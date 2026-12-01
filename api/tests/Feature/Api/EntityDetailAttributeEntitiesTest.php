<?php

declare(strict_types=1);

namespace Tests\Feature\Api;

use App\Enums\VerificationStatus;
use App\Models\Entity;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

class EntityDetailAttributeEntitiesTest extends TestCase
{
    use RefreshDatabase;

    public function test_detail_maps_attribute_qids_to_atlas_entities_in_one_query(): void
    {
        $vilnius = Entity::factory()->create([
            'name' => 'Vilnius',
            'wikidata_id' => 'Q216',
            'verification_status' => VerificationStatus::AutoValidated->value,
        ]);
        $rome = Entity::factory()->create([
            'name' => 'Rome',
            'wikidata_id' => 'Q220',
            'verification_status' => VerificationStatus::HumanVerified->value,
        ]);
        // Merged away: the atlas does not show it, so it is not linked.
        Entity::factory()->create([
            'wikidata_id' => 'Q90',
            'verification_status' => VerificationStatus::Merged->value,
        ]);
        // Held by an atlas entity, but only in internal bookkeeping.
        Entity::factory()->create([
            'wikidata_id' => 'Q1',
            'verification_status' => VerificationStatus::AutoValidated->value,
        ]);

        $person = Entity::factory()->create([
            'verification_status' => VerificationStatus::AutoValidated->value,
            'attributes' => [
                'birth_place_id' => ['label' => 'Vilnius', 'wikidata_id' => 'Q216'],
                'death_place_id' => ['label' => 'Paris', 'wikidata_id' => 'Q90'],
                'roles' => [
                    ['label' => 'physicist', 'wikidata_id' => 'Q169470'],
                    ['label' => 'inventor', 'wikidata_id' => null],
                ],
                'political_control' => [['entity' => ['label' => 'Rome', 'wikidata_id' => 'Q220'], 'start' => -27]],
                '_rejected_wikidata_id' => ['wikidata_id' => 'Q1'],
            ],
        ]);

        DB::enableQueryLog();
        $response = $this->getJson(route('api.v1.entities.show', $person->entity_id));
        $lookups = array_filter(
            DB::getQueryLog(),
            fn (array $q): bool => str_contains($q['query'], '"wikidata_id" in'),
        );

        $response->assertOk();
        $linked = $response->json('data.attribute_entities');
        ksort($linked);
        $this->assertSame([
            'Q216' => ['id' => $vilnius->entity_id, 'name' => 'Vilnius'],
            'Q220' => ['id' => $rome->entity_id, 'name' => 'Rome'],
        ], $linked);
        $this->assertCount(1, $lookups);
    }

    public function test_detail_without_references_sends_an_empty_object_and_skips_the_query(): void
    {
        $entity = Entity::factory()->create(['attributes' => ['capital' => 'Persepolis']]);

        DB::enableQueryLog();
        $response = $this->getJson(route('api.v1.entities.show', $entity->entity_id));
        $lookups = array_filter(
            DB::getQueryLog(),
            fn (array $q): bool => str_contains($q['query'], '"wikidata_id" in'),
        );

        $response->assertOk();
        $this->assertStringContainsString('"attribute_entities":{}', $response->getContent());
        $this->assertCount(0, $lookups);
    }
}
