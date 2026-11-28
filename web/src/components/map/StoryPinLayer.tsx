import type { MapLayerMouseEvent } from 'maplibre-gl';
import maplibregl from 'maplibre-gl';
import { useEffect, useMemo, useRef, useState } from 'react';
import { storyKindLabel } from '@/components/atlas/StoryCard';
import { useChronicleNav, useLiveScrub, useMapInstance, useStoryNav, useStyleEpoch, useTimeState } from '@/hooks';
import { useMapStoryPins } from '@/hooks/useMapStoryPins';
import { instantYear } from '@/lib/format';
import { setSourceData } from '@/lib/map-story/layers';
import {
  addStoryPinLayers,
  pinCollection,
  pinsAt,
  registerStoryPinImages,
  removeStoryPinLayers,
  setStoryPinsVisible,
  STORY_PIN_LAYER,
  STORY_PIN_SOURCE,
} from '@/lib/map-story/pins';

/** The "Play" card for a clicked pin, built as DOM (no React per click). */
function pinCard(props: Record<string, unknown>, play: () => void): HTMLElement {
  const el = document.createElement('div');
  el.style.cssText = 'font:12px/1.4 system-ui,sans-serif;max-width:230px;display:grid;gap:3px';
  const kind = document.createElement('div');
  kind.style.cssText = 'color:#78716c;font-size:11px;text-transform:uppercase;letter-spacing:.04em';
  kind.textContent = [storyKindLabel(String(props.kind ?? '')), props.years].filter(Boolean).join(' · ');
  const title = document.createElement('div');
  title.style.cssText = 'font-weight:600;font-size:13px;color:#1c1917';
  title.textContent = String(props.title ?? '');
  const steps = document.createElement('div');
  steps.style.color = '#57534e';
  steps.textContent = `${Number(props.steps ?? 0)} steps on the map`;
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = '▶ Play the story';
  button.style.cssText =
    'margin-top:5px;justify-self:start;border-radius:8px;background:#b45309;color:#fff;font-weight:600;padding:5px 12px;cursor:pointer';
  button.onclick = play;
  el.append(kind, title, steps, button);
  return el;
}

/**
 * Every map story as a badge at its home point, shown while the timeline's
 * year is inside its years or close to them (lib/map-story/pins): the way into
 * the stories straight from the map. They sit over the entity markers (a click
 * on a pin is the pin's; MapCanvas leaves it alone), follow the timeline live
 * while it is dragged, and hide while a story or a chronicle plays.
 */
export function StoryPinLayer() {
  const { map } = useMapInstance();
  const { styleEpoch } = useStyleEpoch();
  const { isActive: storyActive, enter } = useStoryNav();
  const { isActive: chronicleActive } = useChronicleNav();
  const { time } = useTimeState();
  const { liveScrub } = useLiveScrub();
  const hidden = storyActive || chronicleActive;
  const { data } = useMapStoryPins();
  const year = liveScrub ?? instantYear(time);
  const collection = useMemo(() => pinCollection(pinsAt(data ?? [], year)), [data, year]);
  // Bumped once the badge images and the layer exist, so the data effect runs after them.
  const [ready, setReady] = useState(0);

  const enterRef = useRef(enter);
  useEffect(() => {
    enterRef.current = enter;
  });
  const cardRef = useRef<maplibregl.Popup | null>(null);
  const hoverRef = useRef<maplibregl.Popup | null>(null);

  // ── images and layer, re-added when the style is rebuilt ──
  useEffect(() => {
    // A removed map has no style, and its layer calls throw (see StoryAmbientLayer).
    if (!map || !map.style) return;
    let live = true;
    const hover = new maplibregl.Popup({ closeButton: false, closeOnClick: false, offset: 14 });
    hoverRef.current = hover;
    const onMove = (e: MapLayerMouseEvent) => {
      const p = e.features?.[0]?.properties;
      if (!p) return;
      map.getCanvas().style.cursor = 'pointer';
      const box = document.createElement('div');
      box.style.cssText = 'font:12px/1.4 system-ui,sans-serif;max-width:220px';
      const b = document.createElement('b');
      b.textContent = String(p.title ?? '');
      const sub = document.createElement('div');
      sub.style.color = '#57534e';
      sub.textContent = [storyKindLabel(String(p.kind ?? '')), p.years].filter(Boolean).join(' · ');
      box.append(b, sub);
      hover.setLngLat(e.lngLat).setDOMContent(box).addTo(map);
    };
    const onLeave = () => {
      map.getCanvas().style.cursor = '';
      hover.remove();
    };
    const onClick = (e: MapLayerMouseEvent) => {
      const f = e.features?.[0];
      const p = f?.properties;
      if (!p || typeof p.slug !== 'string') return;
      e.preventDefault();
      hover.remove();
      cardRef.current?.remove();
      const slug = p.slug;
      const at = f.geometry.type === 'Point' ? (f.geometry.coordinates as [number, number]) : e.lngLat.toArray();
      const card = new maplibregl.Popup({ closeButton: true, closeOnClick: true, offset: 16, maxWidth: '250px' });
      card
        .setLngLat(at)
        .setDOMContent(
          pinCard(p, () => {
            card.remove();
            enterRef.current(slug, 0);
          }),
        )
        .addTo(map);
      cardRef.current = card;
    };
    void registerStoryPinImages(map).then(() => {
      if (!live || !map.style) return;
      addStoryPinLayers(map);
      map.on('mousemove', STORY_PIN_LAYER, onMove);
      map.on('mouseleave', STORY_PIN_LAYER, onLeave);
      map.on('click', STORY_PIN_LAYER, onClick);
      setReady((n) => n + 1);
    });
    return () => {
      live = false;
      map.off('mousemove', STORY_PIN_LAYER, onMove);
      map.off('mouseleave', STORY_PIN_LAYER, onLeave);
      map.off('click', STORY_PIN_LAYER, onClick);
      hover.remove();
      cardRef.current?.remove();
      if (map.style) removeStoryPinLayers(map);
    };
  }, [map, styleEpoch]);

  // ── data, and hidden while a story or chronicle plays ──
  useEffect(() => {
    if (!map || !map.style || !map.getSource(STORY_PIN_SOURCE)) return;
    setSourceData(map, STORY_PIN_SOURCE, collection);
  }, [map, collection, ready]);
  useEffect(() => {
    if (!map || !map.style || !map.getLayer(STORY_PIN_LAYER)) return;
    setStoryPinsVisible(map, !hidden);
    if (hidden) {
      cardRef.current?.remove();
      hoverRef.current?.remove();
    }
  }, [map, hidden, ready]);

  return null;
}
