<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * Full-text index on the text of chronicle steps (ListChroniclesAction's
 * search). A search for "napoleon" or "stalingrad" finds the chronicles whose
 * steps tell of it, not only those with the word in their title; without the
 * index that read every step (26k rows, ~190 ms). The expression must match
 * ListChroniclesAction::STEP_MATCH exactly for the planner to use it.
 * Built CONCURRENTLY so a deploy does not block writes to chronicle_entries.
 */
return new class extends Migration
{
    public $withinTransaction = false;

    public function up(): void
    {
        DB::statement("CREATE INDEX CONCURRENTLY IF NOT EXISTS chronicle_entries_narrative_fts_idx ON chronicle_entries USING gin (to_tsvector('english', narrative_text))");
    }

    public function down(): void
    {
        DB::statement('DROP INDEX CONCURRENTLY IF EXISTS chronicle_entries_narrative_fts_idx');
    }
};
