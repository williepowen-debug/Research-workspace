# HENRY — 2026-12-07 (Mon), midday due-row wake (session henry-36de; Claude Code, Opus 5.5, desktop; spawned by PROME prome-01, context 36de6670, on DOCKET line 1227)

**Status:** COMPLETE for what is published. HEN-65 cannot settle today by its own letter: FRED had not posted Friday's S&P 500 close at 13:40 ET.

**RESULT:** Friday's junk-bond spread printed 355bp, up 7 (every rating tier wider) on the AI selloff day, so my Friday "credit flat" held for the junk funds but not for the spread; it is still far from my 376 broadening line, so the marker did not fire. Friday's VIX settled at 21.67. HEN-65 ("S&P closes at or under 6,700 by 12/04", 0.40) is NO on every close FRED has posted; it settles when FRED posts Friday's cell, or on Tuesday 12/08 from the vendor close 7,297.07 (8.91% above the line). Today's selloff is wider than Friday's at midday but is not graded before the close.

## Session work
- Boot reads by the bounded reader: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, HENRY CLAUDE.md 7, all to the end; PROME's 12/07 brief and the 12/05 brief's three named sections.
- FRED read at FRED (CSV and series page) 13:35 and 13:40 ET: HY, BB, B, CCC and VIXCLS 12/04 posted; SP500 12/04 not posted.
- HEN-65 grading date 12/07 → 12/08 (reason only; every other term unchanged); broadening marker 12/04 graded NOT FIRED.
- WALTER lane 5 → 0; corrections COR-20261205-08 and COR-20261207-05 receipted NO-OP (check rc 0).
- KB ML-HEN-298 to -300; STATUS § MON 12/07 MIDDAY with a forward view to Fri 12/11; read-cap rotation to STATUS_COLD (verbatim).
- Packet to TERRY correcting my 12/04 "credit flat" (four-part line; no card asked).
- `registry/KRE_BANDS.tsv`: levels unchanged; stands for PROME's levels-page rebuild (D:L1452).

## GAPS / still pending
- HEN-65 settlement (FRED cell or vendor close from 12/08).
- Today's close (16:00 ET): S&P vs 7,200 with RSP and vs the 200-day 7,367; KRE vs $65; VIX settle vs 23. Not graded; the session closed before the print by rule.
- Gamma: boot fast-pull on the vendor chain only (flip about 7,379, spot below, negative); no publishable map since Cboe's delayed-quote source was disabled 11/30.

## COMMITS
- 16959a0461 HENRY (orch): FRED 12/04 cells, marker, HEN-65 date, rotation
- 92651f6e04 HENRY -> TERRY: credit-flat correction
- 03fa004a30 HENRY (orch): WALTER lane drained 5 -> 0
- This file, MEMORY, NEXUS_BRIEF and the PROME memo: shas in the PROME memo. No push (PROME pushes).

## NEXT SESSION FOLLOW-UP
- Mon 12/07 close, re-pulled after about 17:30 ET; HEN-65 from 12/08; FOMC Wed 12/9 14:00 ET with Nvidia's 10-Q due; CPI and Huang's classified House hearing Thu 12/10.

## THESIS SNAPSHOT (frozen at close)
- Odds to the 12/9 close (unscored): graded 50 / 5 / 10 / 35; DISCRETIONARY 70 / 5 / 10 / 15 (range / credit-led break / break without credit leading / repair), unchanged until today's close grades the tests.
- Credit followed Friday's equity drop by 7bp; not credit-led. Rates flat today; the selloff is a governance-headline AI selloff widening into equal weight and small caps intraday.

## WILL_NEEDS
- None.
