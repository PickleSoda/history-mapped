<?php

declare(strict_types=1);

namespace App\Actions\MapStory;

use Illuminate\Support\Facades\DB;

/**
 * Every map story as a pin for the plain atlas (GET /map-stories/pins): its
 * slug, kind, title, years and a home point, so the atlas can show which
 * stories play around the timeline's year without loading any document.
 *
 * The home point is the story's own opening camera centre; a story without
 * one falls back to the centre of its bounding box. Stories with neither
 * have no place on the map and are left out.
 */
class ListMapStoryPinsAction
{
    /**
     * @return list<array{slug: string, kind: string, title: string, year: int|null, period: array{start: int, end: int}|null, point: array{0: float, 1: float}, step_count: int, entity: string|null}>
     */
    public function __invoke(): array
    {
        $rows = DB::select(<<<'SQL'
            SELECT s.slug, s.kind, s.title, s.year, s.period_start, s.period_end, s.step_count,
                   e.name AS entity,
                   COALESCE((s.document->'camera'->'center'->>0)::float, ST_X(ST_Centroid(s.bbox))) AS lon,
                   COALESCE((s.document->'camera'->'center'->>1)::float, ST_Y(ST_Centroid(s.bbox))) AS lat
            FROM map_stories s
            LEFT JOIN entities e ON e.entity_id = s.entity_id
            ORDER BY s.year ASC NULLS LAST, s.title, s.slug
            SQL);

        $pins = [];
        foreach ($rows as $row) {
            if ($row->lon === null || $row->lat === null) {
                continue;
            }
            $start = $row->period_start ?? $row->year;
            $pins[] = [
                'slug' => $row->slug,
                'kind' => $row->kind,
                'title' => $row->title,
                'year' => $row->year === null ? null : (int) $row->year,
                'period' => $start === null ? null : ['start' => (int) $start, 'end' => (int) ($row->period_end ?? $start)],
                'point' => [round((float) $row->lon, 4), round((float) $row->lat, 4)],
                'step_count' => (int) $row->step_count,
                'entity' => $row->entity,
            ];
        }

        return $pins;
    }

    /** Changes whenever a story is added, removed or re-synced. */
    public function etag(): string
    {
        $row = DB::selectOne('SELECT count(*) AS n, max(updated_at) AS at FROM map_stories');

        return md5('pins:'.$row->n.':'.$row->at);
    }
}
