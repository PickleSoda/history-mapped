<?php

declare(strict_types=1);

namespace App\Actions\Entity;

use App\Models\Entity;
use App\Models\EntityPhase;
use App\Models\EntityRelationship;
use Illuminate\Support\Facades\DB;

/**
 * Load one resources/entity-profiles/*.json file (or one document of a
 * written-text batch, see LoadEntityTextsCommand): an entity's general
 * summary, significance, long description, dated phases and rewritten
 * relationship texts. Every part is optional; a part the document leaves out
 * is left alone.
 *
 *   { "id": "<entity uuid>",                              (or wikidata / name)
 *     "wikidata": "Q34266", "name": "Russian Empire",
 *     "summary": "…", "significance": "…", "description": "…",
 *     "phases": [{ "start": 1721, "end": 1762, "title": "…", "summary": "…" }],
 *     "relationships": [{ "other": "Q…", "other_name": "…", "type": "rules",
 *                         "year": 1762, "description": "…" }],
 *     "sources": ["wiki:Russian Empire#History"] }
 *
 * The entity is found by `id`, else like a description file's (Q-id, else
 * unique name). Phases are replaced as a set. The description shares its
 * edit guard (`attributes._description_sync`) with the description files, so
 * either may replace the other's text but neither overwrites an edit. A summary or relationship text is written
 * the first time, and later only while nobody has edited it since the last
 * sync (the sync keeps hashes in `attributes._profile_sync`); `force`
 * overwrites. The summary and significance the first sync replaces are kept
 * in `attributes._summary_before` / `_significance_before`.
 *
 * A relationship is matched among this entity's own rows by the other end
 * (Q-id or exact name), the type and the start year. A relationship belongs
 * to the first profile that wrote it (its id is in that entity's
 * `_profile_sync.relationships`): another profile naming the same row is
 * reported as `owned` and not written, so two profiles never overwrite each
 * other. Rows a profile no longer lists are released. The timeline's copies
 * of the claimed rows' texts (entity_timeline_entries) are refreshed too.
 */
class SyncEntityProfileFileAction
{
    public const SYNC_KEY = '_profile_sync';

    public const BEFORE_KEY = '_summary_before';

    public const SIGNIFICANCE_BEFORE_KEY = '_significance_before';

    /**
     * @return array{status: 'set'|'unchanged'|'edited'|'unresolved'|'invalid', file: string, entity: string|null, message: string|null, phases: int, relationships: array{set: int, unchanged: int, edited: int, owned: list<string>, unmatched: list<string>}}
     */
    public function __invoke(string $path, bool $force = false): array
    {
        $doc = json_decode((string) file_get_contents($path), true);

        return $this->syncDocument(
            is_array($doc) ? $doc : null,
            basename($path),
            'profile:'.pathinfo($path, PATHINFO_FILENAME),
            $force,
        );
    }

    /**
     * `$descriptionIfEmpty` (written-text batches) sets a description only
     * where the entity has none or where an earlier batch wrote it and nobody
     * edited it since (`_description_by` = `writer:…`), so a reviewed
     * description file is never replaced by a generated text. An empty
     * description in such a batch clears a description an earlier batch wrote.
     *
     * @param  array<mixed>|null  $doc
     * @return array{status: 'set'|'unchanged'|'edited'|'unresolved'|'invalid', file: string, entity: string|null, message: string|null, phases: int, relationships: array{set: int, unchanged: int, edited: int, owned: list<string>, unmatched: list<string>}}
     */
    public function syncDocument(?array $doc, string $file, string $createdBy, bool $force = false, bool $descriptionIfEmpty = false): array
    {
        $none = ['set' => 0, 'unchanged' => 0, 'edited' => 0, 'owned' => [], 'unmatched' => []];
        $result = fn (string $status, ?string $entity, ?string $message, int $phases = 0, array $rels = []) => [
            'status' => $status, 'file' => $file, 'entity' => $entity, 'message' => $message,
            'phases' => $phases, 'relationships' => $rels + $none,
        ];

        $error = is_array($doc) ? self::validate($doc) : 'not a JSON object';
        if ($error !== null) {
            return $result('invalid', null, $error);
        }

        $id = (string) ($doc['id'] ?? '');
        $entity = preg_match('/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i', $id)
            ? Entity::query()->where('entity_id', $id)->first()
            : SyncEntityDescriptionFileAction::resolve([
                'wikidata' => (string) ($doc['wikidata'] ?? ''),
                'name' => (string) ($doc['name'] ?? ''),
            ]);
        if ($entity === null) {
            return $result('unresolved', null, 'no unique atlas entity for '.trim($id.' '.($doc['name'] ?? '').' '.($doc['wikidata'] ?? '')));
        }

        $sources = array_values(array_filter($doc['sources'] ?? [], 'is_string'));

        return DB::transaction(function () use ($doc, $entity, $force, $createdBy, $sources, $result, $descriptionIfEmpty) {
            $attributes = is_array($entity->attributes) ? $entity->attributes : [];
            $sync = is_array($attributes[self::SYNC_KEY] ?? null) ? $attributes[self::SYNC_KEY] : [];
            $syncBefore = $sync;
            $changed = false;
            $edited = [];

            // General summary and significance.
            foreach (['summary' => self::BEFORE_KEY, 'significance' => self::SIGNIFICANCE_BEFORE_KEY] as $field => $beforeKey) {
                $text = isset($doc[$field]) ? trim((string) $doc[$field]) : '';
                if ($text === '' || $text === $entity->{$field}) {
                    continue;
                }
                $current = (string) $entity->{$field};
                $untouched = ! isset($sync[$field]) || $current === '' || sha1($current) === $sync[$field];
                if (! $untouched && ! $force) {
                    $edited[] = $field;

                    continue;
                }
                if (! isset($sync[$field]) && $current !== '' && ! isset($attributes[$beforeKey])) {
                    $attributes[$beforeKey] = $current;
                }
                $entity->{$field} = $text;
                $sync[$field] = sha1($text);
                $changed = true;
            }

            // Long description, guarded like the description files.
            $description = isset($doc['description']) ? trim((string) $doc['description']) : '';
            $current = (string) $entity->description;
            $descKey = SyncEntityDescriptionFileAction::SYNC_KEY;
            $byKey = SyncEntityDescriptionFileAction::BY_KEY;
            $writerOwned = str_starts_with((string) ($attributes[$byKey] ?? ''), 'writer:')
                && $current !== '' && sha1($current) === ($attributes[$descKey] ?? null);
            if ($descriptionIfEmpty && $current !== '' && ! $writerOwned) {
                $description = '';
            } elseif ($descriptionIfEmpty && $writerOwned && $description === '' && array_key_exists('description', $doc)) {
                // A later check emptied a text an earlier batch wrote: take it down.
                $entity->description = null;
                unset($attributes[$descKey], $attributes[$byKey]);
                $changed = true;
            }
            if ($description !== '' && $description !== $entity->description) {
                $untouched = $current === '' || sha1($current) === ($attributes[$descKey] ?? null);
                if ($untouched || $force) {
                    $entity->description = $description;
                    $attributes[$descKey] = sha1($description);
                    if ($descriptionIfEmpty) {
                        $attributes[$byKey] = $createdBy;
                    } else {
                        unset($attributes[$byKey]);
                    }
                    $changed = true;
                } else {
                    $edited[] = 'description';
                }
            }

            // Phases, replaced as a set (left alone when the document has none).
            $phases = array_map(fn (array $p) => [
                'start_year' => (int) $p['start'],
                'end_year' => isset($p['end']) ? (int) $p['end'] : null,
                'title' => trim((string) $p['title']),
                'summary' => trim((string) $p['summary']),
                'sources' => array_values(array_filter($p['sources'] ?? $sources, 'is_string')) ?: null,
            ], $doc['phases'] ?? []);
            $hasPhases = array_key_exists('phases', $doc);
            $before = $entity->phases()->get(['start_year', 'end_year', 'title', 'summary', 'sources'])
                ->map(fn (EntityPhase $p) => [
                    'start_year' => $p->start_year, 'end_year' => $p->end_year,
                    'title' => $p->title, 'summary' => $p->summary, 'sources' => $p->sources,
                ])->all();
            if ($hasPhases && $before !== $phases) {
                $entity->phases()->delete();
                foreach ($phases as $p) {
                    $entity->phases()->create($p + ['created_by' => $createdBy]);
                }
                $changed = true;
            }

            // Relationship texts.
            $rels = ['set' => 0, 'unchanged' => 0, 'edited' => 0, 'owned' => [], 'unmatched' => []];
            $relHashes = is_array($sync['relationships'] ?? null) ? $sync['relationships'] : [];
            $hasRels = array_key_exists('relationships', $doc);
            $owners = $hasRels ? $this->otherOwners($entity->entity_id) : [];
            $claimed = [];
            foreach ($doc['relationships'] ?? [] as $r) {
                $text = trim((string) $r['description']);
                $label = ($r['other_name'] ?? $r['other'] ?? '?').' '.$r['type'].' '.($r['year'] ?? '');
                $match = $this->matchRelationship($entity->entity_id, $r);
                if ($match === null) {
                    $rels['unmatched'][] = $label;

                    continue;
                }
                $id = $match->relationship_id;
                if (isset($owners[$id])) {
                    $rels['owned'][] = "{$label} (written by the {$owners[$id]} profile)";

                    continue;
                }
                if ($match->description === $text) {
                    $claimed[$id] = $relHashes[$id] ?? sha1($text);
                    $rels['unchanged']++;

                    continue;
                }
                $untouched = ! isset($relHashes[$id]) || sha1((string) $match->description) === $relHashes[$id];
                if (! $untouched && ! $force) {
                    $claimed[$id] = $relHashes[$id];
                    $rels['edited']++;

                    continue;
                }
                $match->description = $text;
                $match->save();
                $claimed[$id] = sha1($text);
                $rels['set']++;
                $changed = true;
            }
            // A document without relationships (a text-only batch) keeps the
            // rows this entity's profile owns.
            if ($hasRels && $claimed !== []) {
                $sync['relationships'] = $claimed;
                $this->refreshTimelineCopies(array_keys($claimed));
            } elseif ($hasRels) {
                unset($sync['relationships']);
            }

            if ($changed || $sync !== $syncBefore) {
                $attributes[self::SYNC_KEY] = $sync;
                $entity->attributes = $attributes;
                $entity->save();
            }

            $status = $changed ? 'set' : ($edited !== [] || $rels['edited'] > 0 ? 'edited' : 'unchanged');
            $phaseCount = $hasPhases ? count($phases) : $entity->phases()->count();
            $message = $edited !== [] ? implode(', ', $edited).' edited since the last sync; --force overwrites' : null;

            return $result($status, $entity->name, $message, $phaseCount, $rels);
        });
    }

    /**
     * Copy the relationships' texts into the timeline rows derived from them
     * (ProjectEntityTimelineAction copies `rel.description`, and falls back to
     * it for a geometry period with no text of its own).
     *
     * @param  list<string>  $ids
     */
    public static function refreshTimelineCopies(array $ids): void
    {
        $list = '{'.implode(',', $ids).'}';
        DB::update(
            "UPDATE entity_timeline_entries t SET description = r.description
               FROM relationships r
              WHERE t.source_table = 'relationships' AND t.source_id = r.relationship_id
                AND r.relationship_id = ANY(?::uuid[]) AND t.description IS DISTINCT FROM r.description",
            [$list],
        );
        DB::update(
            "UPDATE entity_timeline_entries t SET description = r.description
               FROM geometry_periods gp JOIN relationships r ON r.relationship_id = gp.relationship_id
              WHERE t.source_table = 'geometry_periods' AND t.source_id = gp.geometry_period_id
                AND gp.description IS NULL AND r.relationship_id = ANY(?::uuid[])
                AND t.description IS DISTINCT FROM r.description",
            [$list],
        );
    }

    /**
     * Relationship id → name of the entity whose profile wrote it, for every
     * other profiled entity.
     *
     * @return array<string, string>
     */
    private function otherOwners(string $entityId): array
    {
        $rows = DB::select(
            "SELECT k AS id, e.name
               FROM entities e, jsonb_object_keys(e.attributes->'_profile_sync'->'relationships') k
              WHERE e.attributes @> '{\"_profile_sync\": {}}'::jsonb
                AND jsonb_typeof(e.attributes->'_profile_sync'->'relationships') = 'object'
                AND e.entity_id <> ?::uuid",
            [$entityId],
        );

        $owners = [];
        foreach ($rows as $row) {
            $owners[$row->id] = $row->name;
        }

        return $owners;
    }

    /**
     * The one relationship of this entity a file row names, or null when none
     * or several match.
     *
     * @param  array<string, mixed>  $row
     */
    private function matchRelationship(string $entityId, array $row): ?EntityRelationship
    {
        $other = (string) ($row['other'] ?? '');
        $otherName = (string) ($row['other_name'] ?? '');
        $year = isset($row['year']) ? (int) $row['year'] : null;

        $matches = EntityRelationship::query()
            ->select('relationships.*')
            ->join('entities as other', fn ($join) => $join->whereRaw(
                'other.entity_id = CASE WHEN relationships.source_entity_id = ?::uuid '
                .'THEN relationships.target_entity_id ELSE relationships.source_entity_id END',
                [$entityId],
            ))
            ->where(fn ($q) => $q->where('relationships.source_entity_id', $entityId)
                ->orWhere('relationships.target_entity_id', $entityId))
            ->where('relationships.relationship_type', (string) $row['type'])
            ->where(function ($q) use ($other, $otherName) {
                if (preg_match('/^Q[1-9][0-9]*$/', $other)) {
                    $q->orWhere('other.wikidata_id', $other);
                }
                if ($otherName !== '') {
                    $q->orWhere('other.name', $otherName);
                }
            })
            ->when($year !== null, fn ($q) => $q->where('relationships.start_year', $year))
            ->limit(2)
            ->get();

        return $matches->count() === 1 ? $matches->first() : null;
    }

    /**
     * Why a profile document is unusable, or null when it is fine.
     *
     * @param  array<mixed>  $doc
     */
    public static function validate(array $doc): ?string
    {
        if (! is_string($doc['id'] ?? null) && ! is_string($doc['wikidata'] ?? null) && ! is_string($doc['name'] ?? null)) {
            return 'needs id, wikidata or name';
        }
        foreach (['summary', 'significance', 'description'] as $field) {
            if (isset($doc[$field]) && ! is_string($doc[$field])) {
                return "{$field} must be a string";
            }
        }

        $previousEnd = null;
        foreach (array_values($doc['phases'] ?? []) as $i => $p) {
            $n = $i + 1;
            if (! is_array($p) || ! is_int($p['start'] ?? null) || ! is_string($p['title'] ?? null) || ! is_string($p['summary'] ?? null)
                || trim($p['title']) === '' || trim($p['summary']) === '') {
                return "phase {$n} needs an integer start, a title and a summary";
            }
            $end = $p['end'] ?? null;
            if ($end !== null && (! is_int($end) || $end < $p['start'])) {
                return "phase {$n} ends before it starts";
            }
            if ($previousEnd === PHP_INT_MAX) {
                return 'only the last phase may be open-ended';
            }
            if ($previousEnd !== null && $p['start'] < $previousEnd) {
                return "phase {$n} overlaps the one before it";
            }
            $previousEnd = $end ?? PHP_INT_MAX;
        }

        foreach (array_values($doc['relationships'] ?? []) as $i => $r) {
            $n = $i + 1;
            if (! is_array($r) || ! is_string($r['type'] ?? null) || ! is_string($r['description'] ?? null) || trim($r['description']) === '') {
                return "relationship {$n} needs a type and a description";
            }
            if (! is_string($r['other'] ?? null) && ! is_string($r['other_name'] ?? null)) {
                return "relationship {$n} needs other (Q-id) or other_name";
            }
            if (isset($r['year']) && ! is_int($r['year'])) {
                return "relationship {$n}: year must be an integer";
            }
        }

        return null;
    }
}
