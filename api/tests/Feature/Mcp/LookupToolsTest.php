<?php

declare(strict_types=1);

namespace Tests\Feature\Mcp;

use App\Enums\EntityType;
use App\Mcp\Servers\ContributeServer;
use App\Mcp\Support\Lookups;
use App\Mcp\Tools\Contribute\FindPlace;
use App\Mcp\Tools\Contribute\LookupWikidata;
use App\Models\User;
use Illuminate\Http\Client\ConnectionException;
use Illuminate\Http\Client\Request as HttpRequest;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Facades\RateLimiter;

/** The contributor server's outside lookups: Wikidata and the OpenHistoricalMap gazetteer. */
class LookupToolsTest extends ContributeTestCase
{
    private User $user;

    protected function setUp(): void
    {
        parent::setUp();
        $this->user = $this->userWithRole('user');
        Cache::flush();
    }

    private function tool(string $tool, array $args, ?User $as = null)
    {
        return ContributeServer::actingAs($as ?? $this->user)->tool($tool, $args);
    }

    private function wikidataItem(string $qid, string $label, string $description, ?array $coord = null): array
    {
        return ['entities' => [$qid => [
            'labels' => ['en' => ['value' => $label]],
            'descriptions' => ['en' => ['value' => $description]],
            'claims' => [
                'P31' => [['mainsnak' => ['datavalue' => ['value' => ['id' => 'Q178561']]]]],
                // A deprecated value is ignored; a BC year stays negative.
                'P585' => [
                    ['rank' => 'deprecated', 'mainsnak' => ['datavalue' => ['value' => ['time' => '+1067-01-01T00:00:00Z', 'precision' => 9]]]],
                    ['rank' => 'normal', 'mainsnak' => ['datavalue' => ['value' => ['time' => '+1066-10-14T00:00:00Z', 'precision' => 11]]]],
                ],
                'P571' => [['mainsnak' => ['datavalue' => ['value' => ['time' => '-0044-00-00T00:00:00Z', 'precision' => 9]]]]],
                ...($coord === null ? [] : ['P625' => [['mainsnak' => ['datavalue' => ['value' => ['longitude' => $coord[0], 'latitude' => $coord[1]]]]]]]),
            ],
        ]]];
    }

    private function ohmHit(string $name, float $lon, float $lat): array
    {
        return [
            'osm_type' => 'node', 'osm_id' => 7, 'display_name' => "{$name}, Yorkshire",
            'class' => 'historic', 'type' => 'battlefield', 'lat' => (string) $lat, 'lon' => (string) $lon,
            'extratags' => ['name' => $name, 'start_date' => '1066-09-25'],
        ];
    }

    public function test_lookup_wikidata_by_qid_says_whether_the_atlas_has_it(): void
    {
        Http::fake(['www.wikidata.org/wiki/Special:EntityData/*' => Http::response($this->wikidataItem('Q83224', 'Battle of Hastings', 'battle in 1066', [0.4875, 50.9114]))]);
        $battle = $this->entity('Battle of Hastings', EntityType::EventBattle, ['wikidata_id' => 'Q83224']);

        $this->tool(LookupWikidata::class, ['qid' => 'q83224'])
            ->assertOk()
            ->assertStructuredContentPath('results.0.qid', 'Q83224')
            ->assertStructuredContentPath('results.0.label', 'Battle of Hastings')
            ->assertStructuredContentPath('results.0.instance_of', ['Q178561'])
            ->assertStructuredContentPath('results.0.coord', ['lon' => 0.4875, 'lat' => 50.9114])
            ->assertStructuredContentPath('results.0.wikidata_url', 'https://www.wikidata.org/wiki/Q83224')
            ->assertStructuredContentPath('results.0.dates.point_in_time', ['year' => 1066, 'date' => '1066-10-14', 'precision' => 'day'])
            ->assertStructuredContentPath('results.0.dates.inception', ['year' => -44, 'date' => '-44', 'precision' => 'year'])
            ->assertStructuredContentPath('results.0.in_atlas.id', $battle->entity_id)
            ->assertSee('[in the atlas as "Battle of Hastings"]');

        // Cached: the second read sends nothing.
        $this->tool(LookupWikidata::class, ['qid' => 'Q83224'])->assertOk();
        Http::assertSentCount(1);
        Http::assertSent(fn (HttpRequest $r): bool => str_contains($r->header('User-Agent')[0] ?? '', 'history-mapped'));
    }

    public function test_lookup_wikidata_search_lists_items_not_yet_in_the_atlas(): void
    {
        Http::fake(['www.wikidata.org/w/api.php*' => Http::response(['search' => [
            ['id' => 'Q1056224', 'label' => 'Battle of Fulford', 'description' => 'battle in 1066'],
            ['id' => 'Q99', 'label' => 'Fulford'],
        ]])]);

        $this->tool(LookupWikidata::class, ['query' => 'Battle of Fulford', 'limit' => 2])
            ->assertOk()
            ->assertStructuredContentCount(2, 'results')
            ->assertStructuredContentPath('results.0.qid', 'Q1056224')
            ->assertStructuredContentPath('results.0.in_atlas', null)
            ->assertStructuredContentPath('results.0.instance_of', null)
            ->assertStructuredContentPath('results.1.description', null)
            ->assertSee('Q1056224 Battle of Fulford, battle in 1066 [not in the atlas]');
        Http::assertSent(fn (HttpRequest $r): bool => $r['action'] === 'wbsearchentities' && $r['search'] === 'Battle of Fulford' && (int) $r['limit'] === 2);
    }

    public function test_lookup_wikidata_errors(): void
    {
        Http::fake(['www.wikidata.org/*' => Http::response(['error' => ['code' => 'no-such-entity']], 404)]);

        $this->tool(LookupWikidata::class, ['qid' => 'Q999999999'])->assertHasErrors(['Wikidata has no item Q999999999']);
        $this->tool(LookupWikidata::class, [])->assertHasErrors(['Give a qid or a query.']);
        $this->tool(LookupWikidata::class, ['qid' => 'Q1', 'query' => 'x y'])->assertHasErrors(['not both']);
        $this->tool(LookupWikidata::class, ['qid' => 'Hastings'])->assertHasErrors();
    }

    public function test_find_place_uses_the_atlas_first_and_skips_ohm_on_an_exact_match(): void
    {
        Http::fake();
        $york = $this->placed('York', -1.08, 53.96, 71, null, ['entity_type' => EntityType::City->value]);

        $this->tool(FindPlace::class, ['name' => 'York'])
            ->assertOk()
            ->assertStructuredContentPath('candidates.0.source', 'atlas')
            ->assertStructuredContentPath('candidates.0.entity_id', $york->entity_id)
            ->assertStructuredContentPath('candidates.0.precision', 'exact')
            ->assertStructuredContentPath('candidates.0.atlas_url', 'https://atlas.test/entities/'.$york->entity_id)
            ->assertStructuredContentPath('warnings', []);
        Http::assertNothingSent();
    }

    public function test_find_place_asks_ohm_once_a_second_and_caches_the_answer(): void
    {
        Http::fake(['nominatim.openhistoricalmap.org/*' => Http::response([$this->ohmHit('Stamford Bridge', -0.9135, 53.9906)])]);

        $this->tool(FindPlace::class, ['name' => 'Stamford Bridge'])
            ->assertOk()
            ->assertStructuredContentPath('candidates.0.source', 'ohm')
            ->assertStructuredContentPath('candidates.0.name', 'Stamford Bridge')
            ->assertStructuredContentPath('candidates.0.lon', -0.9135)
            ->assertStructuredContentPath('candidates.0.entity_id', null)
            ->assertSee('Stamford Bridge (ohm, -0.91350, 53.99060)');

        // Another name within the same second: the global budget is spent, the atlas is still searched.
        $this->tool(FindPlace::class, ['name' => 'Gate Fulford'])
            ->assertOk()
            ->assertStructuredContentPath('candidates', [])
            ->assertSee('one search a second');

        // The first name again: served from the cache, nothing sent.
        $this->tool(FindPlace::class, ['name' => 'stamford bridge'])->assertStructuredContentPath('candidates.0.source', 'ohm');
        Http::assertSentCount(1);
    }

    public function test_an_empty_answer_is_kept_only_for_a_few_minutes(): void
    {
        Http::fakeSequence('www.wikidata.org/w/api.php*')
            ->push(['error' => 'too many requests'], 429)
            ->push(['search' => [['id' => 'Q1056224', 'label' => 'Battle of Fulford']]]);

        $this->tool(LookupWikidata::class, ['query' => 'Battle of Fulford'])->assertOk()->assertStructuredContentPath('results', []);
        $this->tool(LookupWikidata::class, ['query' => 'Battle of Fulford'])->assertStructuredContentPath('results', []);
        Http::assertSentCount(1);

        $this->travel(6)->minutes();
        $this->tool(LookupWikidata::class, ['query' => 'Battle of Fulford'])->assertStructuredContentPath('results.0.qid', 'Q1056224');
        Http::assertSentCount(2);
    }

    public function test_find_place_reports_an_unreachable_gazetteer(): void
    {
        Http::fake(['nominatim.openhistoricalmap.org/*' => fn () => throw new ConnectionException('down')]);

        $this->tool(FindPlace::class, ['name' => 'Nowhere Special', 'source' => 'ohm'])
            ->assertOk()
            ->assertStructuredContentPath('candidates', [])
            ->assertSee('could not be reached');
    }

    public function test_each_account_has_a_lookup_budget(): void
    {
        Http::fake();
        $key = 'mcp-lookup:user:'.$this->user->getAuthIdentifier();
        foreach (range(1, Lookups::PER_USER_PER_MINUTE) as $_) {
            RateLimiter::hit($key, 60);
        }

        $this->tool(FindPlace::class, ['name' => 'York', 'source' => 'atlas'])->assertHasErrors(['Too many lookups']);
        $this->tool(LookupWikidata::class, ['qid' => 'Q1'])->assertHasErrors(['Too many lookups']);
    }
}
