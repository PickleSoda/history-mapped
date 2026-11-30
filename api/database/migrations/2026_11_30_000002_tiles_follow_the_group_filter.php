<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * Atlas tiles that follow the map's group filter (docs/schemas/atlas-tiles.md,
 * "Group filter").
 *
 * The group filter used to be a client-side layer filter only: a tile held the
 * top features of all groups, and the SPA hid the unselected ones. At low zoom
 * the importance gate and the per-century cap leave almost nothing but polities
 * and events, so filtering on Economy (or Culture, or Place) showed an empty
 * world map until the camera was close in.
 *
 * `tiles.atlas_entities` now takes Martin's optional fourth argument,
 * `query_params json` (the tile URL's query string; the app tile driver passes
 * the same). With `?groups=ECONOMY,CULTURE`, a strict subset of the five
 * groups, the tile is cut from the selected groups only:
 *
 *   - the importance gate (`min_zoom`) is lifted, so each group's best
 *     features show from z0;
 *   - the per-century cap is unchanged in size but filled round-robin across
 *     the selected groups (each group's best, then each group's second…), so a
 *     big group cannot crowd out a small one.
 *
 * Without the parameter, or with all five groups, the tile is the same as
 * before. The DEFAULT keeps three-argument calls working.
 */
return new class extends Migration
{
    public function up(): void
    {
        DB::unprepared(<<<'SQL'
DROP FUNCTION IF EXISTS tiles.atlas_entities(integer, integer, integer);

CREATE OR REPLACE FUNCTION tiles.atlas_entities(z integer, x integer, y integer, query_params json DEFAULT '{}'::json)
RETURNS TABLE (mvt bytea, key text)
LANGUAGE plpgsql STABLE PARALLEL SAFE
SET jit = off   -- the cost estimate triggers ~0.7 s of JIT compilation per call
AS $$
DECLARE
  env3857 geometry;
  env4326 geometry;
  cap     integer;
  tol     double precision;
  sel     text[];
  tile    bytea;
BEGIN
  -- Out-of-range (or missing) coordinates (ST_TileEnvelope would raise, and
  -- Martin would answer 500): serve an empty tile instead.
  IF z IS NULL OR x IS NULL OR y IS NULL
     OR z < 0 OR z > 30 OR x < 0 OR y < 0 OR x >= (1::bigint << z) OR y >= (1::bigint << z) THEN
    mvt := ''::bytea;
    key := md5(mvt);
    RETURN NEXT;
    RETURN;
  END IF;

  cap := tiles.tile_cap_for_zoom(z);
  tol := tiles.simplify_tolerance(z);
  env3857 := ST_TileEnvelope(z, x, y);
  env4326 := ST_Transform(env3857, 4326);

  -- `groups`: a comma list of entity groups, any case; unknown names are
  -- ignored. Empty, or all five, means no group filter.
  SELECT array_agg(DISTINCT s.g) INTO sel
  FROM (
    SELECT btrim(raw) AS g
    FROM unnest(string_to_array(upper(COALESCE(query_params ->> 'groups', '')), ',')) AS raw
  ) s
  WHERE s.g IN ('POLITY', 'PLACE', 'EVENT', 'ECONOMY', 'CULTURE');
  IF sel IS NOT NULL AND cardinality(sel) = 5 THEN
    sel := NULL;
  END IF;

  SELECT ST_AsMVT(t, 'entities', 4096, 'geom', 'fid') INTO tile
  FROM (
    SELECT
      ST_AsMVTGeom(
        ST_Transform(
          CASE WHEN tol > 0 AND ST_Dimension(r.geom) > 0
               THEN ST_SimplifyPreserveTopology(r.geom, tol) ELSE r.geom END,
          3857),
        env3857, 4096, 64, true) AS geom,
      r.fid,
      r.id,
      r.name,
      r.entity_type,
      r.entity_group,
      r.impact_score,
      r.display_priority,
      r.start_year,
      r.end_year,
      r.start_decdate,
      r.end_decdate,
      r.entity_color,
      r.ohm_osm_id,
      r.has_map_story
    FROM (
      -- The cap per century, filled round-robin across groups when a group
      -- filter is set (group_rn is 1 for everything without one).
      SELECT g.*,
             row_number() OVER (
               PARTITION BY g.century
               ORDER BY g.group_rn, g.display_priority DESC NULLS LAST, g.impact_score DESC NULLS LAST, g.geometry_period_id
             ) AS rn
      FROM (
        SELECT f.*,
               CASE WHEN sel IS NULL THEN 1 ELSE row_number() OVER (
                 PARTITION BY f.century, f.entity_group
                 ORDER BY f.display_priority DESC NULLS LAST, f.impact_score DESC NULLS LAST, f.geometry_period_id
               ) END AS group_rn
        FROM tiles.atlas_features f
        WHERE f.bbox_geom && env4326
          AND (sel IS NULL AND f.min_zoom <= z OR f.entity_group = ANY (sel))
      ) g
    ) r
    WHERE cap IS NULL OR r.rn <= cap
  ) AS t
  WHERE t.geom IS NOT NULL;

  mvt := COALESCE(tile, ''::bytea);
  key := md5(mvt);
  RETURN NEXT;
END
$$;

COMMENT ON FUNCTION tiles.atlas_entities(integer, integer, integer, json) IS
'{"vector_layers":[{"id":"entities","fields":{"id":"String","name":"String","entity_type":"String","entity_group":"String","impact_score":"Number","display_priority":"Number","start_year":"Number","end_year":"Number","start_decdate":"Number","end_decdate":"Number","entity_color":"String","ohm_osm_id":"Number","has_map_story":"Boolean"}}]}';
SQL);
    }

    public function down(): void
    {
        DB::unprepared(<<<'SQL'
DROP FUNCTION IF EXISTS tiles.atlas_entities(integer, integer, integer, json);

CREATE OR REPLACE FUNCTION tiles.atlas_entities(z integer, x integer, y integer)
RETURNS TABLE (mvt bytea, key text)
LANGUAGE plpgsql STABLE STRICT PARALLEL SAFE
SET jit = off
AS $$
DECLARE
  env3857 geometry;
  env4326 geometry;
  cap     integer  := tiles.tile_cap_for_zoom(z);
  tol     double precision := tiles.simplify_tolerance(z);
  tile    bytea;
BEGIN
  IF z < 0 OR z > 30 OR x < 0 OR y < 0 OR x >= (1::bigint << z) OR y >= (1::bigint << z) THEN
    mvt := ''::bytea;
    key := md5(mvt);
    RETURN NEXT;
    RETURN;
  END IF;

  env3857 := ST_TileEnvelope(z, x, y);
  env4326 := ST_Transform(env3857, 4326);

  SELECT ST_AsMVT(t, 'entities', 4096, 'geom', 'fid') INTO tile
  FROM (
    SELECT
      ST_AsMVTGeom(
        ST_Transform(
          CASE WHEN tol > 0 AND ST_Dimension(r.geom) > 0
               THEN ST_SimplifyPreserveTopology(r.geom, tol) ELSE r.geom END,
          3857),
        env3857, 4096, 64, true) AS geom,
      r.fid, r.id, r.name, r.entity_type, r.entity_group, r.impact_score, r.display_priority,
      r.start_year, r.end_year, r.start_decdate, r.end_decdate, r.entity_color, r.ohm_osm_id, r.has_map_story
    FROM (
      SELECT f.*,
             row_number() OVER (
               PARTITION BY f.century
               ORDER BY f.display_priority DESC NULLS LAST, f.impact_score DESC NULLS LAST, f.geometry_period_id
             ) AS rn
      FROM tiles.atlas_features f
      WHERE f.min_zoom <= z AND f.bbox_geom && env4326
    ) r
    WHERE cap IS NULL OR r.rn <= cap
  ) AS t
  WHERE t.geom IS NOT NULL;

  mvt := COALESCE(tile, ''::bytea);
  key := md5(mvt);
  RETURN NEXT;
END
$$;

COMMENT ON FUNCTION tiles.atlas_entities(integer, integer, integer) IS
'{"vector_layers":[{"id":"entities","fields":{"id":"String","name":"String","entity_type":"String","entity_group":"String","impact_score":"Number","display_priority":"Number","start_year":"Number","end_year":"Number","start_decdate":"Number","end_decdate":"Number","entity_color":"String","ohm_osm_id":"Number","has_map_story":"Boolean"}}]}';
SQL);
    }
};
