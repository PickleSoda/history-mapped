<?php

declare(strict_types=1);

namespace App\Http\Api\V1\Requests;

use Illuminate\Foundation\Http\FormRequest;

/**
 * GET /api/v1/entities/{entity}/relationships
 *
 * With no parameters: every relationship (the entity page). With `limit`
 * (and optionally a `start`..`end` year window): the ranked slice the atlas
 * sidebar shows, plus `meta.total` and `meta.in_window`.
 */
class ListEntityRelationshipsRequest extends FormRequest
{
    public const MAX_LIMIT = 50;

    public function authorize(): bool
    {
        return true;
    }

    /**
     * @return array<string, mixed>
     */
    public function rules(): array
    {
        return [
            'start' => ['nullable', 'integer', 'required_with:end'],
            'end' => ['nullable', 'integer', 'required_with:start'],
            'limit' => ['nullable', 'integer', 'min:1', 'max:'.self::MAX_LIMIT],
        ];
    }

    public function ranked(): bool
    {
        return $this->filled('limit') || $this->filled('start');
    }
}
