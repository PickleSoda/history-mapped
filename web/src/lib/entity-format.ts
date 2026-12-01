/**
 * Display helpers for entity detail fields — pure, shared by the detail panel
 * and the entity page. The free-form JSON fields (`source_citations`,
 * `media_refs`, `attributes`) have no fixed schema, so these flatten whatever
 * shape arrives into rows the UI can render without trusting it.
 */
import { formatYear } from '@/lib/format';

/** snake_case → "Snake case". */
export function humanise(key: string): string {
  const s = key.replace(/[_-]+/g, ' ').trim();
  return s.charAt(0).toUpperCase() + s.slice(1);
}

/** A year (number) or raw date string → display text (strings verbatim). */
export function yearText(v: number | string | null): string | null {
  if (v == null) return null;
  return typeof v === 'number' ? formatYear(v) : v;
}

/** Extract a numeric year from a year number or a date string (null if none). */
export function numericYear(v: number | string | null): number | null {
  if (typeof v === 'number') return v;
  if (typeof v === 'string') {
    const m = v.match(/-?\d{1,6}/);
    if (m) return parseInt(m[0], 10);
  }
  return null;
}

/** Short date line: the display range, else start – end, else the era. */
export function temporalText(d: {
  temporal_display_range: string | null;
  temporal_start: number | string | null;
  temporal_end: number | string | null;
  era_label: string | null;
}): string | null {
  if (d.temporal_display_range) return d.temporal_display_range;
  const s = dateText(d.temporal_start);
  const e = dateText(d.temporal_end);
  if (s && e) return `${s} – ${e}`;
  return s ?? e ?? d.era_label ?? null;
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

/**
 * A temporal bound → readable date. Years get the era suffix ("490 BCE");
 * ISO dates read as "2 Jul 1976 CE" / "Jul 1976 CE"; anything else is shown
 * verbatim.
 */
export function dateText(v: number | string | null): string | null {
  if (v == null) return null;
  if (typeof v === 'number') return formatYear(v);
  const m = v.trim().match(/^(-?\d{1,6})(?:-(\d{2}))?(?:-(\d{2}))?$/);
  if (!m) return v;
  const year = formatYear(parseInt(m[1], 10));
  const month = m[2] ? MONTHS[parseInt(m[2], 10) - 1] : undefined;
  const day = m[3] ? parseInt(m[3], 10) : undefined;
  if (!month) return year;
  return day ? `${day} ${month} ${year}` : `${month} ${year}`;
}

/** Whole-year span between two bounds ("214 years"), or null. */
export function spanText(start: number | string | null, end: number | string | null): string | null {
  const a = numericYear(start);
  const b = numericYear(end);
  if (a == null || b == null || b < a) return null;
  const years = b - a;
  if (years === 0) return 'under a year';
  return `${years.toLocaleString()} year${years === 1 ? '' : 's'}`;
}

export interface CitationRow {
  label: string;
  value: string;
  href?: string;
}

const isUrl = (s: string) => /^https?:\/\//i.test(s);

/** Turn a citation key/value into a link where we know how to. */
function citationHref(key: string, value: string): string | undefined {
  if (isUrl(value)) return value;
  if (key === 'wikidata_id' && /^Q\d+$/.test(value)) return `https://www.wikidata.org/wiki/${value}`;
  if (key === 'ohm_feature' && /^(relation|way|node)\/\d+$/.test(value)) {
    return `https://www.openhistoricalmap.org/${value}`;
  }
  return undefined;
}

function scalar(v: unknown): string | null {
  if (v == null || v === '') return null;
  if (typeof v === 'string') return v;
  if (typeof v === 'number' || typeof v === 'boolean') return String(v);
  return JSON.stringify(v);
}

/**
 * Flatten `source_citations` into labelled rows. Objects become one row per
 * key (dropping `wikidata_id` when its URL is also present); arrays become one
 * row per item (objects read as {title|label|name, url|href}); strings are a
 * single row.
 */
export function citationRows(value: unknown): CitationRow[] {
  if (value == null) return [];
  if (typeof value === 'string') {
    return value ? [{ label: 'Source', value, href: isUrl(value) ? value : undefined }] : [];
  }
  if (Array.isArray(value)) {
    return value.flatMap((item, i): CitationRow[] => {
      if (item && typeof item === 'object' && !Array.isArray(item)) {
        const o = item as Record<string, unknown>;
        const url = scalar(o.url ?? o.href ?? o.link);
        const title = scalar(o.title ?? o.label ?? o.name ?? o.citation);
        if (!url && !title) return [{ label: `Source ${i + 1}`, value: JSON.stringify(o) }];
        return [
          {
            label: title && url ? title : `Source ${i + 1}`,
            value: url ?? (title as string),
            href: url && isUrl(url) ? url : undefined,
          },
        ];
      }
      const s = scalar(item);
      return s ? [{ label: `Source ${i + 1}`, value: s, href: isUrl(s) ? s : undefined }] : [];
    });
  }
  if (typeof value === 'object') {
    const o = value as Record<string, unknown>;
    return Object.entries(o).flatMap(([key, v]): CitationRow[] => {
      if (key === 'wikidata_id' && o.wikidata_url) return [];
      const s = scalar(v);
      if (s == null) return [];
      return [{ label: humanise(key), value: s, href: citationHref(key, s) }];
    });
  }
  const s = scalar(value);
  return s ? [{ label: 'Source', value: s }] : [];
}

/** Who made a linked image and under which license. Shown wherever the
 *  image is: we link to Wikimedia rather than copy, and the license asks
 *  for the credit. */
export interface MediaCredit {
  author: string | null;
  license: string | null;
  licenseUrl: string | null;
  /** The file's description page (e.g. on Wikimedia Commons). */
  pageUrl: string | null;
}

export interface MediaItem {
  url: string;
  caption: string | null;
  isImage: boolean;
  /** What a picture shows: image, flag, coat_of_arms, seal, logo, map or plan. */
  kind?: string;
  credit?: MediaCredit;
}

const IMAGE_EXT = /\.(png|jpe?g|gif|webp|avif|svg)(\?.*)?$/i;

/** Flatten `media_refs` (a URL, a list of URLs, or {url, caption, type}
 *  objects, optionally with author/license/page_url) into renderable items.
 *  Non-URL junk is skipped. */
export function mediaItems(value: unknown): MediaItem[] {
  const one = (v: unknown): MediaItem | null => {
    if (typeof v === 'string') {
      return isUrl(v) ? { url: v, caption: null, isImage: IMAGE_EXT.test(v) } : null;
    }
    if (v && typeof v === 'object' && !Array.isArray(v)) {
      const o = v as Record<string, unknown>;
      const url = scalar(o.url ?? o.src ?? o.href);
      if (!url || !isUrl(url)) return null;
      const type = scalar(o.type ?? o.kind ?? o.media_type);
      const item: MediaItem = {
        url,
        caption: scalar(o.caption ?? o.title ?? o.alt ?? o.description),
        isImage: (type != null && /image|photo/i.test(type)) || IMAGE_EXT.test(url),
      };
      const kind = scalar(o.kind);
      if (kind) item.kind = kind;
      const pageUrl = scalar(o.page_url);
      const credit: MediaCredit = {
        author: scalar(o.author),
        license: scalar(o.license),
        licenseUrl: scalar(o.license_url),
        pageUrl: pageUrl && isUrl(pageUrl) ? pageUrl : null,
      };
      if (credit.author || credit.license || credit.pageUrl) item.credit = credit;
      return item;
    }
    return null;
  };
  const list = Array.isArray(value) ? value : value == null ? [] : [value];
  return list.map(one).filter((m): m is MediaItem => m !== null);
}

/** The image to lead with: the first picture in `media_refs`. */
export function primaryImage(value: unknown): MediaItem | null {
  return mediaItems(value).find((m) => m.isImage) ?? null;
}

const MEDIA_KIND_LABELS: Record<string, string> = {
  flag: 'Flag',
  coat_of_arms: 'Coat of arms',
  seal: 'Seal',
  logo: 'Logo',
  map: 'Map',
  plan: 'Plan',
};

/** "Flag", "Map"…; null for a plain picture. */
export function mediaKindLabel(kind: string | undefined): string | null {
  return (kind && MEDIA_KIND_LABELS[kind]) ?? null;
}

/** Flags, arms, seals and logos: shown whole and small, never cropped. */
export function isEmblem(kind: string | undefined): boolean {
  return kind === 'flag' || kind === 'coat_of_arms' || kind === 'seal' || kind === 'logo';
}

/** Where a credited image is hosted, for the "via …" part of a credit. */
export function mediaHost(credit: MediaCredit | undefined, url: string): string {
  const host = new URL(credit?.pageUrl ?? url).hostname;
  return /(^|\.)wikimedia\.org$/.test(host) ? 'Wikimedia Commons' : host.replace(/^www\./, '');
}

/** Attribute keys already shown elsewhere on the page (or internal). */
const ATTRIBUTE_SKIP = new Set([
  'date_raw',
  'temporal_display_range',
  'era_label',
  'confidence_notes',
  'validation_flags',
  'media_refs',
  'entity_color',
]);

/** A Wikidata item an attribute names, e.g. a birth place. The page shows
 *  its label and links it in the app when an atlas entity holds the QID,
 *  else out to Wikidata. `label` may be empty (the page then shows the atlas
 *  entity's name, or the QID). */
export interface AttributeRef {
  qid: string;
  label: string;
}

/** A piece of an attribute value: text, or a reference to link. */
export type AttributePart = string | AttributeRef;

/** One value of an attribute, as inline pieces:
 *  `['Trade hub (200 BCE – 476 CE)']`, `[{qid: 'Q216', label: 'Vilnius'}]`. */
export type AttributeItem = AttributePart[];

export interface AttributeRow {
  key: string;
  label: string;
  /** The values, in order; a list attribute has several. */
  items: AttributeItem[];
  /** How several items read: a list ("a, b"), or alternatives ("a or b"):
   *  two recorded birth dates are not both true. */
  join: 'list' | 'or';
  /** `lines`: the items are records of several fields, one per line;
   *  `inline`: they run on. */
  layout: 'inline' | 'lines';
}

/** Wikidata's "unknown value" (a blank node), e.g. an unrecorded birth place. */
const WIKIDATA_UNKNOWN = /^https?:\/\/www\.wikidata\.org\/\.well-known\/genid\//;
const QID = /^Q\d+$/;
const WIKIDATA_TIME = /^([+-]?)(\d{1,6})-(\d{2})-(\d{2})T\d{2}:\d{2}:\d{2}Z$/;
const PLAIN_DATE = /^-?\d{1,6}(?:-\d{2}){0,2}$/;
/** Keys whose strings are dates ("birth_date": "1874-07-14"). */
const DATE_KEY = /(^|_)date$/;
/** Keys whose numbers are years ("start": -200). */
const YEAR_KEY = /^(start|end|year|date|from|to|since|until)$|_(date|year)$/;
/** Keys whose digit strings are counts ("population_estimates": "25051"). */
const COUNT_KEY = /population|count|size/;
/** snake_case identifiers ("pitched_battle"), shown as words, in lower case
 *  like the Wikidata labels beside them ("pitched battle"). */
const IDENTIFIER = /^[a-z]+(?:_[a-z0-9]+)+$/;
/** Record fields that name the item, shown first. */
const LEAD_KEYS = ['label', 'name', 'title', 'role', 'type'];
/** Record fields that bound a span. */
const SPAN_KEYS: [string, string][] = [
  ['start', 'end'],
  ['from', 'to'],
];

/**
 * A Wikidata timestamp ("1931-02-23T00:00:00Z") as a date in the app's style
 * ("23 Feb 1931 CE"); null when `s` is not one.
 *
 * Wikidata timestamps number years astronomically (0000 is 1 BCE, -0043 is
 * 44 BCE) where the atlas has no year 0, so BCE years move back by one. The
 * precision is not stored: a year is written as 1 January and a month as its
 * 1st (as BuildAnniversariesAction reads them), so 1 January reads as the
 * year and the 1st of another month as the month; neither invents a day.
 */
export function wikidataTimeText(s: string): string | null {
  const m = s.trim().match(WIKIDATA_TIME);
  if (!m) return null;
  const astronomical = parseInt(m[2], 10) * (m[1] === '-' ? -1 : 1);
  const year = astronomical <= 0 ? astronomical - 1 : astronomical;
  const [, , , month, day] = m;
  if (day === '01' || day === '00') {
    return dateText(month === '01' || month === '00' ? year : `${year}-${month}`);
  }
  return dateText(`${year}-${month}-${day}`);
}

/** A scalar as display text, read in the light of its key; null for nothing
 *  and for Wikidata's "unknown value". */
function scalarText(key: string, v: unknown): string | null {
  if (v == null || v === '') return null;
  if (typeof v === 'boolean') return v ? 'Yes' : 'No';
  if (typeof v === 'number') {
    return YEAR_KEY.test(key) && Number.isInteger(v) ? formatYear(v) : v.toLocaleString();
  }
  if (typeof v !== 'string') return null;
  const s = v.trim();
  if (!s || WIKIDATA_UNKNOWN.test(s)) return null;
  const time = wikidataTimeText(s);
  if (time) return time;
  if ((DATE_KEY.test(key) || YEAR_KEY.test(key)) && PLAIN_DATE.test(s)) return dateText(s);
  if (COUNT_KEY.test(key) && /^\d+(\.\d+)?$/.test(s)) return Number(s).toLocaleString();
  if (IDENTIFIER.test(s)) return s.replace(/_/g, ' ');
  return s;
}

const isRecord = (v: unknown): v is Record<string, unknown> =>
  v != null && typeof v === 'object' && !Array.isArray(v);

/** A field of a record inline: "metal: silver", "side a (killed: 10,000)". */
const fieldText = (key: string, v: unknown, text: string): string => {
  const name = humanise(key).toLowerCase();
  return isRecord(v) ? `${name} (${text})` : `${name}: ${text}`;
};

/** A `{label, wikidata_id}` reference; a QID-less one is a plain value. */
function isWikidataRef(o: Record<string, unknown>): boolean {
  return 'wikidata_id' in o && Object.keys(o).every((k) => k === 'label' || k === 'wikidata_id');
}

/** Any value as compact text, the last resort: no braces, no quotes. */
function plainText(key: string, v: unknown): string | null {
  if (Array.isArray(v)) {
    const parts = v.map((x) => plainText(key, x)).filter((x): x is string => !!x);
    return parts.length ? parts.join(', ') : null;
  }
  if (isRecord(v)) {
    if (isWikidataRef(v)) {
      const qid = typeof v.wikidata_id === 'string' && QID.test(v.wikidata_id) ? v.wikidata_id : null;
      return scalarText(key, v.label) ?? qid;
    }
    const parts = Object.entries(v).flatMap(([k, x]) => {
      const t = plainText(k, x);
      return t ? [fieldText(k, x, t)] : [];
    });
    return parts.length ? parts.join(', ') : null;
  }
  return scalarText(key, v);
}

/** A reference, a plain value, or null for nothing / "unknown value". */
function refOrText(key: string, v: unknown): AttributePart | null {
  if (isRecord(v) && isWikidataRef(v)) {
    const qid = v.wikidata_id;
    if (typeof qid === 'string' && QID.test(qid)) {
      const label = typeof v.label === 'string' && !WIKIDATA_UNKNOWN.test(v.label) ? v.label.trim() : '';
      return { qid, label };
    }
    // No QID: the label is the value itself (a date, a population figure).
    return scalarText(key, v.label);
  }
  return plainText(key, v);
}

/**
 * A record (a list item of several fields) as inline pieces: what names it
 * (label, name, role…) and any references first, then its span or year and
 * the remaining fields in brackets: `{role: 'trade_hub', start: -200, end:
 * 476}` → "Trade hub (200 BCE – 476 CE)".
 */
function recordItem(o: Record<string, unknown>): AttributeItem {
  const used = new Set<string>();
  const lead: AttributePart[] = [];
  // `{label, wikidata_id, …}`: the item is itself a reference, with extras.
  if (typeof o.wikidata_id === 'string' && QID.test(o.wikidata_id)) {
    const named = LEAD_KEYS.find((k) => typeof o[k] === 'string' && !WIKIDATA_UNKNOWN.test(o[k] as string));
    lead.push({ qid: o.wikidata_id, label: named ? (o[named] as string).trim() : '' });
    used.add('wikidata_id');
    if (named) used.add(named);
  }
  for (const k of LEAD_KEYS) {
    if (used.has(k)) continue;
    if (!(k in o)) continue;
    const part = refOrText(k, o[k]);
    used.add(k);
    if (part) lead.push(part);
  }
  for (const [k, v] of Object.entries(o)) {
    if (used.has(k)) continue;
    const isRef =
      (isRecord(v) && isWikidataRef(v)) ||
      (typeof v === 'string' && QID.test(v) && (k === 'wikidata_id' || k.endsWith('_id')));
    if (!isRef) continue;
    used.add(k);
    const part = typeof v === 'string' ? { qid: v, label: '' } : refOrText(k, v);
    if (part) lead.push(part);
  }
  const details: string[] = [];
  for (const [a, b] of SPAN_KEYS) {
    if (!(a in o) && !(b in o)) continue;
    used.add(a).add(b);
    const from = scalarText(a, o[a]);
    const to = scalarText(b, o[b]);
    if (from && to) details.push(from === to ? from : `${from} – ${to}`);
    else if (from) details.push(`from ${from}`);
    else if (to) details.push(`until ${to}`);
  }
  for (const [k, v] of Object.entries(o)) {
    if (used.has(k)) continue;
    const t = plainText(k, v);
    if (!t) continue;
    // A year speaks for itself; other fields say what they are.
    details.push(YEAR_KEY.test(k) && !isRecord(v) ? t : fieldText(k, v, t));
  }
  if (lead.length === 0) return details.length ? [details.join(', ')] : [];
  const item: AttributeItem = [];
  lead.forEach((part, i) => {
    if (i > 0) item.push(', ');
    item.push(part);
  });
  if (details.length) item.push(` (${details.join(', ')})`);
  return item;
}

/** One value (a list element, or the whole attribute) as an item; null for
 *  nothing and for "unknown value". */
function attributeItem(key: string, v: unknown): { item: AttributeItem; record: boolean } | null {
  if (isRecord(v) && !isWikidataRef(v)) {
    const item = recordItem(v);
    return item.length ? { item, record: true } : null;
  }
  const part = refOrText(key, v);
  return part ? { item: [part], record: false } : null;
}

const isUnknown = (v: unknown): boolean =>
  (typeof v === 'string' && WIKIDATA_UNKNOWN.test(v)) ||
  (isRecord(v) && isWikidataRef(v) && typeof v.label === 'string' && WIKIDATA_UNKNOWN.test(v.label));

/**
 * The entity's `attributes` as label/value rows, minus the keys the page
 * already shows. Values come out as items to render, never as JSON:
 * Wikidata references (`{label, wikidata_id}`, alone or listed) as refs to
 * link; Wikidata timestamps and `*_date` strings as dates; years in records
 * with `formatYear`; snake_case identifiers as words; booleans Yes/No;
 * records as "Lead (span, field: value)"; Wikidata's "unknown value" as
 * "Unknown" (dropped from a list that has known values). A key ending in
 * `_id` that holds references loses the "id": "Birth place".
 */
export function attributeRows(attrs: Record<string, unknown>): AttributeRow[] {
  return Object.entries(attrs).flatMap(([key, v]): AttributeRow[] => {
    // `_`-prefixed keys are pipeline/admin bookkeeping.
    if (ATTRIBUTE_SKIP.has(key) || key.startsWith('_') || v == null || v === '') return [];
    const values = Array.isArray(v) ? v : [v];
    const seen = new Set<string>();
    let records = 0;
    const items: AttributeItem[] = [];
    for (const x of values) {
      const one = attributeItem(key, x);
      if (!one) continue;
      const id = JSON.stringify(one.item);
      if (seen.has(id)) continue;
      seen.add(id);
      if (one.record) records++;
      items.push(one.item);
    }
    const unknown = values.some(isUnknown);
    if (items.length === 0) {
      if (!unknown) return [];
      items.push(['Unknown']);
    }
    const refs = unknown || items.some((item) => item.some((p) => typeof p !== 'string'));
    const label = humanise(refs && key.endsWith('_id') ? key.slice(0, -3) : key);
    return [
      {
        key,
        label,
        items,
        join: DATE_KEY.test(key) ? 'or' : 'list',
        layout: records > 0 && items.length > 1 ? 'lines' : 'inline',
      },
    ];
  });
}
