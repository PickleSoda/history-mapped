<?php

declare(strict_types=1);

namespace App\Console\Commands;

use App\Actions\Relationship\SyncRelationshipTextsAction;
use Illuminate\Console\Command;

/**
 * Load batches of generated relationship texts: JSON lines with `id` (the
 * relationship id) and `description`. Written by the relationship writer
 * agents (python -m pipeline.writer rels-…).
 *
 *   php artisan relationship-texts:load storage/app/relationship-texts/*\/texts.jsonl
 */
class LoadRelationshipTextsCommand extends Command
{
    protected $signature = 'relationship-texts:load
        {path* : JSON-lines files}
        {--force : Overwrite texts edited since the last load}';

    protected $description = 'Set relationship descriptions from generated-text batches';

    public function handle(SyncRelationshipTextsAction $sync): int
    {
        $total = [];
        foreach ((array) $this->argument('path') as $path) {
            if (! is_file($path)) {
                $this->components->error("No such file: {$path}");

                return self::FAILURE;
            }
            $docs = [];
            foreach (file($path, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $line) {
                $doc = json_decode($line, true);
                if (is_array($doc) && ($doc['skip'] ?? false) !== true && ($doc['kept'] ?? false) !== true) {
                    $docs[] = $doc;
                }
            }
            foreach ($sync($docs, (bool) $this->option('force')) as $k => $n) {
                $total[$k] = ($total[$k] ?? 0) + $n;
            }
        }
        $this->components->info(collect($total)->filter()->map(fn (int $n, string $k) => "{$n} {$k}")->implode(', ') ?: 'Nothing to load.');

        return ($total['invalid'] ?? 0) > 0 ? self::FAILURE : self::SUCCESS;
    }
}
