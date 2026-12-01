<?php

declare(strict_types=1);

namespace App\Actions\Entity;

use App\Models\Entity;
use App\Support\Discover\DiscoverEntities;

/**
 * The atlas entities that an entity's attributes point at through Wikidata
 * references (`{"label": "Vilnius", "wikidata_id": "Q216"}`, alone, in a
 * list or inside a list item), keyed by QID, so the entity page can link
 * them in the app instead of out to Wikidata. One query; only entities the
 * atlas shows. A QID no atlas entity holds is simply absent.
 */
class ResolveAttributeEntitiesAction
{
    /** More references than any real row holds (roles top out near 40). */
    private const MAX_QIDS = 200;

    /**
     * @param  array<string, mixed>  $attributes  The public attributes (EntityResource::publicAttributes)
     * @return array<string, array{id: string, name: string}>
     */
    public function __invoke(array $attributes): array
    {
        $qids = [];
        $this->collect($attributes, $qids);
        if ($qids === []) {
            return [];
        }

        return Entity::query()
            ->whereIn('wikidata_id', array_slice(array_keys($qids), 0, self::MAX_QIDS))
            ->whereIn('verification_status', DiscoverEntities::VISIBLE_STATUSES)
            ->get(['entity_id', 'name', 'wikidata_id'])
            ->mapWithKeys(fn (Entity $e): array => [$e->wikidata_id => ['id' => $e->entity_id, 'name' => $e->name]])
            ->all();
    }

    /**
     * Every `wikidata_id` that looks like a QID, anywhere in the value.
     *
     * @param  array<string, true>  $qids
     */
    private function collect(mixed $value, array &$qids): void
    {
        if (! is_array($value)) {
            return;
        }
        foreach ($value as $key => $item) {
            if ($key === 'wikidata_id' && is_string($item) && preg_match('/^Q\d+$/', $item) === 1) {
                $qids[$item] = true;
            } else {
                $this->collect($item, $qids);
            }
        }
    }
}
