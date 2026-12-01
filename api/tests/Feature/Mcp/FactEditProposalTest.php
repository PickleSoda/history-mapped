<?php

declare(strict_types=1);

namespace Tests\Feature\Mcp;

use App\Enums\EntityType;
use App\Mcp\Servers\ContributeServer;
use App\Mcp\Tools\Contribute\MyContributions;
use App\Mcp\Tools\Contribute\SuggestFactCorrection;
use App\Models\Contribution;
use App\Models\Entity;
use App\Models\User;
use App\Support\FactEditProposal;
use Illuminate\Support\Facades\Http;
use Inertia\Testing\AssertableInertia;

/** Corrections to an entity's years, type or map point from the contributor connector, reviewed and approved. */
class FactEditProposalTest extends ContributeTestCase
{
    private User $author;

    private User $moderator;

    private Entity $colony;

    protected function setUp(): void
    {
        parent::setUp();
        Http::fake(['*' => Http::response(['entities' => []])]);
        $this->author = $this->userWithRole('user');
        $this->moderator = $this->userWithRole('moderator');
        $this->colony = Entity::factory()->ofType(EntityType::PoliticalEntity)
            ->withTemporalRange('1652', '1961')
            ->create(['name' => 'Cape Colony', 'wikidata_id' => 'Q370736']);
    }

    private function tool(array $args, ?User $as = null)
    {
        return ContributeServer::actingAs($as ?? $this->author)->tool(SuggestFactCorrection::class, $args);
    }

    private const SOURCES = [['title' => 'Cape Colony', 'url' => 'https://en.wikipedia.org/wiki/Cape_Colony']];

    public function test_a_correction_is_recorded_with_before_and_after_and_changes_nothing(): void
    {
        $this->tool(['qid' => 'Q370736', 'end_year' => 1910, 'sources' => self::SOURCES, 'note' => 'Joined the Union of South Africa in 1910.'])
            ->assertOk()
            ->assertStructuredContentPath('recorded', true)
            ->assertStructuredContentPath('changes.0.field', 'end_year')
            ->assertStructuredContentPath('changes.0.before', '1961')
            ->assertStructuredContentPath('changes.0.after', '1910');

        $c = Contribution::query()->sole();
        $this->assertSame(['fact_edit', 'entity', $this->colony->entity_id, 'pending'], [$c->kind->value, $c->target_type->value, $c->target_id, $c->status->value]);
        $this->assertSame(['end_year' => 1910], $c->payload['changes']);
        $this->assertSame(['end_year' => 1961], $c->payload['before']);
        $this->assertSame(1961, $this->colony->fresh()->primaryTemporalRange->end_year);
        $this->assertFalse($c->isStaleAgainst(null));
        $this->assertStringContainsString('End year 1961 → 1910', FactEditProposal::summary($c));

        ContributeServer::actingAs($this->author)->tool(MyContributions::class, [])->assertSee('Fact correction: Cape Colony');
    }

    public function test_bad_corrections_are_refused_and_not_recorded(): void
    {
        // Unchanged value, end before start, year 0, no source, unknown entity.
        $this->tool(['qid' => 'Q370736', 'end_year' => 1961, 'sources' => self::SOURCES])->assertStructuredContentPath('recorded', false)->assertSee('Nothing to correct');
        $this->tool(['qid' => 'Q370736', 'end_year' => 1600, 'sources' => self::SOURCES])->assertStructuredContentPath('recorded', false)->assertSee('before the start');
        $this->tool(['qid' => 'Q370736', 'start_year' => 0, 'sources' => self::SOURCES])->assertStructuredContentPath('recorded', false)->assertSee('no year 0');
        $this->tool(['qid' => 'Q370736', 'end_year' => 1910, 'sources' => []])->assertStructuredContentPath('recorded', false)->assertSee('at least one source');
        $this->tool(['qid' => 'Q1', 'end_year' => 1910, 'sources' => self::SOURCES])->assertHasErrors();
        $this->tool(['qid' => 'Q370736', 'entity_type' => 'dragon_lair', 'sources' => self::SOURCES])->assertStructuredContentPath('recorded', false);

        $this->assertSame(0, Contribution::query()->count());
    }

    public function test_approval_writes_the_years_type_and_point_through_the_edit_path(): void
    {
        $this->tool([
            'id' => $this->colony->entity_id, 'end_year' => 1910, 'entity_type' => 'political_entity',
            'longitude' => 18.4241, 'latitude' => -33.9249, 'sources' => self::SOURCES,
        ])->assertStructuredContentPath('recorded', true);
        $c = Contribution::query()->sole();
        $this->assertArrayNotHasKey('entity_type', $c->payload['changes'], 'an unchanged type is dropped');

        $this->actingAs($this->moderator)->get("/contributions/{$c->id}")
            ->assertOk()
            ->assertInertia(fn (AssertableInertia $page) => $page
                ->component('contributions/show')
                ->where('contribution.kind', 'fact_edit')
                ->where('fact_edit.rows.0.label', 'End year')
                ->where('fact_edit.rows.0.before', '1961')
                ->where('fact_edit.rows.0.now', null)
                ->where('fact_edit.rows.0.after', '1910')
                ->where('fact_edit.entity_exists', true)
                ->where('contribution.is_stale', false));

        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/approve", ['review_note' => 'Thanks'])
            ->assertSessionHasNoErrors()
            ->assertRedirect("/contributions/{$c->id}");

        $colony = $this->colony->fresh(['primaryTemporalRange', 'primaryLocation']);
        $this->assertSame([1652, 1910], [$colony->primaryTemporalRange->start_year, $colony->primaryTemporalRange->end_year]);
        $this->assertEqualsWithDelta(18.4241, $colony->primaryLocation->geom['coordinates'][0], 0.0001);
        $this->assertSame('approved', $c->fresh()->status->value);

        // Reviewed: no "changed since" column, though the record now holds the proposed value.
        $this->actingAs($this->moderator)->get("/contributions/{$c->id}")
            ->assertInertia(fn (AssertableInertia $page) => $page->where('fact_edit.rows.0.now', null));
    }

    public function test_a_type_correction_moves_the_group_too(): void
    {
        $culture = Entity::factory()->ofType(EntityType::PoliticalEntity)->withTemporalRange('-5000', '-3300')->create(['name' => 'Daxi culture', 'wikidata_id' => 'Q1157134']);
        $this->tool(['id' => $culture->entity_id, 'entity_type' => 'archaeological_culture', 'sources' => [['url' => 'https://www.wikidata.org/wiki/Q1157134']]])
            ->assertStructuredContentPath('recorded', true);

        $this->actingAs($this->moderator)->post('/contributions/'.Contribution::query()->sole()->id.'/approve')->assertSessionHasNoErrors();

        $this->assertSame(EntityType::ArchaeologicalCulture, $culture->fresh()->entity_type);
        $this->assertSame(EntityType::ArchaeologicalCulture->group(), $culture->fresh()->entity_group);
    }

    public function test_a_record_changed_since_needs_force(): void
    {
        $this->tool(['qid' => 'Q370736', 'end_year' => 1910, 'sources' => self::SOURCES]);
        $c = Contribution::query()->sole();
        $this->colony->primaryTemporalRange->update(['end_year' => 1909, 'end_date' => '1909']);

        $this->assertTrue($c->fresh()->isStaleAgainst(null));
        $this->actingAs($this->moderator)->get("/contributions/{$c->id}")
            ->assertInertia(fn (AssertableInertia $page) => $page->where('contribution.is_stale', true)->where('fact_edit.rows.0.now', '1909'));
        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/approve")->assertSessionHasErrors('conflict');
        $this->actingAs($this->moderator)->post("/contributions/{$c->id}/approve", ['force' => true])->assertSessionHasNoErrors();
        $this->assertSame(1910, $this->colony->fresh()->primaryTemporalRange->end_year);
    }
}
