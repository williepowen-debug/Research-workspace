# Independent read 2: `AGENTS/LIQUID/scripts/gate069_legs.py --since` (D:L1302), 2026-11-30

**DEFECT FOUND — no repair made yet.**

Reader: independent read-only agent, launched by PROME (context cf672e9c), 2026-11-30. Repository untouched; the only write is this file. All runs were against a scratch copy with FRED and yfinance stubbed (no network). Scratch: `/tmp/claude-1000/-home-willi-Research-workspace-PROME/cf672e9c-6d29-4d00-8b50-2e3c2994b8f0/scratchpad/r2/` (`gate069_cur.py` = copy of HEAD, `cx_since.py` = first reader's pure counterexamples re-created from the packet, `cx_cli2.py` = my CLI stub with new scenarios). Interpreter `.venv/bin/python3 -I`.

## The defect, in my words
KB-LIQ-164: the default run grades only the newest HY session, so a fire on an earlier session behind a newer NOT FIRED session goes unseen. `--since` (commit 60a6b6b83c, 11/27 12:57 ET) was added to grade every session after a date. Read 1 (11/27 20:26 ET, packet `AGENTS/LIQUID/inbox/processed/2026-11-27_from-PROME_gate069-since-independent-read-UNRESOLVED.md`) found that `grade_since` lists only sessions on which data exists, not sessions from the NYSE calendar, so a session with no data disappears or prints as a dash instead of INSTRUMENT-FAULT.

## Has the code changed since read 1?
No. `git log -- AGENTS/LIQUID/scripts/gate069_legs.py`: the newest commit is 60a6b6b83c (2026-11-27 12:57 ET), the commit read 1 reviewed. `git diff 60a6b6b83c -- <file>` is empty, and `cmp` of HEAD with `git show 60a6b6b83c:<file>` reports them IDENTICAL (sha1 af39d11c…). No uncommitted change. LIQUID's 11/29 memo (`PROME/inbox/processed/2026-11-29_from-LIQUID_sunday-night.md` lines 48, 55, 74) says the repair is due 12/02 and was deliberately left "byte-stable for its reader". `AGENTS/LIQUID/STATUS.md:46` gives the same account. `--selftest` still PASSES.

## Status of each read-1 finding (re-run on current HEAD)

| # | Claim (read 1) | Artifact | Command | Observed today | State | Token |
|---|---|---|---|---|---|---|
| 1 ❌ | A common HY+BB+CCC gap on 11/20 removes the 11/20 session (IREN −17.97%) from `--since` output | gate069_legs.py:186 | `cx_since.py gate069_cur.py` (CX-A) | Rows 11/23 and 11/24 only; `11/20 present? False` | NOT ADDRESSED (open) | VERIFIED |
| 2 ❌ | HY-only gap: `g4=None`, CLI prints `— (no HY obs)`, not INSTRUMENT-FAULT; same for L1 `—` | :189-190, :448-451 | CX-A2; plus staggered-publication cases below | `2026-11-20: L1=NOT FIRED L4=None`; stagger A `11/27 L1=None`; stagger B `11/27 L4=None` | NOT ADDRESSED (open) | VERIFIED |
| 3 ❌ | A `since` older than the fetched FRED window drops sessions silently | :186, :394 `ser(n=30)` | CX-C (`since 2026-11-04`, data from 11/12) | `11/05..11/11 in output? []`; no line says they were left out | NOT ADDRESSED (open) | VERIFIED |
| 4 ⚠️ | Veterans Day 11/11 (NYSE open, bonds shut) gets no row of its own | :186 | CX-B | `11/11 present? False`; trace only in the 11/12 fault text | NOT ADDRESSED (owner decision pending) | VERIFIED |
| 5 ⚠️ | Equity sessions after the latest HY row are not in the `--since` block (the default block's ⏳ line names them) | :186, :430 | CX-D; `cx_cli2.py after_last_hy --since 2026-11-25` | `11/25 present? False`; CLI `--since` block empty, ⏳ line names 11/27 and 11/30 | NOT ADDRESSED (open) | VERIFIED |
| 6 ⚠️ | CCC "5-session" change taken over CCC's own observations; a CCC hole stretches it to 6 calendar sessions | :108-111 | CX-G | 11/20 `ccc_from = 2026-11-12` (calendar 5 back = 11/13) | NOT ADDRESSED (owner decision pending) | VERIFIED |
| 7 ⚠️ | `--since` is not validated: `2026-11-1` crashes, `11/19/2026` silently grades the whole window | :383-384, :409 | CX-H/F7; plus `2026-11-25T00:00` | `prev_session('2026-11-1')` ValueError; `'11/19/2026'` grades 11/12 onward; `'2026-11-25T00:00'` lists 11/27 but `prev_session` raises ValueError, so the CLI would crash at line 407 | NOT ADDRESSED (open) | VERIFIED |

Read-1 conditions that held still hold on the same bytes (no-leak, hidden-fire reported, boundaries, default run unchanged); I re-checked the hidden fire (`firstpub_1120` below: 11/20 FIRED behind NOT FIRED 11/23 to 11/27) and did not re-run the others. They are INFERRED to hold because the bytes are identical.

## New counterexamples (not in read 1)

| ID | Input | Expected | Observed | Result |
|---|---|---|---|---|
| N1 Thanksgiving carry | FRED returns an 11/26 row repeating 11/25 for HY, BB and CCC; ICE 11/27 HY +6 vs 11/25; no equity bar on 11/26; IREN −20% 11/25→11/27. `--since 2026-11-24` and `--since 2026-11-26` | 11/26 is not a session; 11/27 is graded against 11/25; CCC lookback skips 11/26 | 11/26 never listed; `2026-11-27: L4 FIRED (HY +6 vs 2026-11-25; worst IREN -20.00%)`; CCC 5-sess vs 11/19 (5 bond sessions); a holiday `since` (11/26) gives exactly 11/27 | HOLDS (VERIFIED) |
| N1b Vendor holiday bar | Same, but yfinance also returns an 11/26 bar repeating the 11/25 close | The bar is ignored | 11/27 still graded against 11/25; identical rows | HOLDS (VERIFIED) |
| N2 Empty window | (a) `fred_fetch` returns its error shape `[{"error": …}]` for all three series; (b) HY latest 11/25, equity through 11/30 with IREN −30% on 11/27, `--since 2026-11-25` | The `--since` block says it graded nothing and why (a fault row), or lists 11/27 and 11/30 as UNGRADEABLE | (a) The `EVERY SESSION after 2026-11-19` header prints with **zero rows and no fault line**; only the default block above it faults L1 and L4. (b) The `--since` block is **empty**; the −30% session appears only in the default block's ⏳ line | DEFECT (VERIFIED) — not reported as a pass, but an empty block reads as "nothing to grade". Same root cause as #1; the calendar-listing fix would close it if it also emits a row when the listing is empty |
| N3 First-published vs revised | The same 11/20 HY cell on two bases: first-published 357 (+5 vs 11/19), latest-revised 356 (+4); IREN −17.97% on 11/20 | Either the tool reads the basis the gate is graded on (LIQUID grades first-published: `AGENTS/LIQUID/STATUS.md:8`), or the header names the basis it does read | First-published input: `2026-11-20 … L4 FIRED (HY +5)`; revised input: `2026-11-20 … L4 NOT FIRED (HY +4)`. Both under the same header, "each graded on the series as they stood at that date". `ser()` (line 363) calls `fred_fetch`, which sends no `realtime_*` (latest-revised; `AGENTS/LIQUID/STATUS.md:78` says so); `fred_fetch_vintage` (fetch.py:437) exists but is not used | ⚠️ DEFECT IN LABEL (VERIFIED that the grade follows the vintage and the header claims "as they stood"; likelihood INFERRED low: STATUS:78 records 0 HY revisions 6/25 to 9/25). `--since` widens exposure because it re-grades older cells. Proposed: label the basis in the header, or read first-published |
| N4 Time zones | yfinance index (a) tz-aware America/New_York midnight; (b) the same instants expressed in UTC (05:00Z) | Session dates unchanged | Identical rows to the tz-naive run in both cases | HOLDS (VERIFIED) for these two forms; a vendor timestamp after 19:00 ET expressed in UTC would roll to the next date (UNKNOWN, not seen) |

**Neighbour categories:** ordinary: N1 and the hidden-fire re-check hold. Overlap: N1b (the vendor bar overlaps a closed day) holds. Wrong owner: N/A; `--since` grades only L1 and L4, the series this script owns, and L2 stays with `crwv_cds_grade.py`, as the footer says. Missing information: N2, N3 and read-1 findings 1, 2 and 3 are all defects. Concurrent activity: staggered publication (HY 11/27 posted between the BB/CCC and HY fetches, or the reverse) yields `None` legs and the CLI prints a dash (finding 2, VERIFIED on the pure function); the same-day revision race is N3.

## Completion states (this repair episode, KB-LIQ-164 `--since`)
- **IMPLEMENTED:** yes, the `--since` feature (60a6b6b83c). The repair of read-1 findings 1 to 7 is NOT implemented.
- **TESTED:** the author's selftest passes (re-run today). It covers none of the read-1 findings.
- **INDEPENDENTLY VERIFIED:** no. Read 1 = STILL UNRESOLVED. Read 2 (this one) = DEFECT FOUND on identical bytes.
- **STILL UNRESOLVED:** findings 1, 2 and 3 (can change a gate grade); 5 and N2 (silent empty block); 4, 6 and 7 (owner decisions); N3 (basis label). Read 1's interim instruction still applies: a PRESENT `--since` row is sound; an ABSENT session or a dash is not a grade. Check listed sessions against the NYSE calendar by hand.

## What was wrong in the brief or launch message
- The brief (step 1) assumes a repair exists, with an author memo and a diff since 11/28. No repair exists. The code is byte-identical to the commit read 1 reviewed, and LIQUID's 11/29 memo says the repair is due 12/02. **This read was of unchanged bytes.** Under PROME/CLAUDE.md § Review budget (three reads per episode at most), counting it as the second read would leave ONE read for the actual repair. PROME should decide whether this read counts against the episode, or whether a third read becomes impossible if the repair needs a fix.
- The first reader's scratch scripts at `/tmp/claude-1000/…/c369a3d5…/scratchpad/` no longer exist. I re-created them from the copies the packet carries verbatim.
- The grep in the launch message lists `AGENTS/LIQUID/inbox` and `AGENTS/LIQUID/inbox/processed`. The read-1 packet is only in `processed/` (it appears twice because both paths match). Harmless.
