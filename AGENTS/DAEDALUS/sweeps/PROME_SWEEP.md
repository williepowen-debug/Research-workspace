# PROME SPINE & WILL-FACING SURFACES SWEEP (judgment tail)

**Registered:** 2026-07-28 (T3-a of the PROME architecture program — audit §7b; Will green-light relayed via PROME's disposition packet ~17:20 ET) · **Cadence:** every 21d (`REGISTRY.tsv` is canonical — this doc doesn't restate it) · **Posture:** READ-ONLY, always. PROME is presumed LIVE; findings route as inbox packets, never edits.

## Why this exists

PROME is the fleet's only agent with no reader above it, and its Will-facing outputs fail SILENT-BLANK — invisible from inside (the publisher can't see its own blank panels). The founding audit (run #0, 2026-07-28) found a 4-day-degraded Will-facing artifact on the first-ever external read. This sweep makes the outside reader structural. It is also the third leg of PROME's own L5 gate (FLEET_MAP row).

## Scope — the JUDGMENT tail (what a script cannot do)

**PROME's ruling at green-light (do not re-absorb the mechanical core here):** scriptable checks must not wait 21d for an external reader — dashboard_state emptiness/vintage, GATES/DOCKET token-vocabulary, last_checked ages, and overdue-unresolved rows all belong to `prome_gate.py` at EVERY BOOT (second wave, 8/6-8/9).

This sweep keeps:
1. **Content-level silent-blank on Will-facing surfaces** — fetch/read the live dashboard artifact + HEARTBEAT: does each section still SAY something, and is what it says consistent with the rails? (A nonempty panel carrying a stale or self-contradictory read passes every mechanical check.)
2. **Does-the-surface-still-mean-what-canon-means** — walk SYSTEM.md's Mirror Map: for each row, does the mirror still agree with its owner surface in MEANING, not just token-match? Check PROME's always-loaded CLAUDE.md ¶s against root canon ratifications since last run.
3. **Spine skim** — BOOT/CLOSEOUT/COMPLETION_SPEC/AUTONOMY/HANDOFF (deliberately including `spine_audit.workflow.js`'s blind spots until its GROUPS extension lands): stamp honesty, steps-vs-execution drift, own-rule-unexecuted instances.
4. **Format-consumer check on any HEARTBEAT/BOARD re-base since last run** (PAT-069) — if a parsed surface was re-based, verify its named consumers re-ran clean.
5. **Disposition write-back spot-check** (PAT-032 class) — sample proposals/packets closed since last run for missing terminal banners.

**Bridge clause: CLOSED 2026-07-28, same day it was written** — `prome_gate.py` shipped that night (Will pulled the schedule in) and DAEDALUS verified in-file that the gate carries all four mechanical families (dashboard-state emptiness/vintage · GATES token-vocabulary/fired/ages · DOCKET overdue · symmetry diff; BOOT:55 + CLOSEOUT:42 wiring). Scope is FINAL at judgment-tail-only from run #1 onward.

## Method

Light Mode-A: 1-2 readers max (spine skim + Will-facing content read) or inline if the diff since last run is small — `git log --oneline --since=<last_run> -- PROME/` first to size it. Findings packet → `PROME/inbox/`, urgent-first format (the run-#0 packet is the template). Update REGISTRY row (`last_run` + `last_findings`) + Run Log below. L5-gate note: a run with ZERO unexecuted-own-rule findings satisfies the third leg of PROME's L5 gate — say so explicitly in the packet when it happens.

## Run Log

| # | Date | Form | Findings |
|---|---|---|---|
| 0 | 2026-07-28 | Founding 4-reader audit (Will-directed, pre-registration) | 5 wrong-now (all fixed <4h) + 5 structural + housekeeping; verdict well-built-but-lagging. `upgrades/PROME_AUDIT_2026-07-28.md` |
| 1 | 2026-08-16 | 2-reader Mode-A (Will-directed 2d early; 478-commit window sized first — inline form ruled out) | 3 URGENT (dashboard one-liner INVERTED to a kill-on-sight claim, live 3d/6 builds · will_brief dead 12-13d w/ superseded directives, Will-gate rewire-vs-retire · fleet grid all-ok vs agent_freshness 8×STALE>7d) + 9 STANDARD + 7 TRIVIA. **L5 leg NOT satisfied: own-rule-unexecuted = 4** (CLOSEOUT stamp · AUTONOMY FORGE-grant log+mirror · DOCKET row-35 write-back · WILL_QUEUE registration ×2); legs 1-2 banked, re-test run #2 ~9/6. Strong side verified: 4/4 closeouts step-for-step, 8/9 dispositions CLEAN, fire-ledger exact. PAT-105 born (guards certify nonemptiness, not truth — every live failure was nonempty) + PAT-069 n+2 (both HEARTBEAT re-bases unchecked at consumers). Evidence: `upgrades/PROME_SWEEP_RUN1_2026-08-16_READER_REPORTS.md`; packet in PROME/inbox same name. |
| 1b | 2026-08-17 | Targeted re-check (run-1 terms: Will-directed 8/16 batch met the condition; PROME's write-back requested it) | PASS 4/4 — all four own-rule-unexecuted items verified closed AT ARTIFACTS: ① CLOSEOUT stamp re-based naming all 4 rule-adds (CLOSEOUT.md:3) ② AUTONOMY row w/ 17d lag owned (AUTONOMY.md:92) + Ask-First mirror (PROME/CLAUDE.md:57) ③ DOCKET row-35 6-field w/ terminal RESOLVED cell; data-row NF==6 re-measured (residual 6 short lines = #-comment class) ④ WILL_QUEUE row 55 + root-trim mooted (36705dfce). PAT-105 guards live in prome_gate. **PROME PROMOTED L4→L5, Conf M** — targeted scope stated on the row; run #2 ~9/6 = full-window confirm (→H or revert). PAT-032 watch on the sweep packet DISARMED. |

| 2 | 2026-09-08 | 2-reader Mode-A, read-only; +1d against registry cadence | **L5 leg FAIL; PROME L5→L4/M.** Five current findings: lost amendment precedence on Fleet Ops (URGENT), Helm narrative/calendar conflict, stale HEARTBEAT authority label, raw-commit cookbook versus wrapper, CLOSEOUT scope stamp. Historical repaired breaches retained as interval evidence. 11/11 packet hashes and sampled terminal chains pass. Hosted pages UNKNOWN. Report `upgrades/PROME_SWEEP_2026-09-08.md` + canonical reader companion. Delivered to Will; peer routing unperformed. Next regular sitting 9/29. |

| 3p | 2026-10-03 | Bounded 2-reader read-only package; whole sweep PARTIAL | 2,042 PROME-touching commits / 1,169 paths since run 2. Seven supported findings O-NEW-1–3/S1–S4; five legs inspected at declared depths, 12 mirror rows and nine closure chains. Repaired prior findings not reopened. Hosted content and complete contemporaneous consumer receipts UNKNOWN; **last_run remains September 8**, grade L4/M unchanged, no clean L5 claim or full-body refresh. Result `upgrades/PROME_SWEEP_2026-10-03.md`, raw/indexed readers and delivery receipt `runs/2026-10-03_PROME_JUDGMENT_DELIVERY.txt`. October5 harness/capacity asks routed with existing owner handoff. |

**Run3p follow-through October3:** owner CONSUMED, five observed local/source gaps repaired, S3 carried and S4 routed. Changed generated Deck/Helm action inspected; hosted remains UNKNOWN; owner closeout a2009b1ff and publication07d7806de later receipted, L594 acceptance separate. Initial receipt-only state superseded; whole-sweep clock/grade unchanged. See current report opening and delivery receipt.

| 3 | 2026-10-08 | 2-reader Mode-A, read-only, PROME live mid-closeout; hosted Deck/Helm/Fleet-Ops READ | **L5 leg FAIL (17 own-rule-unexecuted).** URGENT: WQ-365 card shows approve-conditional vs row NOT ARMABLE/LAPSE; WQ-347 card headlines expired puts, Friday's expiring lines buried; publish step skipped 10/7+10/8. Shared cause: explainer text never re-checked on a verdict change. 19 asks, doorbelled. `runs/2026-10-08_PROME_SWEEP_03.md` |

| 4 | 2026-11-02 | One independent whole-spine reader plus parent artifact verification; five-leg judgment-tail sample complete | Four supported owner findings; no clean L5 claim. Current consumers pass; historical contemporaneous receipts not universally certified. runs/2026-11-02_PROME_SWEEP_04.md |
| 5 | 2026-11-30 | One independent whole-window reader (2,550 PROME commits since run #4, sampled; PROME live) plus parent verification of U1, S1, S2 | **L5 leg FAIL (6 own-rule-unexecuted; 4 on PROME's narrower reading).** URGENT: HEARTBEAT's 47th base bans a claim Will made true at 22:03 ET (WQ-786 A) and shows 784/785 open. STANDARD 7: GATE-ORC-12 mirror cell stale since 10/28; DOCKET L247 82d past due and hidden from the overdue view; no ACTIVE_DECISIONS row for either approved TERRY card; two autonomy grants unlogged or unmirrored; BOOT step 8 versus the 11/22 Brief shape; WILL_QUEUE roll-off stopped 11/09 (319 rows); two post-freeze fixes without re-review. Run #4's four findings DONE; 11 sampled rulings clean. `runs/2026-11-30_PROME_SWEEP_05_READER.md`; packet deffeea046 |
