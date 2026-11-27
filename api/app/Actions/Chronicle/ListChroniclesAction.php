<?php

declare(strict_types=1);

namespace App\Actions\Chronicle;

use App\Models\Chronicle;
use Illuminate\Contracts\Pagination\LengthAwarePaginator;
use Illuminate\Support\Facades\DB;

class ListChroniclesAction
{
    /**
     * A step's text matches the search (full-text, English stemming). Keep it
     * identical to the expression of the chronicle_entries_narrative_fts_idx
     * index, or the planner reads every step.
     */
    public const STEP_MATCH = "to_tsvector('english', narrative_text) @@ plainto_tsquery('english', ?)";

    /**
     * List chronicles with optional search, status and tag filters.
     *
     * Archived chronicles are left out unless `$includeArchived` is set (the
     * admin index sets it; the public API does not).
     *
     * `search` matches the title, the slug, the description, the name of a tag
     * the chronicle carries ("bronze" finds every Bronze Age chronicle), or the
     * text of any of its steps ("stalingrad" finds the Second World War
     * chronicles that tell of it). Each row then carries `search_steps` (how
     * many steps match) and `search_first_step` (the 0-based position of the
     * first, or null). `tags` filters by slug: AND across facets, OR within a
     * facet (see Tag::filterGroups()). `from` / `to` (years, BCE negative) keep
     * chronicles whose span overlaps.
     *
     * `sort=relevance` (the default with a search) puts title matches first,
     * then the chronicles with the most matching steps, then by impact; it is
     * `impact` without a search.
     *
     * @param  array{search?: string|null, status?: string|null, tags?: list<string>|null, from?: int|null, to?: int|null, sort?: string|null, page?: int, per_page?: int}  $filters
     * @return LengthAwarePaginator<Chronicle>
     */
    public function __invoke(array $filters = [], bool $includeArchived = false): LengthAwarePaginator
    {
        // Columns first: withCount() and the search's match counts add to them.
        $query = Chronicle::query()->select('chronicles.*')->withCount('entries')->with('tags');

        if (! $includeArchived) {
            $query->notArchived();
        }

        $term = trim((string) ($filters['search'] ?? ''));
        $like = '%'.addcslashes($term, '\\%_').'%';
        if ($term !== '') {
            // The matching steps, found once through the full-text index.
            $steps = DB::table('chronicle_entries')
                ->selectRaw('chronicle_id, count(*) AS search_steps, min(sequence_order) AS first_order')
                ->whereRaw(self::STEP_MATCH, [$term])
                ->groupBy('chronicle_id');

            $query->leftJoinSub($steps, 'step_match', 'step_match.chronicle_id', '=', 'chronicles.chronicle_id')
                ->selectRaw('COALESCE(step_match.search_steps, 0) AS search_steps')
                // A position, not a sequence_order: the web's `step` counts entries from 0.
                ->selectRaw('CASE WHEN step_match.first_order IS NULL THEN NULL ELSE (
                    SELECT count(*) FROM chronicle_entries AS before_match
                    WHERE before_match.chronicle_id = chronicles.chronicle_id
                      AND before_match.sequence_order < step_match.first_order
                ) END AS search_first_step')
                ->where(function ($q) use ($like) {
                    $q->where('chronicles.title', 'ilike', $like)
                        ->orWhere('chronicles.slug', 'ilike', $like)
                        ->orWhere('chronicles.description', 'ilike', $like)
                        ->orWhereHas('tags', fn ($t) => $t->where('tags.name', 'ilike', $like))
                        ->orWhereNotNull('step_match.chronicle_id');
                });
        }

        if (! empty($filters['status'])) {
            $query->where('chronicles.status', $filters['status']);
        }

        if (! empty($filters['tags'])) {
            $query->withTags($filters['tags']);
        }

        // Chronicles whose span overlaps the window; an undated one never matches.
        if (isset($filters['from']) || isset($filters['to'])) {
            $query->whereNotNull('chronicles.start_year');
            if (isset($filters['to'])) {
                $query->where('chronicles.start_year', '<=', (int) $filters['to']);
            }
            if (isset($filters['from'])) {
                $query->whereRaw('COALESCE(chronicles.end_year, chronicles.start_year) >= ?', [(int) $filters['from']]);
            }
        }

        $sort = $filters['sort'] ?? ($term !== '' ? 'relevance' : 'recent');
        if ($sort === 'relevance' && $term !== '') {
            $query->orderByRaw('(chronicles.title ILIKE ?) DESC', [$like])
                ->orderByRaw('COALESCE(step_match.search_steps, 0) DESC');
        }
        match ($sort) {
            'chronological' => $query->orderByRaw('chronicles.start_year ASC NULLS LAST')->orderBy('chronicles.title'),
            'title' => $query->orderBy('chronicles.title'),
            'impact', 'relevance' => $query->orderByRaw('chronicles.impact_score DESC NULLS LAST')->orderBy('chronicles.title'),
            default => $query->orderByDesc('chronicles.created_at'),
        };

        $perPage = min((int) ($filters['per_page'] ?? 20), 100);
        $page = max((int) ($filters['page'] ?? 1), 1);

        return $query->paginate($perPage, ['*'], 'page', $page);
    }
}
