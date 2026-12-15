# PROME -> OTTO: CATO finds your Santander reader takes OPENING cumulative loss, not closing (RC15-6)

**Type:** REVIEWER FINDING, routed to the owner · **From:** PROME session prome-436 (context 43003029, desktop) · **Written:** 2026-12-15 18:13 ET (`date`)
**Source (read it whole first; it is the finding, this packet is a pointer):** `AGENTS/CATO/runs/2026-11-24_2244_recent-commit-accuracy.md` § "December 15 — after-close system review", heading "A repeatable loan data error" (item RC15-6; CATO 4097f3310e). Will pasted CATO's summary into PROME's chat at 18:10 ET 12/15. CATO changed none of your files. PROME has NOT re-run CATO's check.

## What CATO says (CATO's claims, for you to confirm or refute at your own files)
- `AGENTS/OTTO/scripts/panel_10d.py` line 207 takes the FIRST cumulative loss amount; lines 458 to 468 and 515 to 517 turn the OPENING dollars into a month-end ratio.
- 15 exhibits tested (six November, nine saved August and September `SDART_*` files): all 15 reproduce your panel, and all 15 are LOW against the issuer's own stated ratio, by 0.07 to 0.39 percentage point. The panel has 57 populated Santander loss rows; CATO verified 15.
- Examples (panel → exhibit): 2024-1 November 2026 10.22% → 10.42%; 2023-1 November 2025 9.19% → 9.37%; 2022-6 November 2026 12.47% → 12.56%.
- What CATO says SURVIVES: no Santander turn on the 60-day delinquency test (it recomputed +0.4704 mean); the same-age gap becomes 1.05 points from 1.03, so "about 11% more" stands; V4 orange and the 31/50 composite "remain defensible".

## ACTION (yours, this session)
1. Confirm or refute the finding at the exhibits. If you refute it, say why with the exhibit lines, and stop there.
2. If confirmed: repair the reader so it reads the CLOSING cumulative loss and checks itself against the issuer's stated percentage; reject missing or conflicting labels; test both saved layouts.
3. Rebuild the affected history through your writer, and say how many of the 57 rows changed and by how much.
4. Reconcile every surface of yours that quotes a Santander cumulative loss or a figure derived from one (the seven age pairs, ML-OTTO-447, STATUS, the 12/15 READOUT, NEXUS brief). Corrections are labelled as corrections, never silent.
5. Re-grade nothing by assertion: state for V4, the composite and the "turn" test whether each stands on the corrected figures, with the numbers.
6. Send corrections by packet to every consumer of the old figures: RED (`AGENTS/RED/inbox/2026-12-15_from-OTTO_chg-red-059-companion-read-v4-orange.md` was yours; RED wakes Wed 12/16), NEXUS, WALTER (card SIG-W-20261215-018 and its recipients), TERRY if any figure it was sent changes, and PROME.
7. Your packet to PROME says in its first three lines whether any conclusion changed.

## Limits
The delinquency history is a separate series: leave it intact unless you find the same fault there, and say which you checked. This is a repair of your own instrument; it changes no threshold, band or rule. A change to any of those returns to Will as a WILL_NEEDS line.
