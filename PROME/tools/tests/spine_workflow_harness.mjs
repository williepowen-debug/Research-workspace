// Runs PROME/tools/spine_audit.workflow.js with its Workflow globals replaced by stubs, so the
// date guard, the sample checks and the coverage comparison can be tested without launching a
// reader (DOCKET line 1777). Usage: node spine_workflow_harness.mjs <workflow.js> < scenario.json
// scenario: { args: <any>, anchorReturn?: "all" | "drop-one" | "none" | "could-not-check-one" }
import { readFileSync } from 'node:fs'
const src = readFileSync(process.argv[2], 'utf8').replace(/^export const meta/m, 'const meta')
const scenario = JSON.parse(readFileSync(0, 'utf8'))
const calls = []
let phases = 0
const agent = async (prompt, opts) => {
  calls.push({ label: opts.label, model: opts.model, prompt })
  if (!opts.label.startsWith('anchor:')) return { files: [{ file: opts.label, verdict: 'CLEAN', issues: [] }] }
  const mode = scenario.anchorReturn || 'all'
  if (mode === 'none') return null
  if (mode === 'empty-object') return {}
  let lines = [...prompt.matchAll(/^- DOCKET line (\d+) /gm)].map(m => parseInt(m[1], 10))
  if (mode === 'drop-one') lines = lines.slice(1)
  const checked = lines.map((line, i) => ({ line, result: (mode === 'could-not-check-one' && i === 0) ? 'COULD_NOT_CHECK' : 'SUPPORTED', basis: 'stub' }))
  if (mode === 'bad-entries') { checked[0] = null; checked[1] = { line: lines[1], basis: 'no result' }; checked[2] = { line: lines[2], result: 'FINE', basis: 'x' } }
  return { files: [{ file: 'PROME/DOCKET.tsv (anchor sample)', verdict: 'CLEAN', issues: [], checked }] }
}
const parallel = async fns => Promise.all(fns.map(f => f()))
const phase = () => { phases += 1 }
const log = () => {}
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const run = new AsyncFunction('args', 'agent', 'parallel', 'phase', 'log', src)
let out
try {
  const result = await run(scenario.args, agent, parallel, phase, log)
  out = { threw: false, result }
} catch (e) {
  out = { threw: true, message: String(e.message) }
}
out.agent_calls = calls.length
out.phases = phases
out.labels = calls.map(c => c.label)
out.models = [...new Set(calls.map(c => c.model))]
out.anchor_prompt = (calls.find(c => c.label.startsWith('anchor:')) || {}).prompt || null
process.stdout.write(JSON.stringify(out))
