<?php

declare(strict_types=1);

namespace App\Console\Commands;

use App\Actions\Entity\SyncEntityProfileFileAction;
use Illuminate\Console\Command;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;

/**
 * Load a batch of written entity texts: JSON lines, one entity each, with
 * `id` (or wikidata / name) and any of summary, significance, description.
 * Written by the entity-writer agents (python -m pipeline.writer); same rules
 * and edit guard as entity-profiles:sync, so a text edited in the admin is
 * kept unless forced, and phases or relationship texts are never touched.
 * A description is only set where the entity has none, even with --force.
 *
 *   php artisan entity-texts:load output/writer/<batch>/texts.jsonl
 */
class LoadEntityTextsCommand extends Command
{
    protected $signature = 'entity-texts:load
        {path* : JSON-lines files}
        {--force : Overwrite texts edited since the last load}';

    protected $description = 'Set entity summaries, significance and descriptions from written-text batches';

    public function handle(SyncEntityProfileFileAction $sync): int
    {
        $counts = [];
        foreach ((array) $this->argument('path') as $path) {
            if (! is_file($path)) {
                $this->components->error("No such file: {$path}");

                return self::FAILURE;
            }
            $batch = basename(dirname((string) realpath($path)));
            foreach (file($path, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $n => $line) {
                $doc = json_decode($line, true);
                if (is_array($doc) && ($doc['skip'] ?? false) === true) {
                    $counts['skipped'] = ($counts['skipped'] ?? 0) + 1; // the writer found no true text to write

                    continue;
                }
                if (is_array($doc)) {
                    // Texts only; the writer's own fields (note, kept_summary) are not loaded.
                    $doc = array_intersect_key($doc, array_flip(['id', 'wikidata', 'name', 'summary', 'significance', 'description']));
                    // A profiled entity (one with dated phases) keeps its profile's summary and significance.
                    if (is_string($doc['id'] ?? null) && Str::isUuid($doc['id'])
                        && DB::table('entity_phases')->where('entity_id', $doc['id'])->exists()) {
                        unset($doc['summary'], $doc['significance']);
                        $counts['profiled'] = ($counts['profiled'] ?? 0) + 1;
                    }
                }
                $r = $sync->syncDocument(is_array($doc) ? $doc : null, basename($path).':'.($n + 1), "writer:{$batch}", (bool) $this->option('force'), descriptionIfEmpty: true);
                $counts[$r['status']] = ($counts[$r['status']] ?? 0) + 1;
                if (! in_array($r['status'], ['set', 'unchanged'], true)) {
                    $this->components->twoColumnDetail("{$r['file']} {$r['entity']}", $r['status'].($r['message'] !== null ? " ({$r['message']})" : ''));
                }
            }
        }
        $this->components->info(collect($counts)->map(fn (int $n, string $status) => "{$n} {$status}")->implode(', ') ?: 'Nothing to load.');

        return ($counts['unresolved'] ?? 0) + ($counts['invalid'] ?? 0) > 0 ? self::FAILURE : self::SUCCESS;
    }
}
