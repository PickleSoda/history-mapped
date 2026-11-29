<?php

declare(strict_types=1);

namespace Tests\Feature\Relationship;

use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Tests\TestCase;

/** php artisan relationship-texts:load — generated relationship texts by id. */
class LoadRelationshipTextsTest extends TestCase
{
    use RefreshDatabase;

    private function relate(string $description, int $year = 1770): string
    {
        $a = Entity::factory()->create();
        $b = Entity::factory()->create();
        $id = Str::uuid()->toString();
        DB::table('relationships')->insert([
            'relationship_id' => $id, 'source_entity_id' => $a->entity_id, 'target_entity_id' => $b->entity_id,
            'relationship_type' => 'participated_in', 'temporal_start' => (string) $year, 'temporal_end' => (string) $year,
            'description' => $description, 'created_by' => 'test', 'created_at' => now(),
        ]);

        return $id;
    }

    private function batch(array $docs): string
    {
        $path = sys_get_temp_dir().'/rels-'.Str::random(8).'.jsonl';
        file_put_contents($path, implode("\n", array_map('json_encode', $docs))."\n");

        return $path;
    }

    private function text(string $id): ?string
    {
        return DB::table('relationships')->where('relationship_id', $id)->value('description');
    }

    public function test_it_sets_a_text_keeps_the_old_one_and_the_year(): void
    {
        $id = $this->relate('Russia fought at Chesma.');
        $new = 'The Russian fleet under Alexei Orlov destroyed the Ottoman fleet at Chesma in July 1770.';

        $this->artisan('relationship-texts:load', ['path' => [$this->batch([['id' => $id, 'description' => $new]])]])
            ->expectsOutputToContain('1 set')->assertExitCode(0);

        $row = DB::table('relationships')->where('relationship_id', $id)->first();
        $this->assertSame($new, $row->description);
        $this->assertSame('Russia fought at Chesma.', $row->description_before);
        $this->assertSame(1770, $row->start_year, 'the years trigger keeps the year');
    }

    public function test_an_edited_text_is_kept_unless_forced_and_profile_rows_are_skipped(): void
    {
        $id = $this->relate('Old text.');
        $first = 'A first generated text that is long enough to pass the length check.';
        $this->artisan('relationship-texts:load', ['path' => [$this->batch([['id' => $id, 'description' => $first]])]])->assertExitCode(0);
        DB::table('relationships')->where('relationship_id', $id)->update(['description' => 'Edited by a reviewer in the admin.']);

        $second = $this->batch([['id' => $id, 'description' => 'A second generated text, also long enough to be loaded.']]);
        $this->artisan('relationship-texts:load', ['path' => [$second]])->expectsOutputToContain('1 edited')->assertExitCode(0);
        $this->assertSame('Edited by a reviewer in the admin.', $this->text($id));
        $this->artisan('relationship-texts:load', ['path' => [$second], '--force' => true])->assertExitCode(0);
        $this->assertSame('A second generated text, also long enough to be loaded.', $this->text($id));

        $owned = $this->relate('Profile text.');
        Entity::factory()->create(['attributes' => ['_profile_sync' => ['relationships' => [$owned => sha1('Profile text.')]]]]);
        $this->artisan('relationship-texts:load', ['path' => [$this->batch([['id' => $owned, 'description' => 'A generated text that must not replace the profile one.']])]])
            ->expectsOutputToContain('1 owned')->assertExitCode(0);
        $this->assertSame('Profile text.', $this->text($owned));
    }
}
