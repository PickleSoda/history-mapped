<?php

declare(strict_types=1);

namespace App\Actions\Contribution;

use App\Actions\MapStory\PatchMapStoryAction;
use App\Enums\ContributionKind;
use App\Enums\ContributionSource;
use App\Enums\ContributionStatus;
use App\Enums\ContributionTargetType;
use App\Models\Contribution;
use App\Models\MapStory;
use App\Models\User;
use App\Support\MapStory\MapStoryFile;
use App\Support\StoryEditProposal;
use Illuminate\Validation\ValidationException;

/**
 * Record a contributor's JSON Patch to a map story as a `story_edit` proposal. Nothing changes on
 * the story: the patch is checked now (shape, locked keys, then a dry run through
 * PatchMapStoryAction, which applies it and runs the story checker), stored with the before and
 * after of each operation and the hash of the document it was checked against, and applied only
 * when a moderator approves it (ApproveStoryEditAction). Shares the per-account pending cap.
 */
class ProposeStoryEditAction
{
    public const SUMMARY_MAX = 200;

    public function __construct(private readonly PatchMapStoryAction $patch) {}

    /**
     * @param  mixed  $ops  the RFC 6902 operations
     *
     * @throws ValidationException
     */
    public function __invoke(
        User $user,
        MapStory $story,
        mixed $ops,
        string $summary,
        ?string $note = null,
        ContributionSource $source = ContributionSource::Mcp,
        ?string $client = null,
    ): Contribution {
        $summary = trim((string) preg_replace('/\s+/u', ' ', $summary));
        if ($summary === '' || mb_strlen($summary) > self::SUMMARY_MAX) {
            throw ValidationException::withMessages(['summary' => 'Give a one-line summary of the change (at most '.self::SUMMARY_MAX.' characters).']);
        }
        if (($shape = StoryEditProposal::shapeErrors($ops)) !== []) {
            throw ValidationException::withMessages(['ops' => $shape]);
        }
        $pending = $user->contributions()->where('status', ContributionStatus::Pending)->count();
        if ($pending >= SubmitContributionAction::MAX_PENDING_PER_USER) {
            throw ValidationException::withMessages([
                'ops' => 'You have too many proposals awaiting review. Please wait for some to be reviewed.',
            ]);
        }

        /** @var list<array<string, mixed>> $ops */
        $check = ($this->patch)($story, $ops, 'contribution', dryRun: true);
        if ($check['errors'] !== []) {
            throw ValidationException::withMessages(['ops' => array_slice($check['errors'], 0, 20)]);
        }

        return $user->contributions()->create([
            'kind' => ContributionKind::StoryEdit,
            'target_type' => ContributionTargetType::MapStory,
            'target_id' => $story->story_id,
            'payload' => [
                'slug' => $story->slug,
                'title' => (string) $story->title,
                'summary' => $summary,
                'ops' => $ops,
                'changes' => StoryEditProposal::changes(MapStoryFile::authored($story->document), $check['document'], $ops),
                'base_hash' => StoryEditProposal::hash($story),
                'warnings' => array_values(array_slice($check['warnings'], 0, 20)),
            ],
            'note' => $note === null || trim($note) === '' ? null : trim($note),
            'status' => ContributionStatus::Pending,
            'source' => $source,
            'client' => $client,
        ]);
    }
}
