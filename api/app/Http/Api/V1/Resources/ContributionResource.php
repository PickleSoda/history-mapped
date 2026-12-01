<?php

declare(strict_types=1);

namespace App\Http\Api\V1\Resources;

use App\Models\Contribution;
use App\Support\ContributionProposal;
use App\Support\FactEditProposal;
use App\Support\StoryEditProposal;
use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/**
 * A contribution as its author sees it. `target_label` comes from
 * DescribeContributionTargetsAction (bulk); a deleted target reads "Removed record".
 *
 * @mixin Contribution
 */
class ContributionResource extends JsonResource
{
    /** @return array<string, mixed> */
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            // `edit` (a text correction: field/base_text/proposed_text/diff), `create`
            // (a proposed new entity or relationship: summary/proposal; target_id fills in on approval)
            // `story_edit` (a patch to a map story) or `fact_edit` (an entity's years, type or point): summary only here.
            'kind' => $this->kind->value,
            'source' => $this->source->value,
            'client' => $this->client,
            'target_type' => $this->target_type->value,
            'target_id' => $this->target_id,
            'field' => $this->field ?? '',
            'summary' => match (true) {
                $this->isCreate() => ContributionProposal::summary($this->resource),
                $this->isStoryEdit() => StoryEditProposal::summary($this->resource),
                $this->isFactEdit() => FactEditProposal::summary($this->resource),
                default => null,
            },
            'proposal' => $this->isCreate() ? ContributionProposal::rows($this->resource) : null,
            'target_label' => $this->targetInfo['label'] ?? ($this->isCreate() ? ContributionProposal::label($this->resource) : 'Removed record'),
            'public_url' => $this->targetInfo['public_url'] ?? null,
            'status' => $this->status->value,
            'note' => $this->note,
            'review_note' => $this->review_note,
            'base_text' => $this->base_text ?? '',
            'proposed_text' => $this->proposed_text ?? '',
            'diff' => $this->diff ?? [],
            'stats' => $this->stats(),
            'created_at' => $this->created_at?->toISOString(),
            'reviewed_at' => $this->reviewed_at?->toISOString(),
        ];
    }
}
