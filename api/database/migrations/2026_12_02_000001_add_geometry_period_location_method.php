<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * `geometry_period` as a location method: migration 2026_11_20_110000 gave
 * border-only entities a primary point from their own border and wrote that
 * value to entity_locations.location_method (text), but neither the PHP enum
 * nor the `location_resolution_method` type on entities knew it. Saving such
 * an entity through the edit form (or an approved fact correction) failed
 * when the location's method was copied to entities.location_method
 * (696 entities on 2026-12-02).
 *
 * Postgres cannot drop an enum value, so down() leaves it in place.
 */
return new class extends Migration
{
    // ALTER TYPE … ADD VALUE: the new value is unusable until the transaction
    // that added it commits, so keep it out of one.
    public $withinTransaction = false;

    public function up(): void
    {
        DB::statement("ALTER TYPE location_resolution_method ADD VALUE IF NOT EXISTS 'geometry_period'");
    }

    public function down(): void
    {
        // Enum values cannot be dropped.
    }
};
