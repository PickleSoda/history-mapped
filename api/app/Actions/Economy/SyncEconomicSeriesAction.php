<?php

declare(strict_types=1);

namespace App\Actions\Economy;

use Illuminate\Support\Facades\DB;
use RuntimeException;

/**
 * Load one economic-series data file (database/data/economy/<source>.json, made
 * by `python -m pipeline.maddison build`) into `economic_series` and
 * `economic_series_sources`, replacing that source's rows as a set.
 *
 * Each country goes to the one entity holding its Wikidata QID; a country with
 * no such entity, or with more than one, is skipped and reported. Population
 * and GDP per person are stored as given (people; the file's GDP unit).
 *
 * Design: docs/superpowers/specs/2026-12-01-country-economy-series-design.md
 */
class SyncEconomicSeriesAction
{
    /** File keys → stored indicator names. */
    private const INDICATORS = ['gdppc' => 'gdp_per_capita', 'pop' => 'population'];

    /**
     * @return array{source: string, countries: int, values: int, missing: list<string>, ambiguous: list<string>}
     */
    public function __invoke(string $path): array
    {
        $doc = json_decode((string) file_get_contents($path), true, flags: JSON_THROW_ON_ERROR);
        $source = (string) ($doc['source']['key'] ?? throw new RuntimeException("{$path}: no source.key"));
        $general = array_map(
            fn (string $text): array => ['kind' => 'general', 'period' => '', 'text' => $text],
            array_values($doc['source']['general_sources'] ?? []),
        );

        $countries = $doc['countries'] ?? [];
        $qids = array_values(array_filter(array_column($countries, 'qid')));
        $rows = DB::table('entities')
            ->whereIn('wikidata_id', $qids)
            ->where('verification_status', '!=', 'rejected')
            ->get(['entity_id', 'wikidata_id'])
            ->groupBy('wikidata_id');

        $missing = [];
        $ambiguous = [];
        $series = [];
        $meta = [];
        $now = now();
        foreach ($countries as $code => $country) {
            $matches = $rows->get($country['qid'] ?? '', collect());
            if ($matches->count() !== 1) {
                $matches->isEmpty() ? $missing[] = $code : $ambiguous[] = $code;

                continue;
            }
            $entityId = $matches->first()->entity_id;
            foreach (self::INDICATORS as $key => $indicator) {
                foreach ($country[$key] ?? [] as [$year, $value]) {
                    $series[] = [
                        'entity_id' => $entityId,
                        'source' => $source,
                        'indicator' => $indicator,
                        'year' => (int) $year,
                        'value' => (float) $value,
                    ];
                }
            }
            $citations = [
                ...array_map(fn (array $s): array => ['kind' => 'mpd', 'period' => (string) $s['period'], 'text' => (string) $s['text']], $country['sources'] ?? []),
                ...array_map(fn (array $s): array => ['kind' => 'maddison', 'period' => (string) $s['period'], 'text' => (string) $s['text']], $country['original_sources'] ?? []),
                ...$general,
            ];
            $meta[] = [
                'entity_id' => $entityId,
                'source' => $source,
                'country_code' => (string) $code,
                'country_name' => (string) $country['name'],
                'region' => $country['region'] ?? null,
                'territory' => (string) ($country['territory'] ?? 'present-day borders'),
                'citations' => json_encode($citations, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE),
                'created_at' => $now,
                'updated_at' => $now,
            ];
        }

        DB::transaction(function () use ($source, $series, $meta): void {
            DB::table('economic_series')->where('source', $source)->delete();
            DB::table('economic_series_sources')->where('source', $source)->delete();
            foreach (array_chunk($series, 2000) as $chunk) {
                DB::table('economic_series')->insert($chunk);
            }
            foreach (array_chunk($meta, 200) as $chunk) {
                DB::table('economic_series_sources')->insert($chunk);
            }
        });

        return [
            'source' => $source,
            'countries' => count($meta),
            'values' => count($series),
            'missing' => $missing,
            'ambiguous' => $ambiguous,
        ];
    }
}
