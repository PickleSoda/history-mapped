<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

/**
 * Dated chapters of an entity's life: what the Russian Empire was under
 * Catherine, what Constantinople was after 1453. The atlas sidebar shows the
 * phase covering the timeline year; the entity page lists them all.
 *
 * Authored content, loaded from resources/entity-profiles/*.json by
 * `php artisan entity-profiles:sync` (which replaces an entity's phases as a
 * set). Years are BCE-negative like everywhere else; `end_year` NULL means
 * the phase runs to today. Phases of one entity do not overlap.
 */
return new class extends Migration
{
    public function up(): void
    {
        Schema::create('entity_phases', function (Blueprint $table): void {
            $table->uuid('phase_id')->primary()->default(DB::raw('gen_random_uuid()'));
            $table->uuid('entity_id');
            $table->integer('start_year');
            $table->integer('end_year')->nullable();
            $table->text('title');
            $table->text('summary');
            $table->jsonb('sources')->nullable();
            $table->text('created_by')->nullable();
            $table->timestamps();

            $table->foreign('entity_id')->references('entity_id')->on('entities')->cascadeOnDelete();
            $table->unique(['entity_id', 'start_year']);
        });

        DB::statement('ALTER TABLE entity_phases ADD CONSTRAINT entity_phases_valid_years CHECK (end_year IS NULL OR start_year <= end_year)');
    }

    public function down(): void
    {
        Schema::dropIfExists('entity_phases');
    }
};
