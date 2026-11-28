import type { FilterSpecification, Map as MapLibreMap } from 'maplibre-gl';
import { normalizeOhmDate, toOhmDate } from '@/lib/ohm-date';

export type DateRange = {
    startISODate: string;
    endISODate: string;
    startDecimalDate: number;
    endDecimalDate: number;
};

export type OhmDateFilterInput =
    | Date
    | string
    | null
    | {
          start?: Date | string | null;
          end?: Date | string | null;
      };

type ApplyOptions = {
    includeUndated?: boolean;
};

/**
 * Each layer's own filter, before any date filter was layered on. Keyed by the
 * map's Style instance: a basemap switch (`setStyle`) builds a new Style, so
 * the new layers get a fresh cache instead of another style's filters under
 * the same layer id.
 */
const originalLayerFilters = new WeakMap<
    MapLibreMap['style'],
    Map<string, FilterSpecification | null>
>();

/**
 * Only layers backed by the time-aware `ohm` vector source carry
 * start/end-date attributes. Styles like woodblock also include timeless
 * sources (`ne` Natural Earth, `osm_land` coastlines) — date-filtering those
 * silently erases their features (e.g. all land polygons) after load.
 */
function isTimeAwareLayer(layer: object): boolean {
    return (
        'source-layer' in layer &&
        'source' in layer &&
        (layer as { source?: string }).source === 'ohm'
    );
}

function getOriginalFilters(
    map: MapLibreMap,
): Map<string, FilterSpecification | null> {
    let filters = originalLayerFilters.get(map.style);

    if (!filters) {
        filters = new Map<string, FilterSpecification | null>();
        originalLayerFilters.set(map.style, filters);
    }

    for (const layer of map.getStyle().layers ?? []) {
        if (!isTimeAwareLayer(layer)) {
            continue;
        }

        if (!filters.has(layer.id)) {
            filters.set(
                layer.id,
                (map.getFilter(layer.id) as
                    | FilterSpecification
                    | null
                    | undefined) ?? null,
            );
        }
    }

    return filters;
}

function dateFromUTC(year: number, month: number, day: number): Date {
    const date = new Date(Date.UTC(year, month, day));
    date.setUTCFullYear(year);

    return date;
}

/**
 * A bare year of five or more digits (the timeline reaches 3 million BCE, past
 * what a JS Date holds): the whole year, by arithmetic.
 */
function deepYearRange(isoDate: string): DateRange | null {
    const match = /^(-?)(\d{5,7})$/.exec(isoDate);
    if (!match) {
        return null;
    }
    const year = Number(match[2]) * (match[1] ? -1 : 1);

    return {
        startISODate: `${isoDate}-01-01`,
        endISODate: `${year + 1}-01-01`,
        startDecimalDate: year,
        endDecimalDate: year + 1,
    };
}

function dateRangeFromISODate(isoDate: string): DateRange | null {
    const deep = deepYearRange(isoDate);
    if (deep) {
        return deep;
    }

    if (!isoDate || !/^-?\d{1,4}(?:-\d\d){0,2}$/.test(isoDate)) {
        return null;
    }

    const ymd = isoDate.split('-');
    const isBCE = ymd[0] === '';

    if (isBCE) {
        ymd.shift();
        ymd[0] = String(Number(ymd[0]) * -1);
    }

    const startYear = Number(ymd[0]);
    let endYear = Number(ymd[0]);

    let startMonth = 0;
    let endMonth = 0;

    if (ymd[1]) {
        startMonth = Number(ymd[1]) - 1;
        endMonth = Number(ymd[1]) - 1;
    } else {
        endYear += 1;
    }

    let startDay = 1;
    let endDay = 1;

    if (ymd[2]) {
        startDay = Number(ymd[2]);
        endDay = Number(ymd[2]);
    } else if (ymd[1]) {
        endMonth += 1;
    }

    const startDate = dateFromUTC(startYear, startMonth, startDay);
    const endDate = dateFromUTC(endYear, endMonth, endDay);

    if (Number.isNaN(startDate.getTime()) || Number.isNaN(endDate.getTime())) {
        return null;
    }

    return {
        startISODate: startDate.toISOString().split('T')[0]!,
        endISODate: endDate.toISOString().split('T')[0]!,
        startDecimalDate: toDecimalYear(startDate),
        endDecimalDate: toDecimalYear(endDate),
    };
}

function dateRangeFromDate(date: Date | string | null): DateRange | null {
    if (typeof date === 'string') {
        return dateRangeFromISODate(date);
    }

    if (date instanceof Date && !Number.isNaN(date.getTime())) {
        const isoDate = date.toISOString().split('T')[0]!;

        return {
            startISODate: isoDate,
            endISODate: isoDate,
            startDecimalDate: toDecimalYear(date),
            endDecimalDate: toDecimalYear(date),
        };
    }

    return null;
}

function toDecimalYear(date: Date): number {
    const year = date.getUTCFullYear();
    // Not Date.UTC(year, 0, 1): it reads years 0–99 as 1900–1999.
    const startOfYear = dateFromUTC(year, 0, 1).getTime();
    const startOfNextYear = dateFromUTC(year + 1, 0, 1).getTime();
    const elapsedMs = date.getTime() - startOfYear;
    const yearLengthMs = startOfNextYear - startOfYear;

    if (yearLengthMs <= 0) {
        return year;
    }

    return year + elapsedMs / yearLengthMs;
}

function normalizeDateInput(
    value: Date | string | null | undefined,
): Date | string | null {
    if (typeof value === 'string') {
        return normalizeOhmDate(value);
    }

    if (value instanceof Date) {
        return value;
    }

    return null;
}

function dateRangeFromInput(input: OhmDateFilterInput): DateRange | null {
    if (input && typeof input === 'object' && !(input instanceof Date)) {
        const rangeInput = input as {
            start?: Date | string | null;
            end?: Date | string | null;
        };
        const startRange = dateRangeFromDate(
            normalizeDateInput(rangeInput.start),
        );
        const endRange = dateRangeFromDate(normalizeDateInput(rangeInput.end));

        if (startRange && endRange) {
            return {
                startISODate: startRange.startISODate,
                endISODate: endRange.endISODate,
                startDecimalDate: startRange.startDecimalDate,
                endDecimalDate: endRange.endDecimalDate,
            };
        }

        return startRange ?? endRange ?? null;
    }

    return dateRangeFromDate(normalizeDateInput(input));
}

/**
 * The ISO and decimal-year bounds of a date, read as written (no conversion),
 * for filtering our own tiles: their decimal dates use our numbering. A
 * year-only date spans the whole year; `null` or an invalid date yields `null`.
 */
export function ohmDateRange(input: OhmDateFilterInput): DateRange | null {
    return dateRangeFromInput(input);
}

/**
 * A filter input of ours (historical years) in OHM's numbering; see
 * toOhmDate. A Date is a real instant already, so it passes through.
 */
function toOhmInput(input: OhmDateFilterInput): OhmDateFilterInput {
    const convert = (value: Date | string | null | undefined) =>
        typeof value === 'string' ? toOhmDate(value) : value;

    if (input && typeof input === 'object' && !(input instanceof Date)) {
        return { start: convert(input.start), end: convert(input.end) };
    }

    return convert(input) ?? null;
}

function isLegacyFilter(filter: unknown): boolean {
    if (!Array.isArray(filter) || filter.length < 2) {
        return false;
    }

    const args = filter.slice(1);

    switch (filter[0]) {
        case '!has':
        case '!in':
        case 'none':
            return true;
        case 'has':
            return args[0] === '$id' || args[0] === '$type';
        case 'in':
            return (
                args.length > 2 ||
                args[0] === '$id' ||
                args[0] === '$type' ||
                typeof args[1] === 'number' ||
                typeof args[1] === 'boolean' ||
                (typeof args[0] === 'string' && typeof args[1] === 'string')
            );
        case '==':
        case '!=':
        case '>':
        case '>=':
        case '<':
        case '<=':
            return typeof args[0] === 'string' && !Array.isArray(args[1]);
        case 'all':
        case 'any':
            return args.some(isLegacyFilter);
        default:
            return false;
    }
}

function buildLegacyDateFilter(
    dateRange: DateRange,
    originalFilter: FilterSpecification | null,
    includeUndated: boolean,
): FilterSpecification {
    const dateFilter: unknown[] = [
        'all',
        [
            'any',
            [
                'all',
                ['has', 'start_date'],
                ['<', 'start_date', dateRange.endISODate],
            ],
            ['all', ['!has', 'start_date']],
        ],
        [
            'any',
            [
                'all',
                ['has', 'end_date'],
                ['>=', 'end_date', dateRange.startISODate],
            ],
            ['all', ['!has', 'end_date']],
        ],
    ];

    if (!includeUndated) {
        dateFilter.splice(1, 0, [
            'any',
            ['has', 'start_date'],
            ['has', 'end_date'],
        ]);
    }

    if (originalFilter) {
        dateFilter.push(originalFilter);
    }

    return dateFilter as FilterSpecification;
}

function buildExpressionDateFilter(
    dateRange: DateRange,
    originalFilter: FilterSpecification | null,
    includeUndated: boolean,
): FilterSpecification {
    const startDec = dateRange.startDecimalDate;
    const endDec = dateRange.endDecimalDate;

    const dateFilter: unknown[] = [
        'all',
        [
            'any',
            [
                'all',
                ['has', 'start_decdate'],
                ['<', ['to-number', ['get', 'start_decdate']], endDec],
            ],
            [
                'all',
                ['!', ['has', 'start_decdate']],
                ['has', 'start_date'],
                ['<', ['get', 'start_date'], dateRange.endISODate],
            ],
            ['all', ['!', ['has', 'start_date']]],
        ],
        [
            'any',
            [
                'all',
                ['has', 'end_decdate'],
                ['>=', ['to-number', ['get', 'end_decdate']], startDec],
            ],
            [
                'all',
                ['!', ['has', 'end_decdate']],
                ['has', 'end_date'],
                ['>=', ['get', 'end_date'], dateRange.startISODate],
            ],
            ['all', ['!', ['has', 'end_date']]],
        ],
    ];

    if (!includeUndated) {
        dateFilter.splice(1, 0, [
            'any',
            ['has', 'start_date'],
            ['has', 'end_date'],
        ]);
    }

    if (originalFilter) {
        dateFilter.push(originalFilter);
    }

    return dateFilter as FilterSpecification;
}

/**
 * The date filter applyOhmLayerDateFilter gives the basemap's layers, for a
 * layer of our own on OHM tiles: features current at `date` (ours; converted
 * to OHM's numbering), combined with `base`. Null when the date can't be read.
 */
export function ohmDateFilter(
    date: OhmDateFilterInput,
    base: FilterSpecification | null,
    options?: ApplyOptions,
): FilterSpecification | null {
    const dateRange = dateRangeFromInput(toOhmInput(date));

    return dateRange
        ? buildExpressionDateFilter(
              dateRange,
              base,
              options?.includeUndated ?? false,
          )
        : null;
}

/**
 * Show the OHM basemap as it stood at `date`, a date of ours (historical
 * years), converted to OHM's numbering here. `null` clears the filter.
 */
export function applyOhmLayerDateFilter(
    map: MapLibreMap,
    date: OhmDateFilterInput,
    options?: ApplyOptions,
): void {
    const includeUndated = options?.includeUndated ?? false;
    const dateRange = dateRangeFromInput(toOhmInput(date));
    const filters = getOriginalFilters(map);

    for (const layer of map.getStyle().layers ?? []) {
        if (!isTimeAwareLayer(layer)) {
            continue;
        }

        const originalFilter = filters.get(layer.id) ?? null;

        if (!dateRange) {
            map.setFilter(layer.id, originalFilter);
            continue;
        }

        const nextFilter = isLegacyFilter(originalFilter)
            ? buildLegacyDateFilter(dateRange, originalFilter, includeUndated)
            : buildExpressionDateFilter(
                  dateRange,
                  originalFilter,
                  includeUndated,
              );

        map.setFilter(layer.id, nextFilter);
    }
}
