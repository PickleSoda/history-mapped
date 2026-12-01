<?php

declare(strict_types=1);

namespace App\Actions\Contribution;

use App\Enums\ContributionTargetType;
use App\Models\Chronicle;
use App\Models\ChronicleEntry;
use App\Models\Contribution;
use App\Models\Entity;
use App\Models\EntityRelationship;
use App\Models\MapStory;
use App\Support\ContributionFields;
use App\Support\ContributionProposal;
use Illuminate\Support\Collection;
use Illuminate\Support\Str;

/**
 * Human labels, links and live editable-field values for the records a page of
 * contributions edits, in one query per target type. Returns
 * `"{type}:{id}" => {label, admin_url, public_url, fields}`; a deleted target
 * has no key. `fields` lets callers flag stale contributions in bulk.
 */
class DescribeContributionTargetsAction
{
    /**
     * @param  iterable<Contribution>  $contributions
     * @return array<string, array{label: string, admin_url: string|null, public_url: string|null, fields: array<string, string|null>}>
     */
    public function __invoke(iterable $contributions): array
    {
        $contributions = collect($contributions);
        $idsByType = $contributions
            ->filter(fn (Contribution $c) => $c->target_id !== null)
            ->groupBy(fn (Contribution $c) => $c->target_type->value)
            ->map(fn (Collection $group) => $group->pluck('target_id')->unique()->values()->all());

        $out = [];
        foreach ($idsByType as $type => $ids) {
            $described = match (ContributionTargetType::from($type)) {
                ContributionTargetType::Entity => $this->entities($ids),
                ContributionTargetType::Relationship => $this->relationships($ids),
                ContributionTargetType::Chronicle => $this->chronicles($ids),
                ContributionTargetType::ChronicleEntry => $this->entries($ids),
                ContributionTargetType::MapStory => $this->mapStories($ids),
            };
            foreach ($described as $id => $d) {
                $out["{$type}:{$id}"] = $d;
            }
        }

        // A proposal for a new record: its created record once approved, else what it proposes.
        foreach ($contributions->filter(fn (Contribution $c) => $c->isCreate()) as $c) {
            $out[self::key($c)] = ($c->target_id !== null ? ($out["{$c->target_type->value}:{$c->target_id}"] ?? null) : null)
                ?? [
                    'label' => ContributionProposal::label($c),
                    'admin_url' => null,
                    'public_url' => null,
                    'fields' => [],
                ];
        }

        return $out;
    }

    public static function key(Contribution $c): string
    {
        return $c->isCreate() ? "create:{$c->id}" : "{$c->target_type->value}:{$c->target_id}";
    }

    /**
     * @param  list<string>  $ids
     * @return array<string, array{label: string, admin_url: string, public_url: string, fields: array<string, string|null>}>
     */
    private function entities(array $ids): array
    {
        return Entity::query()->whereKey($ids)
            ->with(['aliases' => fn ($q) => $q->select(['alias_id', 'entity_id', 'name'])])
            ->get(['entity_id', 'name', 'summary', 'significance', 'description'])
            ->mapWithKeys(fn (Entity $e) => [$e->entity_id => [
                'label' => $e->name,
                'admin_url' => url('/entities/'.rawurlencode($e->entity_id)),
                'public_url' => self::atlas(['sel' => $e->entity_id, 'full' => '1']),
                'fields' => [
                    ...$e->only(['name', 'summary', 'significance', 'description']),
                    'aliases' => ContributionFields::listText($e->aliases->pluck('name')),
                ],
            ]])
            ->all();
    }

    /**
     * @param  list<string>  $ids
     * @return array<string, array{label: string, admin_url: string, public_url: string, fields: array<string, string|null>}>
     */
    private function relationships(array $ids): array
    {
        return EntityRelationship::query()->whereKey($ids)
            ->with(['sourceEntity:entity_id,name', 'targetEntity:entity_id,name'])
            ->get()
            ->mapWithKeys(fn (EntityRelationship $r) => [$r->relationship_id => [
                'label' => sprintf(
                    '%s → %s (%s)',
                    $r->sourceEntity->name ?? '?',
                    $r->targetEntity->name ?? '?',
                    Str::of($r->relationship_type?->value ?? 'related')->replace('_', ' '),
                ),
                'admin_url' => url('/entities/'.rawurlencode($r->source_entity_id)),
                'public_url' => self::atlas(['sel' => $r->source_entity_id, 'full' => '1']),
                'fields' => ['description' => $r->description],
            ]])
            ->all();
    }

    /**
     * A map story has no prose field a correction targets; `story_edit` proposals patch its document.
     *
     * @param  list<string>  $ids
     * @return array<string, array{label: string, admin_url: string, public_url: string, fields: array<string, string|null>}>
     */
    private function mapStories(array $ids): array
    {
        return MapStory::query()->whereKey($ids)->get(['story_id', 'slug', 'title'])
            ->mapWithKeys(fn (MapStory $s) => [$s->story_id => [
                'label' => (string) ($s->title ?: $s->slug),
                'admin_url' => url('/map-stories/'.rawurlencode($s->slug).'/edit'),
                'public_url' => self::atlas(['story' => $s->slug]),
                'fields' => [],
            ]])
            ->all();
    }

    /**
     * @param  list<string>  $ids
     * @return array<string, array{label: string, admin_url: string, public_url: string, fields: array<string, string|null>}>
     */
    private function chronicles(array $ids): array
    {
        return Chronicle::query()->whereKey($ids)->get(['chronicle_id', 'slug', 'title', 'description'])
            ->mapWithKeys(fn (Chronicle $c) => [$c->chronicle_id => [
                'label' => $c->title,
                'admin_url' => url('/chronicles/'.rawurlencode($c->slug)),
                'public_url' => self::atlas(['chron' => $c->slug, 'full' => '1']),
                'fields' => ['title' => $c->title, 'description' => $c->description],
            ]])
            ->all();
    }

    /**
     * @param  list<string>  $ids
     * @return array<string, array{label: string, admin_url: string, public_url: string, fields: array<string, string|null>}>
     */
    private function entries(array $ids): array
    {
        $entries = ChronicleEntry::query()->whereKey($ids)
            ->with('chronicle:chronicle_id,slug,title')
            ->get(['entry_id', 'chronicle_id', 'sequence_order', 'narrative_text']);

        // The atlas addresses a step by its 0-based position in the tour.
        $positions = [];
        $seen = [];
        ChronicleEntry::query()
            ->whereIn('chronicle_id', $entries->pluck('chronicle_id')->unique())
            ->orderBy('chronicle_id')
            ->orderBy('sequence_order')
            ->get(['entry_id', 'chronicle_id'])
            ->each(function (ChronicleEntry $step) use (&$positions, &$seen): void {
                $positions[$step->entry_id] = $seen[$step->chronicle_id] = ($seen[$step->chronicle_id] ?? -1) + 1;
            });

        return $entries->mapWithKeys(function (ChronicleEntry $e) use ($positions) {
            $step = (int) ($positions[$e->entry_id] ?? 0);
            $chronicle = $e->chronicle;

            return [$e->entry_id => [
                'label' => sprintf('%s · step %d', $chronicle->title ?? 'Chronicle', $step + 1),
                'admin_url' => $chronicle ? url('/chronicles/'.rawurlencode($chronicle->slug)) : url('/chronicles'),
                'public_url' => $chronicle
                    ? self::atlas(['chron' => $chronicle->slug, 'step' => (string) $step, 'full' => '1'])
                    : self::atlas([]),
                'fields' => ['narrative_text' => $e->narrative_text],
            ]];
        })->all();
    }

    /**
     * A link into the public atlas, which lives at `/app` (the site's landing
     * page is `/`).
     *
     * @param  array<string, string>  $params
     */
    private static function atlas(array $params): string
    {
        $base = config('app.frontend_url').'/app';

        return $params === [] ? $base : $base.'?'.http_build_query($params);
    }
}
