<?php

declare(strict_types=1);

namespace Tests\Feature\Mcp;

use App\Enums\EntityType;
use App\Mcp\Servers\AtlasServer;
use App\Mcp\Servers\ContributeServer;
use App\Mcp\Tools\FindMapStories;
use App\Mcp\Tools\GetEntity;
use App\Mcp\Tools\GetMapStory;
use App\Models\Chronicle;
use App\Models\Entity;
use App\Models\MapStory;

class MapStoryToolsTest extends McpTestCase
{
    /** @param array<string, mixed> $document */
    private function story(string $slug, string $kind, string $title, ?int $year, array $document = [], array $attributes = []): MapStory
    {
        if (! array_key_exists('entity_id', $attributes) && ! array_key_exists('chronicle_id', $attributes)) {
            $attributes['entity_id'] = Entity::factory()->create()->entity_id;
        }

        return MapStory::query()->create([
            'slug' => $slug,
            'kind' => $kind,
            'title' => $title,
            'year' => $year,
            'step_count' => count($document['steps'] ?? []),
            'document' => (object) (['slug' => $slug] + $document),
            ...$attributes,
        ]);
    }

    /** @return array<string, mixed> */
    private function hastingsDocument(int $steps = 2): array
    {
        return [
            'title' => 'Battle of Hastings',
            'date_label' => '14 October 1066',
            'intro' => "On 14 October 1066 Harold met William on a ridge.\n   The day was long.",
            'outcome' => 'A Norman victory.',
            'uncertainty' => 'The unit positions are reconstructed.',
            'sources' => [['title' => 'Battle of Hastings', 'url' => 'https://en.wikipedia.org/wiki/Battle_of_Hastings', 'kind' => 'wikipedia']],
            'sides' => [
                ['id' => 'english', 'name' => 'English army', 'commanders' => [['name' => 'Harold Godwinson', 'role' => 'King of England']]],
                ['id' => 'norman', 'name' => 'Norman army', 'commanders' => [['name' => 'William']]],
            ],
            'units' => [
                ['id' => 'housecarls', 'side' => 'english', 'label' => 'Housecarls', 'strength' => 'c. 2,000'],
                ['id' => 'knights', 'side' => 'norman', 'label' => 'Norman knights'],
            ],
            'steps' => array_map(fn (int $i): array => [
                'id' => "s{$i}",
                'title' => "Step {$i}",
                'time' => "{$i} pm",
                'narrative' => "Narrative of step {$i}.",
                'positions' => ['housecarls' => ['at' => [0.48, 50.91]]],
            ], range(1, $steps)),
        ];
    }

    public function test_find_map_stories_by_words_and_kinds(): void
    {
        $battle = Entity::factory()->ofType(EntityType::EventBattle)->create(['name' => 'Battle of Hastings']);
        $this->story('battle-of-hastings', 'battle', 'Battle of Hastings', 1066, $this->hastingsDocument(), ['entity_id' => $battle->entity_id]);
        $chronicle = Chronicle::factory()->create(['slug' => 'silk', 'title' => 'The Silk Road chronicle']);
        $this->story('silk-road', 'trade_route', 'The Silk Road', -130, [], ['chronicle_id' => $chronicle->chronicle_id]);

        AtlasServer::tool(FindMapStories::class, ['query' => 'hastings'])
            ->assertOk()
            ->assertStructuredContentCount(1, 'stories')
            ->assertStructuredContentPath('stories.0.slug', 'battle-of-hastings')
            ->assertStructuredContentPath('stories.0.entity', ['id' => $battle->entity_id, 'name' => 'Battle of Hastings'])
            ->assertStructuredContentPath('stories.0.chronicle', null)
            ->assertStructuredContentPath('stories.0.atlas_url', 'https://atlas.test/app?story=battle-of-hastings')
            ->assertStructuredContentPath('stories.0.matched_on', 'name')
            ->assertSee('Battle of Hastings (battle, 1066');

        // A story that only mentions the words in its text is labelled so.
        AtlasServer::tool(FindMapStories::class, ['query' => 'Harold'])
            ->assertStructuredContentPath('stories.0.slug', 'battle-of-hastings')
            ->assertStructuredContentPath('stories.0.matched_on', 'text')
            ->assertSee('mentions it in its text');

        AtlasServer::tool(FindMapStories::class, ['kinds' => ['trade_route']])
            ->assertStructuredContentCount(1, 'stories')
            ->assertStructuredContentPath('stories.0.chronicle', ['slug' => 'silk', 'title' => 'The Silk Road chronicle'])
            ->assertStructuredContentPath('stories.0.entity', null);

        AtlasServer::tool(FindMapStories::class, ['query' => 'zzzqqq'])->assertOk()->assertSee('No map stories match');
        AtlasServer::tool(FindMapStories::class, [])->assertHasErrors(['Give a query, kinds, or both.']);
        AtlasServer::tool(FindMapStories::class, ['kinds' => ['picnic']])->assertHasErrors();
    }

    public function test_get_map_story_returns_the_text_and_leaves_the_geometry_out(): void
    {
        $battle = Entity::factory()->ofType(EntityType::EventBattle)->create(['name' => 'Battle of Hastings']);
        $this->story('battle-of-hastings', 'battle', 'Battle of Hastings', 1066, $this->hastingsDocument(), ['entity_id' => $battle->entity_id]);

        AtlasServer::tool(GetMapStory::class, ['slug' => 'battle-of-hastings'])
            ->assertOk()
            ->assertStructuredContentPath('story.title', 'Battle of Hastings')
            ->assertStructuredContentPath('story.date_label', '14 October 1066')
            ->assertStructuredContentPath('story.intro', 'On 14 October 1066 Harold met William on a ridge. The day was long.')
            ->assertStructuredContentPath('story.entity.id', $battle->entity_id)
            ->assertStructuredContentPath('story.sides.0.commanders', ['Harold Godwinson (King of England)'])
            ->assertStructuredContentPath('story.sides.1.commanders', ['William'])
            ->assertStructuredContentPath('story.units.0', ['id' => 'housecarls', 'label' => 'Housecarls', 'side' => 'english', 'strength' => 'c. 2,000'])
            ->assertStructuredContentPath('story.units.1.strength', null)
            ->assertStructuredContentPath('story.steps.0', [
                'n' => 1, 'id' => 's1', 'title' => 'Step 1', 'time' => '1 pm', 'narrative' => 'Narrative of step 1.',
                'atlas_url' => 'https://atlas.test/app?story=battle-of-hastings',
            ])
            ->assertStructuredContentPath('story.steps.1.atlas_url', 'https://atlas.test/app?story=battle-of-hastings&sstep=1')
            ->assertStructuredContentPath('story.step_count', 2)
            ->assertStructuredContentPath('story.sources.0.url', 'https://en.wikipedia.org/wiki/Battle_of_Hastings')
            ->assertSee('Map story "Battle of Hastings" (battle, 14 October 1066), 2 step(s).')
            ->assertDontSee('50.91');
    }

    public function test_long_stories_are_capped_and_archived_chronicles_are_not_linked(): void
    {
        $archived = Chronicle::factory()->archived()->create(['slug' => 'retired']);
        $this->story('long-war', 'war', 'A Long War', 1500, $this->hastingsDocument(GetMapStory::STEPS + 5), ['chronicle_id' => $archived->chronicle_id]);

        AtlasServer::tool(GetMapStory::class, ['slug' => 'long-war'])
            ->assertStructuredContentCount(GetMapStory::STEPS, 'story.steps')
            ->assertStructuredContentPath('story.step_count', GetMapStory::STEPS + 5)
            ->assertStructuredContentPath('story.chronicle', null)
            ->assertSee('the first '.GetMapStory::STEPS.' shown');
    }

    public function test_unknown_slug_is_a_helpful_error(): void
    {
        AtlasServer::tool(GetMapStory::class, ['slug' => 'no-such-story'])->assertHasErrors(['find-map-stories']);
        AtlasServer::tool(GetMapStory::class, [])->assertHasErrors();
    }

    public function test_get_entity_lists_its_map_stories(): void
    {
        $battle = Entity::factory()->verified()->ofType(EntityType::EventBattle)->create(['name' => 'Battle of Hastings', 'wikidata_id' => 'Q83224']);
        $this->story('battle-of-hastings', 'battle', 'Battle of Hastings', 1066, $this->hastingsDocument(), ['entity_id' => $battle->entity_id]);

        AtlasServer::tool(GetEntity::class, ['qid' => 'Q83224'])
            ->assertStructuredContentPath('entity.map_stories', [[
                'slug' => 'battle-of-hastings', 'title' => 'Battle of Hastings', 'kind' => 'battle',
                'atlas_url' => 'https://atlas.test/app?story=battle-of-hastings',
            ]])
            ->assertSee('Map stories: Battle of Hastings (battle-of-hastings).');
    }

    public function test_both_servers_register_the_story_tools(): void
    {
        foreach ([AtlasServer::class, ContributeServer::class] as $server) {
            $tools = (new \ReflectionProperty($server, 'tools'))->getDefaultValue();
            $this->assertContains(FindMapStories::class, $tools);
            $this->assertContains(GetMapStory::class, $tools);
        }
    }
}
