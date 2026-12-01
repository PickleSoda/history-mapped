export const meta = {
  name: 'story-wave',
  description: 'A wave of new map stories: author, reviewer (one redo on REDO), the story-fact-checker in fix mode on every story, and for sensitive items an independent audit (report check + adjudicator) and a targeted fix',
  whenToUse: 'New map stories from catalogue items. args: {wide: [...items], battles: [...items], check: {model: "opus"|"sonnet"}, end_year: 2000}; items come from `catalogue emit` (slug, qid, name, kind, span, scope, description, note, review_note, sensitive, pacific, deep)',
  phases: [
    { title: 'Wide stories', detail: 'wide-story-author then wide-story-reviewer' },
    { title: 'Battles', detail: 'battle-author then battle-reviewer' },
    { title: 'Fact-check', detail: 'story-fact-checker, fix mode, one story per agent' },
    { title: 'Audit', detail: 'sensitive items: report-only check, Opus adjudicator, targeted fix' },
  ],
}

const VERDICT = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['PASS', 'FIXED', 'REDO'] },
    summary: { type: 'string', description: 'the reviewer return lines, verbatim' },
    reasons: { type: 'string', description: 'for REDO: what the author must fix; else empty' },
  },
  required: ['verdict', 'summary', 'reasons'],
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
    slug: { type: 'string' }, claimed: { type: 'integer' }, true_material: { type: 'integer' }, wrong: { type: 'integer' },
    introduced: { type: 'integer' }, bad_cuts: { type: 'integer' },
    list: { type: 'string', description: 'one line per real material error (or supported text wrongly cut), marked [introduced], [missed] or [cut]' },
    notes: { type: 'string' },
  },
  required: ['slug', 'claimed', 'true_material', 'wrong', 'introduced', 'bad_cuts', 'list', 'notes'],
}

const END = args.end_year || 2000
const BASE = `End the story by the year ${END}. Reader text never mentions the article, Wikipedia, "the source", the map, the date line or the tools: state a supported fact plainly, name the historian for a contested one, and put what the sources leave open in the uncertainty block. Run \`hints\` before you finish and resolve every lead.`
const PACIFIC = 'This story may cross the Pacific: routes MAY cross the 180° meridian. Keep every stored longitude between -180 and 180 and write a crossing leg as consecutive points either side (e.g. [178, 20] then [-178, 21]); never bend a route the long way round the world.'
const DEEP = 'Deep past: the timeline reaches 3 million BCE (logarithmic before 10,000 BCE). Convert "N years ago" to a year as 1950 - N, rounded to the nearest 500 (or 10,000 before 100,000 BCE). Give ranges, name the dating method or site when the article does, and say plainly where scholars disagree.'
const SENSITIVE = "Sensitive subject: neutral, encyclopedic wording that follows the source article's framing; contested numbers as ranges with who gives them; no loaded adjectives the article does not use; name places, perpetrators and victims as the article does; the real scholarly disputes in the uncertainty block."

async function roleAgent(type, input, opts) {
  try {
    return await agent(input, { ...opts, agentType: type })
  } catch (e) {
    return await agent(`Read .claude/agents/${type}.md first: it is your role definition. Follow it exactly. Your input:\n\n${input}`, opts)
  }
}

function rules(w) {
  return [w.note, BASE, w.pacific ? PACIFIC : 'Keep every route on one side of the 180° meridian.', w.deep ? DEEP : null, w.sensitive ? SENSITIVE : null]
    .filter(Boolean).join(' ')
}

function focus(w, extra) {
  return [w.sensitive ? SENSITIVE + ' Check every step for this.' : null, w.deep ? DEEP + " Check each step's year against the article's dates." : null,
    `The story must end by ${END}. Resolve every \`hints\` lead or say why it stands.`, w.review_note, extra].filter(Boolean).join(' ')
}

function spec(w, kind) {
  const wide = kind === 'wide'
  const authorInput = (feedback) => (wide
    ? [`slug: ${w.slug}`, `qid: ${w.qid}`, `name: ${w.name}`, `kind: ${w.kind}`, `span: ${w.span}`, `scope: ${w.scope}`,
      `links: ${w.links || 'none'}`, `description: ${w.description}`]
    : [`slug: ${w.slug}`, `qid: ${w.qid}`, `name: ${w.name}`, `year: ${w.year}`, `kind: ${w.kind || 'battle'}`]
  ).concat([`notes: ${rules(w)}`, `feedback: ${feedback || 'none'}`]).join('\n')
  return {
    kind, item: w, label: wide ? w.slug : w.slug.replace(/^(battle-of-|the-)/, ''), phase: wide ? 'Wide stories' : 'Battles',
    authorType: wide ? 'wide-story-author' : 'battle-author', reviewerType: wide ? 'wide-story-reviewer' : 'battle-reviewer',
    authorInput, reviewInput: (extra) => `slug: ${w.slug}\nqid: ${w.qid}${wide ? `\nscope: ${w.scope}` : ''}\nfocus: ${focus(w, extra)}`,
  }
}

async function authorReview(s) {
  const opts = { phase: s.phase, model: 'sonnet' }
  let author = await roleAgent(s.authorType, s.authorInput(null), { ...opts, label: `${s.label}:author` })
  let review = await roleAgent(s.reviewerType, s.reviewInput(null), { ...opts, label: `${s.label}:review`, schema: VERDICT })
  if (review && review.verdict === 'REDO') {
    log(`${s.label} REDO: ${review.reasons.slice(0, 200)}`)
    author = await roleAgent(s.authorType, s.authorInput(review.reasons), { ...opts, label: `${s.label}:author-redo` })
    review = await roleAgent(s.reviewerType, s.reviewInput('This is a redo; check the previous reasons were addressed: ' + review.reasons),
      { ...opts, label: `${s.label}:review-redo`, schema: VERDICT })
  }
  log(`${s.label}: ${review ? review.verdict : 'NO REVIEW'}`)
  return { label: s.label, slug: s.item.slug, kind: s.kind, author, verdict: review ? review.verdict : null, review: review ? review.summary : null }
}

async function factCheck(r, s) {
  if (!r || !(r.verdict === 'PASS' || r.verdict === 'FIXED')) return r
  const w = s.item
  const input = [`slugs: ${w.slug}`, 'mode: fix', `descriptions: ${w.description === 'yes' ? w.slug : 'none'}`,
    `sensitive: ${w.sensitive ? w.slug : 'none'}`, 'leads: none', `focus: ${w.pacific ? PACIFIC : 'none'}`].join('\n')
  const a = await roleAgent('story-fact-checker', input,
    { label: `${s.label}:fact-check`, phase: 'Fact-check', schema: RESULT, model: (args.check && args.check.model) || 'opus' })
  const st = a && a.stories && a.stories[0]
  if (st) log(`${s.label} fact-check: ${st.verdict} (material ${Object.values(st.material).reduce((x, y) => x + y, 0)}, tightening ${st.tightening})`)
  return { ...r, audit: st || null }
}

// Sensitive items: the fix pass is followed by an independent audit (calibration 2026-11-30: one pass left
// 2.7 material errors per sensitive story; audit plus targeted fix brought them to about 0).
function adjPrompt(slug, st) {
  return `You adjudicate a fact-check of ONE map story in the history-mapped repo (work from the repo root). Edit nothing.

Story: ${slug}. Builder: \`grep -l '${slug}' pipeline/map_stories/stories/*.py\`; description, if any, api/resources/entity-descriptions/${slug}.md. Read the prose with \`scripts/capped.sh pipeline/.venv/bin/python3 -m pipeline.map_stories digest api/resources/map-stories/${slug}.json\` (\`--links\` for links); never Read the JSON. Sources: only the cached English Wikipedia articles via \`… research <QID> --section "<name>"\`; never WebFetch.

The story is new and uncommitted; a fact-check pass has just edited it. A fresh, independent checker then read it in report-only mode and listed the findings below.
1. Judge each finding against the story and the source: true material (a reader would believe something false), tightening (real, misleads no one) or wrong.
2. List each true material error in \`list\`. This is a sensitive story: an unattributed contested death toll or a loaded word the article does not use counts as material.
Be strict both ways. Budget about 35 turns.

verdict ${st ? st.verdict : 'none'}; material ${st ? JSON.stringify(st.material) : '{}'}
findings:
${st ? st.findings : '(no result)'}
unresolved: ${st ? (st.unresolved || '').slice(0, 1500) : ''}`
}

async function audit(r, s) {
  const w = s.item
  if (!r || !r.audit || !w.sensitive) return r
  const base = [`slugs: ${w.slug}`, `sensitive: ${w.slug}`, `focus: ${w.pacific ? PACIFIC : 'none'}`]
  const rep = await roleAgent('story-fact-checker', base.concat(['mode: report', 'descriptions: none', 'leads: none']).join('\n'),
    { label: `${s.label}:audit-check`, phase: 'Audit', schema: RESULT, model: 'opus' })
  const st = rep && rep.stories && rep.stories[0]
  const adj = await agent(adjPrompt(w.slug, st), { label: `${s.label}:adjudicate`, phase: 'Audit', schema: ADJ, model: 'opus' })
  if (!adj || !adj.true_material) return { ...r, adjudication: adj || null }
  const leads = 'TARGETED PASS. An independent re-check and an adjudicator confirmed these material errors. Verify each against the source, fix it, and touch nothing else unless it is plainly wrong. Sensitive story: keep attribution; contested figures as ranges with who gives them.\n' + adj.list
  const fix = await roleAgent('story-fact-checker', base.concat(['mode: fix', `descriptions: ${w.description === 'yes' ? w.slug : 'none'}`, `leads: ${leads}`]).join('\n'),
    { label: `${s.label}:targeted-fix`, phase: 'Audit', schema: RESULT, model: 'opus' })
  const ft = fix && fix.stories && fix.stories[0]
  log(`${s.label} audit: ${adj.true_material} confirmed, targeted fix ${ft ? ft.verdict : 'FAILED'}`)
  return { ...r, adjudication: adj, targeted: ft || null }
}

// Interleave the tracks so both make progress; sensitive items first, so their checks start early.
const wide = (args.wide || []).map((w) => spec(w, 'wide'))
const bat = (args.battles || []).map((b) => spec(b, 'battle'))
const specs = []
for (let i = 0; i < Math.max(wide.length, bat.length); i++) {
  if (i < wide.length) specs.push(wide[i])
  if (i < bat.length) specs.push(bat[i])
}
specs.sort((a, b) => Number(!!b.item.sensitive) - Number(!!a.item.sensitive))

const results = (await pipeline(specs, (s) => authorReview(s), (r, s) => factCheck(r, s), (r, s) => audit(r, s))).filter(Boolean)
const tally = {}
for (const r of results) tally[`${r.kind} ${r.verdict}`] = (tally[`${r.kind} ${r.verdict}`] || 0) + 1
const checked = results.filter((r) => r.audit)
const material = checked.reduce((t, r) => t + Object.values(r.audit.material).reduce((x, y) => x + y, 0), 0)
log(`done: ${JSON.stringify(tally)}; ${specs.length - results.length} failed; ${checked.length} fact-checked, ${material} material findings`)
return { tally, checked: checked.length, material, results }
