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
 *
 * A pin's period is the story's core: the run of steps that holds most of
 * them. A prologue or epilogue far from the rest (the Whydah found in 1982,
 * the Alhambra Decree revoked in 1968) is left out, so the pin does not stand
 * on the map for centuries in which the story has nothing to show.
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
                   jsonb_path_query_array(s.document::jsonb, '$.steps[*].date') AS dates,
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
            $period = self::corePeriod(json_decode((string) $row->dates, true) ?: [])
                ?? ($start === null ? null : ['start' => (int) $start, 'end' => (int) ($row->period_end ?? $start)]);
            $pins[] = [
                'slug' => $row->slug,
                'kind' => $row->kind,
                'title' => $row->title,
                'year' => $row->year === null ? null : (int) $row->year,
                'period' => $period,
                'point' => [round((float) $row->lon, 4), round((float) $row->lat, 4)],
                'step_count' => (int) $row->step_count,
                'entity' => $row->entity,
            ];
        }

        return $pins;
    }

    /**
     * The years of the story's core: its dated steps, less a prologue or an
     * epilogue of one or two steps that stands apart, at least five years from
     * the rest and further from it than the rest is long. Null when no step
     * is dated.
     *
     * @param  array<mixed>  $dates  each step's `date` ({year, end?: {year}})
     * @return array{start: int, end: int}|null
     */
    public static function corePeriod(array $dates): ?array
    {
        $spans = [];
        foreach ($dates as $d) {
            if (! is_array($d) || ! is_numeric($d['year'] ?? null)) {
                continue;
            }
            $a = (int) $d['year'];
            $b = is_array($d['end'] ?? null) && is_numeric($d['end']['year'] ?? null) ? (int) $d['end']['year'] : $a;
            $spans[] = [min($a, $b), max($a, $b)];
        }
        if ($spans === []) {
            return null;
        }
        usort($spans, fn (array $x, array $y): int => [$x[0], $x[1]] <=> [$y[0], $y[1]]);

        $apart = function (array $part, array $rest, bool $tail): bool {
            $restStart = min(array_column($rest, 0));
            $restEnd = max(array_column($rest, 1));
            $gap = $tail ? min(array_column($part, 0)) - $restEnd : $restStart - max(array_column($part, 1));

            return $gap >= 5 && $gap > $restEnd - $restStart;
        };
        do {
            $trimmed = false;
            foreach ([2, 1] as $n) {
                if (count($spans) - $n < 3) {
                    continue;
                }
                if ($apart(array_slice($spans, -$n), array_slice($spans, 0, -$n), true)) {
                    $spans = array_slice($spans, 0, -$n);
                    $trimmed = true;
                    break;
                }
                if ($apart(array_slice($spans, 0, $n), array_slice($spans, $n), false)) {
                    $spans = array_slice($spans, $n);
                    $trimmed = true;
                    break;
                }
            }
        } while ($trimmed);

        return ['start' => min(array_column($spans, 0)), 'end' => max(array_column($spans, 1))];
    }

    /** Changes whenever a story is added, removed or re-synced. */
    public function etag(): string
    {
        $row = DB::selectOne('SELECT count(*) AS n, max(updated_at) AS at FROM map_stories');

        return md5('pins:'.$row->n.':'.$row->at);
    }
}
