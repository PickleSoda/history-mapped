<?php

declare(strict_types=1);

namespace App\Services\Tiles;

use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\DB;
use RuntimeException;

/**
 * Serves the `tiles.*` MVT functions from the app, the way Martin does
 * (`TILES_DRIVER=app`; contract docs/schemas/atlas-tiles.md).
 *
 * A source (config/tiles.php) is a PostGIS function
 * `(z, x, y) RETURNS TABLE (mvt bytea, key text)`; its JSON comment carries
 * the TileJSON `vector_layers`. A source with `params` takes a fourth
 * argument, `query_params json`, which holds those keys of the tile URL's
 * query string, as Martin passes it. Rendered tiles are kept in the cache
 * store for `tiles.cache_ttl` seconds, like Martin's in-memory cache, keyed
 * on the coordinates and those params.
 */
class TileServer
{
    /** @return array<string, array{function: string, minzoom: int, maxzoom: int, params: list<string>|null}> */
    public function sources(): array
    {
        $sources = [];
        foreach ((array) config('tiles.sources', []) as $name => $source) {
            $sources[(string) $name] = [
                'function' => (string) $source['function'],
                'minzoom' => (int) ($source['minzoom'] ?? 0),
                'maxzoom' => (int) ($source['maxzoom'] ?? 30),
                'params' => isset($source['params']) ? array_values(array_map('strval', (array) $source['params'])) : null,
            ];
        }

        return $sources;
    }

    public function has(string $source): bool
    {
        return array_key_exists($source, $this->sources());
    }

    /**
     * @param  array<string, mixed>  $query  the tile URL's query string; only the source's `params` are kept
     *
     * @throws UnknownTileSource
     */
    public function tile(string $source, int $z, int $x, int $y, array $query = []): Tile
    {
        $function = $this->functionFor($source);
        $allowed = $this->sources()[$source]['params'];
        $ttl = (int) config('tiles.cache_ttl', 0);

        $params = [];
        foreach ($allowed ?? [] as $name) {
            if (is_string($query[$name] ?? null)) {
                $params[$name] = $query[$name];
            }
        }
        ksort($params);
        $json = json_encode((object) $params, JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);

        $render = function () use ($function, $allowed, $json, $z, $x, $y): array {
            $row = $allowed === null
                ? DB::selectOne("SELECT mvt, key FROM {$function}(?, ?, ?)", [$z, $x, $y])
                : DB::selectOne("SELECT mvt, key FROM {$function}(?, ?, ?, ?::json)", [$z, $x, $y, $json]);

            return [
                'mvt' => self::binary($row?->mvt),
                'key' => (string) ($row?->key ?? md5('')),
            ];
        };

        $cacheKey = "tiles:{$source}:{$z}/{$x}/{$y}".($params === [] ? '' : ':'.md5($json));
        $tile = $ttl > 0
            ? Cache::remember($cacheKey, $ttl, $render)
            : $render();

        return new Tile($tile['mvt'], $tile['key']);
    }

    /**
     * TileJSON 3.0.0 for a source, like Martin's: `tiles` is built from the
     * caller's URL template, `vector_layers` from the function's comment.
     *
     * @return array<string, mixed>
     *
     * @throws UnknownTileSource
     */
    public function tileJson(string $source, string $tileUrlTemplate): array
    {
        $function = $this->functionFor($source);
        $meta = $this->sources()[$source];

        return [
            'tilejson' => '3.0.0',
            'name' => $source,
            'description' => $function,
            'tiles' => [$tileUrlTemplate],
            'minzoom' => $meta['minzoom'],
            'maxzoom' => $meta['maxzoom'],
            'vector_layers' => $this->vectorLayers($source, $function),
        ];
    }

    /**
     * Martin's `/catalog` shape, for the sources served here.
     *
     * @return array{tiles: array<string, array{content_type: string, description: string}>}
     */
    public function catalog(): array
    {
        $tiles = [];
        foreach ($this->sources() as $name => $source) {
            $tiles[$name] = [
                'content_type' => 'application/x-protobuf',
                'description' => $source['function'],
            ];
        }

        return ['tiles' => $tiles];
    }

    /** @return list<array<string, mixed>> */
    private function vectorLayers(string $source, string $function): array
    {
        $signature = $this->sources()[$source]['params'] === null
            ? '(integer,integer,integer)'
            : '(integer,integer,integer,json)';
        $row = DB::selectOne(
            "SELECT obj_description((? || ?)::regprocedure, 'pg_proc') AS comment",
            [$function, $signature],
        );
        $comment = is_string($row?->comment) ? json_decode($row->comment, true) : null;
        $layers = is_array($comment) ? ($comment['vector_layers'] ?? null) : null;

        return is_array($layers) ? array_values($layers) : [];
    }

    /** The SQL function for a source; the name is config, but it is still interpolated, so keep it to an identifier. */
    private function functionFor(string $source): string
    {
        $function = $this->sources()[$source]['function'] ?? throw UnknownTileSource::named($source);

        if (preg_match('/^[a-z_][a-z0-9_]*\.[a-z_][a-z0-9_]*$/', $function) !== 1) {
            throw new RuntimeException("Tile source '{$source}' names an invalid function '{$function}'.");
        }

        return $function;
    }

    /** `bytea` comes back from PDO pgsql as a stream; normalise to a string. */
    private static function binary(mixed $value): string
    {
        if (is_resource($value)) {
            $bytes = stream_get_contents($value);

            return $bytes === false ? '' : $bytes;
        }

        return is_string($value) ? $value : '';
    }
}
