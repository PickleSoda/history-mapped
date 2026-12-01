<?php

declare(strict_types=1);

namespace App\Ai\Tools;

use App\Ai\Tools\Concerns\FindsMapStory;
use App\Support\MapStory\MapStoryFile;
use App\Support\MapStory\MapStoryParts;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Laravel\Ai\Tools\Request;
use LogicException;
use Stringable;

/**
 * Read a map story (battle map, epidemic, trade network, chronicle layer…)
 * one part at a time, with the array indices and JSON Pointers that
 * update_map_story patches need. `full` is capped; large stories answer with
 * a hint to read by part. Read-only.
 */
class GetMapStory extends AgentTool
{
    use FindsMapStory;

    /** The most `full` returns; past it, read by part. */
    public const FULL_LIMIT = MapStoryParts::FULL_LIMIT;

    public static function name(): string
    {
        return 'get_map_story';
    }

    public function description(): string
    {
        return 'Read a map story (a battle map or any step-by-step map story) by `slug`, or the story of an `entity_id` / `chronicle_id`. '
            .'`part` keeps it small: overview (meta, text, sources, a step list), sides, units, terrain (the features), steps (one line each), '
            .'step:<step id> (one step in full), or full (the whole document, capped at about 60k characters). '
            .'Every item comes with its JSON Pointer (e.g. /steps/3) for update_map_story. Read before you patch.';
    }

    public function schema(JsonSchema $schema): array
    {
        return [
            'slug' => $schema->string()->description('The story slug, e.g. battle-of-cannae'),
            'entity_id' => $schema->string()->description('Or: the UUID (or exact name) of the entity the story belongs to'),
            'chronicle_id' => $schema->string()->description('Or: the UUID of the chronicle whose map layer it is'),
            'part' => $schema->string()->description('overview (default) | sides | units | terrain | steps | step:<id> | full'),
        ];
    }

    public function handle(Request $request): Stringable|string
    {
        try {
            $story = $this->findStory($request->all());
        } catch (ToolArgumentException $e) {
            return json_encode(['error' => $e->getMessage()], JSON_THROW_ON_ERROR);
        }

        return json_encode(MapStoryParts::render($story, (string) ($request['part'] ?? 'overview')), MapStoryFile::JSON_FLAGS | JSON_THROW_ON_ERROR);
    }

    public function buildParts(array $args): array
    {
        throw new LogicException('GetMapStory is a read-only tool — it does not stage proposals.');
    }

    public function applyPart(array $payload, array $resolved): array
    {
        throw new LogicException('GetMapStory is a read-only tool — it does not apply parts.');
    }
}
