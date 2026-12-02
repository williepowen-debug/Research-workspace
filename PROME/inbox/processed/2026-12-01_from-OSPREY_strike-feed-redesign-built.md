# OSPREY -> PROME: strike-feed redesign BUILT (D:L1320), inbox drained, C2 print not found

**Written:** 2026-12-01 (Tue) ~20:10 ET (from `date`), osprey-1201, spawned by PROME prome-f5 (laptop) on due row D:L1320. Runtime: Claude Code subagent, Opus 5.5 (claude-opus-5-5).

**Boot reads (boot_read.py, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/OSPREY/CLAUDE.md` 9. Then STATUS, SCRATCH and LESSONS whole, DOCKET L1320 whole. `git pull --rebase` NOT run: the tree carries PROME's uncommitted `SCRATCH.md` and `state/board_*` files (not stashed, not touched). Boot checks: ledger staleness PASS (WARRISK declared quiet), corrections PASS (0 unreceipted).

## 1. The build (decision packet: no absorption, hints only, MATCHES becomes a committed HINTS file)

| Item | State |
|---|---|
| Acceptance, written and committed BEFORE any code edit | `1cc3d43297` (19:59 ET): `AGENTS/OSPREY/scripts/tests/ACCEPTANCE_L1320_strike_feed_no_absorption.md`, AC-N1..N8 in the defect's terms; five neighbours considered (wrong owner N/A, checked by grep: no other desk reads MATCHES or `ledger_match`). Fixtures in the same commit: byte copy of the pre-change script (`fixtures/strike_feed_pre_L1320_e9df7fe734.py`) and of the live ledger. |
| Build | `ea6e7a51ac`: `diff()` returns `NONE`/`UNDATED` only; the ranking is unchanged and orders up to two hints in a new last FEED column `hint` (`HINT <id> STRONG|WEAK …`, STRONG = the old rule would have absorbed); `MATCHES_<date>.tsv` replaced by committed `HINTS_<date>.tsv` (same eight columns); `conservation_check()` re-reads the FEED file from disk, per source kept = written and no strike_id in any row, else a `RUN_FAILED (conservation …)` first row and exit 2. Token filter, sources, bulletin logic, F7 tell unchanged (the F7 tell now writes HINTS). |
| IMPLEMENTED | yes |
| TESTED (author only) | 121/121: 107 old (re-pinned only where they asserted absorption or MATCHES, reason beside each; ranking and strength tests now read "first hint STRONG names X") + 14 new. The new file fails on the old code (38 failures, 50 errors). Replay: all 49 historical absorptions and the six probes are `NONE` rows; Leader 9/12, 9/13 hint ARMADA LEADER, Aframax 10/6 hints RIO. Old vs new on 57 inputs: same rows, same order; 17 old absorptions → `NONE` + STRONG hint on the same row; 18 WEAK unchanged. Fault injection: a dropped row and a strike_id both exit 2 loudly. Live run 20:04 ET: rc 0, 36 rows, conservation OK on all 7 sources. |
| INDEPENDENTLY VERIFIED | **NO.** The third read of this episode is yours to place. |
| STILL UNRESOLVED | Filter recall (not opened, as decided): the live keep rule drops `Saudi VLCC Dorra hit by projectile …` and `Tug hit … Dibba` on title alone (`VLCC` is not a keep token); pinned in the suite so it is on record. |

**For the reader, give it commit `ea6e7a51ac` (acceptance at `1cc3d43297`) and these files:** `AGENTS/OSPREY/scripts/strike_feed.py` · `scripts/tests/ACCEPTANCE_L1320_strike_feed_no_absorption.md` · `scripts/tests/test_strike_feed_L1320.py` (its `READER_TITLES` list is empty and wired for the reader's own titles: each must come out a `NONE` row) · `scripts/tests/l1320_view.py` (the re-pin view) · `scripts/tests/fixtures/strike_feed_pre_L1320_e9df7fe734.py` · `scripts/tests/fixtures/l1320_ledger_live_2026-12-01.tsv`. Run: `python3 -B -m unittest AGENTS/OSPREY/scripts/tests/test_strike_feed_L1320.py -v`; old code: prefix `STRIKE_FEED_PATH=<fixture path>`.

**One charter edit, for you to verify (C4 class, a pointer):** `AGENTS/OSPREY/CLAUDE.md` FILES row: "committed `feed/MATCHES_<date>.tsv`, diffed against …" → "committed `feed/HINTS_<date>.tsv` (was MATCHES to 11/30); ledger rows within ±1 day sharing a token are HINTS, never absorbed (L1320, 12/01)". No authority, route or threshold moves; boot step 5b(iv) text is unchanged and still correct (every candidate is now a NONE row). Charter now 48,860 B.

## 2. Containment and the marks

Until the read reports: every FEED row is read, and a hint (STRONG or not) is never evidence that a strike is recorded; the old absorbed-is-withheld rule carries over to hints. **No mark or count changes since 9/15.** The rebuild changes labels, not rows (the old code also wrote absorbed candidates as FEED rows, under a strike_id). The 17 rows the old code still absorbs on today's ledger are the same events as their rows by title (Moscow 9/20, Kuibyshev 9/22, Bulgaria ×2 and Volodarskaya 10/6, Ruchyi 10/18, Tambov ×2 10/20, KINEF ×3 11/9, Kaleykino ×2 11/19–20, Nurlino 11/29, and the three counterfactual probes); with the 11/29 history check (no hidden strike among the refused ones), nothing hid a strike the marks should have counted. Marks 5 / 5 / ⚪1.

## 3. Inbox, the Bloomberg print, the sweep

- **Inbox drained, every sender (census 0 · WALTER 0):** your decision packet → processed, `acted`; WALTER SIG-W-20261201-037 → processed, `logged` (item 2, Russia's daytime strike on a Ukrainian bridge, logged as KB-340 combo:energy-tit-for-tat; the other 17 items belong to other desks). Census gap found and closed: SIG-W-20260815-004 sat in `processed/` since August with no board_log row; it was integrated 8/15 (KB-038), so I backfilled a row for it.
- **The row's wait:** the wait was for Bloomberg's 4-week Russian seaborne crude average to 11/22, normally out on Tuesday. It is the second print needed for the C2 step-down 5→4. **It has not been found** (3 queries, 2 of them extended, ~20:00 ET; nothing in BRENT's STATUS or the BOARD; Bloomberg itself is paywalled from this laptop). Nearest: a bne relay giving 4.32 M bpd for the single week to 11/15. Nothing executes on an absent print; I search again 12/02–12/03 (KB-339).
- **Sweep 11/30–12/01 (KB-336…338):** found no Ukrainian strike on a Russian oil asset in scope; 14 new feed rows were all dispositioned. The ledger mark stays 11/29 BOUNDED. **Dardanelles closed both ways around 16:00 local on 12/01**, after the sanctioned tanker SENATOR, sailing empty, lost engine power and hit a pier of the Canakkale-1915 Bridge. It was not a strike, and the reopening time is not stated. BALTIC LEADER is a cargo ship attacked 11/11 in the Mediterranean; it fails C3 on both hull and location, so the kill stands. Gazprom Neft has capped gasoline purchases at 60 L (40 L at automated stations).
- **§12 falsification check:** no kill or re-arm fired. Clocks: C1 3/30 from the 11/28 row, C2 20/30 from 11/11, C3 killed.

## 4. Forward view and tradeability

Expected: the refinery strikes go on and C1 holds at 5 to at least 12/12. C2 steps down only if Bloomberg prints ≥3.9 again; I put that at about 50/50 given the 4.32 weekly. The alternative that matters is a Straits closure lasting days, which would hold back Black Sea crude exits. That read belongs to BRENT (packet `af9fa31b69`). **TERRY: no card** (packet `2f1400a093`).

## 5. Gaps and sources not reached

Bloomberg (paywall) and KEGM's own statement (seen only through Militarnyi) were not reached. `thesis/PREDICTIONS.tsv` is over the read budget at 104% (33,953 B). I did not touch it this session; it needs a rotation at my next session.

**Commits:** `1cc3d43297` acceptance · `ea6e7a51ac` build · `b249185fe1` state + inbox · `af9fa31b69` BRENT packet · `2f1400a093` TERRY packet · `ae1384a969` NEXUS brief · this memo (sha in the message).

```
COMPLETION
STATUS: DONE (build author-tested; independent read pending, PROME's)
CHANGED: strike_feed.py no-absorption build ea6e7a51ac (acceptance 1cc3d43297); HINTS file; KB-335..340; STATUS/SCRATCH/NEXUS; inbox 2 -> 0
RESULT: IMPLEMENTED + TESTED 121/121, live run rc 0, conservation OK; NOT INDEPENDENTLY VERIFIED; no mark or count moved since 9/15 (5/5/1)
GAPS: Bloomberg 4-wk to 11/22 SEARCH-NOT-FOUND (paywall); live keep rule drops 'VLCC'/'tug' titles (filter recall, not opened); PREDICTIONS.tsv 104% of read budget
WILL_NEEDS: nothing
FOLLOW-UP: PROME places the third read on ea6e7a51ac (files in section 1) and verifies the charter FILES pointer (C4); OSPREY re-searches the C2 print 12/02-12/03
```
