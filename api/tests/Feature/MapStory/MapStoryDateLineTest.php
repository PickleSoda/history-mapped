<?php

declare(strict_types=1);

namespace Tests\Feature\MapStory;

use App\Support\MapStory\MapStoryGeometry;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

/** A story over the 180° meridian (the Manila galleon) gets a box over the Pacific, not round the world. */
class MapStoryDateLineTest extends TestCase
{
    use RefreshDatabase;

    private const MANILA = [120.98, 14.6];

    private const GUAM = [144.79, 13.44];

    private const ACAPULCO = [-99.89, 16.85];

    public function test_a_pacific_crossing_is_boxed_over_the_pacific(): void
    {
        $box = MapStoryGeometry::extentAcrossDateLine([[self::MANILA, self::GUAM, self::ACAPULCO]]);

        $this->assertEqualsWithDelta([120.98, 13.44, 260.11, 16.85], $box, 1e-9);
    }

    public function test_a_story_away_from_the_date_line_keeps_its_plain_extent(): void
    {
        $line = [[-9.14, 38.72], [18.42, -33.92], [72.88, 19.08]];

        $this->assertSame(MapStoryGeometry::extent([$line]), MapStoryGeometry::extentAcrossDateLine([$line]));
        $this->assertSame('ST_MakeEnvelope(-9.140000, -33.920000, 72.880000, 38.720000, 4326)', MapStoryGeometry::envelopeSql(MapStoryGeometry::extent([$line])));
    }

    public function test_the_stored_box_meets_both_sides_of_the_pacific_and_not_the_atlantic(): void
    {
        $sql = MapStoryGeometry::envelopeSql(MapStoryGeometry::extentAcrossDateLine([[self::MANILA, self::GUAM, self::ACAPULCO]]));
        $meets = fn (float $w, float $s, float $e, float $n): bool => (bool) DB::selectOne(
            "SELECT ST_Intersects({$sql}, ST_MakeEnvelope(?, ?, ?, ?, 4326)) AS hit",
            [$w, $s, $e, $n],
        )->hit;

        $this->assertTrue($meets(170, 10, 179, 20), 'west of the date line');
        $this->assertTrue($meets(-179, 10, -170, 20), 'east of the date line');
        $this->assertTrue($meets(-105, 10, -95, 20), 'Acapulco');
        $this->assertFalse($meets(-40, 10, -20, 20), 'the Atlantic');
        $this->assertFalse($meets(60, 10, 80, 20), 'the Indian Ocean');
    }
}
