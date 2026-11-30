export const meta = {
  name: 'story-fact-retest',
  description: 'Independent audit of fact-checked map stories: a fresh report-only Opus check, then an Opus adjudicator per story that also judges the uncommitted fix diff (introduced errors, bad cuts)',
  whenToUse: 'Before committing sensitive or heavily edited stories after a fix pass. args: {slugs: [...], sensitive: [...]}. Feed each adjudicated list back as leads for a targeted fix pass.',
  phases: [{ title: 'Check' }, { title: 'Adjudicate' }],
}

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
const ADJ = {
  type: 'object',
  properties: {
    slug: { type: 'string' },
    claimed: { type: 'integer' },
    true_material: { type: 'integer', description: 'real material errors still in the story' },
    wrong: { type: 'integer' },
    introduced: { type: 'integer', description: 'real material errors in text the fix pass wrote or changed (from the diff)' },
    bad_cuts: { type: 'integer', description: 'supported claims the fix pass deleted' },
    list: { type: 'string', description: 'one line per real material error, marked [introduced] or [missed]' },
    notes: { type: 'string' },
  },
  required: ['slug', 'claimed', 'true_material', 'wrong', 'introduced', 'bad_cuts', 'list', 'notes'],
}
const sensitive = new Set(args.sensitive || [])

async function check(slug) {
  const input = [`slugs: ${slug}`, 'mode: report', 'descriptions: none', `sensitive: ${sensitive.has(slug) ? slug : 'none'}`, 'leads: none', 'focus: none'].join('\n')
  const opts = { label: `${slug}:recheck`, phase: 'Check', schema: RESULT, model: 'opus' }
  try {
    return await agent(input, { ...opts, agentType: 'story-fact-checker' })
  } catch (e) {
    return await agent(`Read .claude/agents/story-fact-checker.md first: it is your role definition. Follow it exactly. Your input:\n\n${input}`, opts)
  }
}

function adjPrompt(slug, st) {
  return `You adjudicate a fact-check of ONE map story in the history-mapped repo (work from the repo root). Edit nothing.

Story: ${slug}. Its builder is \`grep -l 'slug="${slug}"' pipeline/map_stories/stories/*.py\`; its description, if any, api/resources/entity-descriptions/${slug}.md. Read the prose with \`scripts/capped.sh pipeline/.venv/bin/python3 -m pipeline.map_stories digest api/resources/map-stories/${slug}.json\` (\`--links\` for links); never Read the JSON. Sources: only the cached English Wikipedia articles via \`… research <QID> --section "<name>"\`; never WebFetch.

A fix pass edited this story; if its edits are still uncommitted, \`git diff -- <builder> <description>\` shows exactly what it changed. A fresh, independent checker then read the fixed story in report-only mode and listed the material errors below.

1. Judge each listed finding against the story and the source: true material (a reader would believe something false), tightening (real, misleads no one) or wrong.
2. For each true material error, mark it [introduced] if it sits in text the fix pass wrote or changed (per the diff), else [missed]. If the diff is empty (the fix pass is already committed), mark every error [missed], set introduced and bad_cuts to 0 and skip step 3.
3. Scan the diff's deletions: count in \`bad_cuts\` the supported claims the fix pass deleted (the source says them) whose loss leaves a step thinner or wrong.
Be strict both ways. Budget about 35 turns.

verdict ${st ? st.verdict : 'none'}; material ${st ? JSON.stringify(st.material) : '{}'}
findings:
${st ? st.findings : '(no result)'}
unresolved: ${st ? (st.unresolved || '').slice(0, 1500) : ''}`
}

const slugs = args.slugs || []
const checked = await parallel(slugs.map((s) => () => check(s)))
const by = {}
checked.filter(Boolean).forEach((r) => (r.stories || []).forEach((st) => { by[st.slug] = st }))
phase('Adjudicate')
const adj = await parallel(slugs.map((s) => () => agent(adjPrompt(s, by[s]), { label: `${s}:adjudicate`, phase: 'Adjudicate', schema: ADJ })))
return { checks: by, adjudications: adj.filter(Boolean) }
