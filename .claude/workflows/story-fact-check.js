export const meta = {
  name: 'story-fact-check',
  description: 'Independent fact-check of committed map stories with the story-fact-checker agent: fix or report mode, 1–3 stories per agent',
  whenToUse: 'Fact-check backfills and calibration runs. args: {slugs: [...], mode: "fix"|"report", descriptions: [...], second: [slugs given a second fix pass], batch: 1|2|3, model: "opus"|"sonnet", sensitive: [...], leads: {slug: text}, focus: text}',
  phases: [
    { title: 'Check', detail: 'story-fact-checker, one batch per agent' },
    { title: 'Second pass', detail: 'a fresh checker reviews the first pass\'s diff, for the stories in args.second' },
  ],
}

// One story's result. `findings` is one line per material finding.
const STORY = {
  type: 'object',
  properties: {
    slug: { type: 'string' },
    verdict: { type: 'string', enum: ['OK', 'FIXED', 'CONCERN', 'REPORTED'] },
    material: {
      type: 'object',
      properties: {
        factual: { type: 'integer' }, inverted: { type: 'integer' }, numbers: { type: 'integer' },
        attribution: { type: 'integer' }, links: { type: 'integer' }, geometry: { type: 'integer' },
      },
      required: ['factual', 'inverted', 'numbers', 'attribution', 'links', 'geometry'],
    },
    tightening: { type: 'integer' },
    removed_claims: { type: 'integer' },
    findings: { type: 'string' },
    unresolved: { type: 'string' },
  },
  required: ['slug', 'verdict', 'material', 'tightening', 'removed_claims', 'findings', 'unresolved'],
}
const RESULT = { type: 'object', properties: { stories: { type: 'array', items: STORY } }, required: ['stories'] }

const mode = args.mode || 'fix'
const size = Math.max(1, Math.min(3, args.batch || 1))
const sensitive = new Set(args.sensitive || [])
const leads = args.leads || {}
// Slugs whose long description the checker may edit (tracked story descriptions; another session writes others).
const editable = new Set(args.descriptions || [])

const second = new Set(args.second || [])
const SECOND = 'SECOND PASS. Another checker has just fixed this story; its edits are uncommitted, so `git diff -- <builder> <description>` shows them. First check every changed sentence against its source (errors a fix pass introduces are the commonest kind: a figure narrowed or widened past what one section says, a direction or attribution flipped), and restore supported text it cut. Then look for material errors it missed, starting from `hints`.'

function input(slugs, pass2 = false) {
  const sens = slugs.filter((s) => sensitive.has(s))
  const lead = slugs.filter((s) => leads[s]).map((s) => `--- ${s}\n${leads[s]}`).join('\n')
  return [
    `slugs: ${slugs.join(', ')}`,
    `mode: ${mode}`,
    `descriptions: ${slugs.filter((s) => editable.has(s)).join(', ') || 'none'}`,
    `sensitive: ${sens.length ? sens.join(', ') : 'none'}`,
    `leads: ${pass2 ? SECOND : lead ? '\n' + lead : 'none'}`,
    `focus: ${args.focus || 'none'}`,
  ].join('\n')
}

async function check(slugs, pass2 = false) {
  const opts = { label: `${slugs.join('+')}:${pass2 ? 'second' : mode}`, phase: pass2 ? 'Second pass' : 'Check', schema: RESULT, model: args.model || 'opus' }
  const text = input(slugs, pass2)
  try {
    return await agent(text, { ...opts, agentType: 'story-fact-checker' })
  } catch (e) {
    return await agent(`Read .claude/agents/story-fact-checker.md first: it is your role definition. Follow it exactly. Your input:\n\n${text}`, opts)
  }
}

// The second pass runs only on single-story batches in fix mode; its result is kept beside the first.
async function again(first, slugs) {
  if (!first || mode !== 'fix' || slugs.length !== 1 || !second.has(slugs[0])) return first
  const r = await check(slugs, true)
  const st = r && r.stories && r.stories[0]
  if (st) log(`${slugs[0]} second pass: ${st.verdict} (material ${Object.values(st.material).reduce((a, b) => a + b, 0)})`)
  return { stories: (first.stories || []).map((x) => ({ ...x, second: st || null })) }
}

const batches = []
for (let i = 0; i < (args.slugs || []).length; i += size) batches.push(args.slugs.slice(i, i + size))
const results = (await pipeline(batches, (b) => check(b), (r, b) => again(r, b))).filter(Boolean)
const stories = results.flatMap((r) => r.stories || [])
const material = stories.reduce((t, s) => t + Object.values(s.material).reduce((a, b) => a + b, 0), 0)
const missing = (args.slugs || []).filter((s) => !stories.some((x) => x.slug === s))
log(`done: ${stories.length} stories, ${material} material findings; ${missing.length} without a result${missing.length ? ': ' + missing.join(', ') : ''}`)
return { mode, model: args.model || 'opus', batch: size, results: stories, missing }
