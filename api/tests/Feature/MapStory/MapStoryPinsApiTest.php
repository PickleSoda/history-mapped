<?php

declare(strict_types=1);

namespace Tests\Feature\MapStory;

use App\Models\Entity;
use App\Models\MapStory;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

/** GET /api/v1/map-stories/pins: every story's years and home point, for the atlas. */
class MapStoryPinsApiTest extends TestCase
{
    use RefreshDatabase;

    /**
     * @param  array<string, mixed>  $document
     * @param  array<string, mixed>  $attributes
     */
    private function story(string $slug, ?int $year, array $document = [], array $attributes = []): MapStory
    {
        return MapStory::query()->create([
            'slug' => $slug,
            'kind' => 'campaign',
            'title' => ucfirst(str_replace('-', ' ', $slug)),
            'year' => $year,
            'step_count' => 4,
            'document' => (object) ['slug' => $slug, ...$document],
            'entity_id' => Entity::factory()->create(['name' => "Anchor of {$slug}"])->entity_id,
            ...$attributes,
        ]);
    }

    public function test_pins_carry_years_and_the_opening_camera_centre(): void
    {
        $this->story('blackbeard', 1716, ['camera' => ['center' => [-75.5, 27.25], 'zoom' => 4]], ['period_start' => 1716, 'period_end' => 1718]);
        $this->story('varangians', 800, ['camera' => ['center' => [30.0, 55.0], 'zoom' => 3]]);

        $this->getJson('/api/v1/map-stories/pins')
            ->assertOk()
            ->assertJsonPath('data.0.slug', 'varangians')
            ->assertJsonPath('data.0.period', ['start' => 800, 'end' => 800])
            ->assertJsonPath('data.1.slug', 'blackbeard')
            ->assertJsonPath('data.1.period', ['start' => 1716, 'end' => 1718])
            ->assertJsonPath('data.1.point', [-75.5, 27.25])
            ->assertJsonPath('data.1.entity', 'Anchor of blackbeard')
            ->assertJsonPath('data.1.step_count', 4);
    }

    public function test_a_story_without_a_camera_uses_its_bbox_and_one_with_neither_is_left_out(): void
    {
        $boxed = $this->story('dhow-trade', 900);
        DB::update('UPDATE map_stories SET bbox = ST_MakeEnvelope(40, -10, 80, 30, 4326) WHERE story_id = ?', [$boxed->story_id]);
        $this->story('nowhere', 1000);

        $this->getJson('/api/v1/map-stories/pins')
            ->assertOk()
            ->assertJsonCount(1, 'data')
            ->assertJsonPath('data.0.slug', 'dhow-trade')
            ->assertJsonPath('data.0.point', [60, 10]);
    }

    public function test_an_unchanged_list_answers_not_modified(): void
    {
        $this->story('blackbeard', 1716, ['camera' => ['center' => [-75.5, 27.25]]]);
        $etag = $this->getJson('/api/v1/map-stories/pins')->assertOk()->headers->get('ETag');

        $this->getJson('/api/v1/map-stories/pins', ['If-None-Match' => $etag])->assertStatus(304);
    }
}
