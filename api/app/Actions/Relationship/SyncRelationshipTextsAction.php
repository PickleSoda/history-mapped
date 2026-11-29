<?php

declare(strict_types=1);

namespace App\Actions\Relationship;

use App\Actions\Entity\SyncEntityProfileFileAction;
use Illuminate\Support\Facades\DB;

/**
 * Set generated relationship texts (1–3 sentences each) by relationship id.
 *
 * A text is written when the row has never been loaded (`description_sync`
 * is null), or still holds the text the last load wrote; a text edited since
 * then is kept unless `force`. The text a load replaces the first time is kept
 * in `description_before`. Rows an entity profile owns (its
 * `_profile_sync.relationships`) are never touched: the profile wins. The
 * timeline's copies of the changed texts are refreshed.
 */
class SyncRelationshipTextsAction
{
    public const MIN = 40;

    public const MAX = 600;

    /**
     * @param  list<array<mixed>>  $docs  {id, description}
     * @return array{set: int, unchanged: int, edited: int, owned: int, missing: int, invalid: int}
     */
    public function __invoke(array $docs, bool $force = false): array
    {
        $counts = ['set' => 0, 'unchanged' => 0, 'edited' => 0, 'owned' => 0, 'missing' => 0, 'invalid' => 0];
        $owned = array_flip(array_map(fn ($r) => $r->id, DB::select(
            "SELECT k AS id FROM entities e, jsonb_object_keys(e.attributes->'_profile_sync'->'relationships') k
              WHERE e.attributes @> '{\"_profile_sync\": {}}'::jsonb
                AND jsonb_typeof(e.attributes->'_profile_sync'->'relationships') = 'object'"
        )));

        DB::transaction(function () use ($docs, $force, $owned, &$counts) {
            $changed = [];
            foreach ($docs as $doc) {
                $id = is_string($doc['id'] ?? null) ? $doc['id'] : '';
                $text = is_string($doc['description'] ?? null) ? trim($doc['description']) : '';
                $len = mb_strlen($text);
                if (! preg_match('/^[0-9a-f-]{36}$/i', $id) || $len < self::MIN || $len > self::MAX) {
                    $counts['invalid']++;

                    continue;
                }
                if (isset($owned[$id])) {
                    $counts['owned']++;

                    continue;
                }
                $row = DB::selectOne(
                    'SELECT description, description_sync FROM relationships WHERE relationship_id = ?::uuid',
                    [$id],
                );
                if ($row === null) {
                    $counts['missing']++;

                    continue;
                }
                $current = (string) $row->description;
                if ($text === $current) {
                    $counts['unchanged']++;

                    continue;
                }
                $untouched = $row->description_sync === null || $current === '' || sha1($current) === $row->description_sync;
                if (! $untouched && ! $force) {
                    $counts['edited']++;

                    continue;
                }
                DB::update(
                    'UPDATE relationships SET description = ?, description_sync = ?,
                            description_before = COALESCE(description_before, ?)
                      WHERE relationship_id = ?::uuid',
                    [$text, sha1($text), $current === '' ? null : $current, $id],
                );
                $changed[] = $id;
                $counts['set']++;
            }
            if ($changed !== []) {
                SyncEntityProfileFileAction::refreshTimelineCopies($changed);
            }
        });

        return $counts;
    }
}
