<?php

declare(strict_types=1);

namespace App\Mcp\Tools;

use App\Actions\Entity\ListEntitiesAction;
use App\DTOs\EntityFilterData;
use App\Enums\EntityGroup;
use App\Enums\EntityType;
use App\Http\Api\V1\Controllers\EntityController;
use App\Mcp\Resources\YearMapApp;
use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\EntityCards;
use App\Mcp\Support\EntitySearch;
use App\Mcp\Support\OutputSchemas;
use App\Mcp\Support\Reply;
use App\Mcp\Support\Text;
use App\Models\Entity;
use App\Support\PgSettings;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Illuminate\Contracts\Pagination\LengthAwarePaginator;
use Illuminate\Support\Facades\DB;
use Illuminate\Validation\Rule;
use Laravel\Mcp\Request;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Attributes\RendersApp;
use Laravel\Mcp\Server\Tool;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;

#[Description('What the atlas has on the map in a given year: entities that existed then and have a point on the map, most historically important first. Narrow it with a bounding box [west, south, east, north] or a region slug such as "western-europe", and with entity types. Years are signed (BC negative, no year 0). Results are capped; the list is the top of a larger set.')]
#[RendersApp(resource: YearMapApp::class)]
#[IsReadOnly]
#[IsIdempotent]
class WhatWasHappening extends Tool
{
    /** Every point on the map lies inside this box; it is how "has a point" is asked of the index. */
    private const WORLD = [-180.0, -90.0, 180.0, 90.0];

    /**
     * Impact is coarse: in 1066 seventy placed polities share the top score (98), from the Kingdom of
     * England to Shimotsuke Province, and their order was arbitrary. So the tool takes a pool of the most
     * important, adds the year's own short events (a battle of that year sits at 92, under every one of
     * them) and the entities the chronicles mention most, and ranks the lot by impact + chronicle mentions
     * (as search does, capped) + a bonus for an event of the year. Ties go by mentions, then name, so the
     * view's year stepper gets a stable list.
     */
    private const POOL = 150;

    private const EVENTS = 60;

    /** The entities the chronicles mention most, so a much-told one at a tied impact is not cut from the pool. */
    private const NARRATED = 60;

    /** An event spanning at most this many years that includes the year is "of the year". */
    private const EVENT_SPAN = 10;

    private const EVENT_BONUS = 10.0;

    public function schema(JsonSchema $schema): array
    {
        return [
            'year' => $schema->integer()->description('Signed year: 1066 is AD 1066, -44 is 44 BC.')->required(),
            'bbox' => $schema->array()->items($schema->number())->min(4)->max(4)
                ->description('Bounding box [west, south, east, north] in degrees. Not with region.'),
            'region' => $schema->string()->description('Region tag slug, e.g. "western-europe", "east-asia", "egypt". Not with bbox.'),
            'types' => $schema->array()->items($schema->string()->enum(array_column(EntityType::cases(), 'value')))
                ->description('Only these entity types, e.g. ["event_battle", "city"].'),
            'limit' => $schema->integer()->description('Entities to return, 1 to 50 (default 25).')->min(1)->max(50),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'year' => $schema->integer()->required(),
            'bbox' => $schema->array()->items($schema->number())->description('[west, south, east, north] when one was given.')->nullable()->required(),
            'region' => $schema->string()->nullable()->required(),
            'types' => $schema->array()->items($schema->string())->nullable()->required(),
            'entities' => OutputSchemas::entityList($schema)->required(),
            'total' => $schema->integer()->description('Matches, counted only up to a cap.')->required(),
            'total_capped' => $schema->boolean()->required(),
            'atlas_url' => $schema->string()->description('The map at this year.')->required(),
        ];
    }

    public function handle(Request $request, ListEntitiesAction $list): ResponseFactory
    {
        $input = $request->validate([
            'year' => ['required', 'integer', 'between:-100000,9999', 'not_in:0'],
            'bbox' => ['sometimes', 'nullable', 'array', 'size:4', 'prohibits:region'],
            'bbox.*' => ['numeric'],
            'bbox.0' => ['numeric', 'between:-180,180'],
            'bbox.1' => ['numeric', 'between:-90,90'],
            'bbox.2' => ['numeric', 'between:-180,180', 'gte:bbox.0'],
            'bbox.3' => ['numeric', 'between:-90,90', 'gte:bbox.1'],
            'region' => ['sometimes', 'nullable', 'string', Rule::exists('tags', 'slug')->where('facet', 'region')],
            'types' => ['sometimes', 'nullable', 'array', 'max:30'],
            'types.*' => ['string', Rule::enum(EntityType::class)],
            'limit' => ['sometimes', 'nullable', 'integer', 'min:1', 'max:50'],
        ], [
            'region.exists' => 'Unknown region. Use a region tag slug from GET /api/v1/tags, e.g. "western-europe".',
            'bbox.*.gte' => 'bbox must be [west, south, east, north] with west <= east and south <= north.',
            'bbox.prohibits' => 'Give a bbox or a region, not both.',
        ]);

        $year = (int) $input['year'];
        $bbox = isset($input['bbox']) ? array_map('floatval', array_values($input['bbox'])) : null;
        $region = $input['region'] ?? null;
        $types = $input['types'] ?? null;
        $limit = (int) ($input['limit'] ?? 25);

        // Every case filters by the world box when no narrower one is given:
        // that restricts to entities with a primary point, through the GiST index.
        [$west, $south, $east, $north] = $bbox ?? self::WORLD;
        $filters = EntityFilterData::fromArray([
            'exists_at' => $year,
            'bbox_min_lng' => $west,
            'bbox_min_lat' => $south,
            'bbox_max_lng' => $east,
            'bbox_max_lat' => $north,
            'tags' => $region !== null ? [$region] : null,
            'types' => $types,
            'sort' => 'impact',
            'per_page' => max(self::POOL, 4 * $limit),
        ]);
        $run = fn (): LengthAwarePaginator => $list($filters, totalCap: EntityController::LIST_TOTAL_CAP);
        // Plain index scans off when typed. With an entity type in the filter Postgres walks the impact index
        // backwards, testing every entity for the type, year and point (battles in 1800: 500 ms; people, of
        // whom none are placed, 1.3 s plus a 1.1 s count). Without them it starts from the type, year and
        // spatial indexes instead (36 ms and 0.26 s). Left on for the untyped search, where the impact walk
        // finds 25 rows at once.
        $page = $types !== null ? PgSettings::with(['enable_indexscan' => 'off'], $run) : $run();

        $box = [$west, $south, $east, $north];
        $events = $this->eventsOfTheYear($year, $box, $region, $types);
        $narrated = $this->mostNarrated($year, $box, $region, $types);
        [$ranked, $yearEvents] = $this->rank([...$page->items(), ...$events, ...$narrated], $year, $limit);
        $cards = EntityCards::summaries($ranked);
        $capped = (bool) ($page->totalCapped ?? false);
        $names = array_map(
            fn (array $e): string => $e['name'].' ('.$e['type_label'].($e['date_label'] ? ', '.$e['date_label'] : '').')',
            array_slice($cards, 0, 8),
        );
        $where = $region !== null ? ' in '.Text::humanize($region) : ($bbox !== null ? ' in the box' : '');
        $text = $cards === []
            ? 'Nothing with a point on the map in '.Text::year($year).$where.'.'
            : sprintf(
                '%s%d mapped entities existed in %s%s; showing the top %d by importance. %s.%s',
                $capped ? 'More than ' : '',
                $page->total(),
                Text::year($year),
                $where,
                count($cards),
                implode('; ', $names),
                $yearEvents === [] || count($yearEvents) === count($cards) ? '' : ' Events of the year: '.implode('; ', array_slice($yearEvents, 0, 8)).'.',
            );

        return Reply::make($text, [
            'year' => $year,
            'bbox' => $bbox,
            'region' => $region,
            'types' => $types,
            'entities' => $cards,
            'total' => $page->total(),
            'total_capped' => $capped,
            'atlas_url' => AtlasUrl::map($year),
        ]);
    }

    /**
     * The year's short events in the same box, region and types, most important first.
     *
     * @param  array{0: float, 1: float, 2: float, 3: float}  $box
     * @param  list<string>|null  $types
     * @return list<Entity>
     */
    private function eventsOfTheYear(int $year, array $box, ?string $region, ?array $types): array
    {
        $eventTypes = array_values(array_filter(
            EntityType::cases(),
            fn (EntityType $t): bool => $t->group() === EntityGroup::Event && ($types === null || in_array($t->value, $types, true)),
        ));
        if ($eventTypes === []) {
            return [];
        }

        // Typed, so start from the type, year and spatial indexes rather than walking the impact index.
        return PgSettings::with(['enable_indexscan' => 'off'], fn (): array => Entity::query()->withGeoJson()
            ->ofTypes($eventTypes)
            ->inBbox(...$box)
            ->existsAt($year)
            ->when($region !== null, fn ($q) => $q->withTags([$region]))
            ->orderByImpact()
            ->limit(self::EVENTS)
            ->get()
            ->all());
    }

    /**
     * The entities of the year, box, region and types that the chronicles mention most.
     *
     * @param  array{0: float, 1: float, 2: float, 3: float}  $box
     * @param  list<string>|null  $types
     * @return list<Entity>
     */
    private function mostNarrated(int $year, array $box, ?string $region, ?array $types): array
    {
        $mentions = DB::table('chronicle_entry_entities')->selectRaw('entity_id, count(*) AS mentions')->groupBy('entity_id');

        return Entity::query()->withGeoJson()
            ->joinSub($mentions, 'narrated', 'narrated.entity_id', '=', 'entities.entity_id')
            ->when($types !== null, fn ($q) => $q->ofTypes(array_map(fn (string $t): EntityType => EntityType::from($t), $types)))
            ->inBbox(...$box)
            ->existsAt($year)
            ->when($region !== null, fn ($q) => $q->withTags([$region]))
            ->orderByDesc('narrated.mentions')
            ->limit(self::NARRATED)
            ->get()
            ->all();
    }

    /**
     * The top $limit by score, of which up to a third are reserved for the year's own events.
     *
     * @param  list<Entity>  $entities
     * @return array{0: list<Entity>, 1: list<string>} the entities, and the names of the year's events among them
     */
    private function rank(array $entities, int $year, int $limit): array
    {
        $byId = collect($entities)->keyBy('entity_id');
        $ids = $byId->keys()->all();
        $years = EntityCards::years($ids);
        $mentions = DB::table('chronicle_entry_entities')
            ->whereIn('entity_id', $ids)
            ->groupBy('entity_id')
            ->selectRaw('entity_id, count(*) AS n')
            ->pluck('n', 'entity_id');

        $rows = [];
        foreach ($byId as $id => $e) {
            [$start, $end] = $years[$id] ?? [null, null];
            $event = $e->entity_type?->group() === EntityGroup::Event;
            // Undated rows "exist" in every year, and an event with no end year never ends: neither is news.
            if (($start === null && $end === null) || ($event && $end === null && $start !== null && $year - $start > self::EVENT_SPAN)) {
                continue;
            }
            $ofTheYear = $event && $start !== null && $start <= $year && ($end ?? $start) >= $year
                && ($end ?? $start) - $start <= self::EVENT_SPAN;
            $score = (float) ($e->impact_score ?? 0)
                + EntitySearch::prominence((int) ($mentions[$id] ?? 0))
                + ($ofTheYear ? self::EVENT_BONUS : 0.0);
            $told = (int) ($mentions[$id] ?? 0);
            $rows[] = ['score' => $score, 'told' => $told, 'name' => mb_strtolower((string) $e->name), 'id' => (string) $id, 'year_event' => $ofTheYear, 'entity' => $e];
        }
        // The mention bonus is capped, so the much-told tie at the top: break ties by mentions, then name.
        usort($rows, fn (array $a, array $b): int => [$b['score'], $b['told'], $a['name'], $a['id']] <=> [$a['score'], $a['told'], $b['name'], $b['id']]);

        $reserved = array_slice(array_values(array_filter($rows, fn (array $r): bool => $r['year_event'])), 0, intdiv($limit, 3));
        $keep = array_flip(array_column($reserved, 'id'));
        foreach ($rows as $r) {
            if (count($keep) >= $limit) {
                break;
            }
            $keep[$r['id']] ??= true;
        }
        $picked = array_values(array_filter($rows, fn (array $r): bool => isset($keep[$r['id']])));

        return [
            array_column($picked, 'entity'),
            array_values(array_map(fn (array $r): string => (string) $r['entity']->name, array_filter($picked, fn (array $r): bool => $r['year_event']))),
        ];
    }
}
