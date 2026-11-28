import { ChevronLeft } from 'lucide-react';
import { useEffect, useRef } from 'react';
import { BrowseTab } from '@/components/atlas/BrowseTab';
import { ChronicleList } from '@/components/atlas/ChronicleList';
import {
  ChroniclePlayerContent,
} from '@/components/atlas/ChroniclePlayer';
import { DetailPanelContent } from '@/components/atlas/DetailPanel';
import { ExpandButton } from '@/components/atlas/ExpandButton';
import {
  preloadChroniclePage,
  preloadEntityPage,
  useFocusPage,
} from '@/components/atlas/FullPage';
import { NavBreadcrumb } from '@/components/atlas/NavBreadcrumb';
import { storyKindLabel } from '@/components/atlas/StoryCard';
import { StoryPlayerContent } from '@/components/atlas/StoryPlayer';
import { StoryTab } from '@/components/atlas/StoryTab';
import { DiscoverPanel } from '@/components/discover/DiscoverPanel';
import { TalkPane } from '@/components/talk/TalkHost';
import {
  useBrowseTab,
  useChronicleNav,
  useFullPage,
  useSelection,
  useSheet,
  useMapStory,
  useSheetContent,
  useStoryNav,
  useTalkDock,
} from '@/hooks';
import { BROWSE_TABS } from '@/lib/url/params';
import { cn } from '@/lib/utils';

/** Detail in the sheet: a back bar over the shared detail body. During a tour
 *  clearing the selection returns to the tour, so the label reflects that. */
function SheetDetail() {
  const { clear } = useSelection();
  const { isActive } = useChronicleNav();
  const { isActive: storyActive, story } = useStoryNav();
  const { data: storyData } = useMapStory(story);
  const { expand } = useFullPage();
  return (
    <div className="flex h-full flex-col">
      <div className="flex flex-none items-center justify-between px-2 py-1.5">
        <button
          type="button"
          onClick={clear}
          className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-[13px] text-muted-foreground hover:bg-muted hover:text-foreground"
        >
          <ChevronLeft size={15} /> {storyActive
            ? `Back to ${storyKindLabel(storyData?.kind ?? 'battle').toLowerCase()}`
            : isActive
              ? 'Back to tour'
              : 'Results'}
        </button>
        <ExpandButton
          onClick={expand}
          onPointerDown={preloadEntityPage}
          className="h-8 text-[13px]"
        />
      </div>
      <div className="min-h-0 flex-1 overflow-y-auto overscroll-contain">
        <DetailPanelContent />
      </div>
    </div>
  );
}

/** Chat in the sheet: a back bar (closing the chat) over the conversation. The
 *  input is inside the sheet, so the drawer's focus handling leaves it alone. */
function SheetTalk() {
  const { talkWith, close } = useTalkDock();
  const { sel } = useSelection();
  if (!talkWith) return null;
  const first = talkWith.name.split(/[\s,]/)[0];
  return (
    <div className="flex h-full flex-col">
      <div className="flex flex-none items-center px-2 py-1.5">
        <button
          type="button"
          onClick={close}
          className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-[13px] text-muted-foreground hover:bg-muted hover:text-foreground"
        >
          <ChevronLeft size={15} /> {sel === talkWith.id ? `Back to ${first}` : 'Close chat'}
        </button>
      </div>
      <div className="flex min-h-0 flex-1 flex-col">
        <TalkPane entityId={talkWith.id} name={talkWith.name} variant="sheet" />
      </div>
    </div>
  );
}

/** Chronicle tour in the sheet: an exit-tour bar over the shared chronicle body.
 *  (Desktop puts "Exit tour" in the ChroniclePlayer aside wrapper, which the
 *  sheet doesn't mount — without this bar there is no way out on mobile.) */
function SheetChronicle() {
  const { exit } = useChronicleNav();
  const { expandChronicle } = useFullPage();
  return (
    <div className="flex h-full flex-col">
      <div className="flex flex-none items-center justify-between px-2 py-1.5">
        <button
          type="button"
          onClick={exit}
          className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-[13px] text-muted-foreground hover:bg-muted hover:text-foreground"
        >
          <ChevronLeft size={15} /> Exit tour
        </button>
        <ExpandButton
          onClick={expandChronicle}
          onPointerDown={preloadChroniclePage}
          className="h-8 text-[13px]"
        />
      </div>
      <div className="min-h-0 flex-1">
        <ChroniclePlayerContent />
      </div>
    </div>
  );
}

/** Battle map in the sheet: an exit bar over the shared player body. */
function SheetStory() {
  const { exit, story } = useStoryNav();
  const { data } = useMapStory(story);
  return (
    <div className="flex h-full flex-col">
      <div className="flex flex-none items-center px-2 py-1.5">
        <button
          type="button"
          onClick={exit}
          className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-[13px] text-muted-foreground hover:bg-muted hover:text-foreground"
        >
          <ChevronLeft size={15} /> Exit {storyKindLabel(data?.kind ?? 'battle').toLowerCase()}
        </button>
      </div>
      <div className="min-h-0 flex-1">
        <StoryPlayerContent />
      </div>
    </div>
  );
}

/** List in the sheet: tabs over the browse list, the chronicle list and Today. */
function SheetList() {
  const { sheet, setSheet } = useSheet();
  const [tab, setTab] = useBrowseTab();
  // Arriving on Today (a link from the browse page) lifts the peeking sheet, once.
  const lifted = useRef(false);
  useEffect(() => {
    if (!lifted.current && tab === 'today' && sheet === 'peek') setSheet('half');
    lifted.current = true;
  }, [tab, sheet, setSheet]);
  return (
    <div className="flex h-full flex-col">
      <div className="flex flex-none gap-0.5 rounded-lg bg-muted p-0.5">
        {BROWSE_TABS.map((t) => (
          <button
            key={t}
            type="button"
            onClick={() => setTab(t)}
            className={cn(
              'flex-1 rounded-md py-1.5 text-xs font-medium capitalize transition-colors',
              tab === t ? 'bg-card text-foreground shadow-sm' : 'text-muted-foreground',
            )}
          >
            {t}
          </button>
        ))}
      </div>
      <div className="min-h-0 flex-1 overflow-y-auto overscroll-contain">
        {tab === 'stories' ? (
          <StoryTab />
        ) : tab === 'entities' ? (
          <BrowseTab />
        ) : tab === 'chronicles' ? (
          <ChronicleList />
        ) : (
          <DiscoverPanel />
        )}
      </div>
    </div>
  );
}

/** Sheet body: a navigation trail (when there's one) over the chronicle tour,
 *  entity detail, or the list. At the full snap, a focus with a full page
 *  (the entity page) renders that page instead. */
export function SheetContent() {
  const kind = useSheetContent();
  const { sheet } = useSheet();
  const page = useFocusPage();
  const body =
    kind === 'talk' ? (
      <SheetTalk />
    ) : sheet === 'full' && page ? (
      <page.Page id={page.id} variant="sheet" />
    ) : kind === 'story' ? (
      <SheetStory />
    ) : kind === 'chronicle' ? (
      <SheetChronicle />
    ) : kind === 'detail' ? (
      <SheetDetail />
    ) : (
      <SheetList />
    );
  return (
    <div className="flex h-full flex-col">
      <NavBreadcrumb variant="pill" className="mx-2 mt-1 flex-none" />
      <div className="min-h-0 flex-1">{body}</div>
    </div>
  );
}
