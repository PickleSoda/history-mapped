<?php

declare(strict_types=1);

namespace App\Actions\Chronicle;

use Illuminate\Support\Facades\DB;

/**
 * The years of the chronicle steps that involve one entity (through the
 * step's primary relationship or as a step entity), per chronicle. The atlas
 * sidebar keeps the chronicles that touch the entity near the timeline year;
 * a chronicle's own span ("c. 1750–2000") is too wide to tell.
 */
class GetEntityChronicleYearsAction
{
    /**
     * @return array<string, list<int>> chronicle id → sorted distinct years
     */
    public function __invoke(string $entityId): array
    {
        $rows = DB::select(
            'SELECT ce.chronicle_id::text AS chronicle_id, ce.start_year AS year
               FROM chronicle_entries ce
               JOIN relationships r ON r.relationship_id = ce.primary_relationship_id
              WHERE (r.source_entity_id = ?::uuid OR r.target_entity_id = ?::uuid) AND ce.start_year IS NOT NULL
             UNION
             SELECT ce.chronicle_id::text, ce.start_year
               FROM chronicle_entries ce
               JOIN chronicle_entry_entities cee ON cee.entry_id = ce.entry_id
              WHERE cee.entity_id = ?::uuid AND ce.start_year IS NOT NULL',
            [$entityId, $entityId, $entityId],
        );

        $years = [];
        foreach ($rows as $row) {
            $years[$row->chronicle_id][] = (int) $row->year;
        }
        foreach ($years as &$list) {
            sort($list);
        }

        return $years;
    }
}
