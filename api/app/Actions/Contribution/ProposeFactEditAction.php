<?php

declare(strict_types=1);

namespace App\Actions\Contribution;

use App\Enums\ContributionKind;
use App\Enums\ContributionSource;
use App\Enums\ContributionStatus;
use App\Enums\ContributionTargetType;
use App\Enums\EntityType;
use App\Models\Contribution;
use App\Models\Entity;
use App\Models\User;
use App\Support\FactEditProposal;
use Illuminate\Validation\Rule;
use Illuminate\Validation\ValidationException;

/**
 * Record a correction to an entity's facts (its start or end year, its type, its map point) as a
 * `fact_edit` proposal. Nothing changes on the entity until a moderator approves it
 * (ApproveFactEditAction). Guards: at least one field that differs from the current value, signed
 * years in the atlas's range with no year 0, an end not before the start (the proposed or the current
 * one), at least one source, and the per-account pending cap shared with the other proposals.
 */
class ProposeFactEditAction
{
    /**
     * @param  array<string, mixed>  $changes  any of start_year, end_year, entity_type, point {lon, lat}
     * @param  list<array{title?: string|null, url?: string|null}>  $sources
     *
     * @throws ValidationException
     */
    public function __invoke(
        User $user,
        Entity $entity,
        array $changes,
        array $sources,
        ?string $note = null,
        ContributionSource $source = ContributionSource::Mcp,
        ?string $client = null,
    ): Contribution {
        $data = validator(['changes' => $changes, 'sources' => $sources], [
            'changes' => ['required', 'array'],
            'changes.start_year' => ['sometimes', 'integer', 'between:'.ProposeEntityAction::MIN_YEAR.','.ProposeEntityAction::MAX_YEAR, 'not_in:0'],
            'changes.end_year' => ['sometimes', 'integer', 'between:'.ProposeEntityAction::MIN_YEAR.','.ProposeEntityAction::MAX_YEAR, 'not_in:0'],
            'changes.entity_type' => ['sometimes', 'string', Rule::enum(EntityType::class)],
            'changes.point' => ['sometimes', 'array:lon,lat'],
            'changes.point.lon' => ['required_with:changes.point', 'numeric', 'between:-180,180'],
            'changes.point.lat' => ['required_with:changes.point', 'numeric', 'between:-90,90'],
            'sources' => ['required', 'array', 'min:1', 'max:10'],
            'sources.*.title' => ['nullable', 'string', 'max:300', 'required_without:sources.*.url'],
            'sources.*.url' => ['nullable', 'string', 'max:1000', 'url:http,https'],
        ], [
            'changes.*.not_in' => 'There is no year 0: 1 BC is -1 and AD 1 is 1.',
            'sources.required' => 'Cite at least one source for a correction to the facts.',
        ])->validate();

        $before = FactEditProposal::current($entity);
        $proposed = [];
        foreach (FactEditProposal::FIELDS as $field) {
            if (! array_key_exists($field, $data['changes'])) {
                continue;
            }
            $value = match ($field) {
                'start_year', 'end_year' => (int) $data['changes'][$field],
                'point' => ['lon' => round((float) $data['changes']['point']['lon'], 5), 'lat' => round((float) $data['changes']['point']['lat'], 5)],
                default => (string) $data['changes'][$field],
            };
            if (FactEditProposal::show($value) !== FactEditProposal::show($before[$field])) {
                $proposed[$field] = $value;
            }
        }
        if ($proposed === []) {
            throw ValidationException::withMessages(['changes' => 'Nothing to correct: each value given is already the atlas\'s.']);
        }
        $start = $proposed['start_year'] ?? $before['start_year'];
        $end = $proposed['end_year'] ?? $before['end_year'];
        if ($start !== null && $end !== null && $end < $start) {
            throw ValidationException::withMessages(['changes' => "The end ({$end}) would come before the start ({$start})."]);
        }

        $pending = $user->contributions()->where('status', ContributionStatus::Pending)->count();
        if ($pending >= SubmitContributionAction::MAX_PENDING_PER_USER) {
            throw ValidationException::withMessages([
                'changes' => 'You have too many proposals awaiting review. Please wait for some to be reviewed.',
            ]);
        }

        return $user->contributions()->create([
            'kind' => ContributionKind::FactEdit,
            'target_type' => ContributionTargetType::Entity,
            'target_id' => $entity->entity_id,
            'payload' => [
                'name' => (string) $entity->name,
                'changes' => $proposed,
                'before' => array_intersect_key($before, $proposed),
                'sources' => array_values(array_map(fn (array $s): array => [
                    'title' => isset($s['title']) ? trim((string) $s['title']) : null,
                    'url' => isset($s['url']) ? trim((string) $s['url']) : null,
                ], $data['sources'])),
            ],
            'note' => $note === null || trim($note) === '' ? null : trim($note),
            'status' => ContributionStatus::Pending,
            'source' => $source,
            'client' => $client,
        ]);
    }
}
