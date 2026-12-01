<?php

declare(strict_types=1);

namespace App\Ai;

use App\Models\MapStory;
use App\Support\MapStory\MapStoryFile;

/**
 * What the admin editor has open (a map story and its selected step), sent with each chat message
 * (`focus`). It is checked against the record the chat is bound to: only a story owned by that
 * entity or chronicle counts, and the step is looked up by id, so a stale or foreign focus is
 * dropped rather than trusted. The agents add note() to their instructions.
 */
final class EditorFocus
{
    /**
     * @param  array<string, mixed>  $focus  the request's `focus` (map_story, step_id, dirty)
     * @return array{slug: string, title: string, step_count: int, step_index: int|null, step_id: string|null, step_title: string|null, dirty: bool}|null
     */
    public static function resolve(array $focus, string $contextType, string $contextId): ?array
    {
        $slug = $focus['map_story'] ?? null;
        $owner = match ($contextType) {
            'entity' => 'entity_id',
            'chronicle' => 'chronicle_id',
            default => null,
        };
        if (! is_string($slug) || $slug === '' || $owner === null) {
            return null;
        }

        $story = MapStory::query()->where('slug', $slug)->where($owner, $contextId)->first(['slug', 'title', 'document']);
        if ($story === null) {
            return null;
        }

        $steps = array_values(array_filter(
            (array) (MapStoryFile::toArray(MapStoryFile::authored($story->document))['steps'] ?? []),
            'is_array',
        ));
        $index = null;
        $stepId = is_string($focus['step_id'] ?? null) ? $focus['step_id'] : null;
        foreach ($steps as $i => $step) {
            if ($stepId !== null && ($step['id'] ?? null) === $stepId) {
                $index = $i;
                break;
            }
        }

        return [
            'slug' => $story->slug,
            'title' => (string) $story->title,
            'step_count' => count($steps),
            'step_index' => $index,
            'step_id' => $index === null ? null : $stepId,
            'step_title' => $index === null ? null : (is_string($steps[$index]['title'] ?? null) ? $steps[$index]['title'] : null),
            'dirty' => (bool) ($focus['dirty'] ?? false),
        ];
    }

    /** @param array<string, mixed>|null $focus a resolve() result */
    public static function note(?array $focus): string
    {
        if ($focus === null) {
            return '';
        }

        $lines = ['', '', '## What the editor has open', ''];
        $where = sprintf('The editor has the map story "%s" (slug `%s`, %d steps) open', $focus['title'], $focus['slug'], $focus['step_count']);
        if ($focus['step_index'] !== null) {
            $lines[] = sprintf(
                '%s at step %d%s (id `%s`, JSON Pointer `/steps/%d`). When the user says "this step", "here" or names no step, they mean this one. Read it with get_map_story, part `step:%s`, before you patch it.',
                $where,
                $focus['step_index'] + 1,
                $focus['step_title'] !== null ? ', "'.$focus['step_title'].'"' : '',
                $focus['step_id'],
                $focus['step_index'],
                $focus['step_id'],
            );
        } else {
            $lines[] = $where.'. When the user names no story, they mean this one.';
        }
        if ($focus['dirty']) {
            $lines[] = 'The editor also has unsaved changes. get_map_story returns the last saved version, so if the request depends on those changes, ask the user to save first. An edit applied now does not overwrite their unsaved work: the editor will ask which version to keep.';
        }

        return implode("\n", $lines);
    }
}
