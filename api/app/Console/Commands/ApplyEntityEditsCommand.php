<?php

declare(strict_types=1);

namespace App\Console\Commands;

use App\Actions\Entity\ApplyEntityEditsAction;
use App\Actions\Entity\BackfillEntityAction;
use App\Models\Entity;
use Illuminate\Console\Command;
use Illuminate\Support\Facades\DB;
use Throwable;

/**
 * Apply a file of guarded entity edits (JSON lines), as the writer corrections
 * planner writes them (`python -m pipeline.writer corrections-plan`):
 *
 *   {"entity_id": "…", "expect": {"temporal_end": 1961}, "set": {"temporal_end": 1910}, "pids": ["p0001"]}
 *
 * Keys: temporal_start and temporal_end (signed years; null clears), entity_type,
 * location_name, name. An edit is applied only while every expected value still
 * holds; a field that already has its new value is left alone, and an edit with
 * nothing left to change is "already". Each edit goes through the admin edit
 * form's path (ApplyEntityEditsAction) and then BackfillEntityAction, so map
 * periods and the timeline follow, as when a fact correction is approved.
 * --dry-run runs every edit and rolls it back, so validation errors show too.
 */
class ApplyEntityEditsCommand extends Command
{
    protected $signature = 'entities:apply-edits
        {file : JSON lines of guarded edits}
        {--dry-run : Run each edit, then roll it back}
        {--report= : Write one JSON line per edit with its outcome and before/after values}';

    protected $description = 'Apply guarded entity edits (years, type, place name, name) from a JSON-lines file';

    private const FIELDS = ['temporal_start', 'temporal_end', 'entity_type', 'location_name', 'name'];

    public function handle(ApplyEntityEditsAction $apply, BackfillEntityAction $backfill): int
    {
        $path = (string) $this->argument('file');
        if (! is_file($path)) {
            $this->error("No such file: {$path}");

            return self::FAILURE;
        }
        $dry = (bool) $this->option('dry-run');
        $counts = ['applied' => 0, 'already' => 0, 'stale' => 0, 'missing' => 0, 'error' => 0];
        $report = [];

        foreach (file($path, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $line) {
            $edit = json_decode($line, true, flags: JSON_THROW_ON_ERROR);
            $result = $this->applyOne($edit, $apply, $backfill, $dry);
            $counts[$result['outcome']]++;
            $report[] = ['entity_id' => $edit['entity_id'] ?? null, 'pids' => $edit['pids'] ?? []] + $result;
            if ($result['outcome'] === 'error' || $result['outcome'] === 'stale') {
                $this->line(sprintf('%-7s %s %s', $result['outcome'], $edit['entity_id'] ?? '?', $result['message'] ?? ''));
            }
        }

        if ($file = $this->option('report')) {
            file_put_contents((string) $file, implode('', array_map(
                fn (array $r) => json_encode($r, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)."\n",
                $report,
            )));
        }
        $this->info(($dry ? 'DRY RUN (rolled back): ' : '').collect($counts)->map(fn ($n, $k) => "{$k} {$n}")->implode(', '));

        return $counts['error'] > 0 ? self::FAILURE : self::SUCCESS;
    }

    /**
     * @param  array<string, mixed>  $edit
     * @return array<string, mixed>
     */
    private function applyOne(array $edit, ApplyEntityEditsAction $apply, BackfillEntityAction $backfill, bool $dry): array
    {
        $entity = Entity::query()->find($edit['entity_id'] ?? null);
        if ($entity === null) {
            return ['outcome' => 'missing'];
        }
        $set = array_intersect_key((array) ($edit['set'] ?? []), array_flip(self::FIELDS));
        $expect = (array) ($edit['expect'] ?? []);
        $before = self::current($entity);

        $changes = [];
        foreach ($set as $field => $value) {
            if (self::same($before[$field], $value)) {
                continue;
            }
            if (array_key_exists($field, $expect) && ! self::same($before[$field], $expect[$field])) {
                return ['outcome' => 'stale', 'message' => "{$field} is ".json_encode($before[$field]).', expected '.json_encode($expect[$field]), 'before' => $before];
            }
            $changes[$field] = in_array($field, ['temporal_start', 'temporal_end'], true) && $value !== null ? (string) $value : $value;
        }
        if ($changes === []) {
            return ['outcome' => 'already', 'before' => $before];
        }

        DB::beginTransaction();
        try {
            $apply($entity, $changes);
            $backfill($entity->fresh());
            $after = self::current($entity->fresh());
            foreach ($changes as $field => $value) {
                if (! self::same($after[$field], $value)) {
                    throw new \RuntimeException("{$field} reads ".json_encode($after[$field]).' after the edit');
                }
            }
            $dry ? DB::rollBack() : DB::commit();
        } catch (Throwable $e) {
            DB::rollBack();

            return ['outcome' => 'error', 'message' => mb_substr($e->getMessage(), 0, 300), 'before' => $before];
        }

        return ['outcome' => 'applied', 'before' => $before, 'after' => $after];
    }

    /** @return array<string, int|string|null> */
    private static function current(Entity $entity): array
    {
        $entity->loadMissing(['primaryTemporalRange', 'primaryLocation']);

        return [
            'temporal_start' => $entity->primaryTemporalRange?->start_year,
            'temporal_end' => $entity->primaryTemporalRange?->end_year,
            'entity_type' => $entity->entity_type?->value,
            'location_name' => $entity->primaryLocation?->location_name,
            'name' => $entity->name,
        ];
    }

    private static function same(mixed $a, mixed $b): bool
    {
        return $a === null || $b === null ? $a === $b : (string) $a === (string) $b;
    }
}
