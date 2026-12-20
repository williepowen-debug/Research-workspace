// spine_audit.workflow.js — weekly spine-reconciliation mini-audit (PROME).
//
// PURPOSE: boot-read/protocol docs accumulate canon-contradicting claims between
// Will-triggered deep audits (the 7/1 24-file audit found 9 of 24 files carrying
// rot, incl. a boot-read STATUS with a canon-contradicting push directive). This
// is the standing catch-all: 8 read-only readers over the 16-file spine set vs
// enumerated canon anchors. Companion to the deterministic canon-change mirror
// sweep (PROME/SYSTEM.md → Canonical → Mirrors map, CLOSEOUT Chunk-3 trigger).
//
// RUN (two steps, both required; DOCKET line 1777, 2026-12-20):
//   1. python3 PROME/tools/spine_sample.py --today YYYY-MM-DD --run N   (from the repo root; prints JSON;
//      N = this audit's ordinal, the STATUS stamp's last run number plus one)
//   2. Workflow({ scriptPath: "<repo>/PROME/tools/spine_audit.workflow.js",
//                 args: { today: "YYYY-MM-DD", run: N, sample: <that JSON object> } })
//   The script THROWS before any reader launches when `today` is missing, malformed or
//   not a real calendar date, or when `sample` is missing or is not this run's sample.
//   It no longer falls back to an "UNSTAMPED" run: at least four of audits 16 to 23 ran
//   that way on week zero (CATO SA23-1).
// CADENCE: when the PROME/STATUS.md header "Last spine audit" stamp is >7d
// (checked at boot step 8 / closeout Chunk 3). Update the stamp after each run.
// OUTPUT: consolidated per-file verdicts; PROME applies fixes same-session
// (pathspec commits; shared docs Will-gated) and re-stamps STATUS.
// COST: 10 agents: 9 readers (eight of two files, one of one file; 17 files) + 1 calendar
// (anchor) reader. Nine readers, not nine pairs of readers: each file is read by ONE reader.
//
// FIX-ROUND GUIDANCE (added 8/16, audit-#9 process review, Will-approved): prefer
// DELETE-AND-POINT over annotate-and-accrete. Dated correction parentheticals are
// themselves stale-able claims — one (the AD Am.#1 disambiguation) rotted through
// TWO re-bases before audit #9 caught it. Annotate only when the wrong text must
// stay readable as history; otherwise delete the stale copy and point at the owner.
//
// ANCHOR LEG (added 8/16, audit-#9 process review, Will-approved): the paired
// readers check the spine AGAINST DOCKET.tsv as canon, so an error INSIDE DOCKET
// is self-sealing — the audit would enforce it. The 8th reader samples ~8 future-dated
// PENDING rows (1+ days out; was 8+ while the boot fire-time scan covered the first 7 days —
// that scan retired 2026-10-31, WQ-578 G3, so the sample starts tomorrow, W2) and verifies
// them at their SOURCE ARTIFACTS. THE SAMPLE IS COMPUTED BY CODE, NOT BY THE READER
// (2026-12-20, DOCKET line 1777): PROME/tools/spine_sample.py owns eligibility and
// selection (k = min(8, N); position_j = (run + floor(j*N/k)) mod N, run = the audit's
// ordinal, so coverage does not depend on how many weeks pass between audits); the reader is
// handed the selected DOCKET lines. The retired rule (STEP = floor(N/8), first eight
// matches) could never reach the last rows of the list: 6 of 230 on 2026-12-20 (CATO
// SA23-4). History of the seed (day-of-month, then week counter): `git log -p` on this file.
//
// READING RULE (DAEDALUS 8/16 review, finding 3 — named residual, by design): the
// anchor leg tests DIVERGENCE, not truth. A row and its artifact sharing a wrong
// origin pass clean, and MISSING rows (the prose-only-catalyst class) are
// invisible to it — that class stays covered by registration discipline + the
// paired readers. Anchor CLEAN = "no row-vs-artifact contradiction in the
// sample," never "dates externally confirmed."

export const meta = {
  name: 'spine-audit',
  description: 'Weekly reconciliation of PROME boot-read/protocol docs against canon anchors',
  phases: [{ title: 'Audit', detail: '9 readers over 17 spine files (each file read once) + 1 DOCKET calendar-sample reader vs canon anchors' }],
}

// args must be a JSON OBJECT ({ today: "YYYY-MM-DD", sample: {...}, repo?: "/abs/path" }).
// A JSON-encoded STRING is parsed (the 7/28 run passed one). Anything else STOPS the run
// here, before phase() and before any agent() call.
let ARGS = args
if (typeof ARGS === 'string') { try { ARGS = JSON.parse(ARGS) } catch (e) { ARGS = null } }
function realDate(iso) {
  if (typeof iso !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(iso)) return false
  const y = parseInt(iso.slice(0, 4), 10), m = parseInt(iso.slice(5, 7), 10), d = parseInt(iso.slice(8, 10), 10)
  if (m < 1 || m > 12 || d < 1) return false
  const leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0
  return d <= [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
}
function checkArgs(a) {
  const how = ' Run `python3 PROME/tools/spine_sample.py --today YYYY-MM-DD --run N` from the repo root and pass args { today, run, sample }.'
  if (!a || typeof a !== 'object') return 'SPINE AUDIT STOPPED: no args object was passed.' + how
  if (!realDate(a.today)) return 'SPINE AUDIT STOPPED: args.today is missing, malformed or not a real calendar date (got ' + JSON.stringify(a.today) + ').' + how
  if (!Number.isInteger(a.run) || a.run < 1) return 'SPINE AUDIT STOPPED: args.run (this audit\'s ordinal, a whole number of 1 or more) is missing or invalid (got ' + JSON.stringify(a.run) + ').' + how
  const sm = a.sample
  if (!sm || typeof sm !== 'object' || !Array.isArray(sm.rows) || !Array.isArray(sm.positions) || typeof sm.eligible_count !== 'number')
    return 'SPINE AUDIT STOPPED: args.sample is missing or is not the output of spine_sample.py.' + how
  if (sm.today !== a.today) return 'SPINE AUDIT STOPPED: args.sample was computed for ' + JSON.stringify(sm.today) + ', not for today ' + a.today + '.' + how
  if (sm.run !== a.run) return 'SPINE AUDIT STOPPED: args.sample was drawn for run ' + JSON.stringify(sm.run) + ', not for run ' + a.run + '.' + how
  const want = Math.min(8, sm.eligible_count)
  if (sm.rows.length !== want || sm.positions.length !== want)
    return 'SPINE AUDIT STOPPED: args.sample holds ' + sm.rows.length + ' row(s) for ' + sm.eligible_count + ' eligible; expected ' + want + '.' + how
  const lines = sm.rows.map(r => r && r.line)
  if (lines.some(l => !Number.isInteger(l) || l < 1) || new Set(lines).size !== lines.length)
    return 'SPINE AUDIT STOPPED: args.sample has a missing, invalid or repeated DOCKET line number.' + how
  return null
}
const ARGS_ERROR = checkArgs(ARGS)
if (ARGS_ERROR) throw new Error(ARGS_ERROR)
const TODAY = ARGS.today
const SAMPLE = ARGS.sample
// S4 fix (8/9): repo path from args with fallback — was hardcoded only.
const REPO = (ARGS && typeof ARGS.repo === 'string' && ARGS.repo.startsWith('/'))
  ? ARGS.repo
  : '/home/willi/Research-workspace'

// The spine set: every doc PROME boot-reads or operates the session from,
// two per reader (one reader has a single file). Keep in sync with PROME/BOOT.md's boot sequence.
const GROUPS = [
  ['CLAUDE.md', 'PROME/CLAUDE.md'],
  ['PROME/BOOT.md', 'PROME/CLOSEOUT.md'],
  ['PROME/STATUS.md', 'PROME/SCRATCH.md'],
  ['PROME/ACTIVE_DECISIONS.md', 'HEARTBEAT.md'],
  ['PROME/GIT_COORDINATION.md', 'PROME/SYSTEM.md'],
  // S4 coverage fix (DAEDALUS 7/28 audit, shipped 8/9): the four omitted
  // protocol/spine docs join as two pairs — brought the set to 7/14 AT THAT TIME
  // (current count is stated once, below the skill-runner block).
  // PROME/HANDOFF.md left the set 2026-12-20 (WILL_QUEUE 949): a retired stub (WQ-658 A),
  // unchanged since 2026-11-09. AUTONOMY keeps its reader, so the reader count is unchanged.
  ['PROME/AUTONOMY.md'],
  ['PROME/MACHINE_LOCAL.md', 'PROME/COMPLETION_SPEC.md'],
  // Skill-runner coverage (8/29, Will-approved): the `.claude/skills/` runners
  // execute the manuals already in this set, but were in NO audit — so the
  // root<->PROME parity gate reported green while /boot omitted five of
  // BOOT.md's steps. Parity compares the two COPIES, never a copy to its
  // manual; this set is the only instrument that can see runner<->manual drift.
  // SCOPED TO ONE PAIR ON PURPOSE: /boot and /closeout are the only runners with
  // a prose manual to diverge FROM (/coldread cites no manual; /reconcile and
  // /spineaudit point at an agent def and this script). Adding those three would
  // buy 2 readers/week of coverage over a near-zero divergence surface — the
  // "more work for little benefit" test. Add them IF they ever grow a manual.
  ['PROME/.claude/skills/boot/SKILL.md', 'PROME/.claude/skills/closeout/SKILL.md'],
  // Companion coverage (spine audit 19 residue, D:L1084, 2026-11-11): the rotations
  // moved live closeout and boot procedure into these two files and no reader
  // owned them. 9 readers / 17 files since 2026-12-20 (+ 1 DOCKET calendar reader).
  ['PROME/CLOSEOUT_PROCEDURES.md', 'PROME/BOOT_MODULES.md'],
]

const CANON = `CANON ANCHORS (read these FIRST; they win on any conflict):
- Git/push/commit protocol: ${REPO}/CLAUDE.md "Git Protocol" section (serial multi-machine; a non-ff abort is ROUTINE — recovery is root Git Protocol session-end step 3 IN FULL: the incoming-vs-dirty-path overlap check FIRST, then 'git pull --rebase --autostash' + re-push; escalate to Will only on a rebase conflict outside your own dir or a non-ff that persists through a completed rebase-and-re-push cycle — a bare recurrence is ordinary traffic; ALL git ops from repo root; pathspec commits only).
- Machine model: ${REPO}/PROME/MACHINE_LOCAL.md (serial multi-machine, desktop <-> laptop, one box at a time).
- Forward catalyst dates: ${REPO}/PROME/DOCKET.tsv (canonical docket — prose date claims must match it).
- Roster/classification: ${REPO}/PROME/ROSTER.md.
- Trigger bands/levels: ${REPO}/FORGE/tools/market-data/config.py + ${REPO}/AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md (HY >280 X1 / <260 two-closes re-kill; NEVER cite market LEVELS as current from state files — only band DEFINITIONS are checkable).
- Mirror map: ${REPO}/PROME/SYSTEM.md "Canonical -> Mirrors" table (which doc owns which fact).
- Skill-runner layering (Will-ruled 2026-08-29, BOTH directions are defects): files under .claude/skills/*/SKILL.md are RUNNERS over a manual (/boot -> PROME/BOOT.md, /closeout -> PROME/CLOSEOUT.md; /reconcile -> NONE — its SKILL is its own home, .claude/agents/anvil.md is the clerk's CONTRACT not a manual (reconciled 2026-10-02, audit #15); /spineaudit -> PROME/tools/spine_audit.workflow.js). Manuals own RULES + REASONS; runners own SEQUENCE + COMMANDS and point back. (a) A numbered step, required read, or trigger-gated residual present in the manual but ABSENT from its runner is a defect — the runner is what executes, so a step only in the manual never runs. (b) A RULE stated only in a runner and absent from its manual is a defect — it is invisible to this audit and to a cold reader. Check both directions explicitly; do not assume a runner is complete because it cites the manual.`

const SCHEMA = {
  type: 'object',
  properties: {
    files: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          file: { type: 'string' },
          verdict: { type: 'string', enum: ['CLEAN', 'FLAG'] },
          // calendar reader only: one entry per DOCKET line it was handed (coverage is compared below)
          checked: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                line: { type: 'integer' },
                result: { type: 'string', enum: ['SUPPORTED', 'CONTRADICTED', 'COULD_NOT_CHECK', 'ROW_CHANGED'] },
                basis: { type: 'string' },
              },
              required: ['line', 'result', 'basis'],
            },
          },
          issues: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                severity: { type: 'string', enum: ['blocking', 'minor'] },
                description: { type: 'string' },
                location: { type: 'string' },
              },
              required: ['severity', 'description', 'location'],
            },
          },
        },
        required: ['file', 'verdict', 'issues'],
      },
    },
  },
  required: ['files'],
}

function prompt(pair) {
  return `You are a READ-ONLY spine auditor in a multi-agent research repo. Do NOT edit, write, commit, or run any state-changing command. Today is ${TODAY}.

Repo root: ${REPO}. Your ${pair.length === 1 ? 'file' : pair.length + ' files'}: ${pair.map(f => REPO + '/' + f).join(' and ')}

ACCEPTED RESIDUE: first read ${REPO}/PROME/reports/SPINE_ACCEPTED_RESIDUE.md. It lists minor items PROME has already looked at and accepted or deferred, with reasons. Do NOT report an item listed there again, unless you judge it has become blocking; then report it and say it was on the list.

${CANON}

For EACH of your files:
1. Read it ENTIRELY — including the spine below any fresh header (append-on-top docs rot in the body while the header stays current).
2. Check every load-bearing DIRECTIVE and CLAIM against the canon anchors above: push/git rules, machine-model phrasing, catalyst dates (vs DOCKET.tsv), roster names, trigger-band definitions, ownership claims.
3. Check internal consistency: does the header contradict a row/section below? Do two sections state different rules?
4. Spot-check outbound file pointers (backticked paths) — do they exist on the filesystem? A line that itself declares a path dead/retired is fine.
5. Ignore market LEVELS (prices/spreads change daily by design and state files self-flag "refresh before citing") — flag only stale RULES, DATES, BANDS, POINTERS, and contradictions.

Severity: 'blocking' = a directive/date/band a boot reader would act on wrongly; 'minor' = wording drift, dated phrasing, cosmetic. Verdict CLEAN only if zero blocking issues. Be precise with locations (section name + approximate line). Do not pad — an empty issues list on a genuinely clean file is the correct output. Your final action: return the structured output.`
}

// Anchor leg: the reader is handed the rows spine_sample.py selected (see header).
function anchorPrompt() {
  const list = SAMPLE.rows.map(r => `- DOCKET line ${r.line} · date cell "${r.date}" · owner "${r.owner}" · begins: ${JSON.stringify(String(r.description_head).slice(0, 90))}`).join('\n')
  return `You are a READ-ONLY canon-anchor auditor in a multi-agent research repo. Do NOT edit, write, commit, or run any state-changing command. Today is ${TODAY}.

CONTEXT: the weekly spine audit checks PROME's boot-read docs AGAINST ${REPO}/PROME/DOCKET.tsv as canon — so an error INSIDE DOCKET is self-sealing (views get "corrected" toward it). You audit a sample of the future-dated PENDING rows against the rows' own source artifacts. The sample was chosen by a script; do NOT choose rows yourself and do NOT redo the selection.

YOUR ${SAMPLE.rows.length} ROW(S), by physical line number in ${REPO}/PROME/DOCKET.tsv (rows are TAB-separated: date, description, owner, status, source, notes). Read each with a line-addressed read, e.g. sed -n '<line>p':
${list}

For EACH row above:
1. Read the whole row at that line. If the row at that line no longer begins with the date and text shown above, the file changed after the sample was drawn: report result ROW_CHANGED for that line and go on.
2. Read the file(s) named in its source field (and notes-field pointers where the source is thin) and check: (a) the pointer EXISTS; (b) the artifact SUPPORTS the row's date — a row self-declared "~approximate" or "~TARGET/SLIPPABLE" passes unless the artifact names a DIFFERENT date; (c) the OWNER matches the artifact; (d) STATE — the artifact does not show the catalyst already resolved/graded/retired/superseded while the row still says PENDING; (e) the row's own description does not direct work that its status or notes show is finished or void.
3. NOT findings: an artifact that is merely stale or not recently updated (you are testing CONTRADICTION, not freshness) · market levels · the inherent uncertainty of declared-slippable dates.

Return ONE files[] entry with file "PROME/DOCKET.tsv (anchor sample)". In its "checked" property return EXACTLY ONE entry per row above, with its line number, a result (SUPPORTED · CONTRADICTED · COULD_NOT_CHECK · ROW_CHANGED) and a one-line basis naming the artifact you read. A row you could not check is COULD_NOT_CHECK, never omitted and never SUPPORTED. Put each contradiction in "issues" as well. Verdict CLEAN only if zero blocking issues. Severity "blocking" = a date/state/owner a boot reader would act on wrongly when the row comes due; "minor" = pointer or wording drift. Do not pad — an all-SUPPORTED sample is a valid and useful result. Your final action: return the structured output.`
}

// READER MODEL (2026-11-13): readers never inherit the session model. Will's standing rule
// (WQ-447 A, 2026-10-15): Fable is PROME-only; multi-file auditors run on Opus.
const READER_MODEL = 'opus'

phase('Audit')
const results = await parallel([
  ...GROUPS.map(pair => () =>
    agent(prompt(pair), { label: 'spine:' + pair.map(p => p.split('/').pop()).join('+'), schema: SCHEMA, model: READER_MODEL })),
  // An empty population launches no calendar reader; the result says so.
  ...(SAMPLE.rows.length ? [() => agent(anchorPrompt(), { label: 'anchor:DOCKET-sample', schema: SCHEMA, model: READER_MODEL })] : []),
])

const asList = v => (Array.isArray(v) ? v : [])
const files = results.filter(Boolean).flatMap(r => asList(r.files)).filter(f => f && Array.isArray(f.issues))
const blocking = files.flatMap(f => f.issues.filter(i => i.severity === 'blocking').map(i => ({ file: f.file, ...i })))

// Calendar coverage: what was selected against what the reader returned (AC7). A selected
// line with no returned entry, or returned COULD_NOT_CHECK or ROW_CHANGED, is NOT covered.
const selected = SAMPLE.rows.map(r => r.line)
const anchorResult = SAMPLE.rows.length ? results[GROUPS.length] : null
// Tolerate a malformed reader return: only well-formed entries count (independent read M3, M4).
const returned = asList(anchorResult && anchorResult.files).flatMap(f => asList(f && f.checked)).filter(c => c && typeof c === 'object')
const returnedLines = returned.map(c => c.line)
const COVERED = ['SUPPORTED', 'CONTRADICTED']
const anchor = {
  today: TODAY,
  run: SAMPLE.run,
  eligible_count: SAMPLE.eligible_count,
  k: SAMPLE.rows.length,
  arithmetic: SAMPLE.arithmetic,
  positions: SAMPLE.positions,
  docket_crc32: SAMPLE.docket_crc32,
  selected_rows: SAMPLE.rows,
  excluded_pending_rows: SAMPLE.excluded_pending_rows,
  empty_population: SAMPLE.rows.length === 0,
  reader_returned: !!anchorResult,
  checked: returned,
  missing_lines: selected.filter(l => !returnedLines.includes(l)),
  not_covered_lines: returned.filter(c => !COVERED.includes(c.result)).map(c => c.line),
  unrequested_lines: returnedLines.filter(l => !selected.includes(l)),
  coverage_note: SAMPLE.coverage_note,
}
const readersMissing = GROUPS.filter((pair, i) => !results[i] || asList(results[i].files).length < pair.length).map(pair => pair.join(' + '))
log(`${files.length} files audited; ${files.filter(f => f.verdict === 'FLAG').length} flagged; ${blocking.length} blocking; calendar sample ${anchor.k} of ${anchor.eligible_count} eligible, ${anchor.missing_lines.length} missing, ${anchor.not_covered_lines.length} not covered; ${readersMissing.length} reader(s) returned nothing`)
return { files, blocking_count: blocking.length, anchor, readers_without_result: readersMissing }
