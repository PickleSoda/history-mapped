<?php

declare(strict_types=1);

use App\Support\TimelineRebuild;
use Illuminate\Database\Migrations\Migration;
use Illuminate\Support\Facades\DB;

/**
 * Two data fixes, made and checked on the local database on 1 December 2026 and replayed here from
 * the committed plans in database/data/backfills/:
 *
 * - 2026-12-01-polity-points.json: map points for 106 high-impact polities that had none (the Soviet
 *   Union, the Abbasid Caliphate, Mexico…). Their own OpenHistoricalMap border, tagged with their
 *   Wikidata QID, has no label node, so the point is the centre of the largest circle inside the
 *   border's largest polygon (pipeline.backfill_geo --land-points), or, where that polygon is a lagoon
 *   or sea boundary (five island states), the inner point of the largest island inside the border:
 *   inside its land, never borrowed from another place. Written as pipeline.backfill_geo writes a point, tied to that OHM ref.
 * - 2026-12-01-entity-ends.json: end years for 77 entities whose range had a start and no end, so
 *   they "existed" in every later year (the Minoan civilization in 44 BC), from each item's own
 *   Wikidata end statement (pipeline.backfill_ends). The entity's open map periods with the same
 *   start end with it.
 *
 * Production's content is a copy of the local database, so the ids are the same. Each row is guarded
 * (same QID; still no point; end still open with the same start) and applies once. Nothing is undone
 * on rollback: a data correction is not a schema change.
 */
return new class extends Migration
{
    private const TIER = 'geo-backfill:ohm';

    private const WIKIDATA_TIER = 'geo-backfill:wikidata_p625';

    public function up(): void
    {
        $dir = database_path('data/backfills');
        $points = json_decode((string) file_get_contents($dir.'/2026-12-01-polity-points.json'), true, flags: JSON_THROW_ON_ERROR);
        $ends = json_decode((string) file_get_contents($dir.'/2026-12-01-entity-ends.json'), true, flags: JSON_THROW_ON_ERROR);

        DB::transaction(function () use ($points): void {
            foreach ($points['points'] as $p) {
                $this->place($p, (string) $points['attested_note']);
            }
        });

        TimelineRebuild::withoutRebuilds(function () use ($ends): void {
            DB::transaction(function () use ($ends): void {
                foreach ($ends['ends'] as $e) {
                    if ($this->close($e)) {
                        TimelineRebuild::queue($e['entity_id']);
                    }
                }
            });
        });
    }

    public function down(): void {}

    /** @param array<string, mixed> $p */
    private function place(array $p, string $attestedNote): void
    {
        $entity = DB::table('entities')->where('entity_id', $p['entity_id'])->where('wikidata_id', $p['wikidata_id'])
            ->first(['entity_id', 'name', 'primary_geo_ref_id']);
        $ref = DB::table('entity_geo_refs')->where('entity_id', $p['entity_id'])->where('provider', 'ohm')
            ->where('external_type', $p['ohm_type'])->where('external_id', $p['ohm_id'])->where('is_active', true)
            ->orderBy('created_at')->first(['geo_ref_id']);
        if ($entity === null || $ref === null) {
            return;
        }
        $placed = DB::table('geometry_periods')->where('entity_id', $p['entity_id'])
            ->where(fn ($q) => $q->whereNotNull('geom')->orWhereNotNull('territory_geom'))
            ->where(fn ($q) => $q->whereNull('created_by')->orWhere('created_by', '<>', self::WIKIDATA_TIER))
            ->exists();
        if ($placed) {
            return;
        }

        // An OHM point replaces a Wikidata-coordinate point the earlier backfill gave it.
        $wikidataPoint = DB::table('geometry_periods')->where('entity_id', $p['entity_id'])->where('created_by', self::WIKIDATA_TIER);
        DB::table('entity_geo_refs')->whereIn('geometry_period_id', (clone $wikidataPoint)->select('geometry_period_id'))->update(['geometry_period_id' => null]);
        $replaced = (clone $wikidataPoint)->delete() > 0;

        $period = DB::selectOne(<<<'SQL'
            INSERT INTO geometry_periods
                (entity_id, period_type, start_year, end_year, provenance_mode, geom, confidence, created_by, description, created_at, updated_at)
            VALUES (?, 'territory', ?, ?, 'ohm_import', ST_SetSRID(ST_MakePoint(?, ?), 4326), ?::confidence_level, ?, ?, now(), now())
            RETURNING geometry_period_id
            SQL, [
            $p['entity_id'], $p['start_year'], $p['end_year'], $p['lon'], $p['lat'], $p['confidence'], self::TIER,
            $p['attested'] ? $attestedNote : null,
        ]);
        DB::table('entity_geo_refs')->where('geo_ref_id', $ref->geo_ref_id)
            ->update(['geometry_period_id' => $period->geometry_period_id, 'updated_at' => now()]);

        // The canonical primary location, as the admin editor reads it (OHM points are 'ohm_nominatim').
        $updated = DB::update(<<<'SQL'
            UPDATE entity_locations
            SET geom = ST_SetSRID(ST_MakePoint(?, ?), 4326), location_method = 'ohm_nominatim', updated_at = now()
            WHERE entity_id = ? AND is_primary AND territory_geom IS NULL AND (geom IS NULL OR ?)
            SQL, [$p['lon'], $p['lat'], $p['entity_id'], $replaced]);
        if ($updated === 0) {
            DB::insert(<<<'SQL'
                INSERT INTO entity_locations (entity_id, location_name, geom, location_method, is_primary, created_at, updated_at)
                SELECT ?, ?, ST_SetSRID(ST_MakePoint(?, ?), 4326), 'ohm_nominatim', true, now(), now()
                WHERE NOT EXISTS (SELECT 1 FROM entity_locations WHERE entity_id = ? AND is_primary)
                SQL, [$p['entity_id'], $entity->name, $p['lon'], $p['lat'], $p['entity_id']]);
        }

        if ($entity->primary_geo_ref_id === null || $replaced) {
            DB::table('entities')->where('entity_id', $p['entity_id'])->update(['primary_geo_ref_id' => $ref->geo_ref_id]);
        }
    }

    /** @param array<string, mixed> $e */
    private function close(array $e): bool
    {
        $qidMatches = DB::table('entities')->where('entity_id', $e['entity_id'])->where('wikidata_id', $e['wikidata_id'])->exists();
        if (! $qidMatches) {
            return false;
        }
        $note = 'backfill_ends:'.$e['end_prop'];
        $updated = DB::update(<<<'SQL'
            UPDATE entity_temporal_ranges
            SET end_year = ?, end_date = ?,
                notes = CASE WHEN coalesce(notes, '') = '' THEN ? ELSE notes || ' ' || ? END,
                updated_at = now()
            WHERE temporal_range_id = ? AND entity_id = ? AND end_year IS NULL AND start_year = ?
            SQL, [$e['end_year'], $e['end_date'], $note, $note, $e['range_id'], $e['entity_id'], $e['start_year']]);
        if ($updated === 0) {
            return false;
        }
        DB::table('geometry_periods')->where('entity_id', $e['entity_id'])->whereNull('end_year')
            ->where('start_year', $e['start_year'])
            ->update(['end_year' => $e['end_year'], 'updated_at' => now()]);

        return true;
    }
};
