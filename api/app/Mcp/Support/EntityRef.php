<?php

declare(strict_types=1);

namespace App\Mcp\Support;

use App\Models\Entity;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Laravel\Mcp\Request;

/**
 * One entity named by `id`, `qid` or `name`, as get-entity and get-connections take it.
 * A Wikidata id passed as `id` ("Q517") is read as `qid`, since models often do that.
 */
final class EntityRef
{
    public function __construct(private EntitySearch $search) {}

    /** @return array<string, mixed> */
    public static function schema(JsonSchema $schema): array
    {
        return [
            'id' => $schema->string()->description('Entity uuid, from search_atlas or an atlas_url.')->format('uuid'),
            'qid' => $schema->string()->description('Wikidata id such as "Q517". Use when id is unknown.')->pattern('^[Qq][0-9]+$'),
            'name' => $schema->string()->description('Entity name; the best match is returned. Prefer id or qid when ambiguous.')->min(2)->max(200),
        ];
    }

    /**
     * Validates the three keys plus `$rules` for the tool's other arguments.
     *
     * @param  array<string, mixed>  $rules
     * @return array<string, mixed>
     */
    public static function validate(Request $request, array $rules = []): array
    {
        $args = $request->all();
        if (is_string($args['id'] ?? null) && preg_match('/^[Qq][0-9]+$/', trim($args['id'])) === 1 && empty($args['qid'])) {
            $args['qid'] = trim($args['id']);
            unset($args['id']);
        }

        return validator($args, [
            'id' => ['required_without_all:qid,name', 'nullable', 'uuid'],
            'qid' => ['required_without_all:id,name', 'nullable', 'regex:/^[Qq][0-9]+$/'],
            'name' => ['required_without_all:id,qid', 'nullable', 'string', 'min:2', 'max:200'],
            ...$rules,
        ], [
            'required_without_all' => 'Give one of id, qid or name.',
        ])->validate();
    }

    /** @param array<string, mixed> $input */
    public function resolve(array $input): ?string
    {
        if (isset($input['id'])) {
            return (string) $input['id'];
        }
        if (isset($input['qid'])) {
            return Entity::query()->where('wikidata_id', strtoupper((string) $input['qid']))->value('entity_id');
        }

        // The same ranking as search_atlas: the most important close match.
        $hit = ($this->search)(trim((string) $input['name']), null, null, 1)['items'][0] ?? null;

        return $hit?->entity_id;
    }

    /** @param array<string, mixed> $input */
    public static function describe(array $input): string
    {
        return isset($input['id']) ? 'id '.$input['id']
            : (isset($input['qid']) ? 'QID '.strtoupper((string) $input['qid']) : 'name "'.$input['name'].'"');
    }
}
