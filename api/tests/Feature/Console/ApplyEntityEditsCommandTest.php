<?php

declare(strict_types=1);

namespace Tests\Feature\Console;

use App\Enums\EntityType;
use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

/** Guarded entity edits from a JSON-lines file (the writer corrections' applier). */
class ApplyEntityEditsCommandTest extends TestCase
{
    use RefreshDatabase;

    private string $file;

    protected function setUp(): void
    {
        parent::setUp();
        $this->file = tempnam(sys_get_temp_dir(), 'edits');
    }

    protected function tearDown(): void
    {
        @unlink($this->file);
        parent::tearDown();
    }

    /** @param  list<array<string, mixed>>  $edits */
    private function write(array $edits): void
    {
        file_put_contents($this->file, implode("\n", array_map('json_encode', $edits))."\n");
    }

    public function test_it_applies_years_and_type_through_the_edit_path_and_skips_stale_edits(): void
    {
        $colony = Entity::factory()->ofType(EntityType::City)->withTemporalRange('1652', '1961')->create(['name' => 'Cape Colony']);
        $moved = Entity::factory()->ofType(EntityType::City)->withTemporalRange('1200', '1300')->create(['name' => 'Moved']);
        $this->write([
            ['entity_id' => $colony->entity_id, 'expect' => ['temporal_end' => 1961, 'entity_type' => 'city'],
                'set' => ['temporal_end' => 1910, 'entity_type' => 'political_entity'], 'pids' => ['p0001']],
            ['entity_id' => $moved->entity_id, 'expect' => ['temporal_start' => 1100], 'set' => ['temporal_start' => 1150]],
        ]);

        $this->artisan('entities:apply-edits', ['file' => $this->file])
            ->expectsOutputToContain('applied 1, already 0, stale 1')
            ->assertSuccessful();

        $colony = $colony->fresh(['primaryTemporalRange']);
        $this->assertSame([1652, 1910], [$colony->primaryTemporalRange->start_year, $colony->primaryTemporalRange->end_year]);
        $this->assertSame('political_entity', $colony->entity_type->value);
        $this->assertSame(1200, $moved->fresh()->primaryTemporalRange->start_year);
    }

    public function test_a_dry_run_changes_nothing_and_a_done_edit_counts_as_already(): void
    {
        $e = Entity::factory()->ofType(EntityType::City)->withTemporalRange('-347', '100')->create(['name' => 'Plato test']);
        $this->write([['entity_id' => $e->entity_id, 'expect' => ['temporal_start' => -347], 'set' => ['temporal_start' => -348]]]);

        $this->artisan('entities:apply-edits', ['file' => $this->file, '--dry-run' => true])
            ->expectsOutputToContain('DRY RUN (rolled back): applied 1')
            ->assertSuccessful();
        $this->assertSame(-347, $e->fresh()->primaryTemporalRange->start_year);

        $this->write([['entity_id' => $e->entity_id, 'expect' => ['temporal_start' => -400], 'set' => ['temporal_start' => -347]]]);
        $this->artisan('entities:apply-edits', ['file' => $this->file])->expectsOutputToContain('already 1')->assertSuccessful();
    }
}
