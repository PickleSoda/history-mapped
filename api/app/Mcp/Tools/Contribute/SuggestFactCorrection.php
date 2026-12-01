<?php

declare(strict_types=1);

namespace App\Mcp\Tools\Contribute;

use App\Actions\Contribution\ProposeFactEditAction;
use App\Enums\ContributionSource;
use App\Enums\EntityType;
use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\Reply;
use App\Models\Entity;
use App\Support\FactEditProposal;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Illuminate\Validation\ValidationException;
use Laravel\Mcp\Request;
use Laravel\Mcp\Response;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tools\Annotations\IsDestructive;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;

#[Description('Propose a correction to an entity\'s facts rather than its text: its start year, end year, type, or map point. Give the entity by id (from search-atlas or get-entity) or Wikidata qid, only the fields that are wrong, and at least one source; lookup-wikidata shows the item\'s own dates next to the atlas\'s. Years are signed (1910 is AD 1910, -44 is 44 BC; there is no year 0). Coordinates are decimal longitude and latitude of the place itself. Nothing changes until a moderator approves it. For a wrong name, summary or description use suggest-correction instead.')]
#[IsReadOnly(false)]
#[IsDestructive(false)]
#[IsIdempotent(false)]
class SuggestFactCorrection extends ContributeTool
{
    public function schema(JsonSchema $schema): array
    {
        return [
            'id' => $schema->string()->description('The entity\'s atlas id (UUID).'),
            'qid' => $schema->string()->pattern('^[Qq][0-9]+$')->description('Or its Wikidata id, e.g. "Q370736".'),
            'start_year' => $schema->integer()->min(-20000)->max(3000)->description('The corrected signed start year (founding, birth, beginning).'),
            'end_year' => $schema->integer()->min(-20000)->max(3000)->description('The corrected signed end year (dissolution, death, end).'),
            'entity_type' => $schema->string()->enum(array_column(EntityType::cases(), 'value'))->description('The corrected type, one of the 30 atlas types.'),
            'longitude' => $schema->number()->min(-180)->max(180)->description('Corrected map point: longitude; give with latitude.'),
            'latitude' => $schema->number()->min(-90)->max(90)->description('Corrected map point: latitude; give with longitude.'),
            'sources' => $schema->array()->min(1)->max(10)->items($schema->object([
                'title' => $schema->string()->max(300)->description('Source title.'),
                'url' => $schema->string()->max(1000)->description('http(s) link.'),
            ]))->description('Where the corrected facts come from. At least one, each with a title or url.')->required(),
            'note' => $schema->string()->max(1000)->description('For the moderator: what is wrong and why the correction is right.'),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'recorded' => $schema->boolean()->required(),
            'contribution_id' => $schema->integer()->nullable()->required(),
            'status' => $schema->string()->nullable()->required(),
            'changes' => $schema->array()->items($schema->object([
                'field' => $schema->string()->required(),
                'before' => $schema->string()->required(),
                'after' => $schema->string()->required(),
            ]))->required(),
            'errors' => $schema->array()->items($schema->string())->description('Why nothing was recorded.')->required(),
            'atlas_url' => $schema->string()->nullable()->required(),
        ];
    }

    public function handle(Request $request, ProposeFactEditAction $propose): Response|ResponseFactory
    {
        $input = $request->validate([
            'id' => ['required_without:qid', 'nullable', 'uuid'],
            'qid' => ['required_without:id', 'nullable', 'regex:/^[Qq][0-9]+$/'],
            'start_year' => ['sometimes', 'nullable', 'integer'],
            'end_year' => ['sometimes', 'nullable', 'integer'],
            'entity_type' => ['sometimes', 'nullable', 'string'],
            'longitude' => ['nullable', 'numeric', 'required_with:latitude'],
            'latitude' => ['nullable', 'numeric', 'required_with:longitude'],
            'sources' => ['present', 'array'],
            'note' => ['sometimes', 'nullable', 'string', 'max:1000'],
        ], ['id.required_without' => 'Give the entity\'s id or qid (search-atlas finds it).']);
        $user = $this->account($request);

        $entity = ! empty($input['id'])
            ? Entity::query()->find($input['id'])
            : Entity::query()->where('wikidata_id', strtoupper((string) $input['qid']))->first();
        if ($entity === null) {
            return Response::error('No atlas entity has '.(! empty($input['id']) ? 'id '.$input['id'] : 'qid '.strtoupper((string) $input['qid'])).'. Use search-atlas to find it.');
        }

        $changes = array_filter([
            'start_year' => $input['start_year'] ?? null,
            'end_year' => $input['end_year'] ?? null,
            'entity_type' => $input['entity_type'] ?? null,
        ], fn ($v) => $v !== null);
        if (isset($input['longitude'], $input['latitude'])) {
            $changes['point'] = ['lon' => (float) $input['longitude'], 'lat' => (float) $input['latitude']];
        }

        try {
            $contribution = $propose($user, $entity, $changes, $input['sources'], $input['note'] ?? null, ContributionSource::Mcp, $this->clientName($user));
        } catch (ValidationException $e) {
            return Reply::make(
                "Not recorded for \"{$entity->name}\": fix these and send it again.",
                ['recorded' => false, 'contribution_id' => null, 'status' => null, 'changes' => [], 'errors' => array_values(array_merge(...array_values($e->errors()))), 'atlas_url' => AtlasUrl::entity($entity->entity_id)],
            );
        }

        $rows = array_map(fn (array $r): array => ['field' => $r['field'], 'before' => $r['before'], 'after' => $r['after']], FactEditProposal::rows($contribution));

        return Reply::make(
            "Recorded correction #{$contribution->id} for \"{$entity->name}\" (".implode('; ', array_map(fn (array $r): string => "{$r['field']} {$r['before']} → {$r['after']}", $rows)).'). A moderator reviews it; the atlas is unchanged until then.',
            ['recorded' => true, 'contribution_id' => $contribution->id, 'status' => $contribution->status->value, 'changes' => $rows, 'errors' => [], 'atlas_url' => AtlasUrl::entity($entity->entity_id)],
        );
    }
}
