<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * Trade-route lines get a per-century cap of their own in each tile
 * (docs/schemas/atlas-tiles.md, "Density").
 *
 * A route of importance 56–70 ranked below the importance-90 polities and
 * events of its century in the shared cap (12 per tile at z ≤ 3), so at world
 * zoom only 20 of the 43 drawn routes reached any tile. A line is not a marker
 * and does not crowd the map as one: routes now fill a cap of the same size
 * among themselves. Nothing else changes.
 */
return new class extends Migration
{
    public function up(): void
    {
        DB::unprepared(<<<'SQL'
CREATE OR REPLACE FUNCTION tiles.atlas_entities(z integer, x integer, y integer, query_params json DEFAULT '{}'::json)
RETURNS TABLE (mvt bytea, key text)
LANGUAGE plpgsql STABLE PARALLEL SAFE
SET jit = off   -- the cost estimate triggers ~0.7 s of JIT compilation per call
AS $$
DECLARE
  env3857  geometry;
  env4326  geometry;
  cap      integer;
  tol      double precision;
  sel      text[];
  sel_themes text[];
  filtered boolean;
  tile     bytea;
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

  -- `themes`: a comma list of theme tag slugs (lower case); a feature passes
  -- when it carries any of them. Empty means no theme filter. An unknown slug
  -- matches nothing, as on the REST list.
  SELECT array_agg(DISTINCT s.t) INTO sel_themes
  FROM (
    SELECT btrim(raw) AS t
    FROM unnest(string_to_array(lower(COALESCE(query_params ->> 'themes', '')), ',')) AS raw
  ) s
  WHERE s.t <> '';

  filtered := sel IS NOT NULL OR sel_themes IS NOT NULL;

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
      r.has_map_story,
      NULLIF(array_to_string(r.themes, ','), '') AS themes
    FROM (
      -- The cap per century, filled round-robin across groups when a filter
      -- is set (group_rn is 1 for everything without one). Trade routes
      -- (lines) have a cap of their own: they do not crowd out markers, nor
      -- markers them.
      SELECT g.*,
             row_number() OVER (
               PARTITION BY g.century, g.entity_type = 'trade_route'
               ORDER BY g.group_rn, g.display_priority DESC NULLS LAST, g.impact_score DESC NULLS LAST, g.geometry_period_id
             ) AS rn
      FROM (
        SELECT f.*,
               CASE WHEN NOT filtered THEN 1 ELSE row_number() OVER (
                 PARTITION BY f.century, f.entity_group
                 ORDER BY f.display_priority DESC NULLS LAST, f.impact_score DESC NULLS LAST, f.geometry_period_id
               ) END AS group_rn
        FROM tiles.atlas_features f
        WHERE f.bbox_geom && env4326
          AND (filtered OR f.min_zoom <= z)
          AND (sel IS NULL OR f.entity_group = ANY (sel))
          AND (sel_themes IS NULL OR f.themes && sel_themes)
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
'{"vector_layers":[{"id":"entities","fields":{"id":"String","name":"String","entity_type":"String","entity_group":"String","impact_score":"Number","display_priority":"Number","start_year":"Number","end_year":"Number","start_decdate":"Number","end_decdate":"Number","entity_color":"String","ohm_osm_id":"Number","has_map_story":"Boolean","themes":"String"}}]}';
SQL);
    }

    public function down(): void
    {
        DB::unprepared(<<<'SQL'
CREATE OR REPLACE FUNCTION tiles.atlas_entities(z integer, x integer, y integer, query_params json DEFAULT '{}'::json)
RETURNS TABLE (mvt bytea, key text)
LANGUAGE plpgsql STABLE PARALLEL SAFE
SET jit = off   -- the cost estimate triggers ~0.7 s of JIT compilation per call
AS $$
DECLARE
  env3857  geometry;
  env4326  geometry;
  cap      integer;
  tol      double precision;
  sel      text[];
  sel_themes text[];
  filtered boolean;
  tile     bytea;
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

  -- `themes`: a comma list of theme tag slugs (lower case); a feature passes
  -- when it carries any of them. Empty means no theme filter. An unknown slug
  -- matches nothing, as on the REST list.
  SELECT array_agg(DISTINCT s.t) INTO sel_themes
  FROM (
    SELECT btrim(raw) AS t
    FROM unnest(string_to_array(lower(COALESCE(query_params ->> 'themes', '')), ',')) AS raw
  ) s
  WHERE s.t <> '';

  filtered := sel IS NOT NULL OR sel_themes IS NOT NULL;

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
      r.has_map_story,
      NULLIF(array_to_string(r.themes, ','), '') AS themes
    FROM (
      -- The cap per century, filled round-robin across groups when a filter
      -- is set (group_rn is 1 for everything without one).
      SELECT g.*,
             row_number() OVER (
               PARTITION BY g.century
               ORDER BY g.group_rn, g.display_priority DESC NULLS LAST, g.impact_score DESC NULLS LAST, g.geometry_period_id
             ) AS rn
      FROM (
        SELECT f.*,
               CASE WHEN NOT filtered THEN 1 ELSE row_number() OVER (
                 PARTITION BY f.century, f.entity_group
                 ORDER BY f.display_priority DESC NULLS LAST, f.impact_score DESC NULLS LAST, f.geometry_period_id
               ) END AS group_rn
        FROM tiles.atlas_features f
        WHERE f.bbox_geom && env4326
          AND (filtered OR f.min_zoom <= z)
          AND (sel IS NULL OR f.entity_group = ANY (sel))
          AND (sel_themes IS NULL OR f.themes && sel_themes)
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
'{"vector_layers":[{"id":"entities","fields":{"id":"String","name":"String","entity_type":"String","entity_group":"String","impact_score":"Number","display_priority":"Number","start_year":"Number","end_year":"Number","start_decdate":"Number","end_decdate":"Number","entity_color":"String","ohm_osm_id":"Number","has_map_story":"Boolean","themes":"String"}}]}';
SQL);
    }
};
