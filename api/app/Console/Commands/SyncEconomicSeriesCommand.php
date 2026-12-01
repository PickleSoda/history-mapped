<?php

declare(strict_types=1);

namespace App\Console\Commands;

use App\Actions\Economy\SyncEconomicSeriesAction;
use Illuminate\Console\Command;

/**
 * Load country economic series (GDP per person, population) from
 * database/data/economy/*.json, each file replacing its source's rows.
 * Idempotent; run after a content load.
 *
 *   php artisan economy:sync
 *
 * Design: docs/superpowers/specs/2026-12-01-country-economy-series-design.md
 */
class SyncEconomicSeriesCommand extends Command
{
    protected $signature = 'economy:sync
        {--path= : Read this directory instead of database/data/economy}';

    protected $description = 'Load country GDP per person and population series from database/data/economy/*.json';

    public function handle(SyncEconomicSeriesAction $sync): int
    {
        $directory = rtrim((string) ($this->option('path') ?: database_path('data/economy')), '/');
        $files = glob($directory.'/*.json') ?: [];
        sort($files);

        foreach ($files as $path) {
            $r = $sync($path);
            $this->components->twoColumnDetail(
                basename($path),
                "{$r['countries']} countries, {$r['values']} values",
            );
            if ($r['missing'] !== []) {
                $this->line('    <fg=yellow>no entity</> '.implode(' ', $r['missing']));
            }
            if ($r['ambiguous'] !== []) {
                $this->line('    <fg=yellow>several entities</> '.implode(' ', $r['ambiguous']));
            }
        }

        if ($files === []) {
            $this->components->warn("No data files in {$directory}.");
        }

        return self::SUCCESS;
    }
}
