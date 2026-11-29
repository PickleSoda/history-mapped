<?php

declare(strict_types=1);

namespace Tests\Feature\Entity;

use App\Actions\Entity\SyncEntityProfileFileAction;
use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Tests\TestCase;

/** php artisan entity-profiles:sync — summaries, phases and relationship texts from JSON files. */
class SyncEntityProfilesTest extends TestCase
{
    use RefreshDatabase;

    private string $dir;

    protected function setUp(): void
    {
        parent::setUp();
        $this->dir = sys_get_temp_dir().'/profiles-'.Str::random(8);
        mkdir($this->dir);
    }

    protected function tearDown(): void
    {
        array_map('unlink', glob($this->dir.'/*') ?: []);
        rmdir($this->dir);
        parent::tearDown();
    }

    /** @param  array<string, mixed>  $doc */
    private function write(string $slug, array $doc): void
    {
        file_put_contents("{$this->dir}/{$slug}.json", json_encode($doc));
    }

    private function relate(Entity $source, Entity $target, string $type, int $year, string $description): string
    {
        $id = Str::uuid()->toString();
        DB::table('relationships')->insert([
            'relationship_id' => $id, 'source_entity_id' => $source->entity_id, 'target_entity_id' => $target->entity_id,
            'relationship_type' => $type, 'temporal_start' => (string) $year, 'temporal_end' => (string) $year,
            'start_year' => $year, 'end_year' => $year, 'description' => $description,
            'created_by' => 'test', 'created_at' => now(),
        ]);

        return $id;
    }

    /** @return array<string, mixed> */
    private function profile(array $overrides = []): array
    {
        return $overrides + [
            'wikidata' => 'Q34266',
            'name' => 'Russian Empire',
            'summary' => 'The Romanov empire that ruled northern Eurasia from 1721 to 1917.',
            'significance' => 'It made Russia a European great power.',
            'phases' => [
                ['start' => 1721, 'end' => 1762, 'title' => 'Peter’s empire', 'summary' => 'Peter proclaimed the empire.'],
                ['start' => 1762, 'end' => 1796, 'title' => 'Catherine the Great', 'summary' => 'Expansion to the Black Sea.'],
            ],
            'relationships' => [
                ['other' => 'Q190313', 'other_name' => 'Battle of Chesma', 'type' => 'victorious_at', 'year' => 1770,
                    'description' => 'A Russian squadron under Orlov burned the Ottoman fleet in Chesma bay, opening the Aegean to Russia.'],
            ],
            'sources' => ['wiki:Russian Empire#History'],
        ];
    }

    public function test_it_sets_the_summary_phases_and_relationship_texts(): void
    {
        $russia = Entity::factory()->create(['name' => 'Russian Empire', 'wikidata_id' => 'Q34266', 'summary' => 'Sold Alaska in 1867.', 'significance' => 'Left North America.']);
        $chesma = Entity::factory()->create(['name' => 'Battle of Chesma', 'wikidata_id' => 'Q190313']);
        $relId = $this->relate($russia, $chesma, 'victorious_at', 1770, 'Russia won at Chesma.');
        DB::table('entity_timeline_entries')->insert([
            'entity_id' => $russia->entity_id, 'entry_kind' => 'relationship', 'start_year' => 1770, 'end_year' => 1770,
            'title' => 'Battle of Chesma', 'description' => 'Russia won at Chesma.',
            'source_table' => 'relationships', 'source_id' => $relId,
        ]);
        $this->write('russian-empire', $this->profile());

        $this->artisan('entity-profiles:sync', ['--path' => $this->dir])->assertExitCode(0);

        $russia->refresh();
        $this->assertSame('The Romanov empire that ruled northern Eurasia from 1721 to 1917.', $russia->summary);
        $this->assertSame('Sold Alaska in 1867.', $russia->attributes[SyncEntityProfileFileAction::BEFORE_KEY]);
        $this->assertSame('It made Russia a European great power.', $russia->significance);
        $this->assertSame('Left North America.', $russia->attributes[SyncEntityProfileFileAction::SIGNIFICANCE_BEFORE_KEY]);
        $this->assertSame([1721, 1762], $russia->phases()->pluck('start_year')->all());
        $this->assertSame('profile:russian-empire', $russia->phases()->first()->created_by);
        $this->assertStringStartsWith('A Russian squadron', DB::table('relationships')->where('relationship_id', $relId)->value('description'));
        // The timeline's copy of the text follows.
        $this->assertStringStartsWith('A Russian squadron', DB::table('entity_timeline_entries')->where('source_id', $relId)->value('description'));

        $this->getJson("/api/v1/entities/{$russia->entity_id}")
            ->assertOk()
            ->assertJsonPath('data.phases.1.title', 'Catherine the Great')
            ->assertJsonPath('data.phases.1.end_year', 1796)
            ->assertJsonMissingPath('data.attributes._profile_sync');
    }

    public function test_a_second_sync_is_idempotent_and_keeps_admin_edits(): void
    {
        $russia = Entity::factory()->create(['name' => 'Russian Empire', 'wikidata_id' => 'Q34266', 'summary' => 'Old.']);
        $chesma = Entity::factory()->create(['name' => 'Battle of Chesma', 'wikidata_id' => 'Q190313']);
        $relId = $this->relate($russia, $chesma, 'victorious_at', 1770, 'Old.');
        $this->write('russian-empire', $this->profile());
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir])->assertExitCode(0);
        $phaseIds = $russia->phases()->pluck('phase_id')->all();

        // Nothing changed: nothing is rewritten.
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir])->expectsOutputToContain('1 unchanged')->assertExitCode(0);
        $this->assertSame($phaseIds, $russia->phases()->pluck('phase_id')->all());

        // An editor changes both texts; a new file version leaves them alone.
        $russia->refresh()->forceFill(['summary' => 'Edited by a reviewer.'])->save();
        DB::table('relationships')->where('relationship_id', $relId)->update(['description' => 'Edited too.']);
        $this->write('russian-empire', $this->profile([
            'summary' => 'A newer generated summary.',
            'relationships' => [[...$this->profile()['relationships'][0], 'description' => 'A newer text.']],
        ]));
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir])->assertExitCode(0);
        $this->assertSame('Edited by a reviewer.', $russia->refresh()->summary);
        $this->assertSame('Edited too.', DB::table('relationships')->where('relationship_id', $relId)->value('description'));

        $this->artisan('entity-profiles:sync', ['--path' => $this->dir, '--force' => true])->assertExitCode(0);
        $this->assertSame('A newer generated summary.', $russia->refresh()->summary);
        $this->assertSame('A newer text.', DB::table('relationships')->where('relationship_id', $relId)->value('description'));
    }

    public function test_unmatched_relationships_are_reported_not_guessed(): void
    {
        $russia = Entity::factory()->create(['name' => 'Russian Empire', 'wikidata_id' => 'Q34266']);
        $this->write('russian-empire', $this->profile());

        $this->artisan('entity-profiles:sync', ['--path' => $this->dir])
            ->expectsOutputToContain('unmatched')
            ->assertExitCode(0);
        $this->assertSame(2, $russia->phases()->count());
    }

    public function test_a_relationship_belongs_to_the_first_profile_that_wrote_it(): void
    {
        $city = Entity::factory()->create(['name' => 'Constantinople', 'wikidata_id' => 'Q16869']);
        $empire = Entity::factory()->create(['name' => 'Ottoman Empire', 'wikidata_id' => 'Q12560']);
        $relId = $this->relate($city, $empire, 'capital_of', 1453, 'Old.');
        $row = fn (string $other, string $name, string $text) => [
            'other' => $other, 'other_name' => $name, 'type' => 'capital_of', 'year' => 1453, 'description' => $text,
        ];
        $this->write('constantinople', ['wikidata' => 'Q16869', 'name' => 'Constantinople',
            'relationships' => [$row('Q12560', 'Ottoman Empire', 'The city text, written first and reviewed.')]]);
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir, 'slug' => ['constantinople']])->assertExitCode(0);

        $this->write('ottoman-empire', ['wikidata' => 'Q12560', 'name' => 'Ottoman Empire',
            'relationships' => [$row('Q16869', 'Constantinople', 'The empire text, a second opinion.')]]);
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir, 'slug' => ['ottoman-empire']])
            ->expectsOutputToContain('written by the Constantinople profile')
            ->assertExitCode(0);
        $this->assertSame('The city text, written first and reviewed.', DB::table('relationships')->where('relationship_id', $relId)->value('description'));

        // The city profile drops the row: it is released, and the empire's text goes in.
        $this->write('constantinople', ['wikidata' => 'Q16869', 'name' => 'Constantinople', 'relationships' => []]);
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir, 'slug' => ['constantinople']])->assertExitCode(0);
        $this->artisan('entity-profiles:sync', ['--path' => $this->dir, 'slug' => ['ottoman-empire']])->assertExitCode(0);
        $this->assertSame('The empire text, a second opinion.', DB::table('relationships')->where('relationship_id', $relId)->value('description'));
    }

    public function test_overlapping_or_open_middle_phases_are_invalid(): void
    {
        Entity::factory()->create(['name' => 'Russian Empire', 'wikidata_id' => 'Q34266']);
        $this->write('a-overlap', $this->profile(['phases' => [
            ['start' => 1721, 'end' => 1770, 'title' => 'A', 'summary' => 'a'],
            ['start' => 1762, 'end' => 1796, 'title' => 'B', 'summary' => 'b'],
        ]]));
        $this->write('b-open', $this->profile(['phases' => [
            ['start' => 1721, 'title' => 'A', 'summary' => 'a'],
            ['start' => 1762, 'end' => 1796, 'title' => 'B', 'summary' => 'b'],
        ]]));

        $this->artisan('entity-profiles:sync', ['--path' => $this->dir])
            ->expectsOutputToContain('overlaps the one before it')
            ->expectsOutputToContain('only the last phase may be open-ended')
            ->assertExitCode(1);
    }
}
