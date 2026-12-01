<?php

namespace App\Services;

use Illuminate\Http\Client\PendingRequest;
use Illuminate\Support\Facades\Http;

class WikidataService
{
    public function fetch(string $qid): ?array
    {
        // Wikidata always keys the JSON under the canonical uppercase QID, so a
        // lowercase/padded id (or a merged id that redirects to a new QID) won't
        // match a naive entities.{$qid} lookup. Normalise, then fall back to the
        // single entity the API actually returned.
        $qid = strtoupper(trim($qid));

        $res = $this->http()->get("https://www.wikidata.org/wiki/Special:EntityData/{$qid}.json");
        $entities = $res->json('entities');
        if (! is_array($entities)) {
            return null;
        }

        $entity = $entities[$qid] ?? (count($entities) === 1 ? reset($entities) : null);
        if (! is_array($entity)) {
            return null;
        }

        $claims = $entity['claims'] ?? [];
        $coordVal = data_get($claims, 'P625.0.mainsnak.datavalue.value');

        return [
            'label' => data_get($entity, 'labels.en.value'),
            'description' => data_get($entity, 'descriptions.en.value'),
            'p31' => collect($claims['P31'] ?? [])
                ->map(fn ($c) => data_get($c, 'mainsnak.datavalue.value.id'))
                ->filter()->values()->all(),
            'coord' => $coordVal ? ['lon' => $coordVal['longitude'], 'lat' => $coordVal['latitude']] : null,
            'dates' => self::dates($claims),
        ];
    }

    /** Date properties read for `dates`, by the name they are returned under. */
    private const DATE_PROPS = [
        'inception' => 'P571', 'dissolved' => 'P576', 'start_time' => 'P580', 'end_time' => 'P582',
        'point_in_time' => 'P585', 'born' => 'P569', 'died' => 'P570',
    ];

    private const PRECISION = [6 => 'millennium', 7 => 'century', 8 => 'decade', 9 => 'year', 10 => 'month', 11 => 'day'];

    /**
     * The item's own date statements: per property, its best value (preferred rank first, never a
     * deprecated one) as a signed year (1910, -44 for 44 BC; Wikidata has no year 0 either), the date
     * text to the stated precision, and that precision.
     *
     * @param  array<string, mixed>  $claims
     * @return array<string, array{year: int, date: string, precision: string}>
     */
    private static function dates(array $claims): array
    {
        $out = [];
        foreach (self::DATE_PROPS as $name => $prop) {
            $statements = collect($claims[$prop] ?? [])
                ->filter(fn ($c) => is_array($c) && ($c['rank'] ?? 'normal') !== 'deprecated'
                    && is_array(data_get($c, 'mainsnak.datavalue.value')))
                ->sortBy(fn ($c) => ($c['rank'] ?? 'normal') === 'preferred' ? 0 : 1);
            $value = data_get($statements->first(), 'mainsnak.datavalue.value');
            if (! is_array($value) || ! preg_match('/^([+-])(\d+)-(\d\d)-(\d\d)/', (string) ($value['time'] ?? ''), $m)) {
                continue;
            }
            $year = (int) $m[2] * ($m[1] === '-' ? -1 : 1);
            if ($year === 0) {
                continue;
            }
            $precision = (int) ($value['precision'] ?? 9);
            $date = (string) $year;
            if ($precision >= 10 && $m[3] !== '00') {
                $date = sprintf('%s%04d-%s', $year < 0 ? '-' : '', abs($year), $m[3]).($precision >= 11 && $m[4] !== '00' ? '-'.$m[4] : '');
            }
            $out[$name] = ['year' => $year, 'date' => $date, 'precision' => self::PRECISION[$precision] ?? 'coarser'];
        }

        return $out;
    }

    /**
     * Wikidata items whose label or alias matches `$query` (wbsearchentities), best first.
     *
     * @return list<array{qid: string, label: string|null, description: string|null}>
     */
    public function search(string $query, int $limit = 5): array
    {
        $res = $this->http()->get('https://www.wikidata.org/w/api.php', [
            'action' => 'wbsearchentities',
            'search' => trim($query),
            'language' => 'en',
            'uselang' => 'en',
            'type' => 'item',
            'limit' => max(1, min(20, $limit)),
            'format' => 'json',
        ]);
        $hits = $res->successful() ? $res->json('search') : null;

        return collect(is_array($hits) ? $hits : [])
            ->filter(fn ($h): bool => is_array($h) && is_string($h['id'] ?? null))
            ->map(fn (array $h): array => [
                'qid' => (string) $h['id'],
                'label' => is_string($h['label'] ?? null) ? $h['label'] : null,
                'description' => is_string($h['description'] ?? null) ? $h['description'] : null,
            ])->values()->all();
    }

    private function http(): PendingRequest
    {
        // Wikimedia rejects requests without a descriptive User-Agent with a 403
        // (policy https://w.wiki/4wJS, phabricator T400119), which would make
        // every QID look "not found". Mirror the pipeline's WIKIDATA_USER_AGENT.
        $userAgent = env('WIKIDATA_USER_AGENT', 'history-mapped/1.0 (https://github.com/PickleSoda/history-mapped)');

        return Http::acceptJson()->withUserAgent($userAgent)->timeout(15);
    }
}
