<?php

declare(strict_types=1);

namespace App\Actions\Contribution;

use App\Actions\Entity\ApplyEntityEditsAction;
use App\Actions\Entity\BackfillEntityAction;
use App\Enums\ContributionStatus;
use App\Enums\LocationResolutionMethod;
use App\Models\Contribution;
use App\Models\Entity;
use App\Models\User;
use App\Support\FactEditProposal;
use Illuminate\Support\Facades\DB;
use Illuminate\Validation\ValidationException;

/**
 * Approve a `fact_edit` proposal: write its values through the admin edit form's path
 * (ApplyEntityEditsAction, as the admin assistant's update_entity_fields and set_entity_location do),
 * then BackfillEntityAction so the map periods and timeline follow. A record whose changed fields
 * moved since the proposal needs `$force`.
 */
class ApproveFactEditAction
{
    public function __construct(
        private readonly ApplyEntityEditsAction $apply,
        private readonly BackfillEntityAction $backfill,
    ) {}

    public function __invoke(Contribution $contribution, User $reviewer, ?string $note = null, bool $force = false): Contribution
    {
        $contribution = DB::transaction(function () use ($contribution, $reviewer, $note, $force): Contribution {
            $contribution = Contribution::query()->lockForUpdate()->findOrFail($contribution->getKey());
            if (! $contribution->isPending()) {
                throw ValidationException::withMessages(['status' => 'This contribution has already been '.$contribution->status->value.'.']);
            }
            $entity = $contribution->target_id === null ? null : Entity::query()->find($contribution->target_id);
            if ($entity === null) {
                throw ValidationException::withMessages(['conflict' => 'The entity this corrects no longer exists.']);
            }
            if (! $force && FactEditProposal::isStale($contribution)) {
                throw ValidationException::withMessages([
                    'conflict' => 'The record has changed since this was proposed. Check the current values and confirm.',
                ]);
            }

            $proposed = $contribution->payload['changes'] ?? [];
            $edits = [];
            if (array_key_exists('start_year', $proposed)) {
                $edits['temporal_start'] = (string) $proposed['start_year'];
            }
            if (array_key_exists('end_year', $proposed)) {
                $edits['temporal_end'] = (string) $proposed['end_year'];
            }
            if (array_key_exists('entity_type', $proposed)) {
                $edits['entity_type'] = $proposed['entity_type'];
            }
            if (array_key_exists('point', $proposed)) {
                $edits['geojson'] = ['type' => 'Point', 'coordinates' => [(float) $proposed['point']['lon'], (float) $proposed['point']['lat']]];
                $edits['location_method'] = LocationResolutionMethod::HumanAssigned->value;
            }
            ($this->apply)($entity, $edits);

            $contribution->update([
                'status' => ContributionStatus::Approved,
                'reviewer_id' => $reviewer->id,
                'review_note' => ApproveContributionAction::clean($note),
                'reviewed_at' => now(),
            ]);

            return $contribution;
        });

        ($this->backfill)(Entity::query()->findOrFail($contribution->target_id));

        return $contribution;
    }
}
