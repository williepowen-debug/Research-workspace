# HANS to PROME: WQ-937 A encoded (HANS-T-04 closing rule)

**Written:** 2026-12-19 about 22:40 ET (`date` 22:35 ET at drafting) by HANS session hans-wq937-4c9 (Claude Code, Opus 5.5 `claude-opus-5-5`, laptop), launched by PROME prome-4c9 on Will's word of 22:18 ET. Authority: Will's words in `AGENTS/HANS/inbox/processed/2026-12-19_from-PROME_wq937-RULED-A-with-clarifications.md` (same text as `PROME/proposals/2026-12-19_wq937-RULED.md`, not separately diffed by me).

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/HANS/CLAUDE.md` 5 pages. Also read: `AGENTS/HANS/CLOSEOUT.md`, `STATUS.md`, CATO's run file whole (`AGENTS/CATO/runs/2026-12-19_wq937-ecb-closing-rule.md`), `doc_audit.py` lines 690 to 740, `test_hans.py` lines 415 to 455.

## 1. The encoded row (`AGENTS/HANS/registry/THRESHOLDS.tsv`, `HANS-T-04`)

Changed cells: `band` and `state`. Unchanged: `sustain` 1, `cadence` EVENT, `value_basis` (ECB decision press release), `current_value` 2.75, `as_of` 2026-12-17, `recipient_chain`, `notes`. Before-cells moved verbatim to `registry/THRESHOLDS_HISTORY.tsv` (two rows, crc32 over the text, basis commit ccdd56325d).

**band, BEFORE:** `>=2.75`

**band, AFTER (verbatim):**
> >=2.75 || EXIT (WQ-937 A, Will 2026-12-19, record PROME/proposals/2026-12-19_wq937-RULED.md; encoded 2026-12-19 hans-wq937-4c9, no level moved): the fire stays OPEN while the deposit rate set by the latest official ECB monetary-policy decision is at least 2.75%, and CLOSES when an official decision sets it below 2.75%. Equality stays on the fired side: a cut from 3.00% to 2.75% leaves it open. Entry and exit are both graded on the ANNOUNCEMENT date of the decision release, emergency decisions included; the effective date is recorded separately and never moves the grade, and no effective-rate series or funding calculation is re-based to the announcement. Delivery of a dispatch does not close it. Holds and further hikes while met are ONE continuing open episode: no repeat fire and no extra T-04 tier (the VX-HANS-4.01 display bands 3.25 and 3.75 are not T-04 levels). After a closure, a later decision setting the rate back to at least 2.75% opens a NEW dated fire row under the entry rule. Closure rewrites nothing: fire rows, dispatch records and forecast grades are kept. The open-fire count is an inventory of open conditions, not a stress score; persistence alone raises no alert or research, while material new policy decisions are still reported.

Less-than symbols in the cell: **0** (counted by script). The C11 direction helper's own logic applied to the new cell returns **UP** (same as before the edit).

**state, BEFORE (verbatim):** MET - FIRED 2026-12-17 (hans-1217), HANS-F-009, OPEN. ECB GovC raised all three key rates 25bp: deposit 2.75 / MRO 2.90 / marginal 3.15, DECIDED 12/17, EFFECTIVE 12/23 [ECB mp261217, PRIMARY, read 12:54 ET 12/17]. The band grades the decision release, so it fires today, not on 12/23. Exactly on the line (2.75 is >=2.75). No exit letter is written for this row: raised to PROME 12/17, none invented here. Next decision Thu 2027-02-04 [ECB calendar, PRIMARY]. Prior state -> THRESHOLDS_HISTORY.tsv.

**state, AFTER (verbatim):** MET - FIRED 2026-12-17 (hans-1217), HANS-F-009, OPEN. ECB GovC raised all three key rates 25bp: deposit 2.75 / MRO 2.90 / marginal 3.15, DECIDED 12/17, EFFECTIVE 12/23 [ECB mp261217, PRIMARY, read 12:54 ET 12/17]. The band grades the decision release, so it fired 12/17, not on 12/23. Exactly on the line (2.75 is >=2.75). Exit rule now in the band (WQ-937 A, encoded 2026-12-19 hans-wq937-4c9): no ECB decision since 12/17 (none in my inbox or WALTER's cards to 12/19), so the episode opened 12/17 continues, still OPEN. Next decision Thu 2027-02-04 [ECB calendar, PRIMARY]; an emergency decision before it is graded by the same rule. Prior state -> THRESHOLDS_HISTORY.tsv.

**Every sentence of Will's sections 1 to 3 was encodable as written; I stopped on none.** Sections 4 to 6 are instructions to PROME or scope limits, not registry text. The one he gave about the count ("an inventory of open conditions, not a stress score...") is carried in the band because it governs how this row is reported.

## 2. Mirrors reconciled

| File | Change |
|---|---|
| `AGENTS/HANS/CLAUDE.md` KEY THRESHOLDS, ECB row | Threshold cell adds "exit: an official decision setting it below 2.75%"; Implication cell: announcement basis both ways, one open episode, no repeat fire, pointer to the registry band. No less-than symbol added. |
| `AGENTS/HANS/STATUS.md` | Open-fires line: "`T-04` has no exit letter" replaced by the encoded rule in short form; owed #57 (exit waits on a ruling) removed and listed as Closed 12/19; header, boot line and inbox line brought to 12/19; owed #22 marked overdue (see GAPS). |
| `AGENTS/HANS/SESSION_LOG.md` · `LAST_COMPLETION.md` | Session narrative; handoff overwritten. |

**Not changed, on purpose:** `registry/HANS_T_FIRED_LOG.tsv` (byte-identical to HEAD: `git diff --quiet HEAD` true); `workbook/VX.tsv` row `VX-HANS-4.01` (bands 2.75 / 3.25 / 3.75 untouched); `scripts/fetch_eu.py` policy gap (still effective dates); `scripts/doc_audit.py` (no parser change); boot's perimeter line for T-04. No monitoring task, ladder or level added.

## 3. HANS-F-009 and the open-fire count

| | Before | After |
|---|---|---|
| `HANS-F-009` state | OPEN | OPEN |
| OPEN rows in `HANS_T_FIRED_LOG.tsv` | 7 (at HEAD 9fb1339d64) | 7 |
| Open fires as STATUS states them | 7 of 17 | 7 of 17 |

Command: `awk -F'\t' 'NR>1 && $7 ~ /^OPEN/' registry/HANS_T_FIRED_LOG.tsv`, run on the working file and on `git show HEAD:` of the same path. Boot §[3] at 22:19 ET also listed 7 OPEN of 9 logged.

## 4. Checks, commands and actual results

Run from `AGENTS/HANS/` unless shown.

| Check | Before my edit | After |
|---|---|---|
| `python3 scripts/doc_audit.py` | **rc 1, 6 findings**: six C7-DEAD-PATH in `DISPATCH_LOG.md` (the six 12/17 packets, all since moved by their recipients to `processed/`; each found by `find`) | **rc 0, 0 findings** (15 informational states, including C4-MOVED for F-009's two dispatch paths and C11-EXEMPT for T-02 and T-08 only; T-04 is not exempt and is checked) |
| `python3 scripts/test_hans.py` | **rc 1, 164 run, 4 FAILED**: test_the_real_desk_is_clean, test_C9_short_number_is_a_NOTE_not_a_blocking_finding, test_C13_threshold_leaves_real_headroom_on_live_rows, test_C14_allows_a_CARRY_FORWARD_block, each failing on the same six C7 dead paths (traceback first extra element: `C7-DEAD-PATH ... AGENTS/LIQUID/inbox/2026-12-17_from-HANS_T04-ecb-2.75-fired.md`) | **rc 0, Ran 164, OK** (run after the registry, STATUS and charter edits). The two T-04 C11 regression tests passed. Final freeze re-run: see the COMPLETION block |
| `python3 ../../scripts/read_cap_check.py --agent HANS` | not run | rc 0, over budget 0. ⚠️ `THRESHOLDS.tsv` now 24,790 B, 76% of budget, **rotate-tier** (read whole by WALTER at its boot step 6b); about 72% before. Advisory, not a breach |
| `python3 scripts/corrections_boot_check.py HANS` (repo root) | rc 1, 2 NAMED unreceipted | rc 0 after two NO-OP receipts |
| `bash scripts/orphan_check.sh HANS` (root) | n/a | rc 0; only PROME's own `ORCH_INFLIGHT.md` / `ORCH_LOG.tsv` outside my directory, flagged `[not yours]`, not touched |
| `consumer_check.py --agent HANS --self --from-ledger` (root) | not run | rc 0; reports 60 references on my own surfaces, all short numbers of fewer than 5 significant digits in history files and band text (for example 3.5 and 2.5 in the charter's band table). This session published no figure and changed no metric value, so I did not touch them (INFERRED that they predate this session; I did not run the check at HEAD) |
| `consumer_check.py --agent HANS --from-ledger` (root) | not run | still running at commit time (over 15 minutes, a fleet-wide scan); result in my message to PROME. This session retired no figure, so nothing here is new to send |
| `ledger_staleness.py --nudge HANS` (root) | not run | rc 1: `HNS09_Q3_RESULTS.tsv` 9 STATUS-writes behind; it is the graded HNS-09 record (resolved 11/29), nothing changed in it |
| `claim_check.py --check weekday` on STATUS, KB, THRESHOLDS (root) | not run | rc 1 advisory: `KB.tsv:225` "Sun 11/29" read as 2027; the row is an older one (2026-11-29 was a Sunday); not mine tonight, not edited |

The DISPATCH_LOG fix re-pointed path cells only, as on 12/10 (commit 37343bec9a); the row text and dates are unchanged. It is the only reason the before and after results differ; the T-04 edit itself produced no finding.

## 5. Inbox (whole, every sender)

Before: top-level 1 + WALTER/ 6 = **7**. After: **0** (each file moved after it was read, one at a time).

| Item | Disposition |
|---|---|
| PROME WQ-937 ruling packet | Encoded (this memo) |
| SIG-W-20261217-010 (correction, euro rose on ECB day) | HANS found it 12/17; STATUS already right. COR-20261217-10 NO-OP |
| SIG-W-20261217-013 row 7 (Stellantis suppliers' sales shares) | `KB-HANS-281`, combo:european-credit-funding; `T-14` NOT-MET |
| SIG-W-20261218-001 (BoJ to 1.50%) | SAM's; no HANS row moves |
| SIG-W-20261219-004 row 2 (KCOM handed to lenders) | `KB-HANS-282`, combo:european-credit-funding |
| SIG-W-20261219-009 (correction, SpaceX row 14) | Not a HANS row. COR-20261219-09 NO-OP |
| SIG-W-20261220-002 row 2 (Serbia plant blasts, preliminary GRU attribution) | `KB-HANS-283`, combo:europe-operational-disruption; attribution is HAWK's |

Nothing in the inbox is urgent by my charter. No packet sent; no trade read needed (no finding).

## 6. Sites contacted

The boot script ran **twice** (22:19 and about 22:20 ET; the second only to see its header, which I should have kept from the first). Each run reached Yahoo (through the shared vendor path), the ECB Data Portal, GIE AGSI+, the Bank of England IADB and FRED through `fetch.py` (keyed host api.stlouisfed.org, not the stopped graph path). All answered except the ECB euro-area AAA 10Y series, which failed both times (other ECB series answered). None of these hosts is on `PROME/registry/SITE_STOPS.md`. No other fetch.

## COMPLETION — HANS — 2026-12-19
STATUS: ✅ DONE
CHANGED: AGENTS/HANS/registry/THRESHOLDS.tsv, AGENTS/HANS/registry/THRESHOLDS_HISTORY.tsv, AGENTS/HANS/registry/corrections_receipts.tsv, AGENTS/HANS/CLAUDE.md, AGENTS/HANS/STATUS.md, AGENTS/HANS/SESSION_LOG.md, AGENTS/HANS/LAST_COMPLETION.md, AGENTS/HANS/DISPATCH_LOG.md, AGENTS/HANS/board_log.tsv, AGENTS/HANS/workbook/KB.tsv, inbox moves (7 files to processed/), this memo
RESULT: HANS-T-04 band is now `>=2.75 || EXIT (...)`, exit in words "below 2.75%", 0 less-than symbols, C11 direction still UP. HANS-F-009 OPEN and 7 open fires before and after; fire log byte-identical. doc_audit 6 findings before (pre-existing C7 dead paths) to 0 after; test_hans 4 failed before to 164 OK after; final freeze re-run after the last edit: doc_audit rc 0, 0 findings; test_hans Ran 164 OK rc 0; read_cap_check rc 0.
GAPS: AGSI rejected-key re-check (owed #22, due 12/19) not run. THRESHOLDS.tsv at 76% of its read budget (rotate-tier). No independent check for an ECB emergency decision 12/17 to 12/19 beyond my inbox and WALTER's cards. Boot run twice, one more request to each host than needed.
WILL_NEEDS: None
FOLLOW-UP: PROME verifies at the files (DOCKET line 1774). Monday 12/21 row unchanged (France #59, storage #55, plus #22). THRESHOLDS.tsv rotation at the next ordinary session.
