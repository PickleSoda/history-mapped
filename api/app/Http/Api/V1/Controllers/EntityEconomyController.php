<?php

declare(strict_types=1);

namespace App\Http\Api\V1\Controllers;

use App\Actions\Economy\GetEntityEconomyAction;
use App\Http\Controllers\Controller;
use App\Models\Entity;
use Illuminate\Http\JsonResponse;

class EntityEconomyController extends Controller
{
    /**
     * GET /api/v1/entities/{entity}/economy
     *
     * The entity's GDP per person and population by year, with the source, the
     * territory the figures describe and the citations; `data: null` when it
     * has none (docs/schemas/rest-api.md).
     */
    public function show(string $entity, GetEntityEconomyAction $action): JsonResponse
    {
        Entity::where('entity_id', $entity)->firstOrFail();

        return response()->json(['data' => $action($entity)]);
    }
}
