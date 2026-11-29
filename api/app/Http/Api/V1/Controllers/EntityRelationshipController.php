<?php

declare(strict_types=1);

namespace App\Http\Api\V1\Controllers;

use App\Actions\Relationship\CreateRelationshipAction;
use App\Actions\Relationship\RankEntityRelationshipsAction;
use App\DTOs\RelationshipData;
use App\Http\Api\V1\Requests\ListEntityRelationshipsRequest;
use App\Http\Api\V1\Requests\StoreRelationshipRequest;
use App\Http\Api\V1\Resources\RelationshipResource;
use App\Http\Controllers\Controller;
use App\Models\Entity;
use App\Models\EntityRelationship;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

class EntityRelationshipController extends Controller
{
    /**
     * GET /api/v1/entities/{entity}/relationships
     *
     * List all relationships for an entity (both outgoing and incoming), or
     * with `limit` / `start`..`end` the ranked slice for a year window.
     */
    public function index(
        string $entity,
        ListEntityRelationshipsRequest $request,
        RankEntityRelationshipsAction $rank,
    ): AnonymousResourceCollection {
        $entityModel = Entity::where('entity_id', $entity)->firstOrFail();

        if ($request->ranked()) {
            $start = $request->filled('start') ? (int) $request->integer('start') : null;
            $end = $request->filled('end') ? (int) $request->integer('end') : null;
            $result = $rank(
                $entityModel->entity_id,
                $start,
                $end,
                (int) $request->integer('limit', 8),
            );

            return RelationshipResource::collection($result['rows'])->additional(['meta' => [
                'total' => $result['total'],
                'in_window' => $result['in_window'],
            ]]);
        }

        $relationships = EntityRelationship::query()
            ->where('source_entity_id', $entityModel->entity_id)
            ->orWhere('target_entity_id', $entityModel->entity_id)
            ->with(EntityRelationship::withSummaryEnds())
            ->orderBy('created_at', 'desc')
            ->get();

        return RelationshipResource::collection($relationships);
    }

    /**
     * POST /api/v1/entities/{entity}/relationships
     *
     * Create a new relationship where this entity is the source.
     */
    public function store(
        string $entity,
        StoreRelationshipRequest $request,
        CreateRelationshipAction $action,
    ): JsonResponse {
        // Verify the source entity exists
        Entity::where('entity_id', $entity)->firstOrFail();

        $data = RelationshipData::fromArray(
            array_merge(
                ['source_entity_id' => $entity],
                $request->validated(),
            ),
        );

        $relationship = $action($data, $request->user()?->id);

        return (new RelationshipResource($relationship->load(EntityRelationship::withSummaryEnds())))
            ->response()
            ->setStatusCode(201);
    }

    /**
     * DELETE /api/v1/entities/{entity}/relationships/{relationship}
     */
    public function destroy(string $entity, string $relationship): JsonResponse
    {
        $rel = EntityRelationship::where('relationship_id', $relationship)
            ->where(function ($q) use ($entity) {
                $q->where('source_entity_id', $entity)
                    ->orWhere('target_entity_id', $entity);
            })
            ->firstOrFail();

        $rel->delete();

        return response()->json(null, 204);
    }
}
