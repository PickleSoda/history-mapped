import { describe, expect, it } from 'vitest';
import {
  kindGlyph,
  pinCollection,
  pinPad,
  pinsAt,
  pinState,
  shortTitle,
  StoryPinsSchema,
  storiesAround,
  yearsLabel,
} from './pins';
import type { StoryPin } from './pins';

function pin(slug: string, start: number | null, end = start, extra: Partial<StoryPin> = {}): StoryPin {
  return {
    slug,
    kind: 'campaign',
    title: slug,
    year: start,
    period: start === null || end === null ? null : { start, end },
    point: [10, 20],
    step_count: 10,
    entity: null,
    ...extra,
  };
}

describe('pinPad', () => {
  it('widens with distance from the present', () => {
    expect(pinPad(1900)).toBe(10);
    expect(pinPad(0)).toBe(41);
    expect(pinPad(-3000)).toBe(101);
    expect(pinPad(-50_000)).toBe(1041);
  });
});

describe('pinState', () => {
  const blackbeard = pin('blackbeard', 1716, 1718);
  it('is now inside the story, near just outside, absent further away', () => {
    expect(pinState(blackbeard, 1717)).toBe('now');
    expect(pinState(blackbeard, 1716)).toBe('now');
    expect(pinState(blackbeard, 1726)).toBe('near');
    expect(pinState(blackbeard, 1706)).toBe('near');
    expect(pinState(blackbeard, 1740)).toBeNull();
  });
  it('never pins an undated story', () => expect(pinState(pin('x', null), 1000)).toBeNull());
  it('reaches further in the deep past', () => {
    const clovis = pin('clovis', -11_500, -10_800);
    expect(pinState(clovis, -10_600)).toBe('near');
  });
});

describe('pinsAt and storiesAround', () => {
  const pins = [pin('marathon', -490), pin('blackbeard', 1716, 1718), pin('silk-road', -130, 1453, { step_count: 14 }), pin('undated', null)];

  it('keeps only the stories at or near the year', () => {
    expect(pinsAt(pins, 1717).map((r) => [r.pin.slug, r.state])).toEqual([['blackbeard', 'now']]);
    expect(pinsAt(pins, -489).map((r) => r.pin.slug)).toEqual(['marathon']);
  });

  it('lists the closest stories first, never empty', () => {
    expect(storiesAround(pins, 1000, 2).map((p) => p.slug)).toEqual(['silk-road', 'blackbeard']);
    expect(storiesAround(pins, -5000, 1).map((p) => p.slug)).toEqual(['marathon']);
  });
});

describe('labels', () => {
  it('reads years the short way', () => {
    expect(yearsLabel({ start: 1716, end: 1718 })).toBe('1716–1718');
    expect(yearsLabel({ start: -336, end: -323 })).toBe('336–323 BCE');
    expect(yearsLabel({ start: -130, end: 1453 })).toBe('130 BCE – 1453 CE');
    expect(yearsLabel({ start: -70_000, end: -40_000 })).toBe('70,000 BCE – 40,000 BCE');
    expect(yearsLabel({ start: 1588, end: 1588 })).toBe('1588 CE');
    expect(yearsLabel(null)).toBe('');
  });

  it('drops a title’s trailing dates', () => {
    expect(shortTitle('Blackbeard, 1716-1718')).toBe('Blackbeard');
    expect(shortTitle('Indo-European migrations, c. 4000–1000 BCE')).toBe('Indo-European migrations');
    expect(shortTitle('Battle of Manila (1945)')).toBe('Battle of Manila (1945)');
    expect(shortTitle('The very long and winding title of a story that goes on')).toHaveLength(34);
  });

  it('picks the same glyph as the story cards', () => {
    expect(kindGlyph('exploration')).toBe('compass');
    expect(kindGlyph('naval_battle')).toBe('swords');
    expect(kindGlyph('trade_route')).toBe('ship');
  });
});

describe('pinCollection', () => {
  it('ranks a story playing now ahead of a nearby one', () => {
    const fc = pinCollection([
      { pin: pin('near-one', 1700, 1700, { step_count: 30 }), state: 'near' },
      { pin: pin('now-one', 1716, 1718, { title: 'Blackbeard, 1716-1718' }), state: 'now' },
    ]);
    const [near, now] = fc.features.map((f) => f.properties as Record<string, unknown>);
    expect(now.label).toBe('Blackbeard');
    expect(now.icon).toBe('story-pin-swords');
    expect(Number(now.rank)).toBeLessThan(Number(near.rank));
  });
});

describe('StoryPinsSchema', () => {
  it('parses the API payload', () => {
    const parsed = StoryPinsSchema.parse({ data: [pin('blackbeard', 1716, 1718)] });
    expect(parsed.data[0].period).toEqual({ start: 1716, end: 1718 });
  });
});
