/** Hook inventory barrel (spec §5). Components read the app through these. */

// URL-state
export { useViewport } from './useViewport';
export { useTimeState } from './useTimeState';
export { useFilters } from './useFilters';
export { useSelection } from './useSelection';
export { useSearchFilter, SEARCH_FILTER_MIN } from './useSearchFilter';
export { useChronicleNav } from './useChronicleNav';
export { useStoryNav } from './useStoryNav';
export { useView } from './useView';
export { useBasemap } from './useBasemap';
export { useFullPage } from './useFullPage';

// Public site (track B)
export { useDocumentMeta } from '@/lib/document-meta';

// Derived
export { useScope } from './useScope';
export { useMapInsetsObserver } from './useMapInsetsObserver';
export { useNavTrail, useNavTrailSync } from './useNavTrail';

// Server-cache
export { useEntitiesInView } from './useEntitiesInView';
export { useEntityList } from './useEntityList';
export { useFocusSet, useFocusTarget } from './useFocusSet';
export { useEntity, useEntityConnections, useRankedConnections } from './useEntity';
export { useEntityGeometries } from './useEntityGeometries';
export { useEntitySearch } from './useEntitySearch';
export { STORY_SEARCH_MIN, useStorySearch } from './useStorySearch';
export { useChronicle } from './useChronicle';
export { useChroniclePlaces } from './useChroniclePlaces';
export { useOnThisDay, useMeanwhile, useDailyQuest, useForYou } from './useDiscover';
export { useAtlasGo } from './useAtlasGo';
export { useMapStory } from './useMapStory';
export { useChronicleList } from './useChronicleList';
export { useTags } from './useTags';
export { useBrowseTab, useChronicleTags, useOpenBrowseTab, useShowChroniclesTagged } from './useChronicleTags';
export { useEntityChronicles } from './useEntityChronicles';
export { useEntityEconomy } from './useEntityEconomy';
export { useEntityTimeline } from './useEntityTimeline';
export { useEntityGraph, useChronicleGraph, useFetchNeighbourhood } from './useGraph';
export { usePrefetchEntity } from './usePrefetchEntity';

// Browse (track D)
export { useCollections } from './useCollections';
export { useCollection } from './useCollection';
export { useMapStoryList } from './useMapStoryList';
export { useEntitiesByTag } from './useEntitiesByTag';

// Account (personal, signed-in)
export { useMe, useLoginRedirect, safeNext } from './useMe';
export { useAuthActions } from './useAuthActions';
export {
  starKey,
  useStarKeys,
  useStarState,
  useToggleStar,
  useFolderMembership,
  useFolders,
  useCreateFolder,
  useUpdateFolder,
  useDeleteFolder,
  useStars,
} from './useSaved';
export { useTalkList, useTalkConversation, useSendTalkMessage, useClearTalk } from './useTalk';
export {
  useMyContributions,
  useSubmitContribution,
  useWithdrawContribution,
} from './useContributions';

// Ephemeral / imperative
export {
  useMapInstance,
  useStyleEpoch,
  useLiveScrub,
  useHover,
  useSheet,
  useCommandPalette,
  useMapInsetsReady,
  useTalkDock,
} from './ephemeral';
export { useMapFocus } from './useMapFocus';

// Sheet logic
export { useSheetContent } from './useSheetContent';
export { useSheetSelectionSync } from './useSheetSelectionSync';

// Responsive
export { useMediaQuery, useIsMobile, useReducedMotion } from './useMediaQuery';
export { useNearViewport } from './useNearViewport';

// Era themes
export { useEraEntry, useEraTheme, useVisibleBbox } from './useEraTheme';
