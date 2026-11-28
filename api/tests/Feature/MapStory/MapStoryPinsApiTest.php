<?php

declare(strict_types=1);

namespace Tests\Feature\MapStory;

use App\Actions\MapStory\ListMapStoryPinsAction;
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

    public function test_a_far_prologue_or_epilogue_does_not_stretch_the_pin(): void
    {
        $step = fn (int $year, ?int $end = null): array => ['date' => ['year' => $year, ...($end ? ['end' => ['year' => $end]] : [])]];
        // Bellamy: three years of piracy, then the wreck found in 1982.
        $this->story('samuel-bellamy', 1715, [
            'camera' => ['center' => [-70, 40]],
            'steps' => [$step(1715), $step(1716), $step(1716), $step(1717), $step(1717), $step(1982, 1985)],
        ], ['period_start' => 1715, 'period_end' => 1985]);

        $this->getJson('/api/v1/map-stories/pins')
            ->assertOk()
            ->assertJsonPath('data.0.period', ['start' => 1715, 'end' => 1717]);
    }

    public function test_only_a_short_prologue_or_epilogue_standing_apart_is_trimmed(): void
    {
        $years = fn (array $ys): array => array_map(fn (int $y) => ['year' => $y], $ys);

        // The Alhambra Decree: 1492-1500, then 1924 and 1992.
        $this->assertSame(['start' => 1492, 'end' => 1500], ListMapStoryPinsAction::corePeriod($years([1492, 1492, 1493, 1496, 1497, 1500, 1924, 1992])));
        // A prologue: the Doukhobors' exile in 1841 and 1887 before the 1898-99 migration.
        $this->assertSame(['start' => 1898, 'end' => 1899], ListMapStoryPinsAction::corePeriod($years([1841, 1887, 1898, 1898, 1899, 1899])));
        // Evenly spread deep-time steps stay whole.
        $this->assertSame(['start' => -70000, 'end' => -12000], ListMapStoryPinsAction::corePeriod($years([-70000, -65000, -55000, -45000, -40000, -30000, -20000, -15000, -12000])));
        // A long trade route with sparse steps stays whole.
        $this->assertSame(['start' => -130, 'end' => 1453], ListMapStoryPinsAction::corePeriod($years([-130, -104, -30, 58, 395, 527, 629, 751, 762, 1219, 1271, 1338, 1368, 1453])));
        // A war with yearly steps stays whole.
        $this->assertSame(['start' => 1803, 'end' => 1815], ListMapStoryPinsAction::corePeriod($years([1803, 1805, 1806, 1807, 1809, 1812, 1813, 1814, 1815])));
        $this->assertNull(ListMapStoryPinsAction::corePeriod([null, 'x']));
    }

    public function test_an_unchanged_list_answers_not_modified(): void
    {
        $this->story('blackbeard', 1716, ['camera' => ['center' => [-75.5, 27.25]]]);
        $etag = $this->getJson('/api/v1/map-stories/pins')->assertOk()->headers->get('ETag');

        $this->getJson('/api/v1/map-stories/pins', ['If-None-Match' => $etag])->assertStatus(304);
    }
}
