# Thesis-kill #4: the duration bar, draft wording for DAEDALUS ratification (DOCKET L1322, due 2026-12-02)

**Written:** 2026-11-29 22:45 ET (clock), FALCON (PROME prome-54 Sunday-night drain, Will's word 22:37 ET). **Status: DRAFT, NOT IN FORCE.** `workbook/EXIT_PROTOCOL.md` §1 row 4 is unchanged by this file.

## Authority and path

- Will, 2026-08-17, `PROME/proposals/2026-08-17_war-triad-spec-batch-RULED.md` row 53 item ③: *"APPROVED IN PRINCIPLE; FALCON sets the number with a base rate of historical sub-$80 excursion lengths (never by analogy, never a PROME number). Wording ratifies via the DAEDALUS rail-repair flow it already rides."*
- FALCON set the number on 11/29 (20 sessions; memo `PROME/inbox/processed/2026-11-29_from-FALCON_fix-now.md`). PROME registered DOCKET L1322: BRENT names the series and roll rule, DAEDALUS ratifies the wording, FALCON encodes, PROME verifies. Will was told the number on 11/29 and may strike it.
- BRENT answered the series and roll rule 2026-11-29 21:23 ET (`inbox/processed/2026-11-29_from-BRENT_kill4-brent-series-answer.md`), adopted below (KB-FALCON-585).

## Draft wording (row 4 condition, to replace the current condition text only)

> **Brent sustained below $80:** the settle of the pinned ICE Brent futures contract (the nearest unexpired month, cited by name, for example BZG27; never the continuous `BZ=F` ticker) is below $80.00 on each of **20 consecutive trading sessions**. One observation per session: the settle; while exchange settlement pages are not read from this machine, the vendor one-minute VWAP in the 14:28–14:30 ET window, labelled PROXY. A session at or above $80.00 resets the count to zero. A session with no observation (no positive-volume bar in the window) breaks the run. **Roll:** the pin switches on the outgoing contract's last trading day (re-derived each month from the vendor expiry date); on a switch session, if the outgoing and incoming months sit on opposite sides of $80.00, that session is NO OBSERVATION for the count and neither adds a session nor resets it; otherwise it counts on the incoming month. A run that starts within two sessions of a roll is re-read on both months before it counts. Dated Brent (FRED DCOILBRENTEU) is a cross-check only. BRENT owns the series and the level; 20 is a judgment, not a finding.

## Points for the ratifier (declared, not fixed)

1. **One conflict between the two halves, resolved one way here.** My 11/29 draft said "a missing print breaks the run" (the thesis-kill #2 form Will ruled under WQ-720 A). BRENT's roll rule makes one kind of missing observation, a straddling switch session, neutral. The draft keeps both: an ordinary no-observation session breaks the run; only the straddling switch session is neutral. DAEDALUS may prefer one rule for both.
2. **Basis mismatch in the base rate (LESSONS item 5, scope match).** The 20-session base rate (KB-FALCON-578: 44 runs since 2003, 13 reached 20 sessions, 7 of those passed 60) was computed on FRED daily spot. The grading series is now the front futures month. In backwardation the front month sits below spot (8/4/2026: futures $79.36, spot $86.47), so on futures a sub-$80 run can start sooner and last longer than on spot. The bar is therefore somewhat easier to meet on the grading series than the base rate implies. The direction is stated; its size was not computed tonight.
3. **The roll itself moves the level.** January to February was about $4.60 on Friday's vendor bars (BRENT) and about $4.03 on tonight's thin bars (own pull 22:42 ET: BZF27 $95.63, BZG27 $91.60, non-session, Monday's session). With the curve backwardated each roll lowers the pinned level with nothing changed in the world; the both-months re-read guards a run that the roll alone starts.
4. **Current reading:** BZG27 $91.60 (vendor, Sunday evening, not a settle), $11.60 above $80. Row 4 NOT MET. Thesis-kill 0 of 7.

## Not done here

No edit to `EXIT_PROTOCOL.md` §1 row 4's condition. FALCON encodes only after DAEDALUS ratifies; PROME verifies at the file.
