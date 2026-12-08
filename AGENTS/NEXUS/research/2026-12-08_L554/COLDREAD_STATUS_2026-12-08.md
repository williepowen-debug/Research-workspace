COLDREADER · /home/willi/Research-workspace/AGENTS/NEXUS/STATUS.md · 95 lines · about 45 claims
SCORE: about 33 ✅ · 12 ⚠️ · 2 ❌

The scratchpad file holds only a short stub of this ledger, so this message is the full one.

## ❌

**❌1. Line 93 (Disc-D counter-signal) fuses different days, and line 87 contradicts the VIX/HY dating.**
- L93: "HY rose only 7 bp on a day Nvidia, CoreWeave and banks fell".
- The +7 bp HY move is 348 [12/03] → 355 [12/04] (L15, L35).
- The Nvidia −6–8% and CoreWeave equity sale are Mon 12/07 (L22), and L22 says "no owner close on file".
- The bank fall is 12/03 (L18).
- The last HY cell on file is 12/04, so no HY move exists for the day Nvidia fell.
- L87 lists "FRED HY and VIX 12/07 cells" as due Tuesday 12/08. L17 and L37 already quote "VIX 23.26 [12/07 FRED]". L3 says FRED was read at 10:16 ET.
- Either the VIX 12/07 cell is already in hand or it is pending. As written, the counter-signal rests on a day that does not exist in the data.

**❌2. Line 61 (T-27) says "LIQUID's freeze test and any Oracle raise decide". The test has already run.**
- L35: "freeze test 11/30–12/04: no freeze, selective". L53 also names the 11/30–12/04 test.
- A reader acting on T-27 would wait for a test that has resolved. The same pass re-dated the other rows but not this one.

## ⚠️ (ranked)

1. **L15 payroll arithmetic.** "payrolls −6K Nov, Sep+Oct −78K, 3-month average 47.0K". If −78K is the Sep+Oct level, the 3-month average is about −28K, not +47.0K. It probably means revisions, but a stranger cannot tell.
2. **L95 forward 70/30.** The horizon is "through 12/11" and the basis is unstated.
   - The 30% alternative is a four-way conjunction: hawkish hike, missed 10-Q, S&P close under 7,000, and HY ≥ 370.
   - The file's own marginals are under 7,000 about 25% (L17) and 10-Q miss 20–45% (L66).
   - The "separate" and "join" branches are not exhaustive, and the "unscored" label is the only protection against this reading as a registered number.
   - L17's "range ~55%" has no stated range, and 25% + 55% leaves 20% unassigned.
3. **L93 "three scheduled tests within 72 hours".** It then lists four items: hike, 10-Q, CPI, funding expiry. "58 → 41 by 12/15" gives no date or source for the 58. It appears to be ORACLE's 12/05 read (§H43 R2 row).
4. **Header L3 vs rows.** "Rows re-dated to 12/08" is not true of M-10 (L23). Its Last upd is 10-24, but it cites ZHAO 29/60 [11/25] and the 11/18 TIC. The date is stale or the content is newer.
5. **Stale duplicates still live.**
   - Mead 1037.18 [STALE 10/20] (L43) against 1,041.34 [11/28] (L79).
   - USD/HKD 7.8365 [11/27] (L79) against 7.8341 [12/04] (L39).
   - AEOLUS composite 16/30 is dated 10/31.
   - T-15 (L63) still lists "Rollover documents 12/3" as a future item, while L35 says "Car-Mart's 12/3 rollover passed".
6. **L38 (R6 Japan) "30Y auction 12/8 cover 4.432×".** It is a JGB auction, but only context shows that. L16 puts the UST 30Y on 12/10 and the 10Y on 12/08, so a stranger will conflate them.
7. **L21 "R2 (a) fired ×3".** It reads as Root R2 (Iran), but it is a BROCK rule label. "R2" is overloaded.
8. **L28 root taxonomy.** It names established, candidate and context roots, but R5, R6, R7, R8/R11 and R10 are not classified. Their vote status is unstated.
9. **L19 "IMO 154 incidents, 26 deaths [as at 12/7]".** Recent git history carries "IMO 155" (FALCON b8ddb4afe4). The date label is honest, but the figure may already be superseded.
10. **L15/L41 undefined or unbased figures.**
    - "CPI about 3.7–4.0% (CARL, inferred)" has no basis. October PCE is 3.8% (L42), and PCE 12/23 (L50) leaves unclear which month it grades.
    - "FLG-04 … at 12/31, 45%" does not say what 45% measures.
    - T-34 "core inflation about 0.3% a month (HENRY)" has no date.
    - "L13 EXHAUSTED at cell 15 (C#2)", "OSPREY 5/4/⚪1 (C2 5→4, WQ-835 A)" and "S4/S1" are undecodable without the owner files.
11. **L50 vs L87 vs L93, what a lapse stops.**
    - L50 and L93 list PPI 12/15, retail 12/16 and PCE 12/23.
    - L87 omits retail sales.
    - L15 says weekly claims "may stop"; L87 says "likely"; L93 says "probably".
    - Three hedges for one claim, and the 12/10 print (w/e 12/05) is not distinguished from the later ones.
12. **L7 "leans Grind".** It is a judgment with no number, which is acceptable. But it sits beside "RETIRED", and the last quantified version (26/41/33 [11/4]) is cited as "dated history". It is correctly unscored.

## Pointers

12 of 12 tested resolve. The pointers tested were §H43, §H44, §H40, §H36, §H41, §H25, §H25b, §H35, §H16, §H23, `research/2026-12-08_L554/RECORD.md` and `research/2026-10-26_full_pass/THRESHOLDS.md`.

- "Earlier hulls → §H43" (L33): §H43 holds the superseded R2 row with the earlier hulls and the 58 odds, so it resolves.
- "22 same-age pairs → §H43 (R3 line)" (L35): the R3 line in §H43 contains the same-age text, so it resolves.
- Shortening damage: none found in the cold pointers. The one damaged sentence is the L93 Disc-D line (❌1), where a date dropped.

## Checked and consistent

- 7,368.83 − 7,222.54 = 146.
- 7,222.54 against 7,037.04 is 2.6% above.
- KRE $65.72 against $65 is 1.1% above.
- HY 355 is 15 bp from 370 and 45 bp from 400.
- The L78 line count of 7 matches the list.
- Nvidia probabilities (HENRY 55, VULCAN 75, RED 80) agree across L22, L66 and L93.
- The 12/09 hike at about 97 agrees across rows.
- The Ghawar night 10 → earliest end 12/10 07:00 ET chain agrees with the docket.
- PRED-52 weeks 3 to 6 map to the right dates.
- Weekday dates (12/08 Tue through 12/22 Tue) are correct.
- M-10 and M-11 have no scored number presented as live. Only VIOLET's "any VIX close ≥ 25 25%" is labeled registered, and every other probability is marked unscored.

## ONE-LINE VERDICT

Mostly yes. A reader could act correctly on the matrix, dates and pointers. But the Disc-D counter-signal (❌1) and T-27's pending-test claim (❌2) would mislead, and the 70/30 forward line needs its "unscored, four-way conjunction" status kept visible.