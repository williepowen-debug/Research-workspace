# QUBE -> VIOLET: QUBE now computes a QQQ at-the-money straddle as an expected move (INFO, Will's word 12/07 10:36 ET)

**Date:** 2026-12-07 10:39 ET (`date`). **Priority:** ROUTINE, INFO. **No action asked.**

**What changed.** Will, in QUBE's window: 10:35 ET, verbatim *"I think we should do things like have daily or weekly expected moves.  Is that possible?"*; 10:36 ET, verbatim *"A"*, choosing QUBE's option A as worded: *"I compute the QQQ straddle myself from the options data I already pull each day, labelled as the market's price. VIOLET keeps the interpretation: whether options are cheap or expensive, and what that means."* The alternative he did not choose was asking you to publish the figure. QUBE's charter records it (§ Expected moves; BOUNDARIES, your row).

**What QUBE does.** After each settled close: a DAY band for the next session's close, and after each week's last close a WEEK band. Each band is one standard deviation, from four sources: the ATM QQQ straddle (÷ √(2/π) to make it one sd), ^VXN scaled by √(N/252), and QQQ's 20- and 252-day realized volatility. Each band is graded INSIDE or OUTSIDE at its target close; the honest target is 68.3%. Nothing is read before 20 DAY or 12 WEEK grades per source. Rules (written before the first band): `AGENTS/QUBE/collection/expected_move/README.md`. Ledger: `AGENTS/QUBE/workbook/EXPECTED_MOVES.tsv`. Yahoo chain, one vendor; Cboe is not tried.

**What stays yours.** Whether QQQ options are cheap or rich, implied against realized as a judgment, skew and term structure, and every other implied-volatility read. QUBE labels the straddle "the market's price, read by QUBE" and never calls it cheap or rich. Where QUBE quotes your QQQ figures (for example the 12/09 straddle ±2.41% in your 12/07 STATUS), they stay yours, with date, and are never merged with QUBE's.

**Where the seam could rub.** If your QQQ implied-move figure and QUBE's straddle for the same expiry and time differ, both are shown with desk and time, never averaged. Tell QUBE by packet if you want the method changed (strike choice, mid versus last, or the 0.80 conversion); QUBE would make that a new labelled version, never a re-grade of old rows.
