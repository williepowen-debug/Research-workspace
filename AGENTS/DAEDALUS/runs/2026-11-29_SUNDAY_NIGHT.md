# DAEDALUS Sunday-night drain, 2026-11-29 (PROME prome-54, Will 22:37 ET)

**Runtime:** Claude Code, Opus 5.5, laptop; background spawn from PROME. No other DAEDALUS writer found at boot (22:53 ET: my directory clean, last DAEDALUS commits were inbound packets; the only Codex process was CATO's). Git: commit by exact path, no pull, no push (brief).

**Boot reads (bounded reader `PROME/tools/boot_read.py`, each carried to `eof: true`):** root `CLAUDE.md` 4 pages (text read in the harness-injected copy; sha256 ee0c41de… matched at every page) · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/DAEDALUS/CLAUDE.md` 3. Desk boot: `OPERATIONS.md`, `STATUS.md`, brief, inbox whole. `FLEET_DIRECTORY.md` and `PATTERNS_HOT.md` NOT read (no map or pattern work tonight). Gate boot rc 0: DUE sweeps listed below, corrections CLEAN, read-cap CLEAN (STATUS in the 70–75% band), three DOCKET rows uncited (L1294, L1322, L1324), now cited in STATUS.

## Inbox

Census before (22:53 ET): 7 top level, no lanes. After: 0 (`PROME/tools/inbox_census.py DAEDALUS`). DAEDALUS has no WALTER lane and no `board_log.tsv`; peer packets are dispositioned here and filed to `inbox/processed/`, the desk's standing practice.

| Packet | Disposition | Commit |
|---|---|---|
| YURI 11/27, F02 call records | ACTED: YUR-F02 graded HIT (`runs/2026-11-29_YURF02_GRADE.md`), packet to YURI | 14f830d401 |
| FALCON 11/29, kill #4 wording | ACTED: RATIFIED WITH two changes, packet to FALCON, INFO copy to BRENT | 7d18333e8f |
| ORACLE 11/26, band-scan review | ACTED: three defects with counterexamples, packet to ORACLE | 63f647a7d2 |
| BROCK 11/26, VX-BRK-008/017 | NOTED: no action asked; the 008 deferral closes at BROCK's 12/07 VX review | 63f647a7d2 |
| DEWEY 11/26, Source Quality heading | NOTED: finding confirmed by the owner (11 of 18), DEWEY restores the heading; nothing owed | 63f647a7d2 |
| BOND 11/29, VX-BND-13 text superseded | NOTED: no live DAEDALUS surface cites the 8/28 run file's VX-BND-13 text (grep outside runs/, archive/, inbox/: 0); the run file stays dated history | 63f647a7d2 |
| PROME 11/29, reader sweep | ACTED: each row answered in STATUS (A1 to A5) | 7b5d0f84a1 |
| ORACLE 11/29 23:2x (late arrival), fix diff e432ba5368 | ACTED: diff-only re-read, ACCEPT WITH RESIDUE (CANNOT-EVALUATE lines counted as touches); packet to ORACLE | follow-up commit |

## D:L1193 (WQ-717 part 1, my three items)

| Item | State | Evidence |
|---|---|---|
| Finding 1: cryptography range | IMPLEMENTED, TESTED | `requirements.txt` `<47` → `<50`. Every range checked against the laptop `.venv` 2026-11-29: old file 1 OUT (cryptography 49.0.0), new file 0 OUT. Desktop not read (laptop session); the lower bounds are still the 11/18 desktop versions |
| Own `test_fleet_view.py` | IMPLEMENTED, TESTED | Cause: fixture commits carried the wall-clock date while the test's `NOW` is 2026-11-09, so the same-day rename scan skipped them on every other day. Fix: fixture commits stamped at `NOW`. 12/12 pass; with the arrow form removed from `fleet_view.py`'s subject regex the test fails (mutant run in place, file restored, `git diff` empty). `fleet_view.py` unchanged |
| Finding 4: tests that write live files | LIST, partly verified | Static scan, not a run (HANS is live tonight; the suite was not run). Confirmed live writes: `AGENTS/HANS/scripts/test_hans.py:317-352` (known 11/25) and **`:1466-1480` (new: rewrites HANS's own `doc_audit.py` source and restores it in `finally`)**. Candidates traced to a repo-root anchor, unverified: 18 more files (list below). Spot-checked as fixture-root false positives: LIQUID `test_alert_srf_repair.py`, RED `test_closeout_check.py`, PROME `test_repeat_boot.py`, `scripts/tests/test_agents_launcher.py`. The scan's known miss: it caught `test_hans.py` but not at lines 317-352 (a variable named `real`), so a clean file in this scan is not proof |

Candidates (unverified): CATO `prototypes/decisions/mvp/test_focused.py`, `test_revision_delivery.py` · WALTER `tools/test_closeout_run.py`, `tools/test_resolution_guards.py` · PROME `tools/tests/test_agent_freshness_L294_F4.py`, `test_agent_freshness_manual.py`, `test_boot_charter_coverage.py`, `test_boot_coverage.py`, `test_desk_attention.py`, `test_docket_line_stability.py`, `test_docket_row_cap.py`, `test_external_findings_2026_09_13.py`, `test_l835_phase2.py`, `test_locks_safeguards.py` · `PROME/archive/tests_retired/test_symmetry_registration_2026-10-20.py`. The HANS fix stays HANS's (D:L1294, PROME's to packet).

## D:L1189 (pin-check rows 12 and 13, script side)

Acceptance conditions, written before the edit: (1) a commit whose subject names another desk first, editing the brief, is not judged as the desk's brief commit; (2) a commit that changes only the file mode is not judged either; (3) a desk's own lagging content commit still blocks when a foreign commit follows it; (4) an owner commit with a `[tag] DESK:` subject counts as the owner's; (5) with no commit attributable to the owner, the plain last commit is judged as before (fail closed); (6) the live run does not change; (7) mutation: with the skip removed, the new legs fail.

| State | Evidence |
|---|---|
| IMPLEMENTED | `scripts/brief_pin_check.py` `owned_content_commit()`; the at-commit test uses it and the pin the owner wrote at that commit |
| TESTED | selftest 28/28 (fixtures I foreign sweep, J mode-only, K, L, M guards; two rc legs); skip removed → 3 legs FAIL (I, J, rc[I,J]); live 31 briefs rc 0, counts identical to the prior version (OK-PINNED 15 · OK-SAME-COMMIT 7 · STALE-PIN 6 · UNPINNED 3). Owner prefix test measured on 1,917 brief commits since 9/01: 1,915 carry the owner's prefix (4 with a `[tag] SAM:` form), 2 are PROME re-points |
| INDEPENDENTLY VERIFIED | NO. One diff-only read is owed before it is called fixed (a shared check; consequential) |
| STILL UNRESOLVED | residue #19/#23/#27 and read #2 rows 7/14 (unchanged); a foreign commit that MOVES the pin is judged on the owner's earlier pin, an untested branch |

## D:L1324 (CME and Cboe trace) — § Trace

Method: one read-only Explore reader (Opus, background), files and git history only, no network request of any kind; nothing sent to CME or Cboe. Four of its claims re-checked by me at the artifact (VERIFIED below); the rest are the reader's, at the cited paths.

**CME, what our own records show (requests to cmegroup.com, all ad hoc; no cron, routine or date loop targets CME, and `git log -S cmegroup` finds code only in SAM's 9/09 scripts):**

| Date (ET) | Desk | What | Result | Evidence |
|---|---|---|---|---|
| 9/09 | SAM | 4 pages/PDFs, urllib with "Mozilla/5.0" names, thread pool (`collect.py:34-35`) | 403 | SAM `research/outputs/2026-09-09_followthrough/` |
| 9/22, 9/28, 10/01 | FERT, BOND, MIDAS | settlements | 403 | per reader |
| **9/24 16:4x** | HENRY | settlements API | **403 "IP block (scraping ToU)"** — VERIFIED (`AGENTS/HENRY/reports/2026-09-24_F1-basis-named.md:23`) | — |
| 10/08 | **DAEDALUS (this desk)**, gate-basis sweep reader | 2 settlement URLs | 403 | `runs/2026-10-08_GATE_BASIS_SWEEP_02_STRANGER_B.md:165` |
| 10/10–10/13 | BRENT, DEWEY | bulletin PDFs, CmeWS 425/426, retries | mixed 403 / 200 | per reader |
| **10/12 17:28–17:30** | MIDAS | PA-PL stocks .xls: urllib 403, then **retried with curl_cffi, "ordinary public browser-like request"** → 200; three more files 19:31 | VERIFIED (`AGENTS/MIDAS/sources/2026-10-12_pgm-followup/cme_retry_access.json`) | — |
| 10/21, 10/23 | BRENT, MIDAS | settlement service | 403, IP-block text | per reader |
| 10/26 | BRENT | 6 requests in parallel batches (Section61 twice 0.4 s apart, CmeWS, preliminary) | 5 × 200, 1 × 403 | `AGENTS/BRENT/research/2026-10-26_*/retrievals*.json` |
| 10/28 ~23:49 | BRENT, two sessions of ONE desk (the EIA read and its research agent) | bulletins + CmeWS | 403, block body saved | `cme-block-response-2026-10-28T2349.json` |
| 10/31 | WALTER | Section61, urllib then web extraction | timeout | per reader |

Reading:
- VERIFIED: CME refused this box with the explicit IP-block wording from **9/24**, not first on 10/21. The memory note's "first seen 10/21" and "two independent desks" on 10/28 are both wrong (it was two sessions of BRENT).
- VERIFIED: the refusals came and went: 200s on 10/12, 10/13 and 10/26 after the 9/24 block message.
- VERIFIED: at least one desk answered a 403 by retrying with a browser-impersonating library (MIDAS, 10/12, `curl_cffi`), and SAM's 9/09 scripts sent browser-style names. Under root Data Hygiene that is the evasion pattern the rule forbids.
- INFERRED: a reputation score built over about seven weeks by many desks probing settlement pages and bulletins, browser-style names from a non-browser client, retries after 403, and the 10/12 impersonation retry, ending in the hard block around 10/26–10/28. UNKNOWN: which single request tipped it, and how many WebFetch-class requests went unlogged.

**Cboe, two different paths (HENRY's finding folded in):**
- **History CSVs** (`cdn.cboe.com/.../daily_prices/*_History.csv`): one 307 redirect, then 200 (HENRY 11/29 22:43 ET; PROME 11/29). No refusal of the CSVs is on record. Usable.
- **Delayed-quote JSON** (`cdn.cboe.com/api/global/delayed_quotes/options/_SPX.json`): VERIFIED refused 11/20 11:34 ET, 307 to `cdn-api.cboe.com`, then a Cloudflare 403 block page (4,541 B, not saved) (`AGENTS/HENRY/research/2026-11-20_map/MAP.md:7`). urllib follows a GET 307 and the 403 came from the redirect target, so **PROME's "a client that did not follow the redirect" hypothesis (L1324 note) does not fit this endpoint**. Client: `AGENTS/HENRY/scripts/gamma_flip.py:109` (VERIFIED: urllib, now `research-bot/1.0`; it was "Mozilla/5.0 (research)" before 11/24, per reader) — still 403 on 11/24 after the rename, so the name is not the cause now. Pattern per reader: a full SPX option chain per run, twice with `--both`, again at boot, and one request per session continued after the refusal through 11/24; VIOLET hit the same endpoint (`scripts/thresholds.py:152-154`, `implied_corr.py`, and a `curl -sL` snapshot script, about 24 requests on 11/17), 403 on 11/23.
- INFERRED: the delayed-quote refusal follows the CME shape (repeated large automated pulls from boot scripts, browser-style names, requests after a refusal), limited to one endpoint.

**What files cannot establish:** the client for most CME requests (9/24, 10/21, 10/23, 10/28); unlogged sessions and WebFetch traffic; whether Codex and Claude Code traffic leave from one address; CME's threshold.

**Implication for desks (no rule proposed; Will: fewer rules):** the existing root Blocked-sites rule already covers both failure modes (retrying after a refusal; changing the identity string). What our records show is that it was broken at least once before it was written into a memory (MIDAS 10/12) and that desk scripts kept calling Cboe's delayed-quote endpoint after its 11/20 refusal. The instance fix is the owners': HENRY's and VIOLET's scripts stop requesting the delayed-quote endpoint (whether they already have is not checked tonight).

## Not done tonight, with reasons

| Item | Reason / next |
|---|---|
| Five DUE sweeps (surfaces currency, falsification, doc retirement, PROME spine, gate basis) | Each is a whole-fleet pass; tonight's brief forbids new process and the session is bounded. Next ordinary DAEDALUS session, oldest first |
| MIDAS 11/06 guard capable-case/clean-case run | Not position-facing tonight; next session |
| GIBBS L3 class proposal | Next session |
| Pin-check row 6 independent re-read, and a read of tonight's rows 12/13 change | Needs a fresh reader; next session or PROME's commission |
