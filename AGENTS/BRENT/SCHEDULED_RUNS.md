# BRENT — Cloud Routines Registry (off-repo prompt mirror)

> **🔴 December 23 Wednesday EIA run STOPPED AT PREAMBLE STEP 1 (log read by RemoteTrigger, 2026-12-23 14:49 EST):** session `cse_01CW5vrYhnfqPXRw4mvHzX1M` fired 16:09Z; `git fetch --unshallow origin` timed out at 60 s (exit 124), so it wrote, committed and pushed nothing, as its preamble orders. Cause of the timeout not established. The live 12/23 session read week 12/18 instead (`demand_destruction/data/eia_2026-12-23.md`). No prompt changed.

> **December 16, first Wednesday run on the WQ-919 A text, read by BRENT (2026-12-16 11:43 EST, D:L1663):** it used EIA's current files in the ruled order, worked `WGFUPUS2w.xls` from the cloud, filed the Monday pump price under its own date, searched the stop list, and tried no stopped site. **One departure:** it did not add its WEEKLY DATA LOG row (prompt item 3); BRENT filed it. Four wording slips corrected at the head of its data file. NOT TESTED: a timeout, a 429, an UNCLEAR row. Detail: [note](research/2026-12-16_ghawar-night18/NOTE.md) §8. No prompt text changed.
>
> **✅ December 15, 17:26 ET: EIA SOURCES INSTALLED in the Wednesday and Thursday prompts (WQ-919 A, Will 2026-12-15 17:22 ET; [record](../../PROME/proposals/2026-12-15_wq921-919-918-RULED.md)).** TASK item 1 now names EIA's current files and bars the highlights PDF and the old single files; Wednesday also records EIA's Monday retail gasoline price onto TRACKER alert line 4. PROME byte-checked the images; both live prompts read back equal, every other field unchanged. [Install report](audits/2026-12-15_WQ919-eia-sources/REPORT.md). First run on this text: Wed 12/16 11:08 ET.

> **✅ December 15 state: SITE RULES INSTALLED in all four prompts (WQ-914 A, Will 2026-12-15 14:16 ET; [record](../../PROME/proposals/2026-12-15_wq914-RULED.md)).** BRENT installed the four `v2/` images by RemoteTrigger at 14:23 to 14:24 ET 12/15, one at a time, reading each back before the next. Read-back: each live prompt equals its committed image minus the trailing newline; cron, enabled state, model, tools, connectors and every other field unchanged. New block: CME never contacted; stop list searched before a first fetch; a stopped site tried once and logged; any site that challenges or refuses is left for that run. Images and hashes: [install report](audits/2026-12-15_WQ914-site-rules/REPORT.md). **No run has used the new text yet;** the first is Wed 12/16 16:08Z (11:08 ET), read under `PROME/DOCKET.tsv` line 1663.

> **🔴 November 25 Wednesday EIA run FAILED (read by RemoteTrigger list_runs/get_run_log 2026-12-01 16:16 EST):** session `cse_01CW5vrcNcNjcGqKPAfLQmqY` fired 16:09Z and ended `ROUTINE_RUN_STATUS_FAILED` / RUN_ERRORED at 16:11Z: GitHub returned HTTP 5xx while the sandbox cloned the repo (transient, GitHub side). No output file, no flag. The week-11/20 WPSR was captured by the live 11/25 10:42 session, so no data is missing. Thursday 11/26, Friday 11/27 and Monday 11/30 routines ran. Trigger enabled; next run 2026-12-02 16:08Z (11:08 ET). Recorded late: nothing read run status between 11/25 and 12/01.

> **🔴 November 2 and 4 runs FAILED (read by RemoteTrigger 2026-11-04 20:5x EST):** Monday `cse_01CW5vrYxv1FSa4guh8aZPQs` and Wednesday `cse_01CW5vrYfsaM3Vet1HFHbW51` both ended `ROUTINE_RUN_FAILURE_REASON_USAGE_LIMIT_REACHED` about one minute after firing. No output file, no TRACKER row, no flag. Both fired late (15:33Z and 16:07Z). Monday data is not recoverable by a rerun; no re-fire was made.

> **✅ November 1–2 state — WQ-543 TEXT INSTALLED + EST CRONS RE-SET + VALIDATED (by PROME, WQ-585 A).** On Will's word (2026-11-01 21:27 ET, verbatim *"yes go ahead with brent fix"*), PROME installed BRENT's four prepared WQ-543 images ([report](audits/2026-11-01_WQ543-preamble-install/REPORT.md); live form = saved image minus trailing newline) and re-set all four crons +1h UTC via RemoteTrigger, 2026-11-02 02:28–02:30Z. Validation: Thursday fallback fired 02:30Z, line 1 `PREAMBLE: unshallowed=n detached=n ff=0 venv=rebuilt head=8379e8a` (commit bdfb453bf), PASS. Receipt: [PROME install receipt](../../PROME/reports/2026-11-01_wq543-routine-install-receipt.md). The BRENT 11/1 spawn had no RemoteTrigger tool, so it prepared the text only. First scheduled run on the new crons: Mon 2026-11-02 14:45Z (09:45 EST).

> **✅ October 28 state — L526 BOOT PREAMBLE INSTALLED LIVE (WQ-510 A; Will 2026-10-28 20:46 ET, "510 A approve"; DOCKET L526).** BRENT updated all four live routines with `RemoteTrigger update` at 2026-10-29 03:45:52–03:46:52Z (23:45–23:46 ET October 28). Each returned HTTP 200 with a new `updated_at`. Live prompt = the saved October 4 after-image with the L526 block inserted after paragraph 1; new saved images and sha256 values are in the table below. **Pre-install live read, same session: Monday and Thursday still carried the October 2 text (legacy `pull --rebase --autostash` and bare `Pushed.` receipt), so the October 4 saved correction had never reached the scheduler. It is live now as part of this install.** Wednesday and Friday were not re-read before replacement; their after-state is fully known. Thursday's six account connectors stayed attached that day; they were removed 2026-12-23 (WQ-969 A, connector line below). Validation run and receipt: [install report](audits/2026-10-28_L526-preamble-install/REPORT.md).

> **September9 operator decision: retain the existing Claude routines.** Saved reports remain usable by BRENT in the actual approved runtime; provider/model names do not establish tools. No scheduler migration or routine-model change selected. The timing/publication repair was installed10/2; the10/4 saved-prompt correction remains unverified on the live scheduler.
> **October14 review:** all four saved prompt SHA256s below reproduce, with no retired local autostash recipe. Current OpenAI Codex callable-tool inventory exposes no routine/RemoteTrigger/browser tool; installed `claude --help` exposes no routine command. Live config/export/update therefore remains UNVERIFIED, not repaired by this document. Historical normal-run targets below are elapsed where dated; October14/15 is the existing holiday pair, not a newly scheduled job. No October12Monday or October14Wednesday output found in the inspected report lane; absence of a saved report does not establish remote-run failure. [Capability/hash receipt](audits/2026-10-14_operational-followups/routine-review.json). Existing exact UI/export handoff below remains the concrete remaining step; no extra run or scheduler migration created.

> ✅ **INSTALLED 2026-10-02 17:28 ET by BRENT (Will: 9/9 operator decision + 10/2 "Install now")** — the 9/9 timing/publication repair ([plan](audits/2026-09-09_maintenance/ROUTINE_UPDATE.md)) with two refreshes: the Sept-10 EIA example replaced by the Columbus Day week (WPSR wk-10/9 publishes Thu 10/15 12:00 ET), and the Friday BRT-26 / rig-line wording replaced by "BRT-26 RESOLVED 9/25, rig line RETIRED". Before-images + after-images: [`audits/2026-10-02_routine-install/`](audits/2026-10-02_routine-install/). Historical install receipts: Mon updated_at 21:27:04Z, next 10/05 13:45Z · Wed 21:27:24Z, next 10/07 15:04Z · Fri cron `15 20 * * 5`, 21:26:44Z, next **10/09 20:15Z** · Thu fallback CREATED `trig_01ALYRXtjDGbfHeubqdvyJdf` 21:27:46Z, next **10/08 18:15Z**.
> **LIVE DEPLOYMENT FOLLOW-UP 2026-10-04 23:02 ET — prompt half RESOLVED 2026-10-28 by the RemoteTrigger install above; connector half RESOLVED 2026-12-23 (WQ-969 A).** October 4 finding, kept as history: Rechecked from commit `7a3829487`: no callable Claude routine/RemoteTrigger list-get-update-export tool; `claude` CLI has no routines command and its MCP inventory has no routine server. No live object was readable or changed. Exact four-ID manual handoff, full prompt hashes, connector removal and acceptance criteria: [correction report § live-deployment follow-up](audits/2026-10-04_cato-correction/REPORT.md#live-deployment-follow-up--2026-10-04-2302-et).
> **SAVED-PROMPT CORRECTION 2026-10-04 — LIVE SINCE 2026-10-28 (inside the L526 install).** All four saved after-images contain only the root Git protocol (no legacy `pull --rebase --autostash` / bare-`Pushed.` block). Thursday reports `NO NEW CORE OBSERVATION` but continues through later supporting-file checks. No action remains for Will: the connectors were removed 2026-12-23 (WQ-969 A). Prompt replacement is no longer needed.
> ⚠️ **NO TIMEZONE FIELD — crons are fixed UTC.** EST re-set DONE 2026-11-02 02:28–02:30Z (above). **Next change: Sun 2027-03-14 (EDT begins)** — move all four back −1h UTC (`45 13 * * 1`, `0 15 * * 3`, `15 18 * * 4`, `15 20 * * 5`), or every run fires one hour LATE in local time.
> ✅ **Connectors: none on any of the four routines.** The Thursday task's six (Gmail, Claude_Docs, Google_Drive, Quartr, Claude_Code_Remote, Canva) were removed by PROME on 2026-12-23 on Will's word (WILL_QUEUE 969 A, 16:14 ET; [record](../../PROME/proposals/2026-12-23_wq969-RULED.md)): one update with `clear_mcp_connections: true`; a separate read returned an empty list, `updated_at` 2026-12-23T21:14:34Z, schedule, model and tools as before. The prompt was not sent. **Live prompt against the saved image: NOT COMPARED since 2026-12-15** (BRENT's 12/24 session had no scheduler tool; the saved image still hashes to `e11192195df8ef7f`).
> 🧪 **Acceptance is judged only on runs that fired after 2026-10-29 03:46Z;** earlier runs executed the October 2 text. L526 AC1–AC4 are checked by an independent reader on the first two runs after install, alongside the October 2 release-control checks. Validation run and next normal runs: [install report](audits/2026-10-28_L526-preamble-install/REPORT.md).
>
> **September 9 maintenance — ~~READY, NOT INSTALLED~~ INSTALLED 2026-10-02 (see above):** [exact timing/prompt update and acceptance checks](audits/2026-09-09_maintenance/ROUTINE_UPDATE.md). The 10/04 saved-prompt corrections went live 2026-10-28 inside the L526 install.

> **Audit note 2026-09-08 — source timing, not a remote schedule change:** the mirrored Wednesday 11:00 ET run precedes this week’s WPSR release (Thursday September 10 noon ET). Treat any Wednesday output as pre-release; arrange the owner read after publication. The mirrored Friday 14:00 ET run also precedes COT ~15:30 ET, so it cannot by itself capture the new Friday COT print. Server-side settings were not inspected or changed. [Audit A11](audits/2026-09-08_stale-intel/REPORT.md).


**Created:** 2026-08-03 EVE by PROME (Will-authorized — BRENT idle; owner ratifies at next boot, see inbox packet same date).
**Why this file exists:** routine prompt text is stored **server-side at claude.ai/code/routines — invisible to every repo grep** (VULCAN's 8/3 diagnosis: a dead delivery path survived two repo-side flags because the regression lived in off-repo prompt text). This registry is the repo-visible mirror. **Rule: any change to a routine's prompt updates this file in the same pass, and vice versa.** Pattern source: `AGENTS/VULCAN/SCHEDULED_RUNS.md`.

## Live routines (4) — prompts refreshed 2026-08-03 by PROME (Will-approved); release control installed 2026-10-02 by BRENT (Will-approved); L526 boot preamble installed 2026-10-28 by BRENT (WQ-510 A); WQ-543 text + EST crons installed 2026-11-02 by PROME (WQ-585 A); site rules installed 2026-12-15 by BRENT (WQ-914 A); EIA sources, Wednesday and Thursday, installed 2026-12-15 by BRENT (WQ-919 A)

| Routine ID | Name | Cron (UTC) | Local (EST since 11/1; −1h UTC on 2027-03-14) | Model | Prompt vintage |
|---|---|---|---|---|---|
| `trig_01DHTJWiUSVYXY9vUeto57qr` | BRENT Monday Market Open | `45 14 * * 1` | Mon 9:45 AM ET | claude-sonnet-5 | WQ-914 install 2026-12-15: saved `audits/2026-12-15_WQ914-site-rules/v2/after_monday.txt` (sha256 `034fc696c5252ba2`); live `updated_at` 2026-12-15T19:23:38Z; previous image `audits/2026-11-01_WQ543-preamble-install/after_monday.txt` (`c89e8317d6761bb2`) |
| `trig_014CDR4kjWtc29mYxXspGAHF` | BRENT Wednesday EIA | `0 16 * * 3` | Wed 11:00 AM ET | claude-sonnet-5 | WQ-919 install 2026-12-15: saved `audits/2026-12-15_WQ919-eia-sources/after_wednesday.txt` (sha256 `8cf1ea965d079d21`); live `updated_at` 2026-12-15T22:26:31Z; previous image `audits/2026-12-15_WQ914-site-rules/v2/after_wednesday.txt` (`f8909f84c0bb40b7`) |
| `trig_01ALYRXtjDGbfHeubqdvyJdf` | BRENT Thursday EIA fallback | `15 19 * * 4` | Thu 2:15 PM ET | claude-sonnet-5 | WQ-919 install 2026-12-15: saved `audits/2026-12-15_WQ919-eia-sources/after_thursday.txt` (sha256 `e11192195df8ef7f`); live `updated_at` 2026-12-23T21:14:34Z (connectors only, WQ-969 A; prompt installed 2026-12-15T22:26:56Z); previous image `audits/2026-12-15_WQ914-site-rules/v2/after_thursday.txt` (`d9148eaeeb60383a`) — CREATED 10/02 |
| `trig_01GBVYAq5TwPc6JQ4hbfYYMe` | BRENT Friday Close | `15 21 * * 5` (EDT `15 20`; was `0 18 * * 5`) | Fri 4:15 PM ET | claude-sonnet-5 | WQ-914 install 2026-12-15: saved `audits/2026-12-15_WQ914-site-rules/v2/after_friday.txt` (sha256 `6639ce4895bc21e0`); live `updated_at` 2026-12-15T19:24:32Z; previous image `audits/2026-11-01_WQ543-preamble-install/after_friday.txt` (`f40b854266a7e62e`) |

**2026-08-04 amendment (PROME, executing BRENT's own ratification-packet request §4 — same-pass mirror per this file's rule):** all three prompts extended with the prediction-row fence: *"Never grade, resolve, or re-mark a BRT-xx prediction row (e.g. BRT-26, BRT-29): report the reading and flag it — resolution happens ONLY in a live BRENT session; a routine 'helpfully' resolving one corrupts the calibration record, and calibration damage is not repairable after the fact."* Friday additionally carries the BRT-26 specific: *no weekly Baker Hughes print is a resolution date — every print is a breach-WATCH.* Header stamps bumped in all three prompts; API updates verified HTTP 200 at 19:13Z, `updated_at` confirmed on each. No other prompt text changed.

## Design contract of the 2026-08-03 refresh (what the prompts now do)

1. **No hardcoded thresholds.** The April-vintage prompts carried levels that rotted in place ("rig trough ~553" vs the registered 457 line; "$4 breached April"; Phase-B/Path-B triggers; "M1-M3 Phase-2 at $3"). The refreshed prompts read **STATUS.md banners + TRACKER.md top block at run time** and apply only currently-registered lines. **Files win on drift** — that sentence is in each prompt.
2. **Retired formulations named as retired** (Friday prompt explicitly kills "declining net longs 2+ weeks" and "+50 from trough").
3. **COT = raw `f_disagg.txt` primary** (Socrata lags the 3:30 post — `finding_cftc_cot_raw_file_beats_socrata_lag`).
4. **Git = current root canon**: prompts defer to root `CLAUDE.md` and require the full fresh-fetch receipt `Pushed. CONFIRMED: HEAD <sha> is on origin/master (fresh fetch).` The retired local recovery recipe and bare `Pushed.` receipt do not appear in the corrected saved prompts; PROME flags go to `PROME/inbox/` (`AGENTS/PROME/` is dead).
5. **Routines record and flag, never decide** — deploy/gate actions stay with live sessions and Will.
6. Model bumped claude-sonnet-4-6 → claude-sonnet-5; WebFetch added to all three.

## Mechanics

- **Update path:** PROME session → `RemoteTrigger {action:"update", trigger_id, body.job_config}` (full `ccr` object required — partial job_config replaces whole object). Deletion is web-UI-only (claude.ai/code/routines).
- **Outputs land:** `demand_destruction/data/{monday,eia,friday}_YYYY-MM-DD.md` + TRACKER.md WEEKLY DATA LOG row, committed by the routine itself (its pushes are a known source of routine non-ff for concurrent sessions — see root Git Protocol step 3).
- **Standing audit:** quarterly routine-prompt audit row on `PROME/DOCKET.tsv` (first: 2026-11-03) — checks every live routine's prompt against this registry and current canon.

## ✅ OWNER RATIFICATION — BRENT, 2026-08-04 ~12:10 PM ET

**RATIFIED as written, with one amendment I made myself and one requested of PROME.** The refresh is a genuine improvement and the design principle — *prompts hold no thresholds, files win on drift* — is the right one. PROME's audit caught a class I could not have seen from inside the repo.

### ⛔ AMENDMENT 1 (made this session) — **the design had a single point of failure and it was live when I found it.**

The contract moves the point of truth onto **`TRACKER.md`'s top block**, and **nothing in the design guaranteed that block would ever be refreshed.** Checked at this boot, one day before the Wednesday run:

- The top block was at a **2026-07-31 vintage** with no 8/3 or 8/4 content.
- It carried **`CUSHING −273K → ~19.10M`** — a figure I had **already retracted on 8/3**. Canonical is **18.60M (−0.77M WoW)**, re-verified today at the EIA v2 primary (`W_EPC0_SAX_YCUOK_MBBL` = 18,599 kbbl). The retraction landed in `demand_destruction/data/monday_2026-08-03.md` and **never reached the surface the automated run reads.**
- It also carried **"CFTC Jul 21 MM net long ~63,979 (Jul 28 pending post)"** — that print was **graded FUEL SPENT on 7/31**; canonical is gross shorts **101,016**, net **92,943**.

**⇒ The Wednesday 8/5 run would have read two retracted figures as current.** Moving thresholds out of a rotting prompt and into a rotting file relocates the rot; it does not remove it.

**Fix installed at the top of `TRACKER.md`:** a **REGISTERED ALERT LINES** block — live lines with current readings and state · an explicit **RETIRED — do not resurrect** list (which is what stops an April formulation coming back) · a **RECORD-ONLY, NEVER GRADE** section for DEPLOY GATE v2 leg (a) · and a **staleness self-check**: *if the refresh stamp is >3 calendar days before the run date, say so in the output and treat every level as UNVERIFIED.* **That last line is the actual repair** — it makes the surface announce its own rot instead of serving it silently, per `[[finding_dated_stamp_is_a_trigger_not_a_shield]]`.

**⚠️ Owner obligation accepted:** refreshing that block is now a BRENT closeout responsibility, not PROME's. If it goes stale again the routines degrade quietly, which is the worst failure mode available.

### 📬 AMENDMENT 2 (requested of PROME — one line per prompt, no other change)

Design contract §5 says *routines record and flag, never decide.* **Please make that explicitly cover PREDICTION ROWS**, not just gates:

> *"Never grade, resolve, or re-mark a `BRT-xx` prediction row. Report the reading and flag it; resolution happens in a live BRENT session."*

**Why:** `BRT-29` is OPEN with a By-2026-09-30 window and its premise is contaminated by July prints (LESSONS #9) — a Wednesday run that helpfully "resolves" it off a WPSR would corrupt the calibration record, and calibration damage is not repairable after the fact. Same exposure on **BRT-26**, where **no weekly Baker Hughes print is a resolution date** (window is end-Q3); every weekly print is a breach-**WATCH** only. Both are now stated in the TRACKER block, but the prompt is the belt-and-braces.

### ✅ The check PROME asked me to run

> *"Confirm your TRACKER top block actually carries every line you want a routine to alert on."*

**It did not — that is the finding above.** **It does now**, with the retired lines named so they cannot be resurrected, and with the deploy gate explicitly fenced as record-only.

### ⏱️ Timing note for the 8/5 run

WPSR releases **10:30 ET**; the routine fires **11:00 ET**. **My wk-7/31 pre-registration must be written before 10:30**, independent of the run — a routine's output is never a pre-registration, and a pre-registration assembled after the print is not one.

## History

- **2026-04-06:** all three created (April thesis generation).
- **2026-08-03:** PROME fleet routine audit (VULCAN's off-repo-regression class): prompts refreshed per the design contract above; this registry born. VULCAN's 3 one-shot routines confirmed fired+disabled (dead, not deleted).
