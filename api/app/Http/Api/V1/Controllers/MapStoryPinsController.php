<?php

declare(strict_types=1);

namespace App\Http\Api\V1\Controllers;

use App\Actions\MapStory\ListMapStoryPinsAction;
use App\Http\Controllers\Controller;
use Illuminate\Http\Request;
use Illuminate\Http\Response;

class MapStoryPinsController extends Controller
{
    /**
     * GET /api/v1/map-stories/pins
     *
     * Every map story's kind, title, years and home point, for the story
     * pins on the plain atlas. ETag-cached; it changes only on a sync.
     */
    public function __invoke(Request $request, ListMapStoryPinsAction $action): Response
    {
        $response = new Response('', 200, ['Content-Type' => 'application/json', 'Cache-Control' => 'public, max-age=300']);
        $response->setEtag($action->etag());
        if ($response->isNotModified($request)) {
            return $response;
        }

        return $response->setContent((string) json_encode(['data' => $action()], JSON_UNESCAPED_UNICODE));
    }
}
