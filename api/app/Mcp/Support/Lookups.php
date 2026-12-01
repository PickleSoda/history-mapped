<?php

declare(strict_types=1);

namespace App\Mcp\Support;

use App\Services\Geo\PlaceFinder;
use App\Services\WikidataService;
use Illuminate\Contracts\Auth\Authenticatable;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\RateLimiter;
use RuntimeException;

/**
 * Outside lookups for the contributor tools (lookup-wikidata, find-place): Wikidata and the
 * OpenHistoricalMap gazetteer, called by this server on a signed-in contributor's behalf.
 *
 * - Answers are cached for a day (an empty one for five minutes: it may be a refused request), so
 *   repeated questions cost nothing outside.
 * - Each account gets PER_USER_PER_MINUTE lookups a minute across both tools.
 * - OHM's Nominatim asks for at most one request a second from a client, and every call leaves
 *   from this server's one address, so that limit is global, not per account.
 */
final class Lookups
{
    public const PER_USER_PER_MINUTE = 30;

    private const TTL = 86400;

    private const EMPTY_TTL = 300;

    private const OHM_KEY = 'mcp-lookup:ohm-nominatim';

    public function __construct(
        private readonly WikidataService $wikidata,
        private readonly PlaceFinder $places,
    ) {}

    /** Counts one lookup for the account; returns why it is refused, or null. */
    public static function throttle(?Authenticatable $user): ?string
    {
        $key = 'mcp-lookup:user:'.($user?->getAuthIdentifier() ?? 'guest');
        if (RateLimiter::tooManyAttempts($key, self::PER_USER_PER_MINUTE)) {
            return 'Too many lookups from this account: '.self::PER_USER_PER_MINUTE.' a minute. Try again in '.RateLimiter::availableIn($key).' seconds.';
        }
        RateLimiter::hit($key, 60);

        return null;
    }

    /** @return array{label: string|null, description: string|null, p31: list<string>, coord: array{lon: float, lat: float}|null, dates: array<string, array{year: int, date: string, precision: string}>}|null */
    public function wikidataItem(string $qid): ?array
    {
        $qid = strtoupper(trim($qid));

        // v2: items carry `dates`; a v1 entry cached before that would lack them.
        return Cache::remember('mcp-lookup:wd:item:v2:'.$qid, self::TTL, fn (): ?array => $this->wikidata->fetch($qid));
    }

    /** @return list<array{qid: string, label: string|null, description: string|null}> */
    public function wikidataSearch(string $query, int $limit): array
    {
        $key = 'mcp-lookup:wd:search:'.$limit.':'.md5(mb_strtolower(trim($query)));
        $cached = Cache::get($key);
        if (is_array($cached)) {
            return $cached;
        }

        $found = $this->wikidata->search($query, $limit);
        $this->keep($key, $found);

        return $found;
    }

    /**
     * The OHM gazetteer's point candidates for a name.
     *
     * @return list<array<string, mixed>>
     *
     * @throws RuntimeException when the one-a-second budget is spent
     */
    public function ohm(string $name): array
    {
        $key = 'mcp-lookup:ohm:'.md5(mb_strtolower(trim($name)));
        $cached = Cache::get($key);
        if (is_array($cached)) {
            return $cached;
        }

        $found = null;
        $ran = RateLimiter::attempt(self::OHM_KEY, 1, function () use ($name, &$found): void {
            $found = $this->places->searchOhm($name, 5);
        }, 1);
        if (! $ran) {
            throw new RuntimeException('The OpenHistoricalMap gazetteer allows one search a second from this server and one just ran. Try again in a second.');
        }
        $this->keep($key, $found);

        return $found;
    }

    /**
     * Caches an answer: a day when it found something, a few minutes when it found nothing, since an
     * empty answer may be a refused or failed request (both services return [] on a non-2xx).
     *
     * @param  list<array<string, mixed>>  $found
     */
    private function keep(string $key, array $found): void
    {
        Cache::put($key, $found, $found === [] ? self::EMPTY_TTL : self::TTL);
    }
}
