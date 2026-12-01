<?php

declare(strict_types=1);

namespace Tests\Feature\Api;

use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Tests\TestCase;

/**
 * `economy:sync` and GET /api/v1/entities/{id}/economy
 * (docs/superpowers/specs/2026-12-01-country-economy-series-design.md).
 */
class EntityEconomyTest extends TestCase
{
    use RefreshDatabase;

    private string $dir;

    protected function setUp(): void
    {
        parent::setUp();
        $this->dir = sys_get_temp_dir().'/economy-'.Str::random(8);
        mkdir($this->dir);
    }

    protected function tearDown(): void
    {
        array_map('unlink', glob($this->dir.'/*.json') ?: []);
        rmdir($this->dir);
        parent::tearDown();
    }

    /** @param array<string, array<string, mixed>> $countries */
    private function writeFile(array $countries): void
    {
        file_put_contents($this->dir.'/maddison-2023.json', json_encode([
            'source' => [
                'key' => 'maddison-2023',
                'general_sources' => ['GDP pc: 2008 - 2022: Total Economy Database'],
            ],
            'countries' => $countries,
        ], JSON_THROW_ON_ERROR));
    }

    /** @return array<string, mixed> */
    private function country(string $name, ?string $qid): array
    {
        return [
            'name' => $name,
            'region' => 'Western Europe',
            'qid' => $qid,
            'territory' => 'present-day borders',
            'gdppc' => [[1, 956], [1820, 1809]],
            'pop' => [[1, 5000000], [1820, 31250000]],
            'sources' => [['period' => '1', 'text' => 'Scheidel and Friesen (2009)']],
            'original_sources' => [['period' => '1820-1913', 'text' => 'Toutain (1987)']],
        ];
    }

    public function test_sync_loads_the_series_of_the_entity_holding_the_qid(): void
    {
        $france = Entity::factory()->verified()->create(['wikidata_id' => 'Q142', 'name' => 'France']);
        $this->writeFile([
            'FRA' => $this->country('France', 'Q142'),
            'XXX' => $this->country('Nowhere', 'Q999999999'),
        ]);

        $this->artisan('economy:sync', ['--path' => $this->dir])
            ->expectsOutputToContain('1 countries, 4 values')
            ->assertSuccessful();

        $this->assertSame(4, DB::table('economic_series')->where('entity_id', $france->entity_id)->count());
        $this->assertSame(
            31250000.0,
            (float) DB::table('economic_series')
                ->where(['entity_id' => $france->entity_id, 'indicator' => 'population', 'year' => 1820])
                ->value('value'),
        );
    }

    public function test_sync_replaces_the_sources_rows_and_skips_an_ambiguous_qid(): void
    {
        $france = Entity::factory()->verified()->create(['wikidata_id' => 'Q142']);
        $this->writeFile(['FRA' => $this->country('France', 'Q142')]);
        $this->artisan('economy:sync', ['--path' => $this->dir])->assertSuccessful();

        Entity::factory()->verified()->create(['wikidata_id' => 'Q142']);
        $this->artisan('economy:sync', ['--path' => $this->dir])->assertSuccessful();

        // Two rows now hold Q142: neither gets the series, and the old rows are gone.
        $this->assertSame(0, DB::table('economic_series')->count());
        $this->assertSame(0, DB::table('economic_series_sources')->where('entity_id', $france->entity_id)->count());
    }

    public function test_endpoint_returns_the_series_with_source_territory_and_citations(): void
    {
        $france = Entity::factory()->verified()->create(['wikidata_id' => 'Q142']);
        $this->writeFile(['FRA' => $this->country('France', 'Q142')]);
        $this->artisan('economy:sync', ['--path' => $this->dir])->assertSuccessful();

        $response = $this->getJson(route('api.v1.entities.economy', $france->entity_id));

        $response->assertOk()
            ->assertJsonPath('data.source.key', 'maddison-2023')
            ->assertJsonPath('data.source.licence', 'CC BY 4.0')
            ->assertJsonPath('data.country_code', 'FRA')
            ->assertJsonPath('data.territory', 'present-day borders')
            ->assertJsonPath('data.series.gdp_per_capita.unit', '2011 international dollars')
            ->assertJsonPath('data.series.gdp_per_capita.points', [[1, 956], [1820, 1809]])
            ->assertJsonPath('data.series.population.points.1', [1820, 31250000]);
        $this->assertSame(
            ['mpd', 'maddison', 'general'],
            array_column($response->json('data.citations'), 'kind'),
        );
    }

    public function test_endpoint_returns_null_without_series_and_404_for_an_unknown_entity(): void
    {
        $entity = Entity::factory()->verified()->create();

        $this->getJson(route('api.v1.entities.economy', $entity->entity_id))
            ->assertOk()
            ->assertExactJson(['data' => null]);

        $this->getJson(route('api.v1.entities.economy', (string) Str::uuid()))->assertNotFound();
    }
}
