<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

/**
 * A country's economy over time: GDP per person and population by year, from
 * a statistical source (the Maddison Project Database 2023 first).
 *
 * Reference data, loaded from database/data/economy/*.json by
 * `php artisan economy:sync`, which replaces a source's rows as a set. One
 * entity per source country (matched by Wikidata QID). Figures describe the
 * territory named in `economic_series_sources.territory` (present-day borders
 * for the MPD), not the entity's changing borders.
 * Design: docs/superpowers/specs/2026-12-01-country-economy-series-design.md.
 */
return new class extends Migration
{
    public function up(): void
    {
        Schema::create('economic_series', function (Blueprint $table): void {
            $table->bigIncrements('id');
            $table->uuid('entity_id');
            $table->string('source', 64);
            $table->string('indicator', 32); // gdp_per_capita | population
            $table->integer('year');
            $table->double('value');

            $table->foreign('entity_id')->references('entity_id')->on('entities')->cascadeOnDelete();
            $table->unique(['entity_id', 'source', 'indicator', 'year']);
        });

        Schema::create('economic_series_sources', function (Blueprint $table): void {
            $table->bigIncrements('id');
            $table->uuid('entity_id');
            $table->string('source', 64);
            $table->string('country_code', 8);
            $table->text('country_name');
            $table->text('region')->nullable();
            $table->text('territory');
            $table->jsonb('citations'); // [{kind, period, text}]
            $table->timestamps();

            $table->foreign('entity_id')->references('entity_id')->on('entities')->cascadeOnDelete();
            $table->unique(['entity_id', 'source']);
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('economic_series_sources');
        Schema::dropIfExists('economic_series');
    }
};
