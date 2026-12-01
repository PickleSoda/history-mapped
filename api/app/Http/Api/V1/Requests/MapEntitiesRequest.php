<?php

declare(strict_types=1);

namespace App\Http\Api\V1\Requests;

use App\Enums\ConfidenceLevel;
use App\Enums\EntityGroup;
use App\Enums\EntityType;
use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

/**
 * Validates query parameters for the map endpoint.
 *
 * GET /api/v1/entities/map?bbox_min_lng=...&temporal_start=...
 */
class MapEntitiesRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    protected function prepareForValidation(): void
    {
        if (is_string($this->input('tags'))) {
            $this->merge(['tags' => array_values(array_filter(explode(',', $this->input('tags'))))]);
        }
    }

    /**
     * @return array<string, mixed>
     */
    public function rules(): array
    {
        return [
            // Bounding box is required for map queries. Longitudes accept any
            // numeric (wrapped values are normalized server-side); latitudes clamp.
            'bbox_min_lng' => ['required', 'numeric'],
            'bbox_min_lat' => ['required', 'numeric', 'between:-90,90'],
            'bbox_max_lng' => ['required', 'numeric'],
            'bbox_max_lat' => ['required', 'numeric', 'between:-90,90'],
            // A single year OR a full temporal range is required (MQ-1):
            // no more silent year=1000 default.
            'year' => ['required_without_all:temporal_start,temporal_end', 'integer'],

            // Temporal range (integer year, negative for BCE); both ends together.
            'temporal_start' => ['sometimes', 'required_with:temporal_end', 'integer'],
            'temporal_end' => ['sometimes', 'required_with:temporal_start', 'integer'],

            // Optional type/group filter
            'type' => ['sometimes', 'string', Rule::enum(EntityType::class)],
            'types' => ['sometimes', 'array', 'max:30'],
            'types.*' => ['string', Rule::enum(EntityType::class)],
            'group' => ['sometimes', 'string', Rule::enum(EntityGroup::class)],
            'groups' => ['sometimes', 'array', 'max:5'],
            'groups.*' => ['string', Rule::enum(EntityGroup::class)],
            // Tags (theme lens): AND across facets, OR within one, as on GET /entities.
            'tags' => ['sometimes', 'array', 'max:20'],
            'tags.*' => ['string', 'max:100'],
            'min_confidence' => ['sometimes', 'string', Rule::enum(ConfidenceLevel::class)],

            // Zoom-level based impact threshold
            // Either provide zoom_level (0–22) and the API derives the threshold,
            // or supply min_impact directly to override it.
            'zoom_level' => ['sometimes', 'integer', 'min:0', 'max:22'],
            'min_impact' => ['sometimes', 'nullable', 'integer', 'min:0', 'max:100'],
            // Minimum results floor: when an impact threshold is active but fewer
            // than this many entities clear it (e.g. zoomed out or heavily
            // filtered), backfill with the next highest-impact ones so the map is
            // never empty. 0 / omitted = no floor (pure threshold).
            'min_results' => ['sometimes', 'integer', 'min:0', 'max:500'],
            'include_territories' => ['sometimes', 'boolean'],
            'all_periods' => ['sometimes', 'boolean'],

            // Max features to return (prevent overload)
            'limit' => ['sometimes', 'integer', 'min:1', 'max:5000'],
        ];
    }
}
