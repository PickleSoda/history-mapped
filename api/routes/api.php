<?php

use App\Http\Api\V1\Controllers\ChronicleGraphController;
use App\Http\Api\V1\Controllers\ChroniclePlacesController;
use App\Http\Api\V1\Controllers\CollectionController;
use App\Http\Api\V1\Controllers\ContributionController;
use App\Http\Api\V1\Controllers\DiscoverController;
use App\Http\Api\V1\Controllers\EntityChronicleController;
use App\Http\Api\V1\Controllers\EntityController;
use App\Http\Api\V1\Controllers\EntityEconomyController;
use App\Http\Api\V1\Controllers\EntityGeoRefController;
use App\Http\Api\V1\Controllers\EntityGraphController;
use App\Http\Api\V1\Controllers\EntityRelationshipController;
use App\Http\Api\V1\Controllers\EntityTimelineController;
use App\Http\Api\V1\Controllers\MapResolutionController;
use App\Http\Api\V1\Controllers\MapStoryAmbientController;
use App\Http\Api\V1\Controllers\MapStoryController;
use App\Http\Api\V1\Controllers\MapStoryPinsController;
use App\Http\Api\V1\Controllers\MeController;
use App\Http\Api\V1\Controllers\PersonaConversationController;
use App\Http\Api\V1\Controllers\ReferenceController;
use App\Http\Api\V1\Controllers\SavedFolderController;
use App\Http\Api\V1\Controllers\SourceController;
use App\Http\Api\V1\Controllers\StarController;
use App\Http\Api\V1\Controllers\TagController;
use App\Http\Controllers\Api\V1\ChronicleController;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

// Entity ids are UUIDs: anything else is a 404 at the router, not a database
// error from the model binding.
Route::pattern('entity', '[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}');

Route::prefix('v1')->group(function () {

    // ── Health Check ─────────────────────────────────────────
    Route::get('/health', fn () => response()->json([
        'status' => 'ok',
        'timestamp' => now()->toISOString(),
    ]))->name('api.v1.health');

    // ── Public Read Endpoints ────────────────────────────────
    // No auth required — the SPA and third-party consumers need these.

    // Entities
    Route::get('/entities/map/year', [EntityController::class, 'mapByYear'])
        ->name('api.v1.entities.map.year');

    Route::get('/entities/map/focus', [EntityController::class, 'mapFocus'])
        ->name('api.v1.entities.map.focus');

    Route::get('/entities/map', [EntityController::class, 'map'])
        ->name('api.v1.entities.map');

    // Read-only OHM-feature resolution for the public atlas (click an OHM
    // basemap feature -> matching entity). The editor's mutating counterpart is
    // the permission-gated POST below.
    Route::get('/map/resolve-ohm-feature', [MapResolutionController::class, 'showOhmFeature'])
        ->name('api.v1.map.resolve-ohm-feature.show');

    Route::get('/entities', [EntityController::class, 'index'])
        ->name('api.v1.entities.index');

    Route::get('/entities/{entity}', [EntityController::class, 'show'])
        ->name('api.v1.entities.show');

    Route::get('/entities/{entity}/geography-references', [EntityGeoRefController::class, 'index'])
        ->name('api.v1.entities.geography-references.index');

    Route::get('/entities/{entity}/geography-references/search', [EntityGeoRefController::class, 'search'])
        ->name('api.v1.entities.geography-references.search');

    // Entity Relationships
    Route::get('/entities/{entity}/relationships', [EntityRelationshipController::class, 'index'])
        ->name('api.v1.entities.relationships.index');

    Route::get('/entities/{entity}/graph', [EntityGraphController::class, 'show'])
        ->name('api.v1.entities.graph');

    Route::get('/entities/{entity}/chronicles', [EntityChronicleController::class, 'index'])
        ->name('api.v1.entities.chronicles.index');

    Route::get('/entities/{entity}/timeline', [EntityTimelineController::class, 'index'])
        ->name('api.v1.entities.timeline.index');

    Route::get('/entities/{entity}/economy', [EntityEconomyController::class, 'show'])
        ->name('api.v1.entities.economy');

    Route::get('/entities/{entity}/timeline/{timelineEntry}', [EntityTimelineController::class, 'show'])
        ->name('api.v1.entities.timeline.show');

    // Sources
    Route::get('/sources', [SourceController::class, 'index'])
        ->name('api.v1.sources.index');

    Route::get('/sources/{source}', [SourceController::class, 'show'])
        ->name('api.v1.sources.show');

    // Chronicles
    Route::get('/chronicles', [ChronicleController::class, 'index'])
        ->name('api.v1.chronicles.index');

    Route::get('/chronicles/{slug}/graph', [ChronicleGraphController::class, 'show'])
        ->name('api.v1.chronicles.graph');

    Route::get('/chronicles/{slug}/places', [ChroniclePlacesController::class, 'show'])
        ->name('api.v1.chronicles.places');

    Route::get('/chronicles/{slug}', [ChronicleController::class, 'show'])
        ->name('api.v1.chronicles.show');

    // Map stories (step-by-step story maps)
    Route::get('/map-stories', [MapStoryController::class, 'index'])
        ->name('api.v1.map-stories.index');
    Route::get('/map-stories/ambient', MapStoryAmbientController::class)->name('api.v1.map-stories.ambient');
    Route::get('/map-stories/pins', MapStoryPinsController::class)->name('api.v1.map-stories.pins');
    Route::get('/map-stories/{slug}', [MapStoryController::class, 'show'])
        ->name('api.v1.map-stories.show');

    // Curated collections (public site browse pages; resources/collections)
    Route::get('/collections', [CollectionController::class, 'index'])
        ->name('api.v1.collections.index');
    Route::get('/collections/{slug}', [CollectionController::class, 'show'])
        ->name('api.v1.collections.show');

    // Tags (vocabulary shared by chronicles and entities)
    Route::get('/tags', [TagController::class, 'index'])
        ->name('api.v1.tags.index');

    // Discover ("Today" on /browse and in the atlas: spec 2026-11-20)
    Route::prefix('discover')->name('api.v1.discover.')->group(function () {
        Route::get('/on-this-day', [DiscoverController::class, 'onThisDay'])->name('on-this-day');
        Route::get('/meanwhile', [DiscoverController::class, 'meanwhile'])->name('meanwhile');
        Route::get('/quest', [DiscoverController::class, 'quest'])->name('quest');
        Route::get('/for-you', [DiscoverController::class, 'forYou'])->name('for-you');
    });

    // Reference Tables (cached)
    Route::get('/reference', [ReferenceController::class, 'index'])
        ->name('api.v1.reference.index');

    Route::get('/reference/{table}', [ReferenceController::class, 'show'])
        ->name('api.v1.reference.show');

    // ── Authenticated Write Endpoints ────────────────────────
    // Reads above are public; every write is permission-gated. The `admin` role
    // bypasses all permission checks via a Gate::before super-user rule.
    Route::middleware('auth:sanctum')->group(function () {

        Route::get('/user', fn (Request $request) => $request->user())
            ->name('api.v1.user');

        // ── The signed-in account (public SPA) ───────────────
        // Personal data: authentication is the only gate. The PWA service
        // worker never caches /api/v1/me*.
        Route::get('/me', [MeController::class, 'show'])->name('api.v1.me');

        Route::prefix('me')->name('api.v1.me.')->group(function () {
            $type = 'entity|chronicle|relationship';

            Route::get('/stars/keys', [StarController::class, 'keys'])->name('stars.keys');
            Route::get('/stars', [StarController::class, 'index'])->name('stars.index');
            Route::post('/stars', [StarController::class, 'store'])->name('stars.store');
            Route::delete('/stars/{type}/{id}', [StarController::class, 'destroy'])
                ->where('type', $type)->whereUuid('id')->name('stars.destroy');

            Route::get('/folders', [SavedFolderController::class, 'index'])->name('folders.index');
            Route::post('/folders', [SavedFolderController::class, 'store'])->name('folders.store');
            Route::patch('/folders/{folder}', [SavedFolderController::class, 'update'])
                ->whereNumber('folder')->name('folders.update');
            Route::delete('/folders/{folder}', [SavedFolderController::class, 'destroy'])
                ->whereNumber('folder')->name('folders.destroy');
            Route::put('/folders/{folder}/items/{type}/{id}', [SavedFolderController::class, 'addItem'])
                ->whereNumber('folder')->where('type', $type)->whereUuid('id')->name('folders.items.store');
            Route::delete('/folders/{folder}/items/{type}/{id}', [SavedFolderController::class, 'removeItem'])
                ->whereNumber('folder')->where('type', $type)->whereUuid('id')->name('folders.items.destroy');

            // "Talk with people": one conversation per person (spec 2026-11-19).
            Route::get('/talk', [PersonaConversationController::class, 'index'])->name('talk.index');
            Route::get('/talk/{entity}', [PersonaConversationController::class, 'show'])
                ->whereUuid('entity')->name('talk.show');
            Route::post('/talk/{entity}/messages', [PersonaConversationController::class, 'send'])
                ->whereUuid('entity')
                ->middleware('throttle:'.(int) config('persona.limits.per_minute', 12).',1')
                ->name('talk.send');
            Route::delete('/talk/{entity}', [PersonaConversationController::class, 'destroy'])
                ->whereUuid('entity')->name('talk.destroy');

            Route::get('/contributions', [ContributionController::class, 'mine'])->name('contributions.index');
            Route::post('/contributions/{contribution}/withdraw', [ContributionController::class, 'withdraw'])
                ->whereNumber('contribution')->name('contributions.withdraw');
        });

        // Text corrections from the atlas, reviewed in the admin panel.
        Route::post('/contributions', [ContributionController::class, 'store'])
            ->middleware(['permission:contributions.create', 'throttle:10,1'])
            ->name('api.v1.contributions.store');

        // Entities CRUD
        Route::middleware('permission:entities.write')->group(function () {
            Route::post('/entities', [EntityController::class, 'store'])
                ->name('api.v1.entities.store');

            Route::put('/entities/{entity}', [EntityController::class, 'update'])
                ->name('api.v1.entities.update');

            Route::delete('/entities/{entity}', [EntityController::class, 'destroy'])
                ->name('api.v1.entities.destroy');
        });

        // Geometry / geo-references + OHM feature resolution (editorial geodata tool)
        Route::middleware('permission:geometry.write')->group(function () {
            Route::post('/entities/{entity}/geography-references', [EntityGeoRefController::class, 'store'])
                ->name('api.v1.entities.geography-references.store');

            Route::delete('/entities/{entity}/geography-references/{ref}', [EntityGeoRefController::class, 'destroy'])
                ->name('api.v1.entities.geography-references.destroy');

            Route::post('/map/resolve-ohm-feature', [MapResolutionController::class, 'resolveOhmFeature'])
                ->name('api.v1.map.resolve-ohm-feature');
        });

        // Entity Relationships (write)
        Route::middleware('permission:relationships.write')->group(function () {
            Route::post('/entities/{entity}/relationships', [EntityRelationshipController::class, 'store'])
                ->name('api.v1.entities.relationships.store');

            Route::delete('/entities/{entity}/relationships/{relationship}', [EntityRelationshipController::class, 'destroy'])
                ->name('api.v1.entities.relationships.destroy');
        });

        // Sources (write)
        Route::middleware('permission:sources.write')->group(function () {
            Route::post('/sources', [SourceController::class, 'store'])
                ->name('api.v1.sources.store');
        });

        // Reference cache management
        Route::middleware('permission:reference.manage')->group(function () {
            Route::post('/reference/cache/clear', [ReferenceController::class, 'clearCache'])
                ->name('api.v1.reference.cache.clear');
        });
    });
});
