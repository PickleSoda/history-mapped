<?php

declare(strict_types=1);

namespace App\Mcp\Tools\Contribute;

use App\Mcp\Support\Reply;
use App\Models\MapStory;
use App\Support\MapStory\MapStoryParts;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Laravel\Mcp\Request;
use Laravel\Mcp\Response;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;

#[Description('Read a map story\'s source document one part at a time, with the JSON Pointer of every item, to write a propose-story-edit patch. Parts: overview (meta, texts, sources and a step list; the default), sides, units, terrain (the map features), steps (one line each), step:<step id> (one step in full, with its positions and routes) or full (the whole document, capped). Read the part you will change first. Coordinates are [longitude, latitude].')]
#[IsReadOnly]
#[IsIdempotent]
class GetMapStorySource extends ContributeTool
{
    public function schema(JsonSchema $schema): array
    {
        return [
            'slug' => $schema->string()->min(2)->max(200)->description('The story slug, from find-map-stories or get-entity.')->required(),
            'part' => $schema->string()->max(200)->description(MapStoryParts::PARTS.'. Default overview.'),
        ];
    }

    public function handle(Request $request): Response|ResponseFactory
    {
        $input = $request->validate([
            'slug' => ['required', 'string', 'min:2', 'max:200'],
            'part' => ['sometimes', 'nullable', 'string', 'max:200'],
        ]);
        $this->account($request);

        $slug = trim((string) $input['slug']);
        $story = MapStory::query()->where('slug', $slug)->first();
        if ($story === null) {
            return Response::error("No map story has slug \"{$slug}\". Use find-map-stories to find one.");
        }

        $out = MapStoryParts::render($story, (string) ($input['part'] ?? 'overview'));
        if (isset($out['error'])) {
            return Response::error((string) $out['error']);
        }

        return Reply::make(
            "Map story \"{$story->title}\" ({$story->slug}), part {$out['part']}. Pointers are for propose-story-edit.",
            $out,
        );
    }
}
