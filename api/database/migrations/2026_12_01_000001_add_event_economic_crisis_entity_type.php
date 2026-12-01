<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * A 31st entity type, `event_economic_crisis` (group EVENT): financial crises,
 * crashes, bubbles, depressions, hyperinflations. These were typed
 * `event_natural_disaster`, the nearest of the 30, and read as "Natural
 * disaster" (the Great Depression, the Panic of 1873).
 * docs/entity-model/entity-specification.md.
 *
 * Postgres cannot drop an enum value, so down() leaves it in place; it only
 * moves rows back to the old type.
 */
return new class extends Migration
{
    // ALTER TYPE … ADD VALUE: the new value is unusable until the transaction
    // that added it commits, so keep it out of one.
    public $withinTransaction = false;

    public function up(): void
    {
        DB::statement("ALTER TYPE entity_type ADD VALUE IF NOT EXISTS 'event_economic_crisis' AFTER 'event_legal_reform'");
    }

    public function down(): void
    {
        DB::statement("UPDATE entities SET entity_type = 'event_natural_disaster' WHERE entity_type = 'event_economic_crisis'");
    }
};
