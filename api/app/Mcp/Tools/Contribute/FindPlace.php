<?php

declare(strict_types=1);

namespace App\Mcp\Tools\Contribute;

use App\Enums\EntityType;
use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\Lookups;
use App\Mcp\Support\Reply;
use App\Mcp\Support\Text;
use App\Services\Geo\PlaceFinder;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Illuminate\Validation\Rule;
use Laravel\Mcp\Request;
use Laravel\Mcp\Response;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsOpenWorld;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;
use RuntimeException;
use Throwable;

#[Description('Find where a named place is (a city, island, battlefield, river mouth…) to give propose-entity coordinates. Searches the atlas\'s own entities (names and alternative names) first, then the OpenHistoricalMap gazetteer, which knows historical places and their dates, when no atlas entity has that exact name. Each candidate has lon/lat and a precision: "approximate" means a shared fallback point (a city or country centre), not the place itself. Use the most common English name; pass year to prefer places that existed then. Read-only; the gazetteer allows about one search a second for everyone.')]
#[IsReadOnly]
#[IsIdempotent]
#[IsOpenWorld]
class FindPlace extends ContributeTool
{
    private const SOURCES = ['any', 'atlas', 'ohm'];

    public function schema(JsonSchema $schema): array
    {
        return [
            'name' => $schema->string()->min(2)->max(200)->description('The place name, e.g. "Stamford Bridge" or "Carthage".')->required(),
            'year' => $schema->integer()->description('Prefer atlas places that existed in this signed year (BC negative).'),
            'source' => $schema->string()->enum(self::SOURCES)
                ->description('any (default): the atlas, then OpenHistoricalMap if no atlas entity has that exact name; atlas: the atlas only; ohm: OpenHistoricalMap only.'),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'query' => $schema->string()->required(),
            'candidates' => $schema->array()->items($schema->object([
                'source' => $schema->string()->description('atlas or ohm')->required(),
                'name' => $schema->string()->required(),
                'lon' => $schema->number()->required(),
                'lat' => $schema->number()->required(),
                'precision' => $schema->string()->description('exact or approximate')->required(),
                'detail' => $schema->string()->description('Type and years for an atlas entity; the full name, kind and dates for an OHM feature.')->nullable()->required(),
                'entity_id' => $schema->string()->nullable()->required(),
                'atlas_url' => $schema->string()->nullable()->required(),
            ]))->required(),
            'warnings' => $schema->array()->items($schema->string())->required(),
        ];
    }

    public function handle(Request $request, PlaceFinder $places, Lookups $lookups): Response|ResponseFactory
    {
        $input = $request->validate([
            'name' => ['required', 'string', 'min:2', 'max:200'],
            'year' => ['sometimes', 'nullable', 'integer', 'between:-100000,9999'],
            'source' => ['sometimes', 'nullable', Rule::in(self::SOURCES)],
        ]);
        if (($refused = Lookups::throttle($request->user())) !== null) {
            return Response::error($refused);
        }

        $name = trim((string) $input['name']);
        $source = $input['source'] ?? 'any';
        $year = isset($input['year']) ? (int) $input['year'] : null;
        $warnings = [];

        $atlas = $source === 'ohm' ? [] : $places->searchEntities($name, null, $year, 5);
        $exact = collect($atlas)->contains(fn (array $c): bool => ($c['exact_name'] ?? false) && $c['precision'] === 'exact');
        $ohm = [];
        if ($source === 'ohm' || ($source === 'any' && ! $exact)) {
            try {
                $ohm = $lookups->ohm($name);
            } catch (RuntimeException $e) {
                $warnings[] = $e->getMessage();
            } catch (Throwable $e) {
                report($e);
                $warnings[] = 'The OpenHistoricalMap gazetteer could not be reached, so only the atlas was searched.';
            }
        }

        $candidates = [
            ...array_map(fn (array $c): array => [
                'source' => 'atlas',
                'name' => (string) $c['name'],
                'lon' => (float) $c['lon'],
                'lat' => (float) $c['lat'],
                'precision' => (string) $c['precision'],
                'detail' => self::atlasDetail($c),
                'entity_id' => (string) $c['entity_id'],
                'atlas_url' => AtlasUrl::entity((string) $c['entity_id']),
            ], $atlas),
            ...array_map(fn (array $c): array => [
                'source' => 'ohm',
                'name' => (string) $c['name'],
                'lon' => (float) $c['lon'],
                'lat' => (float) $c['lat'],
                'precision' => (string) ($c['precision'] ?? 'exact'),
                'detail' => implode(' · ', array_filter([
                    $c['display_name'] ?? null,
                    $c['kind'] ?? null,
                    isset($c['start_date']) || isset($c['end_date']) ? ($c['start_date'] ?? '?').'–'.($c['end_date'] ?? '') : null,
                ])) ?: null,
                'entity_id' => null,
                'atlas_url' => null,
            ], $ohm),
        ];

        $text = $candidates === []
            ? "Nothing found for \"{$name}\". Try another spelling, the modern name, or a larger place nearby."
            : implode('; ', array_map(
                fn (array $c): string => sprintf('%s (%s, %.5f, %.5f%s)', $c['name'], $c['source'], $c['lon'], $c['lat'], $c['precision'] === 'approximate' ? ', approximate' : ''),
                array_slice($candidates, 0, 8),
            )).'.';
        if ($warnings !== []) {
            $text .= ' '.implode(' ', $warnings);
        }

        return Reply::make($text, ['query' => $name, 'candidates' => $candidates, 'warnings' => $warnings]);
    }

    /** @param array<string, mixed> $c */
    private static function atlasDetail(array $c): ?string
    {
        $type = Text::typeLabel(EntityType::tryFrom((string) ($c['entity_type'] ?? '')));
        $years = isset($c['start_year']) || isset($c['end_year'])
            ? trim(($c['start_year'] ?? '').'–'.($c['end_year'] ?? ''), '–')
            : null;
        $note = ($c['precision'] ?? null) === 'approximate' ? 'a point shared with other entities' : null;

        return implode(', ', array_filter([$type, $years, $note])) ?: null;
    }
}
