<?php

declare(strict_types=1);

namespace Tests\Feature\Mcp;

use App\Actions\MapStory\SaveMapStoryAction;
use App\Enums\EntityType;
use App\Mcp\Servers\ContributeServer;
use App\Mcp\Tools\Contribute\GetMapStorySource;
use App\Mcp\Tools\Contribute\MyContributions;
use App\Mcp\Tools\Contribute\ProposeStoryEdit;
use App\Mcp\Tools\Contribute\SuggestCorrection;
use App\Models\Contribution;
use App\Models\Entity;
use App\Models\MapStory;
use App\Models\User;
use App\Support\MapStory\MapStoryFile;
use Illuminate\Support\Facades\File;
use Inertia\Testing\AssertableInertia;
use Tests\Feature\MapStory\MapStoryFixture;

/** Map-story patches from the contributor connector: read the source, propose, review, approve. */
class StoryEditProposalTest extends ContributeTestCase
{
    private string $dir;

    private User $author;

    private User $moderator;

    protected function setUp(): void
    {
        parent::setUp();
        $this->dir = MapStoryFixture::directory();
        Entity::factory()->ofType(EntityType::EventBattle)->create(['name' => 'Battle of Testfield', 'wikidata_id' => 'Q179591']);
        $this->author = $this->userWithRole('user');
        $this->moderator = $this->userWithRole('moderator');
    }

    protected function tearDown(): void
    {
        File::deleteDirectory($this->dir);
        parent::tearDown();
    }

    private function story(): MapStory
    {
        $doc = MapStoryFixture::v2Document();
        file_put_contents($this->dir.'/'.$doc['slug'].'.json', MapStoryFile::encode(MapStoryFile::fromArray($doc)));
        $this->artisan('map-stories:sync', ['--path' => $this->dir])->assertSuccessful();

        return MapStory::query()->sole();
    }

    private function tool(string $tool, array $args, ?User $as = null)
    {
        return ContributeServer::actingAs($as ?? $this->author)->tool($tool, $args);
    }

    /** @return list<array<string, mixed>> */
    private function ops(): array
    {
        return [
            ['op' => 'replace', 'path' => '/steps/1/narrative', 'value' => 'The blue horse charges the red foot at the ford.'],
            ['op' => 'replace', 'path' => '/steps/1/positions/red-wing/at', 'value' => [16.136, 41.301]],
        ];
    }

    private function propose(?array $ops = null): Contribution
    {
        $this->tool(ProposeStoryEdit::class, [
            'slug' => 'battle-of-testfield',
            'summary' => 'Step 2: the cavalry charge at the ford',
            'ops' => $ops ?? $this->ops(),
            'note' => 'Polybius 3.115',
        ])->assertOk()->assertStructuredContentPath('errors', [])->assertStructuredContentPath('recorded', true);

        return Contribution::query()->latest('id')->firstOrFail();
    }

    public function test_the_source_comes_by_part_with_pointers(): void
    {
        $this->story();

        $this->tool(GetMapStorySource::class, ['slug' => 'battle-of-testfield', 'part' => 'steps'])
            ->assertOk()
            ->assertStructuredContentPath('steps.1.pointer', '/steps/1')
            ->assertStructuredContentPath('steps.1.id', 'clash');
        $this->tool(GetMapStorySource::class, ['slug' => 'battle-of-testfield', 'part' => 'step:clash'])
            ->assertOk()
            ->assertSee('They fight.');
        $this->tool(GetMapStorySource::class, ['slug' => 'battle-of-testfield', 'part' => 'nonsense'])->assertHasErrors();
        $this->tool(GetMapStorySource::class, ['slug' => 'no-such-story'])->assertHasErrors();
    }

    public function test_a_proposal_is_recorded_with_its_changes_and_nothing_changes_on_the_story(): void
    {
        $story = $this->story();

        $c = $this->propose();

        $this->assertSame(['story_edit', 'map_story', $story->story_id, 'pending', 'mcp'], [$c->kind->value, $c->target_type->value, $c->target_id, $c->status->value, $c->source->value]);
        $this->assertSame('They fight.', $c->payload['changes'][0]['before']);
        $this->assertSame('The blue horse charges the red foot at the ford.', $c->payload['changes'][0]['after']);
        $this->assertSame('Polybius 3.115', $c->note);
        $this->assertSame('They fight.', $story->fresh()->document->steps[1]->narrative);
        $this->assertFalse($c->isStaleAgainst(null));

        $this->tool(MyContributions::class, [])->assertSee('Map story edit: ');
    }

    public function test_a_patch_that_does_not_apply_or_touches_the_identity_is_refused_and_not_recorded(): void
    {
        $this->story();

        $this->tool(ProposeStoryEdit::class, ['slug' => 'battle-of-testfield', 'summary' => 'Bad unit', 'ops' => [
            ['op' => 'replace', 'path' => '/units/0/kind', 'value' => 'dragons'],
        ]])->assertOk()->assertStructuredContentPath('recorded', false)->assertSee('dragons');

        $this->tool(ProposeStoryEdit::class, ['slug' => 'battle-of-testfield', 'summary' => 'Rename', 'ops' => [
            ['op' => 'replace', 'path' => '/slug', 'value' => 'elsewhere'],
            ['op' => 'move', 'from' => '/entity', 'path' => '/notes'],
        ]])->assertOk()->assertStructuredContentPath('recorded', false)->assertSee('/slug cannot be changed')->assertSee('/entity cannot be changed');

        $this->tool(ProposeStoryEdit::class, ['slug' => 'battle-of-testfield', 'summary' => 'Missing', 'ops' => [
            ['op' => 'replace', 'path' => '/steps/99/narrative', 'value' => 'x'],
        ]])->assertOk()->assertStructuredContentPath('recorded', false);

        $this->assertSame(0, Contribution::query()->count());
    }

    public function test_approval_applies_the_patch_as_a_contribution_revision_credited_to_the_author(): void
    {
        $story = $this->story();
        $c = $this->propose();

        $this->actingAs($this->moderator)->get("/contributions/{$c->id}")
            ->assertOk()
            ->assertInertia(fn (AssertableInertia $page) => $page
                ->component('contributions/show')
                ->where('contribution.kind', 'story_edit')
                ->where('story_edit.changes.0.before', 'They fight.')
                ->where('story_edit.story_exists', true)
                ->where('contribution.is_stale', false)
                ->where('admin_url', url('/map-stories/battle-of-testfield/edit')));

        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/approve", ['review_note' => 'Thanks'])
            ->assertRedirect("/contributions/{$c->id}");

        $story->refresh();
        $this->assertSame('The blue horse charges the red foot at the ford.', $story->document->steps[1]->narrative);
        $this->assertSame([16.136, 41.301], $story->document->steps[1]->positions->{'red-wing'}->at);
        $revision = $story->revisions()->first();
        $this->assertSame(['contribution', $this->author->id], [$revision->source, $revision->user_id]);
        $this->assertStringContainsString("Contribution #{$c->id}", (string) $revision->note);
        $this->assertTrue($story->isEdited());
        $this->assertSame('approved', $c->fresh()->status->value);
    }

    public function test_a_story_changed_since_needs_force_and_a_patch_that_no_longer_applies_is_refused(): void
    {
        $story = $this->story();
        $c = $this->propose();
        $later = $this->propose([['op' => 'replace', 'path' => '/steps/0/title', 'value' => 'Deployment at dawn']]);

        // Someone edits the story after both were proposed.
        $doc = MapStoryFile::authored($story->fresh()->document);
        $doc->steps[0]->narrative = 'An edit in the admin.';
        app(SaveMapStoryAction::class)($story->fresh(), $doc, 'admin', $this->moderator->id);

        $this->assertTrue($c->fresh()->isStaleAgainst(null));
        $this->actingAs($this->moderator)->get("/contributions/{$c->id}")
            ->assertInertia(fn (AssertableInertia $page) => $page
                ->where('contribution.is_stale', true)
                ->where('story_edit.applies_now', true));

        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/approve")->assertSessionHasErrors('conflict');
        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/approve", ['force' => true])->assertSessionHasNoErrors();
        $this->assertSame('An edit in the admin.', $story->fresh()->document->steps[0]->narrative, 'the later edit survives');

        // A patch guarded by a `test` on text the admin has since rewritten no longer applies, forced or not.
        $gone = $this->propose([
            ['op' => 'test', 'path' => '/steps/1/narrative', 'value' => 'The blue horse charges the red foot at the ford.'],
            ['op' => 'replace', 'path' => '/steps/1/narrative', 'value' => 'The blue horse breaks through.'],
        ]);
        $s = $story->fresh();
        $d = MapStoryFile::authored($s->document);
        $d->steps[1]->narrative = 'Rewritten by the moderator.';
        $this->assertSame([], app(SaveMapStoryAction::class)($s, $d, 'admin', $this->moderator->id)['errors']);
        $this->actingAs($this->moderator)->post("/contributions/{$gone->id}/approve", ['force' => true])->assertSessionHasErrors('conflict');
        $this->assertSame('pending', $gone->fresh()->status->value);
        $this->assertSame('pending', $later->fresh()->status->value);
    }

    public function test_a_map_story_cannot_be_the_target_of_a_text_correction(): void
    {
        $story = $this->story();

        $this->tool(SuggestCorrection::class, [
            'target_type' => 'map_story', 'target_id' => $story->story_id, 'field' => 'title', 'proposed_text' => 'x',
        ])->assertHasErrors();
        $this->actingAs($this->author)->postJson('/api/v1/contributions', [
            'target_type' => 'map_story', 'target_id' => $story->story_id, 'field' => 'title', 'proposed_text' => 'x',
        ])->assertUnprocessable();
    }

    public function test_rejecting_closes_it_without_touching_the_story(): void
    {
        $story = $this->story();
        $c = $this->propose();

        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/reject", ['review_note' => 'No source'])->assertRedirect();

        $this->assertSame('rejected', $c->fresh()->status->value);
        $this->assertSame('They fight.', $story->fresh()->document->steps[1]->narrative);
        $this->assertSame(0, $story->revisions()->where('source', 'contribution')->count());
    }
}
