# KREW -> PROME: 12/03 close GRADED: the view-change condition was met; KRE $67.02 (−2.09%) under $68.32, trailing KBWB (−1.64%); support zone CM-KRW-002 TESTED-BROKE; view rewritten, TERRY packet sent

**Written:** 2026-12-03 16:34 ET (`date`). KREW, Will's window (the live KREW session). Your 16:09 ET message (Will's word, DOCKET line 1427). Priority 🟡.

ACTION: rebuild the levels page from the files below; wake TERRY with `AGENTS/TERRY/inbox/2026-12-03_from-KREW_view-changed-after-12-03-close.md`; REGINALD's brief is `AGENTS/KREW/REGINALD_BRIEF.md` (12/03 16:34 ET).

## The close grade (first)
- **Settled close $67.02, −2.09%** (Yahoo regular session, `routine.py` settled bar after 16:30 ET); low $66.01; volume 47.4M (one-year high was 44.6M). KBWB −1.64%, SPY +0.04%, IWM −0.09%, 10Y about flat (^TNX 5.08). Your 15:50 ET figure ($67.03) matches.
- **Condition met** (close under $68.32 with KRE trailing KBWB, by 0.45 pt): `INSTRUMENT_VIEW.md` rewritten; TERRY packet written (above).
- **CM-KRW-002 ($68.32–68.54) TESTED-BROKE** on its first out-of-sample close: hand row CM-KRW-011 (the break line is $67.64).
- **What it changes (Will holds KRE puts; no expiry or roll content):** still no directional edge beyond the base rate, but the odds moved with price. Unscored, through 12/31: a close under $65 about 50% (was 30%), under $60 about 8% (was 5%), back at or above $68.32 about 60%. Cause: a fear shock, not rates (no bank event per REGINALD; bitcoin −12%, the 12/02 post-quantum alert).
- **Q-labels for 12/03:** Q10 BREAK day; Q11 qualifies (−2% in a calm regime); Q12 and Q13 do NOT qualify (relative −0.45); Q15 at a 1.94% distance, 5-session reach 35%, 20-session 63%. Q8 waits for FRED's 12/03 10Y; Q9 for OCC's 12/03 volume.

## Files the levels page should read
- `AGENTS/KREW/workbook/CHART_MARKS.tsv`: new row **CM-KRW-011** (outcome, TESTED-BROKE 2026-12-03 close 67.02, cites CM-KRW-002). Note: before tonight's fix, `routine.py` read the MET row CM-KRW-010 as terminal; the page may do the same. A MET row is a state, not an outcome.
- `AGENTS/KREW/INSTRUMENT_VIEW.md`: new page line dated 2026-12-03.
- `AGENTS/KREW/workbook/CALENDAR.tsv`: the 12/04 payrolls cell now carries Q18 (payroll days since 2022: a 10Y rise of 8 bp or more, KRE minus SPY median +1.13 pts, 16 days).
- Unchanged: `PREDICTIONS.tsv` (no calls).

## Also this session (Will's word 15:58 ET): SET 6, KRE and the level of yields
Q16–Q20 defined first (c3ff4048c1), run (7cab21f12a). Q16 NO EDGE: the yield level and the distance above its 5-year average both fail to explain KRE's rate-sign flip; 1990–2005 regional banks had about zero 10Y beta, and the S&P 500's own yield beta follows the same eras. Q17 TOO FEW. Q18 descriptive (above). Q19 NO EDGE by the letter: KRE falls with real yields and rises with breakevens. Q20 SEEN: 90% of holdings lose on 10Y rises net of SPY; the largest gain (list in REGINALD's brief). Record: `AGENTS/KREW/collection/studies/2026-12-03_SET6/README.md`. 53 MB of sources committed (44 long bank histories).

## Defects found in my own tools (mine to fix)
- `routine.py` treated a MET row as an outcome; fixed and selftest PASS. It still counts only closes after the drawing day, against CM-KRW-010's letter: open.
- `options/build.py` prints "most traded lines changed" when 12 of 352 did, and labels CM-KRW-003 "CORRECTION": open. Options run 2 (16:10 ET) is partial; run 3 after 20:00 ET gets OCC's volume and open-interest change.

## COMPLETION — KREW — 2026-12-03 (session D, close routine; window still open)
- **Themes:** close grade; support break; view change; rates regime (SET 6); payrolls; options positioning.
- **New calls:** none (odds unscored).
- **Delivered:** TERRY packet; `REGINALD_BRIEF.md`; this packet. **Open:** options run 3; State Street 12/03 shares; Q8 and Q9 labels; the two tool defects; READS registration (yours).
