<?php

declare(strict_types=1);

namespace Tests\Feature\Tiles;

use App\Enums\EntityGroup;
use App\Enums\EntityType;
use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Tests\TestCase;

/**
 * `tiles.atlas_entities(z, x, y[, query_params])` — the MVT function Martin publishes (D1, D4, D8).
 *
 * Every seeded entity sits at ST_Point(10.5, 40.5), which lies in tile z0 0/0
 * and z12 2167/1543. Names are fixed-width so that none is a prefix of another:
 * presence in a tile is a substring test on the MVT bytes. Tiles are cut from
 * `tiles.atlas_features`, refreshed before each read here.
 */
class AtlasEntitiesTileFunctionTest extends TestCase
{
    use RefreshDatabase;

    public function test_tile_contains_seeded_feature_and_name(): void
    {
        $this->seedFeature('Testland Unique Name', 1200, 95);
        $this->refreshFeatures();

        $row = DB::selectOne(
            "SELECT length(mvt) AS len,
                    position(convert_to('Testland Unique Name', 'UTF8') IN mvt) > 0 AS has_name
             FROM tiles.atlas_entities(0, 0, 0)",
        );

        $this->assertGreaterThan(0, (int) $row->len);
        $this->assertTrue((bool) $row->has_name);
    }

    public function test_etag_is_md5_of_tile_and_stable(): void
    {
        $this->seedFeature('Etag Zed', 1200, 95);
        $this->refreshFeatures();

        $first = DB::selectOne('SELECT key, key = md5(mvt) AS is_md5 FROM tiles.atlas_entities(0, 0, 0)');
        $second = DB::selectOne('SELECT key FROM tiles.atlas_entities(0, 0, 0)');

        $this->assertTrue((bool) $first->is_md5);
        $this->assertSame($first->key, $second->key);
    }

    public function test_per_century_cap_keeps_top_ranked_at_low_zoom(): void
    {
        $names = [];
        foreach (range(0, 8) as $i) {
            $name = sprintf('Cap%02d Zed', $i + 1);
            $this->seedFeature($name, 1000 + $i, 99 - $i);
            $names[] = $name;
        }
        $lowest = array_pop($names);

        // z0 keeps 8 per century: the lowest-impact feature is dropped.
        $z0 = $this->tile(0, 0, 0);
        foreach ($names as $name) {
            $this->assertTileHasName($z0, $name);
        }
        $this->assertTileLacksName($z0, $lowest);

        // z12 keeps 64 per century: everything is there.
        $this->assertTrue((bool) DB::selectOne(
            'SELECT ST_Intersects(ST_TileEnvelope(12, 2167, 1543),
                    ST_Transform(ST_SetSRID(ST_Point(10.5, 40.5), 4326), 3857)) AS inside',
        )->inside);
        $z12 = $this->tile(12, 2167, 1543);
        foreach ([...$names, $lowest] as $name) {
            $this->assertTileHasName($z12, $name);
        }
    }

    public function test_curated_priority_outranks_impact(): void
    {
        // A curated priority both opens the feature at z0 and ranks it first.
        $this->seedFeature('Curated Zed', 1000, 1, displayPriority: 95);

        $names = [];
        foreach (range(0, 7) as $i) {
            $name = sprintf('Pri%02d Zed', $i + 1);
            $this->seedFeature($name, 1000 + $i, 99 - $i);
            $names[] = $name;
        }

        $z0 = $this->tile(0, 0, 0);
        $this->assertTileHasName($z0, 'Curated Zed');
        $this->assertTileLacksName($z0, end($names));
    }

    public function test_cap_is_per_century(): void
    {
        $names = [];
        foreach (range(0, 7) as $i) {
            $this->seedFeature($names[] = sprintf('CentA%02d Zed', $i + 1), 1000 + $i, 99 - $i);
            $this->seedFeature($names[] = sprintf('CentB%02d Zed', $i + 1), 1500 + $i, 99 - $i);
        }

        $z0 = $this->tile(0, 0, 0);
        foreach ($names as $name) {
            $this->assertTileHasName($z0, $name);
        }
    }

    public function test_importance_sets_the_first_zoom_a_feature_appears_at(): void
    {
        $this->seedFeature('Major Zed', 1200, 92);
        $this->seedFeature('Middle Zed', 1210, 85);
        $this->seedFeature('Minor Zed', 1220, 65);

        $z2 = $this->tile(2, ...$this->seedTile(2));
        $this->assertTileHasName($z2, 'Major Zed');
        $this->assertTileLacksName($z2, 'Middle Zed');

        $z3 = $this->tile(3, ...$this->seedTile(3));
        $this->assertTileHasName($z3, 'Middle Zed');
        $this->assertTileLacksName($z3, 'Minor Zed');

        $this->assertTileHasName($this->tile(7, ...$this->seedTile(7)), 'Minor Zed');
    }

    public function test_cities_and_other_places_wait_for_closer_zooms(): void
    {
        $this->seedFeature('Great City Zed', 1200, 95, type: EntityType::City);
        $this->seedFeature('Small City Zed', 1210, 60, type: EntityType::City);
        $this->seedFeature('Monument Zed', 1220, 95, type: EntityType::InfrastructureMonument);

        foreach ([0, 3, 6] as $z) {
            $tile = $this->tile($z, ...$this->seedTile($z));
            $this->assertTileLacksName($tile, 'Great City Zed');
            $this->assertTileLacksName($tile, 'Monument Zed');
        }

        $z7 = $this->tile(7, ...$this->seedTile(7));
        $this->assertTileHasName($z7, 'Great City Zed');
        $this->assertTileLacksName($z7, 'Small City Zed');

        $z9 = $this->tile(9, ...$this->seedTile(9));
        $this->assertTileHasName($z9, 'Small City Zed');
        $this->assertTileHasName($z9, 'Monument Zed');
    }

    public function test_trade_route_lines_show_from_world_zoom_with_a_cap_of_their_own(): void
    {
        $major = $this->seedFeature('Route Zed', 1200, 64, type: EntityType::TradeRoute);
        $minor = $this->seedFeature('Lane Zed', 1210, 55, type: EntityType::TradeRoute);
        // Ten importance-95 markers overfill the century's shared cap (8 at z0).
        foreach (range(1, 10) as $i) {
            $this->seedFeature("Polity {$i} Zed", 1220, 95);
        }
        // The routes' lines in territory_geom, a point on them in geom (pipeline.route_paths).
        DB::table('geometry_periods')->whereIn('entity_id', [$major->entity_id, $minor->entity_id])->update([
            'period_type' => 'route',
            'territory_geom' => DB::raw("ST_SetSRID(ST_GeomFromText('MULTILINESTRING((5 38, 10.5 40.5, 16 43))'), 4326)"),
        ]);

        $z0 = $this->tile(0, 0, 0);
        $this->assertTileHasName($z0, 'Route Zed');
        $this->assertTileLacksName($z0, 'Lane Zed');
        // The markers keep every slot of their own cap (8 at z0): the route took none.
        $markers = count(array_filter(range(1, 10), fn (int $i) => str_contains($z0, "Polity {$i} Zed")));
        $this->assertSame(8, $markers);

        $this->assertTileHasName($this->tile(3, ...$this->seedTile(3)), 'Lane Zed');

        $type = DB::selectOne(
            'SELECT GeometryType(geom) AS t FROM tiles.atlas_features WHERE id = ?',
            [$major->entity_id],
        )->t;
        $this->assertSame('MULTILINESTRING', $type);
    }

    public function test_a_group_filter_keeps_only_those_groups_and_lifts_the_gate(): void
    {
        $this->seedFeature('Empire Zed', 1200, 95);
        // Importance 65: gated until z7 in the unfiltered tile.
        $this->seedFeature('Coinage Zed', 1210, 65, type: EntityType::CurrencyMonetarySystem);
        // A city is gated until z7 whatever its score.
        $this->seedFeature('Old City Zed', 1220, 95, type: EntityType::City);

        $z0 = $this->tile(0, 0, 0);
        $this->assertTileHasName($z0, 'Empire Zed');
        $this->assertTileLacksName($z0, 'Coinage Zed');
        $this->assertTileLacksName($z0, 'Old City Zed');

        $economy = $this->tile(0, 0, 0, '{"groups":"ECONOMY"}');
        $this->assertTileHasName($economy, 'Coinage Zed');
        $this->assertTileLacksName($economy, 'Empire Zed');
        $this->assertTileLacksName($economy, 'Old City Zed');

        // Names are case-insensitive and may carry spaces.
        $places = $this->tile(0, 0, 0, '{"groups":" place , economy"}');
        $this->assertTileHasName($places, 'Old City Zed');
        $this->assertTileHasName($places, 'Coinage Zed');
        $this->assertTileLacksName($places, 'Empire Zed');
    }

    public function test_a_group_filter_fills_the_cap_round_robin(): void
    {
        $polities = [];
        foreach (range(0, 7) as $i) {
            $this->seedFeature($polities[] = sprintf('Realm%02d Zed', $i + 1), 1000 + $i, 99 - $i);
        }
        $this->seedFeature('Mint01 Zed', 1010, 60, type: EntityType::CurrencyMonetarySystem);
        $this->seedFeature('Mint02 Zed', 1020, 55, type: EntityType::CurrencyMonetarySystem);

        // z0 keeps 8 per century: alternating groups, the two weakest polities
        // give way to the two economy features.
        $z0 = $this->tile(0, 0, 0, '{"groups":"POLITY,ECONOMY"}');
        $this->assertTileHasName($z0, 'Mint01 Zed');
        $this->assertTileHasName($z0, 'Mint02 Zed');
        foreach (array_slice($polities, 0, 6) as $name) {
            $this->assertTileHasName($z0, $name);
        }
        $this->assertTileLacksName($z0, $polities[6]);
        $this->assertTileLacksName($z0, $polities[7]);
    }

    public function test_no_groups_all_groups_or_unknown_names_cut_the_unfiltered_tile(): void
    {
        $this->seedFeature('Empire Zed', 1200, 95);
        $this->seedFeature('Coinage Zed', 1210, 65, type: EntityType::CurrencyMonetarySystem);

        $plain = $this->tile(0, 0, 0);
        $this->assertSame($plain, $this->tile(0, 0, 0, '{}'));
        $this->assertSame($plain, $this->tile(0, 0, 0, '{"groups":""}'));
        $this->assertSame($plain, $this->tile(0, 0, 0, '{"groups":"NOPE"}'));
        $this->assertSame($plain, $this->tile(0, 0, 0, '{"groups":"CULTURE,ECONOMY,EVENT,PLACE,POLITY"}'));
        $this->assertSame($plain, $this->tile(0, 0, 0, '{"other":"x"}'));
    }

    public function test_a_theme_filter_keeps_tagged_features_from_any_group_and_lifts_the_gate(): void
    {
        $this->theme('trade');
        $this->theme('war');
        $this->seedFeature('Empire Zed', 1200, 95);
        // A mine is a place (gated until z9 unfiltered) tagged Trade & Economy.
        $mine = $this->seedFeature('Silver Mine Zed', 1210, 60, type: EntityType::ExtractionInfra);
        $this->tag($mine, 'trade');
        $raid = $this->seedFeature('Raid Zed', 1220, 65);
        $this->tag($raid, 'war');

        $z0 = $this->tile(0, 0, 0);
        $this->assertTileHasName($z0, 'Empire Zed');
        $this->assertTileLacksName($z0, 'Silver Mine Zed');

        $trade = $this->tile(0, 0, 0, '{"themes":"trade"}');
        $this->assertTileHasName($trade, 'Silver Mine Zed');
        $this->assertTileLacksName($trade, 'Empire Zed');
        $this->assertTileLacksName($trade, 'Raid Zed');

        // Several themes: any of them. With groups: both must hold.
        $either = $this->tile(0, 0, 0, '{"themes":"war,trade"}');
        $this->assertTileHasName($either, 'Silver Mine Zed');
        $this->assertTileHasName($either, 'Raid Zed');
        $this->assertTileLacksName($this->tile(0, 0, 0, '{"themes":"trade","groups":"POLITY"}'), 'Silver Mine Zed');

        // An unknown theme matches nothing.
        $this->assertSame('', $this->tile(0, 0, 0, '{"themes":"nope"}'));
    }

    public function test_features_carry_their_themes(): void
    {
        $this->theme('trade');
        $this->theme('war');
        $this->theme('europe', 'region');
        $entity = $this->seedFeature('Tagged Zed', 1200, 95);
        $this->tag($entity, 'war');
        $this->tag($entity, 'trade');
        $this->tag($entity, 'europe');

        // Sorted, comma-joined, theme facet only.
        $this->assertTileHasName($this->tile(0, 0, 0), 'trade,war');
        $this->assertTileLacksName($this->tile(0, 0, 0), 'europe');
    }

    public function test_refresh_command_runs_only_when_the_content_changed(): void
    {
        $this->artisan('tiles:refresh')->expectsOutputToContain('refreshed')->assertSuccessful();
        $this->artisan('tiles:refresh')->expectsOutputToContain('current')->assertSuccessful();

        $this->seedFeature('Fresh Zed', 1200, 95);
        $this->artisan('tiles:refresh')->expectsOutputToContain('refreshed')->assertSuccessful();
        $this->assertSame(1, DB::table('tiles.atlas_features')->where('name', 'Fresh Zed')->count());

        $this->artisan('tiles:refresh --force')->expectsOutputToContain('refreshed')->assertSuccessful();
    }

    public function test_out_of_range_coordinates_return_an_empty_tile(): void
    {
        foreach ([[0, 5, 5], [3, -1, 0], [2, 0, 4], [31, 0, 0]] as [$z, $x, $y]) {
            $row = DB::selectOne(
                "SELECT mvt = ''::bytea AS is_empty, key = md5(''::bytea) AS key_ok FROM tiles.atlas_entities(?, ?, ?)",
                [$z, $x, $y],
            );
            $this->assertTrue((bool) $row->is_empty, "z{$z}/{$x}/{$y}");
            $this->assertTrue((bool) $row->key_ok);
        }
    }

    public function test_empty_tile_returns_empty_bytea_not_null(): void
    {
        $this->seedFeature('Elsewhere Zed', 1200, 50);

        $row = DB::selectOne(
            "SELECT mvt IS NULL AS is_null, mvt = ''::bytea AS is_empty, key
             FROM tiles.atlas_entities(14, 0, 0)",
        );

        $this->assertFalse((bool) $row->is_null);
        $this->assertTrue((bool) $row->is_empty);
        $this->assertSame(md5(''), $row->key);
    }

    public function test_tilejson_comment_declares_the_entities_layer(): void
    {
        $comment = DB::selectOne(
            "SELECT obj_description('tiles.atlas_entities(integer,integer,integer,json)'::regprocedure, 'pg_proc') AS c",
        )->c;

        $tileJson = json_decode((string) $comment, true, flags: JSON_THROW_ON_ERROR);

        $this->assertSame('entities', $tileJson['vector_layers'][0]['id']);
        $this->assertSame([
            'id', 'name', 'entity_type', 'entity_group', 'impact_score', 'display_priority',
            'start_year', 'end_year', 'start_decdate', 'end_decdate', 'entity_color', 'ohm_osm_id',
            'has_map_story', 'themes',
        ], array_keys($tileJson['vector_layers'][0]['fields']));
        $this->assertSame('Boolean', $tileJson['vector_layers'][0]['fields']['has_map_story']);
    }

    public function test_tile_carries_has_map_story(): void
    {
        // An MVT bool value is the layer `values` entry 0x22 0x02 0x38 <0|1>
        // (field 4 length 2, Value.bool_value = field 7); no other tile
        // property is a boolean.
        $true = "\x22\x02\x38\x01";
        $false = "\x22\x02\x38\x00";

        // Only a plain entity: the key is there, with false.
        $this->seedFeature('Plain Zed', 1200, 95);
        $z0 = $this->tile(0, 0, 0);
        $this->assertTileHasName($z0, 'has_map_story');
        $this->assertStringContainsString($false, $z0);
        $this->assertStringNotContainsString($true, $z0);

        // Add a story entity: the tile now also carries true.
        $battle = $this->seedFeature('Story Zed', 1200, 94);
        DB::statement(
            "INSERT INTO map_stories (entity_id, slug, kind, title, year, step_count, document, created_at, updated_at)
             VALUES (?, 'battle-of-story-zed', 'battle', 'Story Zed', 1200, 1, '{}'::jsonb, NOW(), NOW())",
            [$battle->entity_id],
        );
        $z0 = $this->tile(0, 0, 0);
        $this->assertTileHasName($z0, 'Story Zed');
        $this->assertTileHasName($z0, 'has_map_story');
        $this->assertStringContainsString($true, $z0);
    }

    /**
     * One entity with one point period at (10.5, 40.5); display_priority NULL
     * unless given, a polity unless a type or group is given.
     */
    private function seedFeature(
        string $name,
        int $startYear,
        int $impact,
        ?int $displayPriority = null,
        ?EntityType $type = null,
        EntityGroup $group = EntityGroup::Polity,
    ): Entity {
        $factory = Entity::factory()->verified();
        $factory = $type === null ? $factory->inGroup($group) : $factory->ofType($type);
        $entity = $factory->create([
            'name' => $name,
            'impact_score' => $impact,
            'display_priority' => $displayPriority,
        ]);

        DB::statement(
            "INSERT INTO geometry_periods (
                geometry_period_id, entity_id, period_type, start_year, end_year,
                geom, provenance_mode, created_by, created_at, updated_at
            ) VALUES (
                ?, ?, 'territory', ?, ?,
                ST_SetSRID(ST_Point(10.5, 40.5), 4326),
                'manual', 'test', NOW(), NOW()
            )",
            [Str::uuid()->toString(), $entity->entity_id, $startYear, $startYear + 50],
        );

        return $entity;
    }

    private function theme(string $slug, string $facet = 'theme'): void
    {
        DB::table('tags')->insertOrIgnore(['slug' => $slug, 'name' => ucfirst($slug), 'facet' => $facet]);
    }

    private function tag(Entity $entity, string $slug): void
    {
        DB::table('entity_tags')->insert(['entity_id' => $entity->entity_id, 'tag' => $slug, 'source' => 'derived']);
    }

    private function refreshFeatures(): void
    {
        DB::statement('REFRESH MATERIALIZED VIEW tiles.atlas_features');
    }

    /** The tile [x, y] that holds the seed point (10.5, 40.5) at zoom z. */
    private function seedTile(int $z): array
    {
        $n = 2 ** $z;
        $lat = deg2rad(40.5);

        return [
            (int) floor((10.5 + 180) / 360 * $n),
            (int) floor((1 - log(tan($lat) + 1 / cos($lat)) / M_PI) / 2 * $n),
        ];
    }

    /** The raw MVT bytes of one tile, cut after a refresh of the feature table. */
    private function tile(int $z, int $x, int $y, ?string $queryParams = null): string
    {
        $this->refreshFeatures();
        $hex = $queryParams === null
            ? DB::selectOne("SELECT encode(mvt, 'hex') AS hex FROM tiles.atlas_entities(?, ?, ?)", [$z, $x, $y])->hex
            : DB::selectOne(
                "SELECT encode(mvt, 'hex') AS hex FROM tiles.atlas_entities(?, ?, ?, ?::json)",
                [$z, $x, $y, $queryParams],
            )->hex;

        return (string) hex2bin((string) $hex);
    }

    private function assertTileHasName(string $tile, string $name): void
    {
        $this->assertTrue(str_contains($tile, $name), "Expected '{$name}' in the tile.");
    }

    private function assertTileLacksName(string $tile, string $name): void
    {
        $this->assertFalse(str_contains($tile, $name), "Did not expect '{$name}' in the tile.");
    }
}
