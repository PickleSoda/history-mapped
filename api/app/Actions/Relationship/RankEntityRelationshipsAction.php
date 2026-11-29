<?php

declare(strict_types=1);

namespace App\Actions\Relationship;

use App\Models\EntityRelationship;
use Illuminate\Database\Eloquent\Collection;

/**
 * The relationships worth showing for one entity in a year window, best
 * first: the atlas sidebar's "what was going on then" list.
 *
 * A relationship is in the window when its years overlap [start, end]; one
 * with no end year counts as a point at its start year. Undated rows (most of
 * the bulk import's) are never in a window, so with no window the ranking runs
 * over every row. Order: has a description, then who ruled it or what it was
 * the capital of (the frame of the moment), then the other end's impact
 * score, then closeness to the window's middle.
 */
class RankEntityRelationshipsAction
{
    /**
     * @return array{rows: Collection<int, EntityRelationship>, total: int, in_window: int|null}
     */
    public function __invoke(string $entityId, ?int $start, ?int $end, int $limit): array
    {
        $windowed = $start !== null && $end !== null;
        if ($windowed && $start > $end) {
            [$start, $end] = [$end, $start];
        }

        $base = EntityRelationship::query()
            ->where(fn ($q) => $q->where('source_entity_id', $entityId)->orWhere('target_entity_id', $entityId));

        $total = (clone $base)->count();

        $query = (clone $base)->select('relationships.*')
            ->join('entities as other', fn ($join) => $join->whereRaw(
                'other.entity_id = CASE WHEN relationships.source_entity_id = ?::uuid '
                .'THEN relationships.target_entity_id ELSE relationships.source_entity_id END',
                [$entityId],
            ));

        $inWindow = null;
        if ($windowed) {
            $query->whereNotNull('relationships.start_year')
                ->where('relationships.start_year', '<=', $end)
                ->whereRaw('COALESCE(relationships.end_year, relationships.start_year) >= ?', [$start]);
            $inWindow = (clone $query)->count();
        }

        $mid = $windowed ? intdiv($start + $end, 2) : null;

        $rows = $query
            ->orderByRaw("(relationships.description IS NOT NULL AND relationships.description <> '') DESC")
            ->orderByRaw("(relationships.relationship_type IN ('rules', 'capital_of')) DESC")
            ->orderByRaw('other.impact_score DESC NULLS LAST')
            ->when($mid !== null, fn ($q) => $q->orderByRaw('ABS(relationships.start_year - ?)', [$mid]))
            ->orderBy('relationships.relationship_id')
            ->limit($limit)
            ->with(EntityRelationship::withSummaryEnds())
            ->get();

        return ['rows' => $rows, 'total' => $total, 'in_window' => $inWindow];
    }
}
