import { ExternalLink } from 'lucide-react';
import { useQueryState } from 'nuqs';
import { useId, useMemo, useRef, useState } from 'react';
import type { KeyboardEvent, PointerEvent } from 'react';
import { Section } from '@/components/atlas/page-kit';
import { useEntityEconomy } from '@/hooks';
import { useTimeState } from '@/hooks/useTimeState';
import {
  formatCompact,
  formatDollars,
  formatPeople,
  latestAtOrBefore,
  nearestIndex,
  niceTicks,
  yearTicks,
} from '@/lib/economy-chart';
import type { Point } from '@/lib/economy-chart';
import { formatYear, instantYear } from '@/lib/format';
import type { EntityEconomy } from '@/lib/schemas/economy';

/** Drawing box (SVG units; the chart scales to its column). */
const W = 640;
const H = 140;
const PAD = { top: 10, right: 12, bottom: 22, left: 44 };

interface ChartProps {
  title: string;
  points: readonly Point[];
  format: (v: number) => string;
  /** The timeline year, marked when the series covers it (none off the atlas). */
  markYear: number | null;
}

/**
 * One series over time: a 2px line in the economy accent, hairline grid,
 * a crosshair + tooltip on hover (arrow keys when focused) and a hairline at
 * the timeline year. Single series, so no legend: the title names it.
 */
function SeriesChart({ title, points, format, markYear }: ChartProps) {
  const [active, setActive] = useState<number | null>(null);
  const svgRef = useRef<SVGSVGElement>(null);
  const titleId = useId();

  const geo = useMemo(() => {
    const x0 = points[0]![0];
    const x1 = Math.max(points[points.length - 1]![0], x0 + 1);
    const yTicks = niceTicks(Math.max(...points.map((p) => p[1])));
    const yMax = yTicks[yTicks.length - 1]! || 1;
    const sx = (year: number) => PAD.left + ((year - x0) / (x1 - x0)) * (W - PAD.left - PAD.right);
    const sy = (v: number) => PAD.top + (1 - v / yMax) * (H - PAD.top - PAD.bottom);
    const path = points.map((p, i) => `${i ? 'L' : 'M'}${sx(p[0]).toFixed(1)},${sy(p[1]).toFixed(1)}`).join('');
    return { x0, x1, sx, sy, path, yTicks, xTicks: yearTicks(x0, x1) };
  }, [points]);

  const onMove = (e: PointerEvent<SVGSVGElement>) => {
    const box = svgRef.current?.getBoundingClientRect();
    if (!box || box.width === 0) return;
    const x = ((e.clientX - box.left) / box.width) * W;
    const year = geo.x0 + ((x - PAD.left) / (W - PAD.left - PAD.right)) * (geo.x1 - geo.x0);
    setActive(nearestIndex(points, year));
  };
  const onKey = (e: KeyboardEvent<SVGSVGElement>) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    e.preventDefault();
    const from = active ?? points.length - 1;
    setActive(Math.min(points.length - 1, Math.max(0, from + (e.key === 'ArrowRight' ? 1 : -1))));
  };

  const at = active !== null ? points[active] : null;
  const marked = markYear !== null && markYear >= geo.x0 && markYear <= geo.x1;
  const last = points[points.length - 1]!;

  return (
    <figure className="min-w-0">
      <figcaption id={titleId} className="mb-1 flex items-baseline justify-between gap-3 text-[12.5px]">
        <span className="font-medium">{title}</span>
        <span className="font-mono text-[11px] text-muted-foreground">
          {formatYear(last[0])}: {format(last[1])}
        </span>
      </figcaption>
      <div className="relative">
        <svg
          ref={svgRef}
          viewBox={`0 0 ${W} ${H}`}
          className="block h-auto w-full touch-none overflow-visible outline-none focus-visible:ring-2 focus-visible:ring-ring"
          role="img"
          aria-labelledby={titleId}
          tabIndex={0}
          onPointerMove={onMove}
          onPointerLeave={() => setActive(null)}
          onKeyDown={onKey}
          onBlur={() => setActive(null)}
        >
          {geo.yTicks.map((t) => (
            <g key={t}>
              <line x1={PAD.left} x2={W - PAD.right} y1={geo.sy(t)} y2={geo.sy(t)} className="stroke-border" strokeWidth={1} />
              <text x={PAD.left - 6} y={geo.sy(t)} dy="0.32em" textAnchor="end" className="fill-muted-foreground text-[10px]">
                {formatCompact(t)}
              </text>
            </g>
          ))}
          {geo.xTicks.map((t) => (
            <text key={t} x={geo.sx(t)} y={H - 6} textAnchor="middle" className="fill-muted-foreground text-[10px]">
              {t < 0 ? `${-t} BCE` : t}
            </text>
          ))}
          {marked && (
            <line
              x1={geo.sx(markYear!)}
              x2={geo.sx(markYear!)}
              y1={PAD.top}
              y2={H - PAD.bottom}
              className="stroke-muted-foreground/60"
              strokeWidth={1}
            />
          )}
          <path d={geo.path} fill="none" stroke="var(--g-economy)" strokeWidth={2} strokeLinejoin="round" strokeLinecap="round" />
          {at && (
            <g>
              <line x1={geo.sx(at[0])} x2={geo.sx(at[0])} y1={PAD.top} y2={H - PAD.bottom} className="stroke-foreground/40" strokeWidth={1} />
              <circle cx={geo.sx(at[0])} cy={geo.sy(at[1])} r={4} fill="var(--g-economy)" className="stroke-background" strokeWidth={2} />
            </g>
          )}
        </svg>
        {at && (
          <div
            role="status"
            className="pointer-events-none absolute top-0 z-10 -translate-x-1/2 rounded-md border bg-popover px-2 py-1 text-[11.5px] whitespace-nowrap text-popover-foreground shadow-sm"
            style={{ left: `${(geo.sx(at[0]) / W) * 100}%` }}
          >
            <strong className="font-semibold">{format(at[1])}</strong>{' '}
            <span className="text-muted-foreground">{formatYear(at[0])}</span>
          </div>
        )}
      </div>
    </figure>
  );
}

/** Every year of either series, for the table view. */
function tableRows(e: EntityEconomy): [number, number | undefined, number | undefined][] {
  const gdp = new Map(e.series.gdp_per_capita.points.map(([y, v]) => [y, v] as const));
  const pop = new Map(e.series.population.points.map(([y, v]) => [y, v] as const));
  return [...new Set([...gdp.keys(), ...pop.keys()])].sort((a, b) => a - b).map((y) => [y, gdp.get(y), pop.get(y)]);
}

/**
 * The entity's economy (GDP per person, population) from a statistical source:
 * two small charts over the series' years, the figures at the timeline year,
 * the territory they describe, the table view and the sources a chart of
 * these figures must cite. Nothing renders for an entity with no series.
 */
export function EconomySection({ id }: { id: string }) {
  const { data } = useEntityEconomy(id);
  const { time } = useTimeState();
  // Only a timeline year the reader set (the atlas's `t`), not the default.
  const [rawTime] = useQueryState('t');
  const [showTable, setShowTable] = useState(false);
  if (!data) return null;

  const year = rawTime ? instantYear(time) : null;
  const gdp = data.series.gdp_per_capita.points as Point[];
  const pop = data.series.population.points as Point[];
  const gdpAt = year === null ? null : latestAtOrBefore(gdp, year);
  const popAt = year === null ? null : latestAtOrBefore(pop, year);
  const territory =
    data.territory === 'present-day borders'
      ? `${data.country_name} within its present-day borders`
      : data.territory;

  return (
    <Section title="Economy">
      <p className="mb-4 text-[13px] text-muted-foreground">
        Estimates for {territory}: GDP per person in 2011 dollars, and population. They describe that
        territory in every year shown, whatever state held it then.
      </p>
      {(gdpAt || popAt) && (
        <p className="mb-4 text-[13px]">
          <span className="text-muted-foreground">Nearest estimates at or before {formatYear(year!)}: </span>
          {gdpAt && (
            <>
              <strong className="font-semibold">{formatDollars(gdpAt[1])}</strong> per person ({formatYear(gdpAt[0])})
            </>
          )}
          {gdpAt && popAt && ' · '}
          {popAt && (
            <>
              <strong className="font-semibold">{formatPeople(popAt[1])}</strong> people ({formatYear(popAt[0])})
            </>
          )}
        </p>
      )}
      <div className="grid gap-6">
        {gdp.length > 0 && <SeriesChart title="GDP per person" points={gdp} format={formatDollars} markYear={year} />}
        {pop.length > 0 && <SeriesChart title="Population" points={pop} format={formatPeople} markYear={year} />}
      </div>

      <details className="mt-4 text-[12.5px]" onToggle={(e) => setShowTable(e.currentTarget.open)}>
        <summary className="cursor-pointer text-muted-foreground hover:text-foreground">The figures as a table</summary>
        {showTable && (
          <div className="mt-2 max-h-72 overflow-auto rounded-lg border">
            <table className="w-full text-left font-mono text-[11.5px]">
              <thead className="sticky top-0 bg-muted">
                <tr>
                  <th className="px-3 py-1.5 font-medium">Year</th>
                  <th className="px-3 py-1.5 text-right font-medium">GDP per person</th>
                  <th className="px-3 py-1.5 text-right font-medium">Population</th>
                </tr>
              </thead>
              <tbody>
                {tableRows(data).map(([y, g, p]) => (
                  <tr key={y} className="border-t">
                    <td className="px-3 py-1">{formatYear(y)}</td>
                    <td className="px-3 py-1 text-right">{g !== undefined ? formatDollars(g) : '—'}</td>
                    <td className="px-3 py-1 text-right">{p !== undefined ? Math.round(p).toLocaleString('en-US') : '—'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </details>

      <details className="mt-2 text-[12.5px]">
        <summary className="cursor-pointer text-muted-foreground hover:text-foreground">
          Sources ({data.citations.length})
        </summary>
        <ul className="mt-2 space-y-1.5 text-[12px] leading-snug">
          {data.citations.map((c, i) => (
            <li key={i}>
              {c.period && <span className="mr-1.5 font-mono text-[11px] text-muted-foreground">{c.period}</span>}
              {c.text}
            </li>
          ))}
        </ul>
      </details>

      <p className="mt-3 text-[11.5px] text-muted-foreground">
        {data.source.url ? (
          <a href={data.source.url} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 underline-offset-2 hover:underline">
            {data.source.name}
            <ExternalLink size={11} aria-hidden />
          </a>
        ) : (
          data.source.name
        )}
        {data.source.citation && <> · {data.source.citation}</>}
        {data.source.licence && (
          <>
            {' · '}
            {data.source.licence_url ? (
              <a href={data.source.licence_url} target="_blank" rel="noreferrer" className="underline-offset-2 hover:underline">
                {data.source.licence}
              </a>
            ) : (
              data.source.licence
            )}
          </>
        )}
      </p>
    </Section>
  );
}
