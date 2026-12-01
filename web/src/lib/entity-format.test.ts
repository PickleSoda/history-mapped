import { describe, expect, it } from 'vitest';
import {
  attributeRows,
  citationRows,
  dateText,
  humanise,
  isEmblem,
  mediaHost,
  mediaItems,
  numericYear,
  primaryImage,
  spanText,
  temporalText,
  wikidataTimeText,
} from './entity-format';

describe('dates', () => {
  it('formats years, ISO dates and passes anything else through', () => {
    expect(dateText(-490)).toBe('490 BCE');
    expect(dateText('1969')).toBe('1969 CE');
    expect(dateText('1976-07-02')).toBe('2 Jul 1976 CE');
    expect(dateText('1976-07')).toBe('Jul 1976 CE');
    expect(dateText('-0044-03-15')).toBe('15 Mar 44 BCE');
    expect(dateText('c. 500 BC')).toBe('c. 500 BC');
    expect(dateText(null)).toBeNull();
  });

  it('spans whole years between two bounds', () => {
    expect(spanText('1969', '1976-07-02')).toBe('7 years');
    expect(spanText(-509, -27)).toBe('482 years');
    expect(spanText(10, 10)).toBe('under a year');
    expect(spanText(10, null)).toBeNull();
    expect(numericYear('-0044-03-15')).toBe(-44);
  });

  it('builds the short date line, preferring the display range', () => {
    const d = { temporal_display_range: null, era_label: 'Antiquity' };
    expect(temporalText({ ...d, temporal_start: '-0509', temporal_end: '-0027-01-16' })).toBe(
      '509 BCE – 16 Jan 27 BCE',
    );
    expect(temporalText({ ...d, temporal_start: null, temporal_end: null })).toBe('Antiquity');
    expect(
      temporalText({ ...d, temporal_display_range: 'c. 500 BC', temporal_start: 1, temporal_end: 2 }),
    ).toBe('c. 500 BC');
  });

  it('humanises keys', () => {
    expect(humanise('transcript_run')).toBe('Transcript run');
  });
});

describe('citationRows', () => {
  it('reads the pipeline citation object, linking what it can', () => {
    const rows = citationRows({
      confidence: 1,
      created_by: 'historical-agent-pipeline',
      ohm_feature: 'relation/2745245',
      wikidata_id: 'Q1072362',
      wikidata_url: 'https://www.wikidata.org/wiki/Q1072362',
      empty: null,
    });
    expect(rows).toEqual([
      { label: 'Confidence', value: '1', href: undefined },
      { label: 'Created by', value: 'historical-agent-pipeline', href: undefined },
      {
        label: 'Ohm feature',
        value: 'relation/2745245',
        href: 'https://www.openhistoricalmap.org/relation/2745245',
      },
      {
        label: 'Wikidata url',
        value: 'https://www.wikidata.org/wiki/Q1072362',
        href: 'https://www.wikidata.org/wiki/Q1072362',
      },
    ]);
  });

  it('links a bare wikidata id', () => {
    expect(citationRows({ wikidata_id: 'Q1' })[0].href).toBe('https://www.wikidata.org/wiki/Q1');
  });

  it('handles arrays of strings and objects, strings, and nothing', () => {
    expect(
      citationRows(['https://a.example', { title: 'Herodotus', url: 'https://b.example' }, 'Book II']),
    ).toEqual([
      { label: 'Source 1', value: 'https://a.example', href: 'https://a.example' },
      { label: 'Herodotus', value: 'https://b.example', href: 'https://b.example' },
      { label: 'Source 3', value: 'Book II', href: undefined },
    ]);
    expect(citationRows('Thucydides')).toEqual([
      { label: 'Source', value: 'Thucydides', href: undefined },
    ]);
    expect(citationRows(null)).toEqual([]);
    expect(citationRows([])).toEqual([]);
  });
});

describe('mediaItems', () => {
  it('accepts URLs and {url, caption, type} objects, skipping junk', () => {
    expect(
      mediaItems([
        'https://x.example/a.jpg',
        { url: 'https://x.example/b', caption: 'Map', type: 'image' },
        { url: 'not a url' },
        42,
      ]),
    ).toEqual([
      { url: 'https://x.example/a.jpg', caption: null, isImage: true },
      { url: 'https://x.example/b', caption: 'Map', isImage: true },
    ]);
    expect(mediaItems('https://x.example/doc.pdf')).toEqual([
      { url: 'https://x.example/doc.pdf', caption: null, isImage: false },
    ]);
    expect(mediaItems(null)).toEqual([]);
  });

  it('keeps the kind and credit of linked Commons images', () => {
    const commons = {
      type: 'image',
      kind: 'flag',
      url: 'https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Flag.svg/960px-Flag.svg.png',
      page_url: 'https://commons.wikimedia.org/wiki/File:Flag.svg',
      author: 'Someone',
      license: 'CC BY-SA 4.0',
      license_url: 'https://creativecommons.org/licenses/by-sa/4.0',
    };
    const [item] = mediaItems([commons]);
    expect(item).toMatchObject({
      isImage: true,
      kind: 'flag',
      credit: {
        author: 'Someone',
        license: 'CC BY-SA 4.0',
        licenseUrl: 'https://creativecommons.org/licenses/by-sa/4.0',
        pageUrl: 'https://commons.wikimedia.org/wiki/File:Flag.svg',
      },
    });
    expect(isEmblem(item.kind)).toBe(true);
    expect(mediaHost(item.credit, item.url)).toBe('Wikimedia Commons');
    expect(mediaHost(undefined, 'https://www.example.org/a.jpg')).toBe('example.org');
  });

  it('leads with the first picture', () => {
    expect(primaryImage(['https://x.example/doc.pdf', 'https://x.example/a.jpg'])?.url).toBe('https://x.example/a.jpg');
    expect(primaryImage([])).toBeNull();
  });
});

describe('wikidataTimeText', () => {
  it('reads a timestamp as a date, without inventing a day', () => {
    expect(wikidataTimeText('1931-02-23T00:00:00Z')).toBe('23 Feb 1931 CE');
    expect(wikidataTimeText('+1931-02-23T00:00:00Z')).toBe('23 Feb 1931 CE');
    // 1 January stands for the year, the 1st of a month for the month.
    expect(wikidataTimeText('1877-01-01T00:00:00Z')).toBe('1877 CE');
    expect(wikidataTimeText('1945-02-01T00:00:00Z')).toBe('Feb 1945 CE');
    expect(wikidataTimeText('1955-01-02T00:00:00Z')).toBe('2 Jan 1955 CE');
    expect(wikidataTimeText('1931-02-23')).toBeNull();
    expect(wikidataTimeText('physicist')).toBeNull();
  });

  it('shifts astronomical BCE years to the atlas numbering (no year 0)', () => {
    expect(wikidataTimeText('-0043-03-15T00:00:00Z')).toBe('15 Mar 44 BCE');
    expect(wikidataTimeText('-0044-03-15T00:00:00Z')).toBe('15 Mar 45 BCE');
    expect(wikidataTimeText('-0499-01-01T00:00:00Z')).toBe('500 BCE');
    expect(wikidataTimeText('0000-01-01T00:00:00Z')).toBe('1 BCE');
  });
});

describe('attributeRows', () => {
  const ref = (qid: string, label: string) => ({ qid, label });

  it('formats scalars and skips keys shown elsewhere', () => {
    expect(
      attributeRows({
        capital: 'Persepolis',
        population: 50000,
        is_empire: true,
        languages: ['Old Persian', 'Elamite'],
        battle_subtype: 'pitched_battle',
        date_raw: 'c. 550 BC',
        nothing: null,
        none: [],
        _backfill_runs: [{ at: 'x' }],
      }),
    ).toEqual([
      { key: 'capital', label: 'Capital', items: [['Persepolis']], join: 'list', layout: 'inline' },
      {
        key: 'population',
        label: 'Population',
        items: [[(50000).toLocaleString()]],
        join: 'list',
        layout: 'inline',
      },
      { key: 'is_empire', label: 'Is empire', items: [['Yes']], join: 'list', layout: 'inline' },
      {
        key: 'languages',
        label: 'Languages',
        items: [['Old Persian'], ['Elamite']],
        join: 'list',
        layout: 'inline',
      },
      { key: 'battle_subtype', label: 'Battle subtype', items: [['pitched battle']], join: 'list', layout: 'inline' },
    ]);
  });

  it('turns Wikidata references into refs and drops "id" from the label', () => {
    const rows = attributeRows({
      roles: [
        { label: 'physicist', wikidata_id: 'Q169470' },
        { label: 'inventor', wikidata_id: 'Q205375' },
      ],
      birth_place_id: { label: 'Bremerton', wikidata_id: 'Q695417' },
      currency: { label: '', wikidata_id: 'Q99815418' },
    });
    expect(rows.map((r) => [r.label, r.items])).toEqual([
      ['Roles', [[ref('Q169470', 'physicist')], [ref('Q205375', 'inventor')]]],
      ['Birth place', [[ref('Q695417', 'Bremerton')]]],
      ['Currency', [[ref('Q99815418', '')]]],
    ]);
  });

  it('reads Wikidata timestamps as dates, and several as alternatives', () => {
    const rows = attributeRows({
      birth_date: '1931-02-23T00:00:00Z',
      death_date: [
        { label: '1973-01-01T00:00:00Z', wikidata_id: null },
        { label: '1973-03-02T00:00:00Z', wikidata_id: null },
      ],
      founding_date: '1874-07-14',
    });
    expect(rows.map((r) => [r.label, r.items, r.join])).toEqual([
      ['Birth date', [['23 Feb 1931 CE']], 'or'],
      ['Death date', [['1973 CE'], ['2 Mar 1973 CE']], 'or'],
      ['Founding date', [['14 Jul 1874 CE']], 'or'],
    ]);
  });

  it('shows Wikidata "unknown value" as Unknown, and drops it beside known values', () => {
    const genid = 'http://www.wikidata.org/.well-known/genid/8041ac7550e4038da6a94c561492b175';
    const rows = attributeRows({
      birth_place_id: genid,
      death_date: [
        { label: '1797-01-01T00:00:00Z', wikidata_id: null },
        { label: genid, wikidata_id: null },
      ],
    });
    expect(rows.map((r) => [r.label, r.items])).toEqual([
      ['Birth place', [['Unknown']]],
      ['Death date', [['1797 CE']]],
    ]);
  });

  it('formats QID-less figures and drops repeats', () => {
    const [row] = attributeRows({
      population_estimates: [
        { label: '3312', wikidata_id: null },
        { label: '27738', wikidata_id: null },
        { label: '27738', wikidata_id: null },
      ],
    });
    expect(row.items).toEqual([[(3312).toLocaleString()], [(27738).toLocaleString()]]);
  });

  it('reads lists of records as lines: lead, references, then span and fields', () => {
    const [roles, denominations] = attributeRows({
      economic_roles: [
        { role: 'trade_hub', start: -200, end: 476 },
        { role: 'mint', start: 300 },
      ],
      denominations: [{ name: 'denarius', value: 1, metal: 'silver', weight_g: 3.9 }],
    });
    expect(roles).toMatchObject({
      label: 'Economic roles',
      layout: 'lines',
      items: [['trade hub', ' (200 BCE – 476 CE)'], ['mint', ' (from 300 CE)']],
    });
    expect(denominations.items).toEqual([['denarius', ` (value: 1, metal: silver, weight g: ${(3.9).toLocaleString()})`]]);
    expect(denominations.layout).toBe('inline');
  });

  it('resolves references inside records', () => {
    const [row] = attributeRows({
      political_control: [
        { entity: { label: 'Roman Empire', wikidata_id: 'Q2277' }, start: -27, end: 476 },
        { label: 'Byzantine Empire', wikidata_id: 'Q12544', year: 600 },
        { size_estimates: [{ count: 5000, year: 100 }] },
      ],
    });
    expect(row.items).toEqual([
      [ref('Q2277', 'Roman Empire'), ' (27 BCE – 476 CE)'],
      [ref('Q12544', 'Byzantine Empire'), ' (600 CE)'],
      [`size estimates: count: ${(5000).toLocaleString()}, year: 100 CE`],
    ]);
  });

  it('never falls back to JSON', () => {
    const rows = attributeRows({
      casualties: { side_a: { killed: 10000 }, civilian: 5000 },
      matrix: [[1, 2], [3]],
    });
    for (const r of rows) {
      const text = r.items.flat().join('');
      expect(text).not.toMatch(/[{}"[\]]/);
    }
    expect(rows[0].items).toEqual([
      [`side a (killed: ${(10000).toLocaleString()}), civilian: ${(5000).toLocaleString()}`],
    ]);
  });
});
