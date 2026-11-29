<?php

declare(strict_types=1);

namespace Tests\Feature\Api;

use App\Models\Chronicle;
use App\Models\ChronicleEntry;
use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Inertia\Testing\AssertableInertia as Assert;
use Tests\TestCase;

class ChronicleApiTest extends TestCase
{
    use RefreshDatabase;

    public function test_index_returns_paginated_chronicles_with_entry_count(): void
    {
        // Create 3 chronicles with entries
        $chronicle1 = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Chronicle One',
            'slug' => 'chronicle-one',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
        ]);

        $chronicle2 = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Chronicle Two',
            'slug' => 'chronicle-two',
            'source_type' => 'article',
            'status' => 'published',
            'metadata' => [],
        ]);

        $chronicle3 = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Chronicle Three',
            'slug' => 'chronicle-three',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
        ]);

        // Add entries to chronicle1
        ChronicleEntry::create([
            'entry_id' => Str::uuid()->toString(),
            'chronicle_id' => $chronicle1->chronicle_id,
            'sequence_order' => 0,
            'narrative_text' => 'First entry',
        ]);

        ChronicleEntry::create([
            'entry_id' => Str::uuid()->toString(),
            'chronicle_id' => $chronicle1->chronicle_id,
            'sequence_order' => 1,
            'narrative_text' => 'Second entry',
        ]);

        // Add 1 entry to chronicle2
        ChronicleEntry::create([
            'entry_id' => Str::uuid()->toString(),
            'chronicle_id' => $chronicle2->chronicle_id,
            'sequence_order' => 0,
            'narrative_text' => 'Only entry',
        ]);

        $this->getJson(route('api.v1.chronicles.index'))
            ->assertOk()
            ->assertJsonCount(3, 'data')
            ->assertJsonPath('data.0.entry_count', 2)
            ->assertJsonPath('data.1.entry_count', 1)
            ->assertJsonPath('data.2.entry_count', 0)
            ->assertJsonStructure([
                'data' => [
                    '*' => [
                        'chronicle_id',
                        'title',
                        'slug',
                        'source_type',
                        'status',
                        'entry_count',
                    ],
                ],
                'meta',
            ]);
    }

    public function test_index_returns_empty_for_no_chronicles(): void
    {
        $this->getJson(route('api.v1.chronicles.index'))
            ->assertOk()
            ->assertJsonCount(0, 'data');
    }

    public function test_index_sorts_by_created_at_desc(): void
    {
        $first = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'First Chronicle',
            'slug' => 'first-chronicle',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
            'created_at' => now()->subDays(2),
        ]);

        $second = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Second Chronicle',
            'slug' => 'second-chronicle',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
            'created_at' => now()->subDays(1),
        ]);

        $third = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Third Chronicle',
            'slug' => 'third-chronicle',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
            'created_at' => now(),
        ]);

        $response = $this->getJson(route('api.v1.chronicles.index'));

        $response->assertOk();
        $response->assertJsonPath('data.0.chronicle_id', $third->chronicle_id);
        $response->assertJsonPath('data.1.chronicle_id', $second->chronicle_id);
        $response->assertJsonPath('data.2.chronicle_id', $first->chronicle_id);
    }

    public function test_show_returns_chronicle_with_entries(): void
    {
        $chronicle = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Test Chronicle',
            'slug' => 'test-chronicle',
            'source_type' => 'video_transcript',
            'status' => 'published',
            'metadata' => ['event_count' => 1],
        ]);

        $entry1Id = Str::uuid()->toString();
        $entry2Id = Str::uuid()->toString();

        ChronicleEntry::create([
            'entry_id' => $entry1Id,
            'chronicle_id' => $chronicle->chronicle_id,
            'sequence_order' => 0,
            'narrative_text' => 'First narrative',
        ]);

        ChronicleEntry::create([
            'entry_id' => $entry2Id,
            'chronicle_id' => $chronicle->chronicle_id,
            'sequence_order' => 1,
            'narrative_text' => 'Second narrative',
        ]);

        $this->getJson(route('api.v1.chronicles.show', $chronicle->slug))
            ->assertOk()
            ->assertJsonPath('data.chronicle_id', $chronicle->chronicle_id)
            ->assertJsonPath('data.title', 'Test Chronicle')
            ->assertJsonPath('data.status', 'published')
            ->assertJsonCount(2, 'data.entries')
            ->assertJsonPath('data.entries.0.entry_id', $entry1Id)
            ->assertJsonPath('data.entries.0.sequence_order', 0)
            ->assertJsonPath('data.entries.0.narrative_text', 'First narrative')
            ->assertJsonPath('data.entries.1.entry_id', $entry2Id)
            ->assertJsonPath('data.entries.1.sequence_order', 1);
    }

    public function test_show_returns_404_for_invalid_slug(): void
    {
        $this->getJson(route('api.v1.chronicles.show', 'non-existent-slug'))
            ->assertNotFound();
    }

    public function test_show_includes_secondary_entities_when_loaded(): void
    {
        $chronicle = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Chronicle with Entities',
            'slug' => 'chronicle-with-entities',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
        ]);

        $entry = ChronicleEntry::create([
            'entry_id' => Str::uuid()->toString(),
            'chronicle_id' => $chronicle->chronicle_id,
            'sequence_order' => 0,
            'narrative_text' => 'Entry with entities',
        ]);

        // Create test entities
        $entity1Id = Str::uuid()->toString();
        $entity2Id = Str::uuid()->toString();

        DB::table('entities')->insert([
            [
                'entity_id' => $entity1Id,
                'name' => 'Test Entity 1',
                'entity_type' => 'person',
                'entity_group' => 'POLITY',
                'verification_status' => 'pipeline_draft',
                'created_at' => now(),
                'updated_at' => now(),
            ],
            [
                'entity_id' => $entity2Id,
                'name' => 'Test Entity 2',
                'entity_type' => 'person',
                'entity_group' => 'POLITY',
                'verification_status' => 'pipeline_draft',
                'created_at' => now(),
                'updated_at' => now(),
            ],
        ]);

        // Attach secondary entities
        DB::table('chronicle_entry_entities')->insert([
            [
                'entry_id' => $entry->entry_id,
                'entity_id' => $entity1Id,
                'role' => 'participant',
                'sequence_in_entry' => 0,
            ],
            [
                'entry_id' => $entry->entry_id,
                'entity_id' => $entity2Id,
                'role' => 'mentioned',
                'sequence_in_entry' => 1,
            ],
        ]);

        $this->getJson(route('api.v1.chronicles.show', $chronicle->slug))
            ->assertOk()
            ->assertJsonCount(2, 'data.entries.0.secondary_entities')
            ->assertJsonPath('data.entries.0.secondary_entities.0.entity_id', $entity1Id)
            ->assertJsonPath('data.entries.0.secondary_entities.0.role', 'participant')
            ->assertJsonPath('data.entries.0.secondary_entities.1.entity_id', $entity2Id)
            ->assertJsonPath('data.entries.0.secondary_entities.1.role', 'mentioned');
    }

    public function test_show_returns_timestamp_from_primary_relationship(): void
    {
        $chronicle = Chronicle::create([
            'chronicle_id' => Str::uuid()->toString(),
            'title' => 'Chronicle with Relationship',
            'slug' => 'chronicle-with-relationship',
            'source_type' => 'video_transcript',
            'status' => 'draft',
            'metadata' => [],
        ]);

        $sourceEntityId = Str::uuid()->toString();
        $targetEntityId = Str::uuid()->toString();
        $relationshipId = Str::uuid()->toString();
        $entryId = Str::uuid()->toString();

        // Create entities for the relationship FK constraints
        DB::table('entities')->insert([
            [
                'entity_id' => $sourceEntityId,
                'name' => 'Source Entity',
                'entity_type' => 'person',
                'entity_group' => 'POLITY',
                'verification_status' => 'pipeline_draft',
                'created_at' => now(),
                'updated_at' => now(),
            ],
            [
                'entity_id' => $targetEntityId,
                'name' => 'Target Entity',
                'entity_type' => 'person',
                'entity_group' => 'POLITY',
                'verification_status' => 'pipeline_draft',
                'created_at' => now(),
                'updated_at' => now(),
            ],
        ]);

        // Create a relationship with temporal data
        DB::table('relationships')->insert([
            'relationship_id' => $relationshipId,
            'source_entity_id' => $sourceEntityId,
            'target_entity_id' => $targetEntityId,
            'relationship_type' => 'participated_in',
            'temporal_start' => '1121-08-12',
            'temporal_end' => '1121-08-12',
            'start_year' => 1121,
            'end_year' => 1121,
            'created_at' => now(),
        ]);

        ChronicleEntry::create([
            'entry_id' => $entryId,
            'chronicle_id' => $chronicle->chronicle_id,
            'sequence_order' => 0,
            'primary_relationship_id' => $relationshipId,
            'narrative_text' => 'Entry with relationship',
        ]);

        $this->getJson(route('api.v1.chronicles.show', $chronicle->slug))
            ->assertOk()
            ->assertJsonPath('data.entries.0.timestamp', '1121-08-12');
    }

    public function test_archived_chronicles_are_left_out_of_the_public_api(): void
    {
        Chronicle::factory()->create(['slug' => 'a-draft']);
        Chronicle::factory()->published()->create(['slug' => 'a-published']);
        Chronicle::factory()->archived()->create(['slug' => 'an-archived']);

        $slugs = collect($this->getJson('/api/v1/chronicles')->assertOk()->json('data'))
            ->pluck('slug')->sort()->values()->all();
        $this->assertSame(['a-draft', 'a-published'], $slugs);

        // Asking for the status does not bring them back.
        $this->getJson('/api/v1/chronicles?status=archived')->assertOk()->assertJsonCount(0, 'data');

        $this->getJson('/api/v1/chronicles/a-draft')->assertOk();
        $this->getJson('/api/v1/chronicles/an-archived')->assertNotFound();
        $this->getJson('/api/v1/chronicles/an-archived/graph')->assertNotFound();
    }

    public function test_an_entitys_chronicles_leave_out_archived_ones(): void
    {
        $entity = Entity::factory()->create();
        foreach (['kept' => 'draft', 'retired' => 'archived'] as $slug => $status) {
            $chronicle = Chronicle::factory()->create(['slug' => $slug, 'status' => $status]);
            $entry = ChronicleEntry::factory()->create(['chronicle_id' => $chronicle->chronicle_id]);
            DB::table('chronicle_entry_entities')->insert([
                'entry_id' => $entry->entry_id,
                'entity_id' => $entity->entity_id,
            ]);
        }

        $this->getJson("/api/v1/entities/{$entity->entity_id}/chronicles")
            ->assertOk()
            ->assertJsonPath('data.*.slug', ['kept']);
    }

    public function test_an_entitys_chronicles_carry_the_years_of_the_steps_that_involve_it(): void
    {
        $entity = Entity::factory()->create();
        $other = Entity::factory()->create();
        $chronicle = Chronicle::factory()->create(['slug' => 'survey', 'start_year' => 1750, 'end_year' => 2000]);

        // A step naming the entity, one through a relationship of it, one that does not involve it.
        $named = ChronicleEntry::factory()->create(['chronicle_id' => $chronicle->chronicle_id, 'start_year' => 1867]);
        DB::table('chronicle_entry_entities')->insert(['entry_id' => $named->entry_id, 'entity_id' => $entity->entity_id]);
        $relId = (string) Str::uuid();
        DB::table('relationships')->insert([
            'relationship_id' => $relId, 'source_entity_id' => $entity->entity_id, 'target_entity_id' => $other->entity_id,
            'relationship_type' => 'participated_in', 'temporal_start' => '1770', 'start_year' => 1770, 'created_by' => 'test',
        ]);
        ChronicleEntry::factory()->create(['chronicle_id' => $chronicle->chronicle_id, 'start_year' => 1770, 'primary_relationship_id' => $relId]);
        ChronicleEntry::factory()->create(['chronicle_id' => $chronicle->chronicle_id, 'start_year' => 1950]);

        $this->getJson("/api/v1/entities/{$entity->entity_id}/chronicles")
            ->assertOk()
            ->assertJsonPath('data.0.start_year', 1750)
            ->assertJsonPath('data.0.end_year', 2000)
            ->assertJsonPath('data.0.entity_years', [1770, 1867]);
    }

    public function test_the_admin_index_still_lists_archived_chronicles(): void
    {
        Chronicle::factory()->create(['slug' => 'a-draft']);
        Chronicle::factory()->archived()->create(['slug' => 'an-archived']);

        $this->actingAs($this->userWithRole('admin'))
            ->get(route('chronicles.index'))
            ->assertOk()
            ->assertInertia(fn (Assert $page) => $page->has('chronicles.data', 2));
    }

    public function test_chronicles_can_be_limited_to_a_span_of_years(): void
    {
        Chronicle::factory()->create(['title' => 'Before', 'start_year' => 1700, 'end_year' => 1750]);
        Chronicle::factory()->create(['title' => 'Across', 'start_year' => 1790, 'end_year' => 1815]);
        Chronicle::factory()->create(['title' => 'Within', 'start_year' => 1850, 'end_year' => null]);
        Chronicle::factory()->create(['title' => 'After', 'start_year' => 1950, 'end_year' => 1960]);

        $titles = $this->getJson('/api/v1/chronicles?from=1800&to=1913&sort=chronological')->assertOk()->json('data.*.title');

        $this->assertSame(['Across', 'Within'], $titles);
    }

    public function test_search_finds_chronicles_whose_steps_tell_of_the_term(): void
    {
        $wars = Chronicle::factory()->create(['title' => 'Wars of the Coalitions', 'impact_score' => 90]);
        foreach (['A peace was signed at Amiens.', 'Napoleon crowned himself emperor.', 'The army of Napoleon marched east.'] as $i => $text) {
            ChronicleEntry::factory()->create(['chronicle_id' => $wars->chronicle_id, 'sequence_order' => $i, 'narrative_text' => $text]);
        }
        $titled = Chronicle::factory()->create(['title' => 'Napoleon and his Empire', 'impact_score' => 10]);
        ChronicleEntry::factory()->create(['chronicle_id' => $titled->chronicle_id, 'narrative_text' => 'A consulate became an empire.']);
        Chronicle::factory()->create(['title' => 'Bronze Age Collapse']);

        $res = $this->getJson('/api/v1/chronicles?search=napoleon')->assertOk();

        // A title match first, then the chronicle that tells most of it.
        $res->assertJsonPath('data.*.title', ['Napoleon and his Empire', 'Wars of the Coalitions'])
            ->assertJsonPath('data.0.search_match', ['steps' => 0, 'first_step' => null])
            ->assertJsonPath('data.1.search_match', ['steps' => 2, 'first_step' => 1])
            ->assertJsonPath('meta.total', 2);

        // Stemmed: "marching" finds "marched"; an explicit sort keeps the filter.
        $this->getJson('/api/v1/chronicles?search=marching&sort=title')
            ->assertOk()
            ->assertJsonPath('data.*.title', ['Wars of the Coalitions']);

        // Without a search a row says nothing of matches.
        $this->getJson('/api/v1/chronicles')->assertOk()->assertJsonMissingPath('data.0.search_match');
    }

    public function test_search_position_counts_steps_not_sequence_numbers(): void
    {
        $chronicle = Chronicle::factory()->create(['title' => 'Gaps']);
        foreach ([10 => 'The river froze.', 20 => 'The river flooded.', 30 => 'Stalingrad held.'] as $order => $text) {
            ChronicleEntry::factory()->create(['chronicle_id' => $chronicle->chronicle_id, 'sequence_order' => $order, 'narrative_text' => $text]);
        }

        $this->getJson('/api/v1/chronicles?search=stalingrad')
            ->assertOk()
            ->assertJsonPath('data.0.search_match', ['steps' => 1, 'first_step' => 2]);
    }

    public function test_search_treats_like_wildcards_as_text(): void
    {
        Chronicle::factory()->create(['title' => 'Anything at all']);

        $this->getJson('/api/v1/chronicles?search=%25')->assertOk()->assertJsonPath('meta.total', 0);
        $this->getJson('/api/v1/chronicles?search=_')->assertOk()->assertJsonPath('meta.total', 0);
        $this->getJson('/api/v1/chronicles?sort=relevance')->assertOk()->assertJsonPath('meta.total', 1);
    }
}
