<?php

declare(strict_types=1);

namespace App\Mcp\Tools;

use App\Actions\MapStory\ListMapStoriesAction;
use App\Http\Api\V1\Resources\MapStorySummaryResource;
use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\Reply;
use App\Mcp\Support\Text;
use App\Models\MapStory;
use App\Support\MapStory\MapStoryVocabulary;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Illuminate\Validation\Rule;
use Laravel\Mcp\Request;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tool;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;

#[Description('Find map stories: animated, step-by-step map accounts of one battle, siege, war, campaign, voyage, trade route, migration, spread or epidemic, with the armies or routes drawn on the map at each step. Search by words in the title, the subject\'s name or the story\'s text, and/or filter by kind. Open one with get-map-story.')]
#[IsReadOnly]
#[IsIdempotent]
class FindMapStories extends Tool
{
    public function schema(JsonSchema $schema): array
    {
        return [
            'query' => $schema->string()->description('Words from the title, the subject (e.g. "Hastings", "Silk Road") or the text.')->min(2)->max(200),
            'kinds' => $schema->array()->items($schema->string()->enum(MapStoryVocabulary::STORY_KINDS))
                ->description('Only these kinds, e.g. ["battle", "siege"].'),
            'limit' => $schema->integer()->description('Stories to return, 1 to 20 (default 10).')->min(1)->max(20),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'stories' => $schema->array()->items($schema->object([
                'slug' => $schema->string()->required(),
                'title' => $schema->string()->required(),
                'kind' => $schema->string()->required(),
                'year' => $schema->integer()->nullable()->required(),
                'step_count' => $schema->integer()->required(),
                'entity' => $schema->object([
                    'id' => $schema->string()->required(),
                    'name' => $schema->string()->required(),
                ])->description('The entity the story is about, when it has one.')->nullable()->required(),
                'chronicle' => $schema->object([
                    'slug' => $schema->string()->required(),
                    'title' => $schema->string()->required(),
                ])->description('The chronicle the story belongs to, when it has one.')->nullable()->required(),
                'matched_on' => $schema->string()->enum(['name', 'text'])->description('With a query: name when the title, slug or subject matches it (listed first), text when only the story\'s prose mentions it.')->nullable()->required(),
                'atlas_url' => $schema->string()->required(),
            ]))->required(),
            'total' => $schema->integer()->required(),
        ];
    }

    public function handle(Request $request, ListMapStoriesAction $list): ResponseFactory
    {
        $input = $request->validate([
            'query' => ['required_without:kinds', 'nullable', 'string', 'min:2', 'max:200'],
            'kinds' => ['required_without:query', 'nullable', 'array', 'min:1', 'max:12'],
            'kinds.*' => ['string', Rule::in(MapStoryVocabulary::STORY_KINDS)],
            'limit' => ['sometimes', 'nullable', 'integer', 'min:1', 'max:20'],
        ], [
            'query.required_without' => 'Give a query, kinds, or both.',
            'kinds.required_without' => 'Give a query, kinds, or both.',
        ]);

        $page = $list([
            'search' => $input['query'] ?? null,
            'kind' => $input['kinds'] ?? null,
            'per_page' => (int) ($input['limit'] ?? 10),
        ]);

        $term = mb_strtolower(trim((string) ($input['query'] ?? '')));
        $rows = array_map(function (MapStory $story) use ($term): array {
            $row = MapStorySummaryResource::row($story);
            $names = mb_strtolower(implode(' ', [$row['title'], $row['slug'], $row['entity']['name'] ?? '']));

            return [
                'slug' => $row['slug'],
                'title' => $row['title'],
                'kind' => $row['kind'],
                'year' => $row['year'],
                'step_count' => (int) $row['step_count'],
                'entity' => $row['entity'] === null ? null : ['id' => $row['entity']['id'], 'name' => $row['entity']['name']],
                'chronicle' => $row['chronicle'],
                'matched_on' => $term === '' ? null : (str_contains($names, $term) || str_contains($names, str_replace(' ', '-', $term)) ? 'name' : 'text'),
                'atlas_url' => AtlasUrl::story($row['slug']),
            ];
        }, $page->items());

        $text = $rows === []
            ? 'No map stories match. Try other words or no kind filter.'
            : sprintf('%d map stor%s of %d: %s.', count($rows), count($rows) === 1 ? 'y' : 'ies', $page->total(), implode('; ', array_map(
                fn (array $r): string => $r['title'].' ('.Text::humanize($r['kind']).($r['year'] !== null ? ', '.Text::year((int) $r['year']) : '').', '.$r['step_count'].' steps'.($r['matched_on'] === 'text' ? ', mentions it in its text' : '').')',
                array_slice($rows, 0, 8),
            )));

        return Reply::make($text, ['stories' => $rows, 'total' => $page->total()]);
    }
}
