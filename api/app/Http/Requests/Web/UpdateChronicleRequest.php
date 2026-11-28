<?php

declare(strict_types=1);

namespace App\Http\Requests\Web;

use App\Enums\ChronicleStatus;
use App\Enums\RelationshipType;
use App\Enums\SourceType;
use App\Models\Chronicle;
use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

class UpdateChronicleRequest extends FormRequest
{
    private ?Chronicle $chronicle = null;

    public function authorize(): bool
    {
        return $this->user() !== null;
    }

    private function getChronicle(): Chronicle
    {
        if ($this->chronicle === null) {
            $this->chronicle = Chronicle::where('slug', $this->route('slug'))->firstOrFail();
        }

        return $this->chronicle;
    }

    /**
     * @return array<string, mixed>
     */
    public function rules(): array
    {
        $chronicle = $this->getChronicle();

        return [
            'title' => ['sometimes', 'string', 'max:500'],
            'slug' => [
                'sometimes',
                'nullable',
                'string',
                'max:255',
                Rule::unique('chronicles', 'slug')->ignore($chronicle->chronicle_id, 'chronicle_id'),
            ],
            'source_type' => ['sometimes', 'nullable', 'string', Rule::enum(SourceType::class)],
            'source_reference' => ['sometimes', 'nullable', 'string', 'max:2000'],
            'description' => ['sometimes', 'nullable', 'string', 'max:20000'],
            'status' => ['sometimes', 'nullable', 'string', Rule::enum(ChronicleStatus::class)],
            'start_year' => ['sometimes', 'nullable', 'integer', 'min:-3000000', 'max:10000'],
            'end_year' => ['sometimes', 'nullable', 'integer', 'min:-3000000', 'max:10000'],
            'impact_score' => ['sometimes', 'nullable', 'integer', 'min:0', 'max:100'],
            'approximate_location' => ['sometimes', 'nullable', 'array'],
            'approximate_location.lat' => ['sometimes', 'nullable', 'numeric'],
            'approximate_location.lng' => ['sometimes', 'nullable', 'numeric'],
            'metadata' => ['sometimes', 'nullable', 'array'],
            'tags' => ['sometimes', 'nullable', 'array', 'max:40'],
            'tags.*' => ['string', 'max:100'],
            'entries' => ['sometimes', 'nullable', 'array'],
            'entries.*.sequence_order' => ['sometimes', 'integer', 'min:0'],
            'entries.*.narrative_text' => ['required', 'string', 'max:10000'],
            'entries.*.notes' => ['sometimes', 'nullable', 'string', 'max:5000'],
            'entries.*.source_evidence' => ['sometimes', 'nullable'],
            'entries.*.primary_relationship_id' => ['sometimes', 'nullable', 'string', 'uuid'],
            'entries.*.secondary_entity_ids' => ['sometimes', 'nullable', 'array'],
            'entries.*.secondary_entity_ids.*' => ['string', 'uuid'],
            'entries.*.secondary_roles' => ['sometimes', 'nullable', 'array'],
            'entries.*.secondary_roles.*' => ['string', 'max:50'],
            // Authoring a relationship from a chronicle entry (source/type/target).
            'entries.*.new_relationship' => ['sometimes', 'nullable', 'array'],
            'entries.*.new_relationship.source_entity_id' => ['sometimes', 'nullable', 'string', 'uuid'],
            'entries.*.new_relationship.target_entity_id' => ['sometimes', 'nullable', 'string', 'uuid'],
            'entries.*.new_relationship.relationship_type' => ['sometimes', 'nullable', Rule::enum(RelationshipType::class)],
            'entries.*.start_year' => ['sometimes', 'nullable', 'integer', 'min:-3000000', 'max:10000'],
            'entries.*.end_year' => ['sometimes', 'nullable', 'integer', 'min:-3000000', 'max:10000'],
            'entries.*.impact_score' => ['sometimes', 'nullable', 'integer', 'min:0', 'max:100'],
            'entries.*.approximate_location' => ['sometimes', 'nullable', 'array'],
            'entries.*.approximate_location.lat' => ['sometimes', 'nullable', 'numeric'],
            'entries.*.approximate_location.lng' => ['sometimes', 'nullable', 'numeric'],
        ];
    }
}
