<?php

declare(strict_types=1);

namespace Tests\Feature\Api;

use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Tests\TestCase;

/** GET /entities/{id}/relationships?start=&end=&limit= — the sidebar's ranked slice. */
class EntityRelationshipWindowTest extends TestCase
{
    use RefreshDatabase;

    private function relate(Entity $source, Entity $target, string $type, ?int $start, ?int $end = null, ?string $description = null): string
    {
        $id = Str::uuid()->toString();
        $year = fn (?int $y) => $y === null ? null : sprintf('%04d', $y);
        DB::table('relationships')->insert([
            'relationship_id' => $id,
            'source_entity_id' => $source->entity_id,
            'target_entity_id' => $target->entity_id,
            'relationship_type' => $type,
            'temporal_start' => $year($start),
            'temporal_end' => $year($end),
            'start_year' => $start,
            'end_year' => $end,
            'description' => $description,
            'created_by' => 'test',
            'created_at' => now(),
        ]);

        return $id;
    }

    public function test_without_parameters_every_relationship_is_listed(): void
    {
        $russia = Entity::factory()->create(['name' => 'Russian Empire']);
        $this->relate($russia, Entity::factory()->create(), 'participated_in', 1770);
        $this->relate(Entity::factory()->create(), $russia, 'rules', null);

        $this->getJson("/api/v1/entities/{$russia->entity_id}/relationships")
            ->assertOk()
            ->assertJsonCount(2, 'data')
            ->assertJsonMissingPath('meta.total');
    }

    public function test_a_window_keeps_overlapping_dated_rows_ranked_best_first(): void
    {
        $russia = Entity::factory()->create(['name' => 'Russian Empire']);
        $chesma = Entity::factory()->create(['name' => 'Battle of Chesma', 'impact_score' => 60]);
        $catherine = Entity::factory()->create(['name' => 'Catherine the Great', 'impact_score' => 95]);
        $war = Entity::factory()->create(['name' => 'Russo-Turkish War (1768–1774)', 'impact_score' => 80]);
        $alaska = Entity::factory()->create(['name' => 'Alaska Purchase', 'impact_score' => 90]);
        $born = Entity::factory()->create(['name' => 'Someone born there', 'impact_score' => 99]);

        $this->relate($russia, $chesma, 'victorious_at', 1770, 1770, 'The fleet burned the Ottoman navy.');
        $this->relate($catherine, $russia, 'rules', 1762, 1796, 'Catherine ruled for 34 years.');
        $this->relate($russia, $war, 'participated_in', 1768, 1774);           // no description: ranked last
        $this->relate($russia, $alaska, 'participated_in', 1867, 1867, 'Sold.'); // outside the window
        $this->relate($born, $russia, 'born_in', null);                         // undated: never in a window

        $response = $this->getJson("/api/v1/entities/{$russia->entity_id}/relationships?start=1762&end=1796&limit=8")
            ->assertOk()
            ->assertJsonPath('meta.total', 5)
            ->assertJsonPath('meta.in_window', 3)
            ->assertJsonCount(3, 'data');

        $names = collect($response->json('data'))->map(fn (array $r) => $r['source_entity_id'] === $russia->entity_id
            ? $r['target_entity']['name'] : $r['source_entity']['name'])->all();
        $this->assertSame(['Catherine the Great', 'Battle of Chesma', 'Russo-Turkish War (1768–1774)'], $names);
    }

    public function test_an_open_ended_row_counts_as_a_point_and_limit_caps_the_slice(): void
    {
        $russia = Entity::factory()->create();
        $this->relate(Entity::factory()->create(), $russia, 'rules', 1721);          // point at 1721
        $this->relate($russia, Entity::factory()->create(), 'signed_by', 1770, 1770, 'a');
        $this->relate($russia, Entity::factory()->create(), 'signed_by', 1774, 1774, 'b');

        $this->getJson("/api/v1/entities/{$russia->entity_id}/relationships?start=1760&end=1780&limit=1")
            ->assertOk()
            ->assertJsonPath('meta.in_window', 2)
            ->assertJsonCount(1, 'data');
    }

    public function test_limit_alone_ranks_over_every_row(): void
    {
        $russia = Entity::factory()->create();
        $this->relate($russia, Entity::factory()->create(['impact_score' => 10]), 'signed_by', 1770, 1770, 'x');
        $this->relate($russia, Entity::factory()->create(['impact_score' => 90]), 'born_in', null);

        $this->getJson("/api/v1/entities/{$russia->entity_id}/relationships?limit=5")
            ->assertOk()
            ->assertJsonPath('meta.total', 2)
            ->assertJsonPath('meta.in_window', null)
            ->assertJsonCount(2, 'data')
            ->assertJsonPath('data.0.description', 'x');
    }

    public function test_a_half_window_is_rejected(): void
    {
        $russia = Entity::factory()->create();
        $this->getJson("/api/v1/entities/{$russia->entity_id}/relationships?start=1700")->assertUnprocessable();
    }
}
