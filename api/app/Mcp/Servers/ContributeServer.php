<?php

declare(strict_types=1);

namespace App\Mcp\Servers;

use App\Mcp\Resources\ConnectionsApp;
use App\Mcp\Resources\EntityCardApp;
use App\Mcp\Resources\TimelineApp;
use App\Mcp\Resources\YearMapApp;
use App\Mcp\Tools\Contribute\FindPlace;
use App\Mcp\Tools\Contribute\GetMapStorySource;
use App\Mcp\Tools\Contribute\LookupWikidata;
use App\Mcp\Tools\Contribute\MyContributions;
use App\Mcp\Tools\Contribute\ProposeEntity;
use App\Mcp\Tools\Contribute\ProposeRelationship;
use App\Mcp\Tools\Contribute\ProposeStoryEdit;
use App\Mcp\Tools\Contribute\SuggestCorrection;
use App\Mcp\Tools\Contribute\SuggestFactCorrection;
use App\Mcp\Tools\FindChronicles;
use App\Mcp\Tools\FindMapStories;
use App\Mcp\Tools\GetChronicle;
use App\Mcp\Tools\GetConnections;
use App\Mcp\Tools\GetEntity;
use App\Mcp\Tools\GetMapStory;
use App\Mcp\Tools\SearchAtlas;
use App\Mcp\Tools\WhatWasHappening;
use Laravel\Mcp\Server;
use Laravel\Mcp\Server\Attributes\Instructions;
use Laravel\Mcp\Server\Attributes\Name;
use Laravel\Mcp\Server\Attributes\Version;

/**
 * The signed-in MCP server at /mcp/contribute (OAuth 2.1 via Passport). It
 * serves everything the public server does, and, to accounts that may
 * contribute, tools that record corrections, new-record proposals and map-story patches. Every
 * write is a `contributions` row a moderator reviews in the admin; no tool
 * writes to the atlas directly or deletes anything.
 */
#[Name('History Mapped (contribute)')]
#[Version('1.0.0')]
#[Instructions(<<<'TXT'
History Mapped is an interactive historical atlas: about 640,000 entities (people, polities, settlements, battles, wars, treaties, monuments, works, movements and more, 30 types) with dates, places, relationships and narrative chronicles, drawn mostly from Wikidata and Wikipedia.

READING
- Years are signed integers: 1066 is AD 1066, -44 is 44 BC. There is no year 0.
- Start with search-atlas to find ids, then get-entity, get-connections or what-was-happening. Chronicles are curated narratives: find-chronicles, then get-chronicle. Map stories are animated maps of one battle, war, voyage or spread, step by step: find-map-stories (or get-entity's map_stories), then get-map-story; link their atlas_url, since the map itself shows only in the atlas.
- Every record has an atlas_url. Cite it when you use the record. Most records were imported automatically and are unreviewed (verification_status): say so when a claim rests on one.

CONTRIBUTING (signed-in users who may contribute)
- suggest-correction, suggest-fact-correction, propose-entity, propose-relationship and propose-story-edit never change the atlas. Each records a proposal that a moderator reviews; only an approved one becomes real. Say so to the user: "I have proposed this; a moderator will review it."
- Always look before you propose: search-atlas for the entity, get-connections for the relationship. Do not propose what exists.
- lookup-wikidata finds the right QID (and says whether the atlas already has it); find-place gives coordinates from the atlas or OpenHistoricalMap. Both are read-only, rate-limited and need no confirmation.
- Propose only what you can source. Give sources and a note for the moderator; do not invent facts, dates or coordinates.
- Confirm with the user before each call; these tools write proposals under their account.
- To add an entity and link it: propose-entity, then propose-relationship using the contribution_id it returned. Check my-contributions for what was decided.
- Wrong text (name, summary, description): suggest-correction. Wrong facts (start or end year, type, map point): suggest-fact-correction, with a source; lookup-wikidata by qid shows the item's own dates beside the atlas's years.
- To change a map story: get-map-story-source for the part you will change (each item comes with its JSON Pointer), then propose-story-edit with JSON Patch operations on those pointers and a one-line summary. The patch is checked at once and refused with its errors if it does not apply; nothing changes on the story until a moderator approves it.
TXT)]
class ContributeServer extends Server
{
    /**
     * The read tools of the public server, plus the contribution tools
     * (each registers itself only for accounts with contributions.create).
     *
     * @var array<int, class-string<Server\Tool>>
     */
    protected array $tools = [
        SearchAtlas::class,
        GetEntity::class,
        WhatWasHappening::class,
        GetConnections::class,
        FindChronicles::class,
        GetChronicle::class,
        FindMapStories::class,
        GetMapStory::class,
        SuggestCorrection::class,
        ProposeEntity::class,
        ProposeRelationship::class,
        MyContributions::class,
        LookupWikidata::class,
        FindPlace::class,
        GetMapStorySource::class,
        ProposeStoryEdit::class,
        SuggestFactCorrection::class,
    ];

    /**
     * The same ui:// views as the public server.
     *
     * @var array<int, class-string<Server\Resource>>
     */
    protected array $resources = [
        EntityCardApp::class,
        YearMapApp::class,
        ConnectionsApp::class,
        TimelineApp::class,
    ];

    protected array $prompts = [];

    /** Every tool on one tools/list page: past 15 the list is paged, and a client that ignores the cursor misses the rest. */
    public int $defaultPaginationLength = 50;
}
