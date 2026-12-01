<?php

declare(strict_types=1);

namespace App\Support\MapStory;

use App\Models\MapStory;
use Illuminate\Support\Str;

/**
 * A map story's authored document one part at a time, each item with the JSON Pointer a patch needs:
 * overview (meta, text, sources, a step list), sides, units, terrain (the features), steps (one line
 * each), step:<id> (one step in full) or full (capped). Shared by the admin assistant's get_map_story
 * and the contributor connector's get-map-story-source.
 */
final class MapStoryParts
{
    /** The most `full` returns; past it, read by part. */
    public const FULL_LIMIT = 60000;

    /** Geometry lists longer than this are summarised outside `full` and `step:<id>`. */
    private const MAX_POINTS = 16;

    public const PARTS = 'overview | sides | units | terrain | steps | step:<id> | full';

    /** @return array<string, mixed> `slug`, `part`, `edited_since_file` and the part (or `error`) */
    public static function render(MapStory $story, string $part): array
    {
        $doc = MapStoryFile::toArray(MapStoryFile::authored($story->document));
        $part = trim($part) ?: 'overview';
        $featuresKey = array_key_exists('terrain', $doc) && ! array_key_exists('features', $doc) ? 'terrain' : 'features';

        $out = ['slug' => $story->slug, 'part' => $part, 'edited_since_file' => $story->isEdited()];

        return $out + match (true) {
            $part === 'overview' => self::overview($doc, $featuresKey),
            $part === 'sides' => ['sides' => self::indexed($doc['sides'] ?? [], '/sides')],
            $part === 'units' => ['units' => self::indexed($doc['units'] ?? [], '/units')],
            $part === 'terrain', $part === 'features' => [
                'features_key' => $featuresKey,
                'features' => self::indexed(array_map(self::compactGeometry(...), $doc[$featuresKey] ?? []), "/{$featuresKey}"),
            ],
            $part === 'steps' => ['steps' => self::stepLines($doc)],
            str_starts_with($part, 'step:') => self::step($doc, substr($part, 5)),
            $part === 'full' => self::full($doc),
            default => ['error' => "Unknown part '{$part}'. Use overview, sides, units, terrain, steps, step:<id> or full."],
        };
    }

    /** @return array<string, mixed> */
    private static function overview(array $doc, string $featuresKey): array
    {
        $meta = array_intersect_key($doc, array_flip([
            'schema', 'slug', 'kind', 'entity', 'chronicle', 'title', 'date_label', 'year', 'period', 'ambient',
            'intro', 'outcome', 'uncertainty', 'sources', 'alt_sites', 'legend', 'camera',
        ]));

        return [
            'document' => $meta,
            'counts' => [
                'sides' => count($doc['sides'] ?? []),
                'units' => count($doc['units'] ?? []),
                $featuresKey => count($doc[$featuresKey] ?? []),
                'steps' => count($doc['steps'] ?? []),
            ],
            'features_key' => $featuresKey,
            'steps' => self::stepLines($doc, false),
            'warnings' => MapStoryWarnings::of($doc),
        ];
    }

    /** @return list<array<string, mixed>> */
    private static function stepLines(array $doc, bool $detail = true): array
    {
        $lines = [];
        foreach (array_values($doc['steps'] ?? []) as $i => $step) {
            $line = ['pointer' => "/steps/{$i}", 'id' => $step['id'] ?? null, 'title' => $step['title'] ?? null];
            foreach (['date', 'time', 'entry'] as $key) {
                if (isset($step[$key])) {
                    $line[$key] = $step[$key];
                }
            }
            if ($detail) {
                $line['narrative'] = Str::limit((string) ($step['narrative'] ?? ''), 160);
                $line['positions'] = array_keys($step['positions'] ?? []);
                $line['moves'] = count($step['moves'] ?? []);
                $line['notes'] = count($step['notes'] ?? []);
                $line['beats'] = count($step['beats'] ?? []);
                $line['feature_states'] = array_keys($step['features'] ?? $step['terrain_state'] ?? []);
                $line['entities'] = array_column($step['entities'] ?? [], 'name');
            }
            $lines[] = $line;
        }

        return $lines;
    }

    /** @return array<string, mixed> */
    private static function step(array $doc, string $id): array
    {
        foreach (array_values($doc['steps'] ?? []) as $i => $step) {
            if (($step['id'] ?? null) === $id) {
                return ['pointer' => "/steps/{$i}", 'step' => $step];
            }
        }

        return ['error' => "No step '{$id}'. Steps: ".implode(', ', array_column($doc['steps'] ?? [], 'id'))];
    }

    /** @return array<string, mixed> */
    private static function full(array $doc): array
    {
        $size = strlen((string) json_encode($doc, MapStoryFile::JSON_FLAGS));
        if ($size > self::FULL_LIMIT) {
            return ['error' => "The document is {$size} characters — too large for part=full. Use part=overview, sides, units, terrain, steps or step:<id>."];
        }

        return ['document' => $doc];
    }

    /**
     * @param  list<array<string, mixed>>  $items
     * @return list<array<string, mixed>>
     */
    private static function indexed(array $items, string $prefix): array
    {
        return array_map(fn (array $item, int $i) => ['pointer' => "{$prefix}/{$i}"] + $item, array_values($items), array_keys(array_values($items)));
    }

    /** @return array<string, mixed> a feature with long lines and areas summarised */
    private static function compactGeometry(array $feature): array
    {
        foreach (['line', 'area'] as $key) {
            $value = $feature[$key] ?? null;
            if (! is_array($value)) {
                continue;
            }
            $points = $key === 'line' ? $value : (is_array($value[0][0] ?? null) ? array_merge(...$value) : $value);
            if (count($points) > self::MAX_POINTS) {
                $lons = array_column($points, 0);
                $lats = array_column($points, 1);
                $feature[$key] = ['summary' => count($points).' points (replace the whole '.$key.' to change it; part=full shows them)',
                    'bbox' => [min($lons), min($lats), max($lons), max($lats)]];
            }
        }

        return $feature;
    }
}
