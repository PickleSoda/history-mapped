<?php

declare(strict_types=1);

namespace App\Actions\Economy;

use Illuminate\Support\Facades\DB;

/**
 * An entity's economic series (GDP per person, population) with the source,
 * the territory the figures describe and the citations a chart must carry;
 * null when it has none. One source per entity today (the Maddison Project
 * Database 2023); with several, the first by key.
 */
class GetEntityEconomyAction
{
    /** Source metadata by key: the data files' `source` blocks, without the per-country parts. */
    public const SOURCES = [
        'maddison-2023' => [
            'key' => 'maddison-2023',
            'name' => 'Maddison Project Database 2023',
            'licence' => 'CC BY 4.0',
            'licence_url' => 'https://creativecommons.org/licenses/by/4.0/',
            'citation' => 'Bolt, Jutta and Jan Luiten van Zanden (2024), "Maddison style estimates of the evolution of the world economy: A new 2023 update", Journal of Economic Surveys, 1–41. DOI: 10.1111/joes.12618',
            'url' => 'https://doi.org/10.34894/INZBF2',
        ],
    ];

    private const UNITS = [
        'gdp_per_capita' => '2011 international dollars',
        'population' => 'people',
    ];

    /**
     * @return array<string, mixed>|null
     */
    public function __invoke(string $entityId): ?array
    {
        $meta = DB::table('economic_series_sources')
            ->where('entity_id', $entityId)
            ->orderBy('source')
            ->first();
        if ($meta === null) {
            return null;
        }

        $points = DB::table('economic_series')
            ->where('entity_id', $entityId)
            ->where('source', $meta->source)
            ->orderBy('year')
            ->get(['indicator', 'year', 'value'])
            ->groupBy('indicator');

        $series = [];
        foreach (self::UNITS as $indicator => $unit) {
            $series[$indicator] = [
                'unit' => $unit,
                'points' => ($points->get($indicator) ?? collect())
                    ->map(fn (object $p): array => [(int) $p->year, (float) $p->value])
                    ->values()
                    ->all(),
            ];
        }

        return [
            'source' => self::SOURCES[$meta->source] ?? ['key' => $meta->source, 'name' => $meta->source],
            'country_code' => $meta->country_code,
            'country_name' => $meta->country_name,
            'region' => $meta->region,
            'territory' => $meta->territory,
            'series' => $series,
            'citations' => json_decode((string) $meta->citations, true, flags: JSON_THROW_ON_ERROR),
        ];
    }
}
