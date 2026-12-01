<?php

declare(strict_types=1);

namespace App\Mcp\Tools;

use App\Enums\ChronicleStatus;
use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\Reply;
use App\Mcp\Support\Text;
use App\Models\MapStory;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Laravel\Mcp\Request;
use Laravel\Mcp\Response;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tool;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;

/**
 * A map story as text: what it is about, the sides and units, and each step's narrative. The map
 * itself (positions, moves, routes, areas) stays in the atlas player that atlas_url opens.
 */
#[Description('Read one map story by its slug (from find-map-stories or get-entity\'s map_stories): the introduction, outcome and how certain the reconstruction is, the sides with their commanders, the units, and every step\'s title, time and narrative. Positions and routes are drawn in the atlas, not returned: link the story\'s atlas_url, or a step\'s, for the reader to watch it.')]
#[IsReadOnly]
#[IsIdempotent]
class GetMapStory extends Tool
{
    public const STEPS = 60;

    public const UNITS = 40;

    private const NARRATIVE_CHARS = 1500;

    private const PROSE_CHARS = 1200;

    public function schema(JsonSchema $schema): array
    {
        return [
            'slug' => $schema->string()->description('The story slug, e.g. "battle-of-hastings".')->min(2)->max(200)->required(),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'story' => $schema->object([
                'slug' => $schema->string()->required(),
                'title' => $schema->string()->required(),
                'kind' => $schema->string()->required(),
                'date_label' => $schema->string()->nullable()->required(),
                'year' => $schema->integer()->nullable()->required(),
                'intro' => $schema->string()->nullable()->required(),
                'outcome' => $schema->string()->nullable()->required(),
                'uncertainty' => $schema->string()->description('What in the map is reconstructed or disputed.')->nullable()->required(),
                'entity' => $schema->object([
                    'id' => $schema->string()->required(),
                    'name' => $schema->string()->required(),
                    'atlas_url' => $schema->string()->required(),
                ])->nullable()->required(),
                'chronicle' => $schema->object([
                    'slug' => $schema->string()->required(),
                    'title' => $schema->string()->required(),
                ])->nullable()->required(),
                'sides' => $schema->array()->items($schema->object([
                    'id' => $schema->string()->required(),
                    'name' => $schema->string()->required(),
                    'commanders' => $schema->array()->items($schema->string())->required(),
                ]))->required(),
                'units' => $schema->array()->items($schema->object([
                    'id' => $schema->string()->required(),
                    'label' => $schema->string()->required(),
                    'side' => $schema->string()->nullable()->required(),
                    'strength' => $schema->string()->nullable()->required(),
                ]))->description('Capped at '.self::UNITS.'.')->required(),
                'steps' => $schema->array()->items($schema->object([
                    'n' => $schema->integer()->description('1-based step number.')->required(),
                    'id' => $schema->string()->required(),
                    'title' => $schema->string()->nullable()->required(),
                    'time' => $schema->string()->nullable()->required(),
                    'narrative' => $schema->string()->nullable()->required(),
                    'atlas_url' => $schema->string()->required(),
                ]))->description('Capped at '.self::STEPS.'.')->required(),
                'step_count' => $schema->integer()->required(),
                'sources' => $schema->array()->items($schema->object([
                    'title' => $schema->string()->nullable()->required(),
                    'url' => $schema->string()->nullable()->required(),
                ]))->required(),
                'atlas_url' => $schema->string()->required(),
            ])->required(),
        ];
    }

    public function handle(Request $request): Response|ResponseFactory
    {
        $input = $request->validate(['slug' => ['required', 'string', 'min:2', 'max:200']]);
        $slug = trim((string) $input['slug']);

        $story = MapStory::query()->with(['entity:entity_id,name', 'chronicle:chronicle_id,slug,title,status'])
            ->where('slug', $slug)->first(MapStory::DETAIL_COLUMNS);
        if ($story === null) {
            return Response::error("No map story has slug \"{$slug}\". Use find-map-stories to find one.");
        }

        /** @var array<string, mixed> $doc */
        $doc = json_decode((string) json_encode($story->document ?? new \stdClass), true) ?: [];
        $steps = array_values(array_filter(is_array($doc['steps'] ?? null) ? $doc['steps'] : [], 'is_array'));
        $shown = array_slice($steps, 0, self::STEPS);
        $chronicle = $story->chronicle !== null && $story->chronicle->status !== ChronicleStatus::Archived ? $story->chronicle : null;

        $out = [
            'slug' => $story->slug,
            'title' => (string) $story->title,
            'kind' => (string) $story->kind,
            'date_label' => self::str($doc['date_label'] ?? null),
            'year' => $story->year !== null ? (int) $story->year : null,
            'intro' => Text::limit(self::str($doc['intro'] ?? null), self::PROSE_CHARS),
            'outcome' => Text::limit(self::str($doc['outcome'] ?? null), self::PROSE_CHARS),
            'uncertainty' => Text::limit(self::str($doc['uncertainty'] ?? null), self::PROSE_CHARS),
            'entity' => $story->entity === null ? null : [
                'id' => $story->entity->entity_id,
                'name' => (string) $story->entity->name,
                'atlas_url' => AtlasUrl::entity($story->entity->entity_id),
            ],
            'chronicle' => $chronicle === null ? null : ['slug' => $chronicle->slug, 'title' => (string) $chronicle->title],
            'sides' => array_map(fn (array $s): array => [
                'id' => (string) ($s['id'] ?? ''),
                'name' => (string) ($s['name'] ?? $s['id'] ?? ''),
                'commanders' => array_values(array_filter(array_map(
                    fn ($c): ?string => is_array($c) && isset($c['name'])
                        ? $c['name'].(isset($c['role']) ? ' ('.$c['role'].')' : '')
                        : null,
                    is_array($s['commanders'] ?? null) ? $s['commanders'] : [],
                ))),
            ], array_values(array_filter(is_array($doc['sides'] ?? null) ? $doc['sides'] : [], 'is_array'))),
            'units' => array_map(fn (array $u): array => [
                'id' => (string) ($u['id'] ?? ''),
                'label' => (string) ($u['label'] ?? $u['name'] ?? $u['id'] ?? ''),
                'side' => self::str($u['side'] ?? null),
                'strength' => self::str($u['strength'] ?? null),
            ], array_slice(array_values(array_filter(is_array($doc['units'] ?? null) ? $doc['units'] : [], 'is_array')), 0, self::UNITS)),
            'steps' => array_map(fn (int $i, array $s): array => [
                'n' => $i + 1,
                'id' => (string) ($s['id'] ?? $i),
                'title' => self::str($s['title'] ?? null),
                'time' => self::str($s['time'] ?? $s['date'] ?? null),
                'narrative' => Text::limit(self::str($s['narrative'] ?? null), self::NARRATIVE_CHARS),
                'atlas_url' => AtlasUrl::story($story->slug, $i),
            ], array_keys($shown), $shown),
            'step_count' => count($steps),
            'sources' => array_map(fn (array $s): array => [
                'title' => self::str($s['title'] ?? null),
                'url' => self::str($s['url'] ?? null),
            ], array_values(array_filter(is_array($doc['sources'] ?? null) ? $doc['sources'] : [], 'is_array'))),
            'atlas_url' => AtlasUrl::story($story->slug),
        ];

        $text = sprintf(
            'Map story "%s" (%s%s), %d step(s)%s.%s',
            $out['title'],
            Text::humanize($out['kind']),
            $out['date_label'] !== null ? ', '.$out['date_label'] : ($out['year'] !== null ? ', '.Text::year($out['year']) : ''),
            $out['step_count'],
            $out['step_count'] > self::STEPS ? ', the first '.self::STEPS.' shown' : '',
            $out['intro'] !== null ? ' '.Text::firstSentence($out['intro'], 200).'.' : '',
        );

        return Reply::make($text, ['story' => $out]);
    }

    private static function str(mixed $value): ?string
    {
        if (! is_string($value) && ! is_numeric($value)) {
            return null;
        }
        $value = trim((string) preg_replace('/\s+/u', ' ', (string) $value));

        return $value === '' ? null : $value;
    }
}
