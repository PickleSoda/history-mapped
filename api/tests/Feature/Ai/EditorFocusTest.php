<?php

namespace Tests\Feature\Ai;

use App\Ai\Agents\ChronicleEditorAgent;
use App\Ai\Agents\EntityEditorAgent;
use App\Ai\EditorFocus;
use App\Models\Chronicle;
use App\Models\Entity;
use App\Models\MapStory;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Http;
use Laravel\Ai\Prompts\AgentPrompt;
use Tests\TestCase;

/** The map-story step the admin editor has open, sent with each chat message as `focus`. */
class EditorFocusTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void
    {
        parent::setUp();
        Http::fake(['*' => Http::response(['entities' => []])]);
    }

    private function story(string $slug, array $owner): MapStory
    {
        return MapStory::query()->create([
            'slug' => $slug,
            'kind' => 'battle',
            'title' => 'Battle of '.ucfirst($slug),
            'year' => 1066,
            'step_count' => 3,
            'document' => (object) [
                'slug' => $slug,
                'steps' => [
                    ['id' => 'dawn', 'title' => 'Dawn', 'narrative' => 'x'],
                    ['id' => 'archery', 'title' => 'Arrows against the shields', 'narrative' => 'y'],
                    ['id' => 'dusk', 'narrative' => 'z'],
                ],
            ],
            ...$owner,
        ]);
    }

    public function test_resolve_finds_the_step_of_a_story_the_record_owns(): void
    {
        $battle = Entity::factory()->create();
        $this->story('hastings', ['entity_id' => $battle->entity_id]);

        $focus = EditorFocus::resolve(['map_story' => 'hastings', 'step_id' => 'archery', 'dirty' => true], 'entity', $battle->entity_id);

        $this->assertSame([
            'slug' => 'hastings',
            'title' => 'Battle of Hastings',
            'step_count' => 3,
            'step_index' => 1,
            'step_id' => 'archery',
            'step_title' => 'Arrows against the shields',
            'dirty' => true,
        ], $focus);

        $note = EditorFocus::note($focus);
        $this->assertStringContainsString('at step 2, "Arrows against the shields" (id `archery`, JSON Pointer `/steps/1`)', $note);
        $this->assertStringContainsString('part `step:archery`', $note);
        $this->assertStringContainsString('unsaved changes', $note);
    }

    public function test_a_story_of_another_record_or_an_unknown_step_is_not_trusted(): void
    {
        $battle = Entity::factory()->create();
        $other = Entity::factory()->create();
        $this->story('hastings', ['entity_id' => $other->entity_id]);
        $chronicle = Chronicle::factory()->create();
        $this->story('plague', ['chronicle_id' => $chronicle->chronicle_id]);

        $this->assertNull(EditorFocus::resolve(['map_story' => 'hastings', 'step_id' => 'dawn'], 'entity', $battle->entity_id));
        $this->assertNull(EditorFocus::resolve(['map_story' => 'nope', 'step_id' => 'dawn'], 'entity', $battle->entity_id));
        $this->assertNull(EditorFocus::resolve(['step_id' => 'dawn'], 'entity', $battle->entity_id));
        $this->assertSame('', EditorFocus::note(null));

        // The chronicle's own story counts; a step id it lacks leaves the story without a step.
        $focus = EditorFocus::resolve(['map_story' => 'plague', 'step_id' => 'gone'], 'chronicle', $chronicle->chronicle_id);
        $this->assertSame(['plague', null, null], [$focus['slug'], $focus['step_index'], $focus['step_id']]);
        $this->assertStringContainsString('When the user names no story, they mean this one.', EditorFocus::note($focus));
        $this->assertStringNotContainsString('unsaved', EditorFocus::note($focus));
    }

    public function test_the_chat_endpoint_tells_the_entity_agent_which_step_is_open(): void
    {
        EntityEditorAgent::fake(['ok']);
        $user = $this->userWithPermissions(['admin.access', 'entities.write']);
        $battle = Entity::factory()->create(['name' => 'Battle of Hastings']);
        $this->story('hastings', ['entity_id' => $battle->entity_id]);

        $this->actingAs($user)->postJson('/ai/chat', [
            'context_type' => 'entity',
            'context_id' => $battle->entity_id,
            'prompt' => 'Move the housecarls 100 m north here.',
            'focus' => ['map_story' => 'hastings', 'step_id' => 'dusk', 'step_number' => 3, 'step_title' => null, 'dirty' => false],
        ])->assertOk()->streamedContent();

        EntityEditorAgent::assertPrompted(fn (AgentPrompt $p): bool => str_contains($p->agent->instructions(), 'at step 3 (id `dusk`, JSON Pointer `/steps/2`)'));
    }

    public function test_the_chat_endpoint_tells_the_chronicle_agent_too(): void
    {
        ChronicleEditorAgent::fake(['ok']);
        $user = $this->userWithPermissions(['admin.access', 'entities.write']);
        $chronicle = Chronicle::factory()->create();
        $this->story('plague', ['chronicle_id' => $chronicle->chronicle_id]);

        $this->actingAs($user)->postJson('/ai/chat', [
            'context_type' => 'chronicle',
            'context_id' => $chronicle->chronicle_id,
            'prompt' => 'Tighten this step.',
            'focus' => ['map_story' => 'plague', 'step_id' => 'dawn', 'dirty' => true],
        ])->assertOk()->streamedContent();

        ChronicleEditorAgent::assertPrompted(fn (AgentPrompt $p): bool => str_contains($p->agent->instructions(), 'map story "Battle of Plague"')
            && str_contains($p->agent->instructions(), 'unsaved changes'));
    }

    public function test_a_bad_focus_is_refused_or_ignored(): void
    {
        EntityEditorAgent::fake(['ok']);
        $user = $this->userWithPermissions(['admin.access', 'entities.write']);
        $battle = Entity::factory()->create();

        $this->actingAs($user)->postJson('/ai/chat', [
            'context_type' => 'entity', 'context_id' => $battle->entity_id, 'prompt' => 'Hi',
            'focus' => ['map_story' => ['not', 'a', 'string']],
        ])->assertUnprocessable();

        // A story the entity does not own: the chat goes on without the note.
        $other = Entity::factory()->create();
        $this->story('hastings', ['entity_id' => $other->entity_id]);
        $this->actingAs($user)->postJson('/ai/chat', [
            'context_type' => 'entity', 'context_id' => $battle->entity_id, 'prompt' => 'Hello',
            'focus' => ['map_story' => 'hastings', 'step_id' => 'dawn'],
        ])->assertOk()->streamedContent();

        EntityEditorAgent::assertPrompted(fn (AgentPrompt $p): bool => $p->prompt === 'Hello'
            && ! str_contains($p->agent->instructions(), 'What the editor has open'));
    }
}
