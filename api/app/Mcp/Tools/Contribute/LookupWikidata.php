<?php

declare(strict_types=1);

namespace App\Mcp\Tools\Contribute;

use App\Mcp\Support\AtlasUrl;
use App\Mcp\Support\Lookups;
use App\Mcp\Support\Reply;
use App\Models\Entity;
use Illuminate\Contracts\JsonSchema\JsonSchema;
use Laravel\Mcp\Request;
use Laravel\Mcp\Response;
use Laravel\Mcp\ResponseFactory;
use Laravel\Mcp\Server\Attributes\Description;
use Laravel\Mcp\Server\Tools\Annotations\IsIdempotent;
use Laravel\Mcp\Server\Tools\Annotations\IsOpenWorld;
use Laravel\Mcp\Server\Tools\Annotations\IsReadOnly;
use Throwable;

#[Description('Look something up on Wikidata, live: give a qid to read that item (English label and description, instance-of classes as Q-ids, coordinates, and its own dates: inception, dissolution, start and end time, point in time, birth, death), or a query to find the items named that. Each result says whether the atlas already has the item (in_atlas, with its id, its years in the atlas and atlas_url), so dates can be compared before suggest-fact-correction. Use it before propose-entity to find the right QID and to avoid proposing what exists. Read-only; limited to '.Lookups::PER_USER_PER_MINUTE.' lookups a minute per account.')]
#[IsReadOnly]
#[IsIdempotent]
#[IsOpenWorld]
class LookupWikidata extends ContributeTool
{
    public function schema(JsonSchema $schema): array
    {
        return [
            'qid' => $schema->string()->pattern('^[Qq][0-9]+$')->description('A Wikidata id such as "Q83224", to read that item.'),
            'query' => $schema->string()->min(2)->max(200)->description('A name to search Wikidata for, e.g. "Battle of Fulford".'),
            'limit' => $schema->integer()->min(1)->max(10)->description('Search results, 1 to 10 (default 5).'),
        ];
    }

    public function outputSchema(JsonSchema $schema): array
    {
        return [
            'results' => $schema->array()->items($schema->object([
                'qid' => $schema->string()->required(),
                'label' => $schema->string()->nullable()->required(),
                'description' => $schema->string()->nullable()->required(),
                'instance_of' => $schema->array()->items($schema->string())->description('P31 classes as Q-ids; only when read by qid.')->nullable()->required(),
                'coord' => $schema->object([
                    'lon' => $schema->number()->required(),
                    'lat' => $schema->number()->required(),
                ])->nullable()->required(),
                'dates' => $schema->object()->description('Only when read by qid: the item\'s own dates by property (inception, dissolved, start_time, end_time, point_in_time, born, died), each {year, date, precision}. Years are signed: -44 is 44 BC.')->nullable()->required(),
                'wikidata_url' => $schema->string()->required(),
                'in_atlas' => $schema->object([
                    'id' => $schema->string()->required(),
                    'name' => $schema->string()->required(),
                    'start_year' => $schema->integer()->nullable()->required(),
                    'end_year' => $schema->integer()->nullable()->required(),
                    'atlas_url' => $schema->string()->required(),
                ])->nullable()->required(),
            ]))->required(),
        ];
    }

    public function handle(Request $request, Lookups $lookups): Response|ResponseFactory
    {
        $input = $request->validate([
            'qid' => ['required_without:query', 'nullable', 'regex:/^[Qq][0-9]+$/', 'prohibits:query'],
            'query' => ['required_without:qid', 'nullable', 'string', 'min:2', 'max:200'],
            'limit' => ['sometimes', 'nullable', 'integer', 'min:1', 'max:10'],
        ], [
            'qid.required_without' => 'Give a qid or a query.',
            'query.required_without' => 'Give a qid or a query.',
            'qid.prohibits' => 'Give a qid or a query, not both.',
        ]);
        if (($refused = Lookups::throttle($request->user())) !== null) {
            return Response::error($refused);
        }

        try {
            if (isset($input['qid'])) {
                $qid = strtoupper((string) $input['qid']);
                $item = $lookups->wikidataItem($qid);
                if ($item === null) {
                    return Response::error("Wikidata has no item {$qid}.");
                }
                $rows = [[
                    'qid' => $qid,
                    'label' => $item['label'],
                    'description' => $item['description'],
                    'instance_of' => $item['p31'],
                    'coord' => $item['coord'] === null ? null : ['lon' => (float) $item['coord']['lon'], 'lat' => (float) $item['coord']['lat']],
                    'dates' => ($item['dates'] ?? []) === [] ? null : $item['dates'],
                ]];
            } else {
                $rows = array_map(fn (array $h): array => $h + ['instance_of' => null, 'coord' => null, 'dates' => null],
                    $lookups->wikidataSearch((string) $input['query'], (int) ($input['limit'] ?? 5)));
            }
        } catch (Throwable $e) {
            report($e);

            return Response::error('Wikidata could not be reached. Try again shortly.');
        }

        $known = Entity::query()->whereIn('wikidata_id', array_column($rows, 'qid'))
            ->with('primaryTemporalRange:temporal_range_id,entity_id,start_year,end_year')
            ->get(['entity_id', 'name', 'wikidata_id'])->keyBy('wikidata_id');
        $rows = array_map(function (array $r) use ($known): array {
            $e = $known->get($r['qid']);

            return [
                'qid' => $r['qid'],
                'label' => $r['label'],
                'description' => $r['description'],
                'instance_of' => $r['instance_of'],
                'coord' => $r['coord'],
                'dates' => $r['dates'],
                'wikidata_url' => 'https://www.wikidata.org/wiki/'.$r['qid'],
                'in_atlas' => $e === null ? null : [
                    'id' => $e->entity_id,
                    'name' => (string) $e->name,
                    'start_year' => $e->primaryTemporalRange?->start_year,
                    'end_year' => $e->primaryTemporalRange?->end_year,
                    'atlas_url' => AtlasUrl::entity($e->entity_id),
                ],
            ];
        }, $rows);

        $text = $rows === []
            ? 'Wikidata has no item named "'.$input['query'].'". Try another spelling or the English name.'
            : implode('; ', array_map(
                fn (array $r): string => $r['qid'].' '.($r['label'] ?? '(no English label)')
                    .($r['description'] ? ', '.$r['description'] : '')
                    .($r['in_atlas'] !== null ? ' [in the atlas as "'.$r['in_atlas']['name'].'"]' : ' [not in the atlas]'),
                $rows,
            )).'.';

        return Reply::make($text, ['results' => $rows]);
    }
}
