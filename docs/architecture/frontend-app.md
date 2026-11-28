# Public web app

`web/` is the public single-page app at historymapped.org. It has two frames: the
**site** (landing, browse, entity and chronicle pages, docs, account) and the **atlas** at `/app`,
a full-screen map with a timeline. This page covers its routes, where state lives, how data is
fetched, and the main user flows.

> **Audience:** developers · **Read time:** 12 minutes · **Last reviewed:** 2026-11-20 ·
> **Stack:** React 19, Vite 7, react-router 7, nuqs 2, TanStack Query 5, zustand 5, zod 4, MapLibre GL 5,
> Tailwind 4 with shadcn/Base UI, vite-plugin-pwa

## At a glance

```mermaid
flowchart TB
    subgraph Site["SiteLayout: header, footer, page scroll"]
        L["/ landing"] --> B["/browse: sets, eras, regions, stories"]
        L --> D["/docs"]
        B --> EP["/entities/:id"]
        B --> CP["/chronicles/:slug"]
    end
    subgraph Atlas["/app: AtlasLayout, all state in the URL"]
        DS["DesktopShell: 768 px and wider"]
        MS["MobileShell"]
    end
    subgraph Acc["AccountLayout"]
        LG["/login, /register"]
        SV["/saved, /contributions: signed in"]
    end
    EP -->|"Open on the globe"| Atlas
    CP -->|"Play on the map"| Atlas
    Atlas -->|"a guest saves or suggests: sign in, then back"| Acc
    OLD["old links: /?sel=…"] -->|"redirect"| Atlas
```

- Every page is a lazy chunk, the atlas included. Only `SiteLayout` and `AccountLayout` load
  eagerly. The atlas chunk carries MapLibre and both shells.
- The router is `app/router.tsx`. Providers, outside to inside: `QueryClientProvider`,
  `BrowserRouter`, `NuqsAdapter` (`app/providers.tsx`).
- `/` with a query string is an atlas link from before the atlas moved to `/app`, so it redirects
  there with the same query and hash (`lib/legacy-redirect.ts`).

## Routes

| Path | Page | Notes |
|---|---|---|
| `/` | `LandingPage` | Collections, top chronicles, three map stories, tags |
| `/browse` | `BrowseIndexPage` | Curated sets, era, region and theme grids, chronicles and battle-map strips |
| `/browse/stories` | `StoriesPage` | Every map story, filterable by kind, sorted by year or title |
| `/search?q=` | `SearchPage` | Map stories, chronicles (with the step that first mentions the word) and entities matching a word; not crawled (`robots.txt`) |
| `/browse/collections/:slug` | `CollectionPage` | Cards for the set's entities, chronicles, stories and tags |
| `/browse/:facet/:tag` | `BrowseFacetPage` | Chronicles and entities with a tag; a wrong facet redirects to the right one |
| `/entities/:id` | `EntityRoute` → `EntityPage` | A non-UUID id, or an API 404, shows "not found" |
| `/chronicles/:slug` | `ChronicleRoute` → `ChroniclePage` | `?step=n` (0-based) is read once on mount |
| `/docs`, `/docs/:slug` | `DocsLayout` → `DocPage` | Markdown from the repo's `docs/` ([below](#the-docs-pages)) |
| `/login`, `/register` | account pages | `?next=` is checked by `safeNext` |
| `/saved`, `/contributions` | account pages | Wrapped in `RequireUser`, which redirects guests to `/login?next=` |
| `/app` | `AtlasLayout` | `DesktopShell` at 768 px and wider, `MobileShell` below |
| `*` | `NotFoundPage` | |

## The atlas (`/app`)

### Where state lives

Every piece of state has exactly one home. Shareable state goes in the URL, server data in the query
cache, and short-lived interaction state in zustand.

```mermaid
flowchart TB
    subgraph URL["URL search params (nuqs): shareable, survives reload"]
        U1["bbox · t · g · view · base"]
        U2["sel · chron, step · story, sstep · full · ct"]
    end
    subgraph Z["zustand: interaction only"]
        Z1["liveScrub · hoverId · paletteOpen · sheet"]
        Z2["map instance · styleEpoch · mapInsets · trail"]
    end
    subgraph QC["TanStack Query cache: server data"]
        Q1["entities in view · entity · relationships · graph · timeline"]
        Q2["chronicles · map stories · tags · collections · me"]
    end
    U1 -->|"useScope: snap bbox to tiles and the year"| QC
    U2 --> QC
    Z1 -->|"commit on pointer up"| U1
    QC --> R[Components and MapCanvas]
    URL --> R
    Z --> R
```

| URL key | Hook | History | Meaning |
|---|---|---|---|
| `bbox` | `useViewport` | replace | Camera bounds, written 250 ms after the map stops moving. Default `-25,30,65,70` |
| `t` | `useTimeState` | replace | The timeline year (default 1121). `a..b` is a range |
| `g` | `useFilters` | replace | Entity groups shown; empty means all |
| `view` / `base` | `useView` / `useBasemap` | replace | `map` or `globe` projection; basemap `woodblock` (default), `historical` or `railway` |
| `sel` | `useSelection` | push | Selected entity id: opens the detail panel |
| `chron`, `step` | `useChronicleNav` | push | Chronicle tour and step (0-based). Entering one clears `sel` and any story |
| `story`, `sstep` | `useStoryNav` | push | Map story and step. Entering one clears `sel`, `chron`, `step` and `full` |
| `full` | `useFullPage` | push | Expands the focus (`sel` wins over `chron`) into a full page |
| `ct` | `useChronicleTags` | replace | Tag filter on the Chronicles tab |
| `preview=1` | read once | — | The admin's map-story preview iframe (postMessage bridge) |

Panning, zooming and scrubbing use `replace`, so they do not flood the history. Opening something
uses `push`, so **Back** closes it again. nuqs writes the URL shallowly, so code that needs the live
atlas URL reads `window.location`.

**Derived scope.** `useScope()` crops the URL bbox by the share of the map hidden under panels
(`mapInsets`), then snaps it to a tile grid two zoom levels finer than the map. A small pan inside
the same tiles keeps the same query key, so it fetches nothing. Viewport queries wait until the
shells have measured `mapInsets`.

### Shells

| | Desktop (`DesktopShell`) | Phone (`MobileShell`) |
|---|---|---|
| Top bar | Brand, search (⌘K), map/globe, theme, basemap menu, account menu | Search, theme, a tools menu |
| Left | Story player, else chronicle player, else the sidebar (Browse and Chronicles tabs) | One bottom sheet (vaul) with snaps at 130 px, 55% and 97% |
| Right | Detail panel whenever `sel` is set, beside a running tour | none: a selection takes the sheet |
| Timeline | A strip under the map | A card floating over the map |
| Full pages | Slide up over the map in two layers: a chronicle page with an entity page above it | The sheet's top snap is the page |

Crossing 768 px swaps shells, which remounts the map; the camera is restored from `bbox`.

### The map

`components/map/MapCanvas.tsx` owns one MapLibre map per shell. It loads an OpenHistoricalMap style,
adds our layers on every style load, and filters everything by the timeline year. Layers from bottom
to top: OHM basemap, OHM admin polygons (shown only to highlight a linked entity), battle relief,
ambient stories, our entities, then the active map story. The full layer stack and the date rule
are in [Maps, tiles and OHM](ohm-integration.md).

Our entities come from one of two sources:

| Mode | When | Entities from | A year change |
|---|---|---|---|
| **Tile mode** | `VITE_MAP_TILES_URL` is set (the hosted site) | Vector tiles from Martin or the app | Re-filters the loaded tiles on the client; no tile request |
| **REST mode** | variable unset (local default) | Two merged `GET /entities/map` calls: the visible area, and a denser core at z+3 | Refetches, with the previous pins kept on screen |

In both modes a committed year also refetches the sidebar list (`GET /entities?exists_at=…`) and the
ambient stories.

### Timeline, panels, search

- **Timeline** (`TimelineScope.tsx`, built on `@timescope/react`). Years from 3 million BCE to
  2050. The axis is linear from 10,000 BCE and logarithmic before it: each tenfold step back
  (10,000 → 100,000 → 1 million years) takes the same width, and a year there snaps to two
  significant figures, with compact tick labels ("250k BCE"). `lib/timeline/year.ts` converts
  (`yearToAxis` / `axisToYear`). Dragging updates only the readout (`liveScrub`); releasing commits
  `t`, and the map re-filters then. There is no play button or range control.
- **Detail panel** (`DetailPanel.tsx`): entity, relationships and chronicles. It shows the image,
  save controls, map-story buttons, chronicle chips and a relationship timeline. Expand opens
  `EntityPage` as a full page.
- **Chronicle player** (`ChroniclePlayer.tsx`): one entry per step. Moves the timeline to the step's
  year and frames the entities it involves. If the chronicle has a map story, that story draws as
  its map layer. See [Chronicles](chronicles.md).
- **Map-story player** (`StoryPlayer.tsx` with `map/StoryOverlay.tsx`): step-by-step playback with
  animated units, routes and regions. See [Map stories](map-stories.md).
- **Search** (`CommandPalette.tsx`, ⌘K or Ctrl-K): global name search through
  `GET /entities?search=…&sort=relevance`. Above the entities it lists up to three map stories and
  three chronicles that tell of the word (`useStorySearch`: `GET /map-stories` and
  `GET /chronicles` with `search` and `sort=relevance`); a chronicle opens at the first step that
  mentions it. The Chronicles tab uses the same chronicle search, best matches first. The site has
  a search box in its header and a `/search?q=` page (stories, chronicles, entities).

### Era themes

The atlas restyles itself for the time and place on the map: sand and lapis for Ancient Egypt,
off-white marble and a dentil cornice for Rome, grey and red for the Cold War. Colours, the heading
font, a texture, an ornamented border down the side panels and the map's borders, land and sea all
follow the era. Readers
can turn it off in the Layers menu (stored per browser).

```mermaid
flowchart TB
    T["Committed year (t)"] --> R["resolveEra"]
    B["Visible map (bbox minus the panels)"] --> R
    R -->|"zoomed in on a region in its years"| RE["Regional era: Egypt, Rome, Victorian Britain…"]
    R -->|otherwise| GE["Global era for the year"]
    RE --> L["Load the theme chunk (first use only)"]
    GE --> L
    L --> D["Document: tokens, font, texture, ornament"]
    L --> M["Map: border paint, land and sea washes, texture"]
```

| Part | What it does |
|---|---|
| **Manifest** (`lib/era/manifest.ts`) | The only part in the main bundle: each era's id, label, years, regions (lon/lat boxes) and priority. Nine global eras tile the whole timeline, from earthy Prehistory to the blue Global Age |
| **Resolve** (`lib/era/resolve.ts`) | Zoomed in (the visible map at most 60° wide), the highest-priority regional era whose years and box hold the view's centre wins; else the global era for the year |
| **Theme modules** (`lib/era/themes/*.ts`) | One lazily loaded chunk per theme (about 0.6 kB): paper, ink and accent colours, a heading font, a texture, an ornament and the map styling |
| **Tokens** (`lib/era/tokens.ts`) | Derives the full light and dark token set from those colours, pushing text until it meets WCAG contrast (tests check every theme in both modes) |
| **Document** (`lib/era/apply.ts`, `hooks/useEraTheme.ts`) | Adds the theme's stylesheet under `html[data-era-theme=…]`, loads its @fontsource font, draws its texture. Colour tokens are registered with `@property`, so they ease between eras |
| **Map** (`lib/era/map-style.ts`, `components/era/EraLayer.tsx`) | Recolours OHM's admin lines and adds a sea wash, a land wash and a land texture, after every basemap switch. Each call restores the basemap first, so eras never compound |
| **UI pieces** (`components/era/`) | `EraBorder` (the era's ornament as a 6px solid border down each side panel's inner edge, hidden beside an empty side), the `era-surface` texture on panels, a vignette, and an announcer that names a new era as the map enters it |
| **Textures and ornaments** (`lib/era/textures.ts`, `ornaments.ts`) | Drawn in code: canvas noise for textures, and pixel-art tiles for the ornaments (whole pixels, so the thin border stays crisp and solid). Nothing to download, and only the active era's texture is drawn |

To add an era: write `lib/era/themes/<id>.ts`, add a manifest row (with regions and a priority for a
regional era), and run `pnpm test`, which checks contrast, colours and coverage.

`prefers-reduced-motion` stops the easing and the announcer's slide; `prefers-contrast: more`
removes textures and the vignette.

## Key flows

### Opening the atlas

```mermaid
sequenceDiagram
    autonumber
    participant R as Router
    participant A as AtlasLayout
    participant M as MapCanvas
    participant OHM as OHM
    participant S as Our server
    R->>A: /app?t=1121&bbox=…, lazy chunk, then DesktopShell or MobileShell
    A->>A: measure panels into mapInsets
    M->>OHM: style JSON (woodblock), basemap tiles
    M->>M: style.load: markers, entity layers, OHM admin layers, date filter
    alt tile mode
        M->>S: GET /tiles/atlas_entities/z/x/y
    else REST mode
        M->>S: GET /api/v1/entities/map (outer and core)
    end
    A->>S: GET /api/v1/entities?exists_at=1121 (sidebar list)
    A->>S: GET /api/v1/map-stories/ambient, GET /api/v1/me
```

### Scrubbing the timeline

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant TL as TimelineScope
    participant Z as zustand
    participant URL as URL (t)
    participant M as MapCanvas
    participant API as /api/v1

    U->>TL: drag
    TL->>Z: setLiveScrub(year): only the readout re-renders
    U->>TL: release
    TL->>URL: setInstant(year), replace
    URL->>M: year effect
    M->>M: date filter on the OHM layers
    alt tile mode
        M->>M: filter our entity layers in the browser
    else REST mode
        M->>API: GET /entities/map ×2, aborting stale requests
    end
    URL->>API: GET /entities?exists_at=year · /map-stories/ambient (debounced)
```

The two filters are `applyOhmLayerDateFilter` (`lib/ohm-layer-date-filter.ts`) and
`applyEntityLayerFilters` (`lib/map-tiles.ts`).

### Selecting an entity on the map

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant M as MapCanvas
    participant URL as URL (sel)
    participant P as DetailPanel
    participant API as /api/v1

    U->>M: click
    alt hit on our entity layer
        M->>URL: select(id), push
    else click on an OHM label or area
        M->>M: look the signed OHM id up in loaded tiles
        M->>API: GET /map/resolve-ohm-feature (if not found)
        API-->>M: entity id
        M->>URL: select(id), push
    end
    URL->>P: mount
    P->>API: GET /entities/{id} · /relationships · /chronicles
    P->>M: frame the geometry, highlight the linked OHM polygon
    U->>P: Expand
    P->>URL: full=1 → EntityPage (graph, timeline)
```

## Data fetching

Every call goes through typed functions in `lib/api/` over axios (base URL `VITE_API_URL`), and every
response is parsed with zod. Query keys come from one factory, `qk` in `lib/query/queryKeys.ts`.
Defaults: 5 minutes stale, 30 minutes in memory, one retry. Entities, chronicles, graphs and map
stories never go stale (`staleTime: Infinity`), because historical records change rarely.

| Hook | Endpoint | Used by |
|---|---|---|
| `useEntitiesInView` | `GET /entities/map` (twice) | Map pins, REST mode only |
| `useEntityList` | `GET /entities?exists_at=…&sort=impact` | The sidebar's "notable here" list |
| `useEntitySearch` | `GET /entities?search=…` | ⌘K search, `/search` |
| `useStorySearch` | `GET /map-stories?search=…`, `GET /chronicles?search=…` (`sort=relevance`) | ⌘K search, `/search` |
| `useEntity`, `usePrefetchEntity` | `GET /entities/{id}` | Detail panel, pages, chronicle framing |
| `useEntityConnections`, `useEntityChronicles`, `useEntityTimeline` | `GET /entities/{id}/relationships`, `…/chronicles`, `…/timeline` | Detail panel, entity page |
| `useEntityGraph`, `useFetchNeighbourhood` | `GET /entities/{id}/graph` | Relation graph, "expand node" |
| `useChronicleList`, `useChronicle`, `useChronicleGraph` | `GET /chronicles`, `/chronicles/{slug}`, `…/graph` | Chronicles tab, player, chronicle page |
| `useMapStory`, `useMapStoryList`, `useAmbientStories` | `GET /map-stories/{slug}`, `/map-stories`, `/map-stories/ambient` | Players, browse, ambient layer |
| `useTags`, `useCollections`, `useCollection` | `GET /tags`, `/collections[/{slug}]` | Browse, landing |
| `useMe`, account hooks | `GET /me`, `/me/stars`, `/me/folders`, `/me/contributions`; `POST /contributions` | Account menu, saved items, suggest-an-edit |

The [REST API reference](../schemas/rest-api.md) documents the parameters.

## Site pages and link mode

`EntityPage` and `ChroniclePage` render in three places: as the atlas's full page, in the phone
sheet, and as the standalone `/entities/:id` and `/chronicles/:slug` pages. What their links do
depends on the **link mode** (`components/atlas/link-mode.tsx`, policy in `lib/page-nav.ts`):

| Action in a page | In the atlas | On the site |
|---|---|---|
| Open another entity | select it (push `sel`) | go to `/entities/:id` |
| Open a chronicle step | enter the tour at that step | go to `/chronicles/:slug?step=n` |
| Open a map story | enter the story | go to `/app?story=…&sstep=n` (it needs the map) |
| Show on the map | set the year, collapse, frame it | go to `/app?sel=…&t=<year>` |
| A tag pill | filter the Chronicles tab | go to `/browse/:facet/:tag` |

On the site each of these controls is a real link (`<a href>` with the URL above), so crawlers
follow it and it opens in a new tab like any other link; a plain click is still client-side
navigation. In the atlas they stay buttons that run the hooks. The pieces:

| Piece | Where | Site | Atlas |
|---|---|---|---|
| `PageLink` | `components/atlas/link-mode.tsx` | router `<Link>` to `siteHref(intent)` | the button, `onOpen` runs the hook |
| `PageTagPills` | `components/atlas/TagPills.tsx` | pills link to their browse pages | `TagPills` |
| `PageWhatChanged` | `components/atlas/ChroniclePlayer.tsx` | both entities link to their pages | `WhatChanged` |

What stays a button on the site: the relation graph's Open (it appears only after a click on the
canvas, which crawlers never make) and the actions that do not leave the page (save, suggest an
edit, graph depth and filters, the step scrubber). Tests: `components/atlas/link-mode.test.ts`.

Site pages set the document title and description through `useDocumentMeta`. Links into the atlas
are built in one place: `atlasHref()` in `lib/site-links.ts`.

## What crawlers see

The site is rendered in the browser, so `index.html` is an empty shell. Search engines that run
JavaScript cope with that; most AI crawlers and link previews do not run it. For the two page kinds
whose text lives in the database, the app server sends the same `index.html` with the page already
written into it. The web app then starts and replaces that text with its own page.

```mermaid
flowchart TB
    R["GET /entities/:id or /chronicles/:slug"] --> C["Caddy, web domain"]
    C --> A["App: /site-pages/..."]
    A --> S["index.html + title, description, text"]
    C -.->|"app fails or is away"| P["plain index.html"]
    S --> B["Browser: the web app starts and takes over"]
```

| Address | What is sent | Where |
|---|---|---|
| `/entities/:id`, `/chronicles/:slug` | The shell with a title, description, canonical link, Open Graph tags (the entity's picture, or the site's card when it has none), `schema.org` JSON and, inside `#root`, the page as text: summary, significance, description, up to 40 connections and the chronicles for an entity; the dated steps and their entities for a chronicle. A missing page is the same shell with status 404 and `noindex` | `api/routes/site.php`, `App\Services\Site\SitePages`, views in `api/resources/views/site/` |
| `/sitemap.xml`, `/sitemaps/*.xml` | An index, the fixed pages and curated sets, the chronicles, and the entities in 256 files by the first two hex digits of their id (about 2,500 each). Entities without a summary are left out | `App\Http\Site\SitemapController` |
| `/robots.txt` | Allows everything except the sign-in and account pages, and names the sitemap | `web/public/robots.txt` |
| `/llms.txt` | A short guide for language models: what the site is, the page addresses, the JSON API and the MCP server | `web/public/llms.txt` |
| every other page | The shell with the home title ("History Mapped: interactive atlas of world history"), a default description, the site's link-preview card (`web/public/og-image.jpg`, 1200×630, a large-image card on X) and a `<noscript>` note. Browse, docs and the atlas still need JavaScript | `web/index.html` |
| the API hostname | Its own `robots.txt` lets crawlers into `/api/v1/`, `/mcp`, `/tiles/` and `/.well-known/` and nothing else, so the sign-in page, the admin and the second copy of these pages at `/site-pages/…` are not crawled. Every answer carries `X-Robots-Tag: noindex`, which keeps JSON and tiles out of search results | `api/public/robots.txt`, `docker/Caddyfile` |

How it fits together:

| Point | Detail |
|---|---|
| One shell | `App\Services\Site\SiteShell` reads the built `index.html` (`SITE_SHELL_PATH`, the `web_dist` volume on the hosted site), so the script and stylesheet names always match the current release. It follows the `current` symlink by hand, because PHP remembers a resolved path for two minutes |
| Same HTML for everyone | Visitors get the page text too, for the moment before the web app starts. `createRoot().render()` replaces whatever is in `#root`, so nothing is hydrated |
| Never required | If the app answers 5xx or cannot be reached, Caddy serves the plain `index.html`. Without the shell file the app answers 503 for the same reason. Sitemap errors are passed on as errors |
| Returning visitors | The service worker answers navigations from its cached `index.html`, so they see the web app's page directly. `robots.txt`, `llms.txt` and the sitemap paths are excluded from that fallback (`vite.config.ts`) |
| Links after rendering | Crawlers that run JavaScript follow only `<a href>`. Every control on the site pages (landing, browse, docs, Discover cards, entity and chronicle pages) that opens another page is one; see [Site pages and link mode](#site-pages-and-link-mode) |
| Load | A typical entity page costs about one API call (30 ms on a developer machine; a hub such as a world war about 150 ms). `SITE_RATE_LIMIT` (120 a minute per address) paces crawlers; a visitor loads one such page per visit |
| Addresses | Canonical and sitemap URLs use `FRONTEND_URL`. `robots.txt` and `llms.txt` are static and name the production host |
| What stays open on the API hostname | A crawler that runs JavaScript (Googlebot) loads `/api/v1/` and `/tiles/` while it renders a page, and `llms.txt` sends tools to `/api/v1/` and `/mcp`. A new public path there needs an `Allow` line in `api/public/robots.txt`; list `Allow` lines before `Disallow: /`, because some readers of the file stop at the first rule that matches |

Tests: `api/tests/Feature/Site/`. To try it locally, build the web app, point `SITE_SHELL_PATH` at the
built `index.html` and open `/site-pages/entities/<id>` on the API.

## The docs pages

`/docs` renders a curated subset of the repo's `docs/` folder. The list of pages is
`content/docs/manifest.ts`; the sources are bundled at build time as lazy chunks under
`assets/docs/`, which the service worker does not precache. `DocMarkdown` renders GitHub-flavoured
Markdown and draws ```` ```mermaid ```` fences as themed SVG diagrams. Relative links to other
published pages stay on the site; any other relative link goes to the file on GitHub.

## Cross-cutting concerns

| Concern | How |
|---|---|
| **Offline and caching (PWA)** | `vite-plugin-pwa`, auto-update. Precaches the app shell (not the docs). Runtime caches: OHM tiles and styles (cache-first, 30 days), our vector tiles (stale-while-revalidate, 1 day), `GET /api/v1/*` except `/me` and `/user` (stale-while-revalidate, 7 days). Manifest `start_url` is `/app` |
| **Themes** | Light and dark (`.dark` on `<html>`, set before first paint; follows the OS until toggled). MapLibre, Mermaid and the timeline are re-themed in code. The OHM basemaps stay light; dark mode dims the canvas. On top, the [era theme](#era-themes) of the time and place on the map, in both modes |
| **Auth** | Sanctum cookie session on the API domain. axios sends credentials and fetches the CSRF cookie before each write. The token header goes on writes only (`sendsXsrfToken` in `lib/api/client.ts`): a custom header on a read would cost an extra permission request (a CORS preflight) before every API call, for visitors and for crawlers that render the pages. `GET /me` returning 401 means "guest". Two-factor sign-in is supported |
| **Environment** | `VITE_API_URL` (required for builds), `VITE_MAP_TILES_URL` (turns on tile mode), `VITE_ADMIN_ORIGINS` (who may drive the preview iframe) |
| **Analytics** | None: no analytics or telemetry script is loaded |

## Performance principles

- **Snap before keying.** Queries key on the snapped scope, not the raw camera, so most pans are
  cache hits.
- **Commit gestures once.** Scrubbing changes only the readout until release, and the camera is
  written to the URL 250 ms after it stops moving.
- **Keep the map imperative.** Highlights use MapLibre feature-state, filters and `setData`, never a
  React re-render of the map.
- **Keep old data on screen** (`placeholderData`) and abort superseded requests through the query
  `signal`.
- **Load heavy code late.** Cytoscape, Mermaid, the full pages and each era theme (with its font)
  are separate chunks.

## Code layout (`web/src/`)

```text
app/            router, providers, route components (site/, browse/, docs/, atlas and account layouts)
components/
  atlas/        shells, panels, players, EntityPage, ChroniclePage, page kit
  map/          MapCanvas, StoryOverlay, StoryAmbientLayer
  era/          EraLayer (map styling, vignette, announcer), EraBorder
  graph/        RelationGraph (cytoscape, lazy)
  ui/           shadcn primitives
hooks/          URL-state, server-cache and ephemeral hooks (the only way components reach state)
lib/            api/, query/, url/, scope/, schemas/ (zod), map-story/, graph/, docs/, era/, pure helpers
stores/         zustand stores
content/docs/   the docs manifest
```

## Build and test

- `pnpm build` runs `tsc -b && vite build`. Production builds happen in CI, in
  `docker/web/Dockerfile.prod`; see [Deployment and operations](deployment.md).
- Vitest with jsdom runs `src/**/*.test.ts`: 38 files, mostly pure logic in `lib/` (map-story
  geometry, graph model, scope snapping, docs, URL rules). The map, shells and players have no tests.
- CI runs the web lint, type check, Vitest suite and build (`pnpm test` in `web/` locally).

## Where next

- [Maps, tiles and OHM](ohm-integration.md): the map layers and the date rule
- [Map stories](map-stories.md) and [Chronicles](chronicles.md): the two players
- [REST API](../schemas/rest-api.md): the endpoints this app calls
