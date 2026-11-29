<?php

declare(strict_types=1);

namespace App\Console\Commands;

use App\Actions\Entity\SyncEntityProfileFileAction;
use Illuminate\Console\Command;

/**
 * Load entity profiles (general summary, dated phases, relationship texts)
 * from resources/entity-profiles/*.json. Idempotent; texts edited since the
 * last sync are kept unless forced.
 *
 *   php artisan entity-profiles:sync
 *   php artisan entity-profiles:sync russian-empire --force
 *
 * Format and rules: docs/superpowers/specs/2026-11-28-entity-phases-and-enrichment-design.md
 */
class SyncEntityProfilesCommand extends Command
{
    public const DIRECTORY = 'entity-profiles';

    protected $signature = 'entity-profiles:sync
        {slug?* : Only these files (slug or file name)}
        {--force : Overwrite texts edited since the last sync}
        {--path= : Read this directory instead of resources/entity-profiles}';

    protected $description = 'Set entity summaries, phases and relationship texts from resources/entity-profiles/*.json';

    public function handle(SyncEntityProfileFileAction $sync): int
    {
        $directory = rtrim((string) ($this->option('path') ?: resource_path(self::DIRECTORY)), '/');
        $only = array_map(fn (string $s) => basename($s, '.json'), (array) $this->argument('slug'));
        $files = glob($directory.'/*.json') ?: [];
        if ($only !== []) {
            $files = array_values(array_filter($files, fn (string $f) => in_array(basename($f, '.json'), $only, true)));
        }
        sort($files);
        $counts = [];

        foreach ($files as $path) {
            $r = $sync($path, (bool) $this->option('force'));
            $counts[$r['status']] = ($counts[$r['status']] ?? 0) + 1;
            $label = $r['entity'] !== null ? "{$r['file']} → {$r['entity']}" : $r['file'];
            $rels = $r['relationships'];
            $detail = $r['status'];
            if (in_array($r['status'], ['set', 'unchanged', 'edited'], true)) {
                $detail .= " · {$r['phases']} phases · rels {$rels['set']} set, {$rels['unchanged']} same, {$rels['edited']} kept, "
                    .count($rels['owned']).' owned elsewhere, '.count($rels['unmatched']).' unmatched';
            }
            if ($r['message'] !== null) {
                $detail .= " ({$r['message']})";
            }
            $this->components->twoColumnDetail($label, $detail);
            foreach ($rels['unmatched'] as $miss) {
                $this->line("    <fg=yellow>unmatched</> {$miss}");
            }
            foreach ($rels['owned'] as $owned) {
                $this->line("    <fg=yellow>owned</> {$owned}");
            }
        }

        $this->components->info(collect($counts)->map(fn (int $n, string $status) => "{$n} {$status}")->implode(', ') ?: 'No profile files.');

        return ($counts['unresolved'] ?? 0) + ($counts['invalid'] ?? 0) > 0 ? self::FAILURE : self::SUCCESS;
    }
}
