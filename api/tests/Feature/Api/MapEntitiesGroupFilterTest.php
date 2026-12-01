<?php

declare(strict_types=1);

namespace Tests\Feature\Api;

use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

class MapEntitiesGroupFilterTest extends TestCase
{
    use RefreshDatabase;

    private function setGeometryPeriod(Entity $entity, int $startYear, int $endYear): void
    {
        DB::statement(
            "INSERT INTO geometry_periods (
                geometry_period_id, entity_id, period_type, start_year, end_year,
                territory_geom, provenance_mode, created_by, created_at, updated_at
            ) VALUES (
                gen_random_uuid(), ?, 'territory', ?, ?,
                ST_SetSRID(ST_GeomFromText('POLYGON((10 40, 11 40, 11 41, 10 41, 10 40))'), 4326),
                'manual', 'test', NOW(), NOW()
            )",
            [$entity->entity_id, $startYear, $endYear],
        );
    }

    public function test_group_filter_excludes_other_groups(): void
    {
        $polity = Entity::factory()->verified()->create(['entity_group' => 'POLITY']);
        $place = Entity::factory()->verified()->create(['entity_group' => 'PLACE']);
        $this->setGeometryPeriod($polity, 900, 1100);
        $this->setGeometryPeriod($place, 900, 1100);

        $response = $this->getJson(route('api.v1.entities.map', [
            'bbox_min_lng' => 0,
            'bbox_min_lat' => 30,
            'bbox_max_lng' => 30,
            'bbox_max_lat' => 50,
            'year' => 1000,
            'group' => 'POLITY',
        ]));

        $response->assertOk();
        $ids = collect($response->json('features'))->pluck('id')->all();
        $this->assertContains($polity->entity_id, $ids);
        $this->assertNotContains($place->entity_id, $ids);
    }

    public function test_groups_filter_includes_only_selected_groups(): void
    {
        $polity = Entity::factory()->verified()->create(['entity_group' => 'POLITY']);
        $event = Entity::factory()->verified()->create(['entity_group' => 'EVENT']);
        $place = Entity::factory()->verified()->create(['entity_group' => 'PLACE']);
        $this->setGeometryPeriod($polity, 900, 1100);
        $this->setGeometryPeriod($event, 900, 1100);
        $this->setGeometryPeriod($place, 900, 1100);

        $response = $this->getJson(route('api.v1.entities.map', [
            'bbox_min_lng' => 0,
            'bbox_min_lat' => 30,
            'bbox_max_lng' => 30,
            'bbox_max_lat' => 50,
            'year' => 1000,
            'groups' => ['POLITY', 'EVENT'],
        ]));

        $response->assertOk();
        $ids = collect($response->json('features'))->pluck('id')->all();
        $this->assertContains($polity->entity_id, $ids);
        $this->assertContains($event->entity_id, $ids);
        $this->assertNotContains($place->entity_id, $ids);
    }

    public function test_tags_filter_keeps_entities_with_one_of_the_themes(): void
    {
        DB::table('tags')->insert([
            ['slug' => 'trade', 'name' => 'Trade & Economy', 'facet' => 'theme'],
            ['slug' => 'war', 'name' => 'War & Conflict', 'facet' => 'theme'],
        ]);
        $mine = Entity::factory()->verified()->create(['entity_group' => 'PLACE']);
        $fort = Entity::factory()->verified()->create(['entity_group' => 'PLACE']);
        $plain = Entity::factory()->verified()->create(['entity_group' => 'PLACE']);
        foreach ([$mine, $fort, $plain] as $entity) {
            $this->setGeometryPeriod($entity, 900, 1100);
        }
        DB::table('entity_tags')->insert([
            ['entity_id' => $mine->entity_id, 'tag' => 'trade', 'source' => 'derived'],
            ['entity_id' => $fort->entity_id, 'tag' => 'war', 'source' => 'derived'],
        ]);
        $query = ['bbox_min_lng' => 0, 'bbox_min_lat' => 30, 'bbox_max_lng' => 30, 'bbox_max_lat' => 50, 'year' => 1000];

        $ids = collect($this->getJson(route('api.v1.entities.map', [...$query, 'tags' => ['trade']]))->assertOk()->json('features'))->pluck('id')->all();
        $this->assertSame([$mine->entity_id], $ids);

        // Comma-separated, OR within the theme facet.
        $ids = collect($this->getJson(route('api.v1.entities.map', [...$query, 'tags' => 'trade,war']))->assertOk()->json('features'))->pluck('id')->all();
        $this->assertEqualsCanonicalizing([$mine->entity_id, $fort->entity_id], $ids);

        // An unknown slug matches nothing.
        $this->assertSame([], $this->getJson(route('api.v1.entities.map', [...$query, 'tags' => ['nope']]))->assertOk()->json('features'));
    }
}
