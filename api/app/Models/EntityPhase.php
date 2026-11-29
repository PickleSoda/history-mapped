<?php

declare(strict_types=1);

namespace App\Models;

use Illuminate\Database\Eloquent\Attributes\Fillable;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

/**
 * One dated chapter of an entity's life (see the entity_phases migration).
 *
 * @property string $phase_id
 * @property string $entity_id
 * @property int $start_year
 * @property int|null $end_year
 * @property string $title
 * @property string $summary
 * @property array<int, string>|null $sources
 */
#[Fillable([
    'entity_id',
    'start_year',
    'end_year',
    'title',
    'summary',
    'sources',
    'created_by',
])]
class EntityPhase extends Model
{
    protected $table = 'entity_phases';

    protected $primaryKey = 'phase_id';

    public $incrementing = false;

    protected $keyType = 'string';

    protected function casts(): array
    {
        return [
            'start_year' => 'integer',
            'end_year' => 'integer',
            'sources' => 'array',
        ];
    }

    /** @return BelongsTo<Entity, $this> */
    public function entity(): BelongsTo
    {
        return $this->belongsTo(Entity::class, 'entity_id', 'entity_id');
    }
}
