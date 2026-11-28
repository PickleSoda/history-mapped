<?php

declare(strict_types=1);

use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * A stored full-text vector of what each map story tells (title and slug
 * aside): the intro, the outcome, the subject's name, the sides, and every
 * step's title and narrative. Computing it per row on each search cost about
 * 350 ms at 107 stories; stored, the search reads it.
 *
 * It is a generated column over an IMMUTABLE function, so every write path
 * (SaveMapStoryAction, sync, restores) keeps it current, and a data-only
 * pg_dump leaves it out and the restore recomputes it.
 */
return new class extends Migration
{
    public function up(): void
    {
        DB::statement(<<<'SQL'
            CREATE OR REPLACE FUNCTION map_story_search_text(doc json) RETURNS text
            LANGUAGE sql IMMUTABLE PARALLEL SAFE AS $$
                SELECT concat_ws(' ',
                    doc->>'intro',
                    doc->>'outcome',
                    doc->'entity'->>'name',
                    (SELECT string_agg(side->>'name', ' ') FROM json_array_elements(
                        CASE WHEN json_typeof(doc->'sides') = 'array' THEN doc->'sides' ELSE '[]'::json END
                    ) AS side),
                    (SELECT string_agg(concat_ws(' ', step->>'title', step->>'narrative'), ' ') FROM json_array_elements(
                        CASE WHEN json_typeof(doc->'steps') = 'array' THEN doc->'steps' ELSE '[]'::json END
                    ) AS step)
                )
            $$
            SQL);

        DB::statement(<<<'SQL'
            ALTER TABLE map_stories ADD COLUMN IF NOT EXISTS search_vector tsvector
                GENERATED ALWAYS AS (to_tsvector('english', map_story_search_text(document))) STORED
            SQL);
    }

    public function down(): void
    {
        DB::statement('ALTER TABLE map_stories DROP COLUMN IF EXISTS search_vector');
        DB::statement('DROP FUNCTION IF EXISTS map_story_search_text(json)');
    }
};
