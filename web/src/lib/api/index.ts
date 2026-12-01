/**
 * API barrel. Import the transport (`api`, `getCsrfCookie`) or the typed domain
 * endpoints from here: `import { entitiesInView } from '@/lib/api'`.
 */
export { api, getCsrfCookie } from './client';
export {
  entitiesInView,
  entityList,
  entity,
  entityConnections,
  entityRelationshipsRanked,
  type YearWindow,
  mapFocus,
  type MapFocusTarget,
  entityTimeline,
} from './entities';
export { searchEntities } from './discovery';
export {
  chronicle,
  chronicleList,
  chroniclePlaces,
  entityChronicles,
  type ChronicleListParams,
} from './chronicles';
export { tagList } from './tags';
export { entityEconomy } from './economy';
export { onThisDay, meanwhile, dailyQuest, forYou } from './discover';
export { collectionList, collection } from './collections';
export { mapStoryList, type MapStoryListParams } from './map-stories';
export { entitiesByTags, type EntitiesByTagsParams } from './browse';
export {
  fetchEntityGraph,
  fetchChronicleGraph,
  normaliseEntityGraphParams,
  normaliseChronicleGraphParams,
  type EntityGraphParams,
  type ChronicleGraphParams,
} from './graph';
export { mapParams, listParams, type ListOptions } from './params';
export {
  me,
  login,
  twoFactorChallenge,
  register,
  logout,
  forgotPassword,
  type LoginInput,
  type RegisterInput,
} from './auth';
export {
  starKeys,
  stars,
  star,
  unstar,
  folders,
  createFolder,
  updateFolder,
  deleteFolder,
  addToFolder,
  removeFromFolder,
  type StarListParams,
  type FolderInput,
} from './saved';
export {
  submitContribution,
  myContributions,
  withdrawContribution,
  type ContributionInput,
  type MyContributionsParams,
} from './contributions';
export { talkList, talkConversation, sendTalkMessage, clearTalk, talkErrorCode } from './talk';
export { errorMessage, errorStatus, fieldErrors } from './errors';
