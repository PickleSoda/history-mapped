<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * Trade routes show from world zoom (docs/schemas/atlas-tiles.md, "Density").
 *
 * A trade route is now a line across a continent or an ocean (the Silk Road,
 * the Manila galleon; `python -m pipeline.route_paths`), stored as a `route`
 * geometry period. Under the importance gate a route of importance 60–79 began
 * at z5–z7, where a Silk Road no longer fits the screen. Trade routes now
 * begin at z0 from importance 60 and z3 below it (with a cap of their own,
 * 2026_12_01_000005); everything else is unchanged. The materialized
 * feature table stores `min_zoom`, so it is
 * refreshed here.
 */
return new class extends Migration
{
    public function up(): void
    {
        DB::unprepared(<<<'SQL'
CREATE OR REPLACE FUNCTION tiles.feature_min_zoom(entity_group text, entity_type text, importance integer)
RETURNS integer LANGUAGE sql IMMUTABLE PARALLEL SAFE AS $$
  SELECT CASE
    WHEN entity_type = 'city' THEN CASE WHEN COALESCE(importance, 0) >= 80 THEN 7 ELSE 9 END
    WHEN entity_group = 'PLACE' THEN CASE WHEN COALESCE(importance, 0) >= 70 THEN 9 ELSE 11 END
    WHEN entity_type = 'trade_route' THEN CASE WHEN COALESCE(importance, 0) >= 60 THEN 0 ELSE 3 END
    WHEN COALESCE(importance, 0) >= 90 THEN 0
    WHEN importance >= 80 THEN 3
    WHEN importance >= 70 THEN 5
    WHEN importance >= 60 THEN 7
    ELSE 9
  END
$$;
REFRESH MATERIALIZED VIEW tiles.atlas_features;
SQL);
    }

    public function down(): void
    {
        DB::unprepared(<<<'SQL'
CREATE OR REPLACE FUNCTION tiles.feature_min_zoom(entity_group text, entity_type text, importance integer)
RETURNS integer LANGUAGE sql IMMUTABLE PARALLEL SAFE AS $$
  SELECT CASE
    WHEN entity_type = 'city' THEN CASE WHEN COALESCE(importance, 0) >= 80 THEN 7 ELSE 9 END
    WHEN entity_group = 'PLACE' THEN CASE WHEN COALESCE(importance, 0) >= 70 THEN 9 ELSE 11 END
    WHEN COALESCE(importance, 0) >= 90 THEN 0
    WHEN importance >= 80 THEN 3
    WHEN importance >= 70 THEN 5
    WHEN importance >= 60 THEN 7
    ELSE 9
  END
$$;
REFRESH MATERIALIZED VIEW tiles.atlas_features;
SQL);
    }
};
