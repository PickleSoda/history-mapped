<?php

declare(strict_types=1);

namespace Tests\Feature\Entity;

use App\Actions\Entity\SyncEntityDescriptionFileAction;
use App\Models\Entity;
use App\Models\EntityPhase;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Str;
use Tests\TestCase;

/** php artisan entity-texts:load — written summaries and descriptions, by entity id. */
class LoadEntityTextsTest extends TestCase
{
    use RefreshDatabase;

    private function batch(array $docs): string
    {
        $dir = sys_get_temp_dir().'/writer-'.Str::random(8);
        mkdir($dir);
        $path = "{$dir}/texts.jsonl";
        file_put_contents($path, implode("\n", array_map('json_encode', $docs))."\n");

        return $path;
    }

    public function test_a_profiled_entity_keeps_its_summary_and_phases(): void
    {
        $mali = Entity::factory()->create(['name' => 'Mali Empire', 'summary' => 'Predecessor of Songhai.']);
        EntityPhase::create(['entity_id' => $mali->entity_id, 'start_year' => 1235, 'end_year' => 1255, 'title' => 'T', 'summary' => 'S']);

        $path = $this->batch([[
            'id' => $mali->entity_id, 'name' => 'Mali Empire',
            'summary' => 'West African empire of the Mandinka.',
            'significance' => 'It tied the gold trade to the Islamic world.',
            'description' => "First paragraph.\n\nSecond paragraph.",
            'phases' => [],
        ]]);
        $this->artisan('entity-texts:load', ['path' => [$path]])->expectsOutputToContain('1 profiled')->assertExitCode(0);

        $mali->refresh();
        $this->assertSame('Predecessor of Songhai.', $mali->summary, 'the profile owns summary and significance');
        $this->assertSame("First paragraph.\n\nSecond paragraph.", $mali->description);
        $this->assertSame(sha1($mali->description), $mali->attributes[SyncEntityDescriptionFileAction::SYNC_KEY]);
        $this->assertSame(1, $mali->phases()->count(), 'a text batch never replaces phases');
    }

    public function test_it_takes_writer_lines_as_written(): void
    {
        $thin = Entity::factory()->create(['summary' => 'Wool workers.', 'description' => null]);
        $kept = Entity::factory()->create(['summary' => 'Kept as it was.']);
        $skip = Entity::factory()->create(['summary' => 'Unknown.']);
        $path = $this->batch([
            ['id' => $thin->entity_id, 'summary' => 'Wool workers of Florence who rose in revolt in July 1378.', 'significance' => '', 'description' => '', 'kept_summary' => false, 'note' => 'thin sources'],
            ['id' => $kept->entity_id, 'summary' => 'Kept as it was.', 'significance' => 'Why it matters.', 'description' => '', 'kept_summary' => true, 'note' => ''],
            ['id' => $skip->entity_id, 'summary' => 'Unsure text.', 'skip' => true, 'note' => 'no source'],
        ]);

        $this->artisan('entity-texts:load', ['path' => [$path]])
            ->expectsOutputToContain('2 set, 1 skipped')
            ->assertExitCode(0);
        $this->assertSame('Wool workers of Florence who rose in revolt in July 1378.', $thin->refresh()->summary);
        $this->assertNull($thin->description);
        $this->assertSame('Why it matters.', $kept->refresh()->significance);
        $this->assertSame('Unknown.', $skip->refresh()->summary);
    }

    public function test_an_existing_description_is_never_replaced(): void
    {
        // A description file's text, synced (its hash recorded), so it reads as untouched.
        $e = Entity::factory()->create(['summary' => 'Old.', 'description' => 'Reviewed story.']);
        $e->update(['attributes' => [SyncEntityDescriptionFileAction::SYNC_KEY => sha1('Reviewed story.')]]);
        $path = $this->batch([['id' => $e->entity_id, 'summary' => 'A better summary of the thing.', 'description' => 'A generated text.']]);

        $this->artisan('entity-texts:load', ['path' => [$path], '--force' => true])->expectsOutputToContain('1 set')->assertExitCode(0);
        $e->refresh();
        $this->assertSame('Reviewed story.', $e->description);
        $this->assertSame('A better summary of the thing.', $e->summary);
    }

    public function test_an_edited_summary_is_kept_unless_forced(): void
    {
        $e = Entity::factory()->create(['summary' => 'Old.']);
        $path = $this->batch([['id' => $e->entity_id, 'summary' => 'A first written summary.']]);
        $this->artisan('entity-texts:load', ['path' => [$path]])->assertExitCode(0);
        $e->refresh()->update(['summary' => 'Edited in the admin.']);

        $again = $this->batch([['id' => $e->entity_id, 'summary' => 'A second written summary.']]);
        $this->artisan('entity-texts:load', ['path' => [$again]])->expectsOutputToContain('1 edited')->assertExitCode(0);
        $this->assertSame('Edited in the admin.', $e->refresh()->summary);

        $this->artisan('entity-texts:load', ['path' => [$again], '--force' => true])->assertExitCode(0);
        $this->assertSame('A second written summary.', $e->refresh()->summary);
    }

    public function test_a_later_batch_replaces_or_clears_its_own_description_but_not_an_edited_one(): void
    {
        $e = Entity::factory()->create(['summary' => 'Old.']);
        $first = "First paragraph of the first text.\n\nSecond paragraph.";
        $this->artisan('entity-texts:load', ['path' => [$this->batch([['id' => $e->entity_id, 'description' => $first]])]])->assertExitCode(0);
        $this->assertSame($first, $e->refresh()->description);
        $this->assertStringStartsWith('writer:', $e->attributes[SyncEntityDescriptionFileAction::BY_KEY]);

        $second = "First paragraph, corrected by a later check.\n\nSecond paragraph.";
        $this->artisan('entity-texts:load', ['path' => [$this->batch([['id' => $e->entity_id, 'description' => $second]])]])->assertExitCode(0);
        $this->assertSame($second, $e->refresh()->description, 'a text an earlier batch wrote is replaced');

        $this->artisan('entity-texts:load', ['path' => [$this->batch([['id' => $e->entity_id, 'description' => '']])]])->assertExitCode(0);
        $this->assertNull($e->refresh()->description, 'an emptied text takes the old one down');

        $this->artisan('entity-texts:load', ['path' => [$this->batch([['id' => $e->entity_id, 'description' => $first]])]])->assertExitCode(0);
        $e->refresh()->update(['description' => 'Edited in the admin.']);
        $this->artisan('entity-texts:load', ['path' => [$this->batch([['id' => $e->entity_id, 'description' => $second]])]])->assertExitCode(0);
        $this->assertSame('Edited in the admin.', $e->refresh()->description, 'an edited text is kept');
    }
}
