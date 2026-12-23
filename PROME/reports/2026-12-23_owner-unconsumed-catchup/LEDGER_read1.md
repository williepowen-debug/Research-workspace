# Independent read: owner-unconsumed gate line, catch-up grant (DOCKET line 1824)
2026-12-23, about 13:17 to 13:20 ET. Read-only on the repository. Fixtures and scripts: /tmp/claude-1000/s/476125272364/scratchpad/reader1824.wXH8 (ce.py, mut.py).

COUNTS: 0 WRONG · 8 WEAK · A1 to A8 all VERIFIED.
Author's suite: 20 tests, OK. The suite does not execute prome_gate.check_owner_unconsumed.

## A1 to A8
| # | Grade | Basis |
|---|---|---|
| A1 | VERIFIED | real gate function run with record() captured; every limit A1 lists is in the advice string; old phrase gone |
| A2 | VERIFIED | same string: "launches nothing", preflight, WQ-206, WQ-221 all present |
| A3 | VERIFIED | C1, C2b, C3, C6, C11; gate function returned False on a recent-only result |
| A4 | VERIFIED | hits list equal old vs new in all 15 fixtures; aged desk never in recent (C2, C3, C10, I1) |
| A5 | VERIFIED | C3: dark 6 days not named, with recent or aged mail |
| A6 | VERIFIED | C7, C8: special and dormant not in recent; tail count unchanged; C8 passes |
| A7 | VERIFIED | C9 (unparseable date), C10 (None): listed UNKNOWN; the pass expression reads not clean |
| A8 | VERIFIED | C4, C5: due-excluded, scaffold and undated files not counted as recent |

## Counterexamples (day N = file dated N days ago; expected = observed in every row)
| Case | Input | Observed |
|---|---|---|
| C1 | ALPHA dark 9: one 2d lane file, one 1d top file, processed/ at both levels | recent ALPHA 2 |
| C2 | lane file named 2d, delivery log says 8d | hit, not recent |
| C2b | lane file named 20d, delivery log says 2d | recent 1, not a hit |
| C3 | mail/dark 7/7, 6/7, 6/6, 7/6 | hit, recent, nothing, nothing |
| C4 | undated + recent + due today + due yesterday + README | recent 2, undated 1, excluded 1, skipped 1 |
| C5 | only a 20d file due tomorrow | nothing, passes |
| C6 | file dated 3 days in the future | recent 1 |
| C7 | special desk, undated + recent | undated only, as before |
| C8 | special aged, dormant recent-only | tail count 1, passes |
| C9 | ACTIVE, recent mail, garbage liveness date | UNKNOWN, not clean |
| C10 | hit + recent + unknown together | each desk in its own place, once |
| C11 | 1d ACTION item | recent, no ACTION label |
| C12 | off-roster desk, recent mail | nothing |

## Old against new
Byte-identical on fixtures I1 (aged + special aged + live recent + undated) and I2 (unknown liveness), and also C2, C5, C7, C8, C12. Live tree: identical, no recent-only desk today; both print ZHAO 17 items, oldest 7d, dark 7d.

## Pass expression
The gate's expression and gate_passes are the same (equal syntax trees). The copy is by hand, so a later gate edit would not fail the suite. I ran the gate function itself with recent-only, clean and live data: False, True, False.

## My own further check: mutations of inbox_census.py under the author's suite
5 of 6 mutants killed. Survivor: removing `roster[desk] == ""` from `if fresh and roster[desk] == ""`.

## WEAK
1. The surviving mutant: no test covers a special or dormant desk with BOTH undated and recent mail. The code is right (C7); the guard is untested.
2. A desk with undated and recent mail is named twice on the line (recent segment, then undated tail) (C4). A4 forbids this only for aged desks; the author's A8 test expects it.
3. Each segment has its own cap of 8, so up to 16 desks print. render_owner_unconsumed's docstring still says "at most `shown` desks named", as does the 11/16 record ("at most eight").
4. The advice drops the charter's "trades and spend keep their own rails" (A1 did not require it; the charter is cited).
5. "Any other unread mail" sweeps in a Will RULING packet, which the charter puts in the WQ-206 class at any age. The old advice omitted it too, but sent it to "Will's word", not to a catch-up session.
6. A recent ACTION item prints as plain mail with no ACTION label (C11).
7. WALTER's TERRY falsifier (BOARD_CONSUMPTION_SPEC.md line 235, ROUTING_CARVEOUTS.md line 101) keys on this line naming TERRY for an action item over 72h. TERRY can now be named for one-day-old mail of any kind. The falsifier's own words still need the action item, but a hasty reader could misfire it.
8. The 11/16 acceptance A14 requires the text to say "never an authorization"; the new text says only that the line launches nothing. A15's clean condition also changed. The new acceptance file does not declare either superseded.

## Advice and leftover text
AGREE with the charter's third branch and USER.md apart from WEAK 4 and 5. It states nothing the charter lacks. The grant itself is permission; the line does not claim to be, and requires the preflight.
"else Will's word", "untyped backlog" and the old check name: no live tool, runner or manual found. Remaining hits are records: DOCKET line 1824, WILL_QUEUE.md, the new acceptance file, WQ-953 proposals, NEXUS research.
