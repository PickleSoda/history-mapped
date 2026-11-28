<?php

declare(strict_types=1);

namespace App\Actions\MapStory;

use App\Http\Api\V1\Resources\MapStorySummaryResource;
use App\Models\MapStory;
use Illuminate\Contracts\Pagination\LengthAwarePaginator;

class ListMapStoriesAction
{
    /**
     * The words a story tells, for its full-text search: the intro and
     * outcome, the subject and the sides, and every step's title and
     * narrative. A stored generated column (migration 2026_11_28_000002);
     * computing it per row cost ~350 ms at 107 stories.
     */
    private const DOCUMENT_TEXT = 'map_stories.search_vector';

    /**
     * A page of map stories (no documents), with the entity and chronicle
     * each is attached to. `sort`: `year` (oldest first, undated last),
     * `title`, or `relevance` (the default with a search: title or subject
     * matches first, then the stories that tell most of the term); slug
     * breaks ties so pages are stable.
     *
     * `search` matches the title, the slug, the name of the story's entity,
     * or (full-text) what the story tells: "napoleon" finds Austerlitz and
     * Waterloo.
     *
     * @param  array{kind?: list<string>|null, search?: string|null, sort?: string|null, page?: int, per_page?: int}  $filters
     * @return LengthAwarePaginator<MapStory>
     */
    public function __invoke(array $filters = []): LengthAwarePaginator
    {
        $query = MapStory::query()
            ->select(MapStory::SUMMARY_COLUMNS)
            ->with(MapStorySummaryResource::RELATIONS);

        if (! empty($filters['kind'])) {
            $query->whereIn('kind', $filters['kind']);
        }

        $term = trim((string) ($filters['search'] ?? ''));
        $like = '%'.addcslashes($term, '\\%_').'%';
        $named = '(map_stories.title ILIKE ? OR EXISTS (
            SELECT 1 FROM entities WHERE entities.entity_id = map_stories.entity_id AND entities.name ILIKE ?
        ))';
        if ($term !== '') {
            $query->where(function ($q) use ($term, $like, $named) {
                $q->whereRaw($named, [$like, $like])
                    ->orWhere('map_stories.slug', 'ilike', $like)
                    ->orWhereRaw(self::DOCUMENT_TEXT." @@ plainto_tsquery('english', ?)", [$term]);
            });
        }

        $sort = $filters['sort'] ?? ($term !== '' ? 'relevance' : 'year');
        match ($sort) {
            'title' => $query->orderBy('title'),
            'relevance' => $term === ''
                ? $query->orderByRaw('year ASC NULLS LAST')->orderBy('title')
                : $query->orderByRaw("{$named} DESC", [$like, $like])
                    ->orderByRaw('ts_rank('.self::DOCUMENT_TEXT.", plainto_tsquery('english', ?)) DESC", [$term])
                    ->orderByRaw('year ASC NULLS LAST'),
            default => $query->orderByRaw('year ASC NULLS LAST')->orderBy('title'),
        };
        $query->orderBy('slug');

        $perPage = min((int) ($filters['per_page'] ?? 20), 100);
        $page = max((int) ($filters['page'] ?? 1), 1);

        return $query->paginate($perPage, ['*'], 'page', $page)->withQueryString();
    }
}
