<?php

declare(strict_types=1);

namespace App\Support;

use App\Enums\EntityType;
use App\Models\Contribution;
use App\Models\Entity;

/**
 * A `fact_edit` contribution: a correction to an entity's facts rather than its prose, held until a
 * moderator approves it (ApproveFactEditAction). Its payload:
 *
 *   name        the entity's name when proposed
 *   changes     the proposed values, any of start_year, end_year (signed years, no year 0),
 *               entity_type, point {lon, lat}
 *   before      the same fields as they were when proposed, to tell whether the record changed since
 *   sources     [{title, url}], at least one
 */
final class FactEditProposal
{
    public const FIELDS = ['start_year', 'end_year', 'entity_type', 'point'];

    public const LABELS = ['start_year' => 'Start year', 'end_year' => 'End year', 'entity_type' => 'Type', 'point' => 'Map point'];

    /**
     * The entity's current values of the correctable facts.
     *
     * @return array{start_year: int|null, end_year: int|null, entity_type: string|null, point: array{lon: float, lat: float}|null}
     */
    public static function current(Entity $entity): array
    {
        $entity->loadMissing(['primaryTemporalRange', 'primaryLocation']);
        $range = $entity->primaryTemporalRange;
        $geom = $entity->primaryLocation?->geom;
        $coordinates = is_array($geom) && ($geom['type'] ?? null) === 'Point' ? ($geom['coordinates'] ?? null) : null;

        return [
            'start_year' => $range?->start_year,
            'end_year' => $range?->end_year,
            'entity_type' => $entity->entity_type?->value,
            'point' => is_array($coordinates) && count($coordinates) >= 2
                ? ['lon' => round((float) $coordinates[0], 5), 'lat' => round((float) $coordinates[1], 5)]
                : null,
        ];
    }

    /** Whether any field the proposal changes differs now from what it was when proposed. */
    public static function isStale(Contribution $c): bool
    {
        $entity = $c->target_id === null ? null : Entity::query()->find($c->target_id);
        if ($entity === null) {
            return true;
        }
        $now = self::current($entity);
        $before = $c->payload['before'] ?? [];
        foreach (array_keys($c->payload['changes'] ?? []) as $field) {
            if (self::show($now[$field] ?? null) !== self::show($before[$field] ?? null)) {
                return true;
            }
        }

        return false;
    }

    /**
     * One row per changed field: as proposed against, as it is now (null when unchanged since), proposed.
     *
     * @return list<array{field: string, label: string, before: string, now: string|null, after: string}>
     */
    public static function rows(Contribution $c, ?Entity $entity = null): array
    {
        $now = $entity === null ? null : self::current($entity);
        $rows = [];
        foreach (self::ordered($c->payload['changes'] ?? []) as $field => $value) {
            $before = self::show($c->payload['before'][$field] ?? null);
            $current = $now === null ? null : self::show($now[$field] ?? null);
            $rows[] = [
                'field' => (string) $field,
                'label' => self::LABELS[$field] ?? (string) $field,
                'before' => $before,
                'now' => $current === $before ? null : $current,
                'after' => self::show($value),
            ];
        }

        return $rows;
    }

    public static function summary(Contribution $c): string
    {
        $p = $c->payload ?? [];
        $parts = [];
        foreach (self::ordered($p['changes'] ?? []) as $field => $value) {
            $parts[] = (self::LABELS[$field] ?? $field).' '.self::show($p['before'][$field] ?? null).' → '.self::show($value);
        }

        return 'Fact correction: '.($p['name'] ?? '?').': '.implode('; ', $parts);
    }

    /**
     * The changes in FIELDS order (jsonb stores object keys shortest first).
     *
     * @param  array<string, mixed>  $changes
     * @return array<string, mixed>
     */
    private static function ordered(array $changes): array
    {
        return array_replace(array_intersect_key(array_flip(self::FIELDS), $changes), $changes);
    }

    /** A value as text: a signed year as "1910" / "44 BC", a type by its label, a point as "lon, lat". */
    public static function show(mixed $value): string
    {
        return match (true) {
            $value === null => '—',
            is_int($value) => $value < 0 ? abs($value).' BC' : (string) $value,
            is_array($value) => sprintf('%.5f, %.5f', (float) ($value['lon'] ?? 0), (float) ($value['lat'] ?? 0)),
            is_string($value) && EntityType::tryFrom($value) !== null => str_replace('_', ' ', $value),
            default => (string) $value,
        };
    }
}
