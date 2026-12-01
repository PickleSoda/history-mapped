<?php

declare(strict_types=1);

namespace App\Support;

use App\Enums\ContributionKind;
use App\Models\Contribution;
use App\Models\MapStory;
use App\Support\MapStory\JsonPatch;
use App\Support\MapStory\MapStoryFile;
use stdClass;

/**
 * A `story_edit` contribution: a contributor's JSON Patch to a map story, held until a moderator
 * approves it. Its payload:
 *
 *   slug, title       the story as it was when proposed
 *   summary           one line from the contributor: what the patch does
 *   ops               the RFC 6902 operations, applied all or none
 *   changes           per op, the value before and after, for the review page
 *   base_hash         hash of the authored document the patch was checked against
 *   warnings          the story checker's warnings for the patched document
 *
 * The patch may not touch the story's identity (slug, kind, schema, subject entity or chronicle).
 */
final class StoryEditProposal
{
    /** The most operations one proposal may carry. */
    public const MAX_OPS = 40;

    /** The most characters the operations may take as JSON. */
    public const MAX_OPS_CHARS = 40000;

    /** Top-level keys a contributor's patch may not touch. */
    public const LOCKED = ['schema', 'slug', 'kind', 'entity', 'chronicle'];

    /** A before or after value is cut to this many characters on the review page. */
    private const VALUE_CHARS = 1500;

    /** Hash of a story's authored document, to tell whether it changed since a proposal. */
    public static function hash(MapStory $story): string
    {
        return sha1((string) json_encode(MapStoryFile::authored($story->document), MapStoryFile::JSON_FLAGS));
    }

    /**
     * Problems with the operations' shape, before any is tried on the document.
     *
     * @return list<string>
     */
    public static function shapeErrors(mixed $ops): array
    {
        if (! is_array($ops) || ! array_is_list($ops) || $ops === []) {
            return ['Send the operations as a non-empty list.'];
        }
        if (count($ops) > self::MAX_OPS) {
            return ['At most '.self::MAX_OPS.' operations in one proposal; split it.'];
        }
        if (strlen((string) json_encode($ops)) > self::MAX_OPS_CHARS) {
            return ['The operations are too large (over '.self::MAX_OPS_CHARS.' characters); split the proposal.'];
        }

        $errors = [];
        foreach ($ops as $i => $op) {
            $n = $i + 1;
            if (! is_array($op) || ! in_array($op['op'] ?? null, JsonPatch::OPS, true)) {
                $errors[] = "Operation {$n}: `op` must be one of ".implode(', ', JsonPatch::OPS).'.';

                continue;
            }
            foreach (in_array($op['op'], ['move', 'copy'], true) ? ['path', 'from'] : ['path'] as $key) {
                $pointer = $op[$key] ?? null;
                if (! is_string($pointer) || ! str_starts_with($pointer, '/')) {
                    $errors[] = "Operation {$n}: `{$key}` must be a JSON Pointer such as /steps/2/narrative.";
                } elseif (in_array(self::root($pointer), self::LOCKED, true)) {
                    $errors[] = "Operation {$n}: /".self::root($pointer).' cannot be changed by a proposal.';
                }
            }
            if (in_array($op['op'], ['add', 'replace', 'test'], true) && ! array_key_exists('value', $op)) {
                $errors[] = "Operation {$n}: `{$op['op']}` needs a `value`.";
            }
        }

        return $errors;
    }

    /**
     * Before and after per operation, for the review page.
     *
     * @param  list<array<string, mixed>>  $ops
     * @return list<array{op: string, path: string, from: string|null, before: string|null, after: string|null}>
     */
    public static function changes(stdClass $current, stdClass $patched, array $ops): array
    {
        return array_map(function (array $op) use ($current, $patched): array {
            $path = (string) $op['path'];
            $from = isset($op['from']) ? (string) $op['from'] : null;

            return [
                'op' => (string) $op['op'],
                'path' => $path,
                'from' => $from,
                'before' => match ($op['op']) {
                    'add' => null,
                    'move', 'copy' => self::show(self::at($current, (string) $from)),
                    default => self::show(self::at($current, $path)),
                },
                'after' => match ($op['op']) {
                    'remove', 'test' => null,
                    default => self::show(self::at($patched, $path)),
                },
            ];
        }, $ops);
    }

    public static function isStale(Contribution $c): bool
    {
        $story = $c->target_id === null ? null : MapStory::query()->find($c->target_id, ['story_id', 'document']);

        return $story === null || self::hash($story) !== ($c->payload['base_hash'] ?? null);
    }

    public static function summary(Contribution $c): string
    {
        $p = $c->payload ?? [];

        return 'Map story edit: '.($p['title'] ?? $p['slug'] ?? '?').' — '.($p['summary'] ?? count($p['ops'] ?? []).' change(s)');
    }

    public static function is(Contribution $c): bool
    {
        return $c->kind === ContributionKind::StoryEdit;
    }

    private static function root(string $pointer): string
    {
        return str_replace(['~1', '~0'], ['/', '~'], explode('/', $pointer, 3)[1] ?? '');
    }

    private static function at(stdClass $doc, string $pointer): mixed
    {
        try {
            return JsonPatch::at($doc, $pointer);
        } catch (\Throwable) {
            return null;
        }
    }

    private static function show(mixed $value): ?string
    {
        if ($value === null) {
            return null;
        }
        $text = is_string($value) ? $value : (string) json_encode($value, MapStoryFile::JSON_FLAGS | JSON_PRETTY_PRINT);

        return mb_strlen($text) > self::VALUE_CHARS ? mb_substr($text, 0, self::VALUE_CHARS - 1).'…' : $text;
    }
}
