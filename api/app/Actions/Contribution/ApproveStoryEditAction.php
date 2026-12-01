<?php

declare(strict_types=1);

namespace App\Actions\Contribution;

use App\Actions\MapStory\PatchMapStoryAction;
use App\Enums\ContributionStatus;
use App\Models\Contribution;
use App\Models\MapStory;
use App\Models\User;
use App\Support\StoryEditProposal;
use Illuminate\Support\Facades\DB;
use Illuminate\Validation\ValidationException;

/**
 * Approve a `story_edit` proposal: apply its JSON Patch to the story through PatchMapStoryAction,
 * which checks the patched document again and saves it as one revision (source `contribution`,
 * credited to the contributor, so map-stories:sync keeps it as an edit). If the story changed
 * since the proposal (its hash differs), approval needs `$force`, and the patch must still apply
 * cleanly to the story as it is now.
 */
class ApproveStoryEditAction
{
    public function __construct(private readonly PatchMapStoryAction $patch) {}

    public function __invoke(Contribution $contribution, User $reviewer, ?string $note = null, bool $force = false): Contribution
    {
        return DB::transaction(function () use ($contribution, $reviewer, $note, $force): Contribution {
            $contribution = Contribution::query()->lockForUpdate()->findOrFail($contribution->getKey());
            if (! $contribution->isPending()) {
                throw ValidationException::withMessages(['status' => 'This contribution has already been '.$contribution->status->value.'.']);
            }
            $story = $contribution->target_id === null ? null : MapStory::query()->lockForUpdate()->find($contribution->target_id);
            if ($story === null) {
                throw ValidationException::withMessages(['conflict' => 'The map story this proposal edits no longer exists.']);
            }
            $payload = $contribution->payload ?? [];
            if (! $force && StoryEditProposal::hash($story) !== ($payload['base_hash'] ?? null)) {
                throw ValidationException::withMessages([
                    'conflict' => 'The story has changed since this was proposed. Check the changes against the story as it is now and confirm.',
                ]);
            }

            $result = ($this->patch)(
                $story,
                $payload['ops'] ?? [],
                'contribution',
                $contribution->user_id,
                mb_substr('Contribution #'.$contribution->id.': '.($payload['summary'] ?? ''), 0, 500),
            );
            if ($result['errors'] !== []) {
                throw ValidationException::withMessages([
                    'conflict' => 'The patch no longer applies to the story as it is now: '.implode(' · ', array_slice($result['errors'], 0, 5)),
                ]);
            }

            $contribution->update([
                'status' => ContributionStatus::Approved,
                'reviewer_id' => $reviewer->id,
                'review_note' => ApproveContributionAction::clean($note),
                'reviewed_at' => now(),
            ]);

            return $contribution;
        });
    }
}
