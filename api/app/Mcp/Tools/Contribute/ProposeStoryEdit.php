<?php

declare(strict_types=1);

namespace App\Mcp\Tools\Contribute;

use App\Actions\Contribution\ProposeStoryEditAction;
use App\Enums\ContributionSource;
use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\Reply;
use App\Models\MapStory;
use App\Support\StoryEditProposal;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Illuminate\Validation\ValidationException;
use Laravel\Mcp\Request;
use Laravel\Mcp\Response;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tools\Annotations\IsDestructive;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;

#[Description('Propose a change to a map story (a battle map or any step-by-step map story): fix a step\'s narrative or title, move a unit\'s position, redraw a route, add or remove a step, correct a source. Read the part first with get-map-story-source and send the change as JSON Patch operations (RFC 6902: add, remove, replace, move, copy, test) on the pointers it gives, all applied together or not at all. The patch is checked now against the story; if it does not apply or the story checker finds errors, nothing is recorded and the errors come back to fix. Nothing changes on the story until a moderator approves. The story\'s slug, kind, schema, entity and chronicle cannot be changed. Coordinates are [longitude, latitude]. Say in summary what the change does and, in note, the source for it.')]
#[IsReadOnly(false)]
#[IsDestructive(false)]
#[IsIdempotent(false)]
class ProposeStoryEdit extends ContributeTool
{
    public function schema(JsonSchema $schema): array
    {
        return [
            'slug' => $schema->string()->min(2)->max(200)->description('The story slug.')->required(),
            'summary' => $schema->string()->min(3)->max(ProposeStoryEditAction::SUMMARY_MAX)
                ->description('One line for the moderator: what the change does, e.g. "Step 4: the Norman cavalry charge came from the south-west".')->required(),
            'ops' => $schema->array()->min(1)->max(StoryEditProposal::MAX_OPS)->items($schema->object([
                'op' => $schema->string()->enum(['add', 'remove', 'replace', 'move', 'copy', 'test'])->required(),
                'path' => $schema->string()->description('JSON Pointer from get-map-story-source, e.g. /steps/3/narrative.')->required(),
                'from' => $schema->string()->description('For move and copy: the pointer to take the value from.'),
                'value' => $schema->anyOf([
                    $schema->string(), $schema->number(), $schema->boolean(), $schema->object(), $schema->array(),
                ])->description('For add, replace and test: the new value (any JSON).'),
            ]))->description('The JSON Patch operations, applied in order, all or none.')->required(),
            'note' => $schema->string()->max(1000)->description('For the moderator: the source for the change and anything uncertain.'),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'recorded' => $schema->boolean()->required(),
            'contribution_id' => $schema->integer()->nullable()->required(),
            'status' => $schema->string()->nullable()->required(),
            'changes' => $schema->array()->items($schema->object([
                'op' => $schema->string()->required(),
                'path' => $schema->string()->required(),
                'before' => $schema->string()->nullable(),
                'after' => $schema->string()->nullable(),
            ]))->description('Each operation\'s value before and after, as the moderator will see it.')->required(),
            'warnings' => $schema->array()->items($schema->string())->description('The story checker\'s warnings for the patched story (not blocking).')->required(),
            'errors' => $schema->array()->items($schema->string())->description('Why nothing was recorded.')->required(),
            'atlas_url' => $schema->string()->required(),
        ];
    }

    public function handle(Request $request, ProposeStoryEditAction $propose): Response|ResponseFactory
    {
        $input = $request->validate([
            'slug' => ['required', 'string', 'min:2', 'max:200'],
            'summary' => ['required', 'string', 'min:3', 'max:'.ProposeStoryEditAction::SUMMARY_MAX],
            'ops' => ['required', 'array', 'min:1', 'max:'.StoryEditProposal::MAX_OPS],
            'note' => ['sometimes', 'nullable', 'string', 'max:1000'],
        ]);
        $user = $this->account($request);

        $slug = trim((string) $input['slug']);
        $story = MapStory::query()->where('slug', $slug)->first();
        if ($story === null) {
            return Response::error("No map story has slug \"{$slug}\". Use find-map-stories to find one.");
        }

        try {
            $contribution = $propose($user, $story, array_values($input['ops']), (string) $input['summary'], $input['note'] ?? null, ContributionSource::Mcp, $this->clientName($user));
        } catch (ValidationException $e) {
            $errors = array_values(array_merge(...array_values($e->errors())));

            return Reply::make(
                'Not recorded: the patch was refused. Fix these and send it again (read the part with get-map-story-source for the right pointers).',
                ['recorded' => false, 'contribution_id' => null, 'status' => null, 'changes' => [], 'warnings' => [], 'errors' => $errors, 'atlas_url' => AtlasUrl::story($story->slug)],
            );
        }

        $payload = $contribution->payload;
        $changes = array_map(fn (array $c): array => [
            'op' => $c['op'],
            'path' => $c['path'],
            'before' => $c['before'],
            'after' => $c['after'],
        ], $payload['changes']);

        return Reply::make(
            "Recorded proposal #{$contribution->id} for the map story \"{$story->title}\". A moderator reviews it; the story is unchanged until then. my-contributions shows the decision.",
            [
                'recorded' => true,
                'contribution_id' => $contribution->id,
                'status' => $contribution->status->value,
                'changes' => $changes,
                'warnings' => $payload['warnings'],
                'errors' => [],
                'atlas_url' => AtlasUrl::story($story->slug),
            ],
        );
    }
}
