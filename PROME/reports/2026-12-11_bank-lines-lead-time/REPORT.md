# Regional banks: did the warning lines fire too late? (lookback, Fri 2026-12-11)

**Answer.** Partly supported. For the KRE fund itself the claim holds by construction: HENRY's yellow line ($65) sits 16.6% under the 8/14 high and fired on 12/10 after 100% of the 18.2% fall had happened, and the only KRE line that can release fresh put money (REG-T-01, KRE under $60, 23.0% under the high) has not fired at all. But "selling off for three months" is not what the tape did, and the single-name line did fire early: KRE fell 12.0% to 10/14, then won back 8.2% by 11/4, and 12/10 is 14.0% under that 11/4 high, so most of the present drawdown is five weeks old; WAL's $78 line fired 9/1 with only 33% of WAL's Aug-to-Dec fall done (WAL $77.26 then, $63.02 on 12/10).

All prices: vendor daily close (yfinance, unadjusted, pulled 12/11). The 12/11 bar is intraday and is not used. Status: VERIFIED unless marked.

## Table A. Price path (2026 high close → 12/10 close)
| Ticker | 2026 high close (date) | 12/10 close | Fall | Legs (KRE dates; the others follow the same weeks) |
|---|---|---|---|---|
| KRE | 77.93 (8/14) | 63.75 | −18.2% | L1 8/14→10/14 −12.0% (to 68.54) · bounce to 74.13 (11/4) +8.2% · L2 11/4→11/20 −7.8% (68.32) · bounce to 70.35 (11/27) · L3 11/27→12/10 −9.4% |
| KBE | 71.67 (8/14) | 58.66 | −18.2% | same shape: 62.50 (10/14) → 67.83 (11/4) → 58.66 |
| SPY | 779.09 (10/6) | 703.50 | −9.7% | from 8/14 (776.34): −9.4%; KRE lagged SPY by about 9 points over the same span |
| WAL | 96.08 (2/9); Jun–Dec high 84.33 (8/4) | 63.02 | −34.4% / −25.3% | 72.22 (10/14) → 79.24 (11/4) → 63.02 |
| FLG | 15.36 (7/16) | 9.34 | −39.2% | 10.96 (10/19) → 11.44 (10/22) → 9.34; steady fall, smallest bounce |
| OZK | 53.09 (7/16) | 44.31 | −16.5% | 43.56 (10/7) → 51.96 (11/2) → 44.31; round trip |
| ZION | 73.31 (7/16) | 56.93 | −22.3% | 61.78 (10/14) → 66.63 (11/4) → 56.93 |
Worst weeks for KRE (Friday closes): w/e 8/21 −3.9%, w/e 11/20 −6.1%, w/e 12/04 −5.1%, w/e 12/11 (to Thu 12/10) −4.5%.

## Table B. The lines
| Line (owner) | Level | First set (commit) | Price that day | % under 2026 high | First fired | Days after high | Share of fall done at firing |
|---|---|---|---|---|---|---|---|
| KRE yellow (HENRY) | <65 | 2026-04-17 (5570f2a7f3) | 70.37 (file said 68.93, see note 1) | −16.6% | 12/10 at 63.75 | 82 | 100% |
| KRE orange (HENRY) | <62 | 2026-04-17 (5570f2a7f3) | 70.37 | −20.4% | not fired | — | — |
| KRE red (HENRY) / REG-T-01 (REGINALD) | <60 | REGINALD 2026-03-02 (3e6a0ed982); registry 2026-05-10 (e33eba14d8) | 67.76 (3/2) | −23.0% | not fired | — | — |
| REG-T-02 WAL (REGINALD; PROME GATE-REG-T02 registered 8/23) | <78 | 2026-03-05 (10579d0acf) | 80.74 | −7.5% vs 8/4 high | cycle 2: 9/1 at 77.26 (cycle 1 fired 3/6) | 20 after 8/4 | 33% (49% of the full-year fall) |
| FLG ladder yellow VX-REG-6.03 (REGINALD) | <12.82 | 2026-08-12 (179e5088d0), frozen base 14.24 | 14.21 | −16.5% | 9/16 at 12.58 | 43 | 46% |
| FLG ladder orange | <12.10 | same | 14.21 | −21.2% | 9/28 at 12.04 | 51 | 55% |
| FLG ladder red | <11.39 | same | 14.21 | −25.8% | 10/7 at 11.30 | 58 | 67% |
| OZK (OZK desk, first in REGINALD) | <45 | 2026-04-23 (a8ba243470) | 48.51 | −15.2% | 10/6 at 44.58; again 12/10 at 44.31 | 57 | 97% (OZK round-tripped, so the 10/6 fire was near its October low) |
| OZK | <40 | 2026-04-23 | 48.51 | −24.7% | not fired | — | — |
| ZION | none found | — | — | — | — | — | — |
"Share of fall done" = (high − close on fire day) ÷ (high − 12/10 close). Pattern: every line was a fixed price set months earlier; KRE rose 11% after its lines were set (70.37 on 4/17 to 77.93 on 8/14), so the lines ended up deep under the peak.

## Table C. Dated forward calls, 8/01–10/15 (read in the git diffs of the named files)
| Date | Desk | What it said | KRE close that day | What happened next |
|---|---|---|---|---|
| 8/06 | HENRY | KRE "still the rate/margin story, not credit"; yellow ~11.5 away | 76.49 | KRE +1.9% to the 8/14 high, then −18.2% |
| 8/20 | REGINALD | the 8/14→8/20 bank selloff "sorts on nothing" (no credit ranking explains it) | 74.71 | KRE −14.7% to 12/10 |
| 9/01 | REGINALD | WAL line fired; "the line was crossed while the mechanism stood still". Puts bought 9/2: WAL Dec-18 $70P ×1 at $2.20 (GATE-TERRY-ROLL70) | 72.62 | WAL −18.4% to 12/10; card declared dead by Will 10/29; whether the put is still held is UNKNOWN |
| 9/24 | REGINALD | "KRE is drifting, not breaking"; credit has not moved | 70.94 | KRE −10.1% to 12/10, after a +4.5% bounce to 11/4 |
| 9/29 | REGINALD | attribution: leg 1 small-cap beta, leg 2 size-led financials; "the tape has moved ahead of any evidence I can produce" | 69.83 | KRE −8.7% to 12/10 |
| 9/29–9/30 | Will → TERRY | Will asked for a card to add KRE puts; TERRY wrote TRY-COND-KREADD: no fill | 69.44 (9/30) | not filled; see Table D |
| 10/02 | HENRY | HY spread 324 over his 320 yellow, "before payrolls" | 70.78 | HY reached 376 (12/10) |
| 10/12 | REGINALD | KRE study: "broad technical weakness without established repair"; credit cause unproved | (10/09) 69.01 | KRE +7.4% to 11/4, then −14.0% |
No REGINALD or HENRY prediction-ledger row between 8/01 and 10/15 forecast a KRE or bank price fall (SEARCH-NOT-FOUND: both PREDICTIONS.tsv files, rows dated 2026-06 to 10-15). The desks said "no bank-credit cause" throughout; the price fell anyway.

## Table D. Entry days and the unfired card
| Window | KRE green closes | Red closes | Sessions |
|---|---|---|---|
| 8/14 high → 12/10 | 30 | 50 | 82 (17 of the green closes were above $72) |
| 9/29 → 12/10 | 19 | 31 | 51 |
| 11/04 → 12/10 | 6 | 19 | 25 |
| 11/30 → 12/10 | 0 | 9 | 9 |
Green-day rule (root rule #6) was not the binding block: 30 green days were available. The binding blocks on TRY-COND-KREADD (TERRY, 9/30, commit 4ad672c430): (a) fresh capital only on a fired trigger, and KRE's trigger is REG-T-01 (<60), never fired; (b) sizing gate X1 "CLOSED / DON'T-SIZE"; arm leg A1 needed bank-credit evidence (HY over 320 ×3 with banks NOT "BANK-ABSENT", a failed Q3 breadth test, or KRE under 60). Graded NOT ARMED on 11/18 (HY over 320 met, bank leg absent, X1 closed). The card itself named the risk on 9/30: "waiting for credit confirmation means buying after more of the move".
Context from the record (INFERRED, position truth is off-repo): bank puts held before the fall (KRE $60P Sep-30 ×2, sold 9/30 at $0.01; KRE $60P Dec-18 ×5 marked $0.46 on 9/29) were struck near the $60 line, 23% under the high.

## Not established
- Note 1: HENRY's 4/17 commit records KRE $68.93; the vendor close is 70.37 (4/16 close 68.83). The file likely carried a prior or intraday figure. INFERRED.
- KRE closes under $65 also occurred 3/6–3/30 (19 closes in 2026 including 12/31/2025); HENRY's line was set after that dip. Whether HENRY's yellow line existed before 4/17 in another file: SEARCH-NOT-FOUND (git log -S/-G on AGENTS/HENRY/).
- Whether the WAL $70P (Robinhood), KRE Dec-18 $60P ×5, and any "Dec-31 $65P ×2" (REGINALD 10/10 text says a roll; HEARTBEAT 9/30 says sold) are held today: UNKNOWN, conflicting records, not reconciled here.
- Whether Will registered TRY-COND-KREADD's arm conditions: INFERRED yes (TERRY grades arm state 11/18); ruling record not read.
- ZION: no desk line found (grep of REGINALD THRESHOLDS.tsv and STATUS; GATES.tsv). Not a full fleet search.
- HEARTBEAT 8/22 lists "regional alpha divergence w/ rates eliminated" as a break-side item; meaning not established, left out of Table C.
- REGINALD STATUS diffs were grepped by keyword, not read whole; a forward call phrased without "KRE" or "regional" may be missed.
