# MIDAS — STATUS

**Ruling encode 2026-12-05 23:42 ET (Will's 23:29 ET rulings WQ-854 B and WQ-839 A; PROME's ruling-encode wave): rule 3 and rule 6 below and the M2 row; no score moved.** **As of 2026-12-05 22:01 ET (Saturday catch-up, PROME's wave of Will's 21:36 ET word): weekly gold rail graded on the 12/04 closes (NOT met; KB-314); bands re-graded on the 12/04 closes (no score moved; KB-315); DAEDALUS's record corrections applied (KB-318); inbox drained. Prices are the Friday 12/04 session: vendor daily bars (MIRROR), not exchange settles; markets reopen Sun 12/06 18:00 ET.** The one action list is `OPEN_ITEMS.md` § Open now. Session history: `analysis/STATUS_ARCHIVE_2026-11.md` (and `_2026-10.md`). Mechanisms: `THESIS.md`.

## Current state

| Channel | Score | In one line |
|---|:---:|---|
| M1 gold / real rates | **2** (latched) | Gold has lost its premium over real yields: gold below $4,050 with the real 10Y ≥ 2.40% every session since 11/10 (December GCZ26 through 12/03; February GCG27 from 12/04, $3,783.30 with real 2.90%). Weekly rail 11/13 → 12/04 not met |
| M2 silver / GSR | **4** | SLV 30.0% under its 200-day average (red since 10/14; red line −20%); GSR 82.2, benign |
| I1 copper / China | **1** | Price band ORANGE (−16.5% in three months); LME stocks +47.2% (yellow); the red conjunction is not met |
| I2 platinum / palladium | **4** | PPLT and PALL red (−22.9%, −26.5% vs 200-day); I2 leaves 4 only when both clear their red lines (−20%, −25%); no supply outage |

**Composite 11/20 (2+4+1+4).** One shared root: silver (10/14) and palladium (10/22) fired within 15 sessions, so the two 4s are not independent.

### Gold (M1) rules in force — stated once here; full text in `THESIS.md` § Standing rules; rulings are Will's
1. **Flip to 2:** a COMEX gold daily close on the rule-4 contract (December through 12/03, February GCG27 from 12/04) below **$4,050** while the 10-year real yield (DFII10, Treasury real par curve) is at or above **2.40%** (FIRED; run since 11/10).
2. **Which price counts:** the Yahoo daily bar read after the session, cross-checked against a Hammerstone/eOption "settle" figure where one exists, carried as MIRROR (a vendor copy, not an exchange record). A bar read after the evening reopen belongs to the next session (WQ-763 B, 11/29).
3. **Way back up (the latch):** once 2, M1 stays 2 until gold rises while real yields rise over three weekly intervals, judged endpoint to endpoint (GLD close and PRIMARY real 10Y, Friday to the Friday three weeks later, both up). The three weekly signs are printed as a diagnostic, not the test. A price rebound above $4,050 alone does not restore 4 (WQ-768 B). This is the same shape as kill condition #3 below: it kills the "premium is gone" reading that M1 2 expresses, which is why the same event lifts the score. Latest: 11/13 → 12/04, real 2.91 → 2.90 (−1 bp, PRIMARY Treasury), GLD 355.45 → 346.91 (−2.40%), not met (KB-314). Next endpoint Fri 12/11 on 11/20 → 12/11: base real 2.77, GLD 322.87 (the post-liquidation low); on 12/04 both legs are above it (2.90, 346.91). **Combination (WQ-854 B, Will 2026-12-05 23:29 ET):** the $4,050 rule governs while its condition holds: while gold is under $4,050 (rule 1's close, contract and vendor pair) with the real 10Y at or above 2.40%, M1 is 2 even if this test passes. Rules 1 and 3 both stay in force. The 12/11 grade applies it on 12/11's data (not graded before then).
4. **Contract:** **February gold (GCG27.CMX) grades from the 12/04 contract-map review** (datum: GCG27 144,623 lots against GCZ26 1,076 on 12/01, vendor volumes; KB-310). December gold graded through the 12/03 session. Same levels, no adjustment for the price gap between months (WQ-769 A; "at the 12/04 review" is MIDAS's reading of the ruling's "next review 12/04"). The next review moves it again when another month leads.
5. **Kill line:** a gold close below **$3,317** with DFII10 **under 2.6%**, on the same vendor pair (rule 2) and the same contract month (rule 4, now GCG27) (WQ-758 A, 770 A, 771 A). A fall through it with real yields at or above 2.6% reads as rate-driven and does not fire. GCG27's 12/04 bar ($3,783.30) is 14.1% above it, with PRIMARY real 10Y 2.90% (12/04).
6. **Not settled:** whether copper's price bands should move I1 (OPEN_ITEMS item 9); whether a rail pass made below $4,050 still counts once gold later closes back above the line (WQ-854 B does not say; returned to PROME 12/05, OPEN_ITEMS item 3).
7. **Gold/silver ratio contract (M2; WQ-839 A, Will 2026-12-05 23:29 ET):** both legs on the March contracts (GCH27.CMX / SIH27.CMX from 12/05), rolled whenever silver's busiest month rolls; read after the close only (March gold is thin intraday); the 85, 90 and 95 lines unchanged; February gold stays rule 4's contract. Instrument: `metals_watch.py` GSR_PAIR.

### Codes used in these files
- **WQ-NNN X:** Will Queue decision NNN and the option Will chose (`PROME/WILL_QUEUE.md`; ruling records in `PROME/proposals/`).
- **DOCKET Lnnnn:** line nnnn of `PROME/DOCKET.tsv`, a dated obligation PROME tracks. Not the same as **WQ-451 L1/L2/L3** (the three tests in the 10/23 WQ-451 gold letter, `gold/research/2026-10-23_WQ451-decomposition-letter.md`) or **L-nn** (a lesson, `LESSONS.md`).
- **KB-nnn:** row KB-MIDAS-nnn in `workbook/KB.tsv`. **MIDAS-NN:** a registered prediction in `workbook/PREDICTIONS.tsv`. **COR-…:** a fleet correction receipt.
- **PRIMARY:** read at the publisher (Treasury, CFTC, the fund issuer). **MIRROR:** a vendor copy (Yahoo via FORGE `fetch.py`, Westmetall). Sources and access limits: `sources/SOURCES.md`.
- **d200 / dd252:** % from the 200-session average / from the 252-session high. **T/C/S legs:** the trend, crash and spike legs of the silver/PGM bands (charter § Thresholds).
- **Kill condition #3 (KC#3):** the three-week gold-up-with-real-yields-up test (rule 3).

## Domain and scoring state

| # | Channel | Score (1–5) | Local state | Independence | Key signal [source/date] | Upgrade trigger |
|---|---|:---:|---|---|---|---|
| M1 | Gold / real rates | **2** (flipped 11/29 on the 11/27 session; latched) | Re-coupled to real rates: gold below $4,050 with real 10Y ≥ 2.40 every session 11/10 → 12/04 (GCZ26 through 12/03, GCG27 from 12/04). Weekly rail 11/13 → 12/04 not met (KB-314); the last two weeks were joint-up (11/27 → 12/04: real +11 bp, GLD +3.74%). Off its rate model on the daily classes: 11/19–11/20 LIQUIDATION (issuer tonnes), 11/23 UNEXPLAINED-UP, 11/24 UNEXPLAINED-DOWN, 11/25 RATE; MIDAS-17 MISS; three-month lean NEUTRAL (trust line crossed 11/20) | Monetary root shared with M2; 11/18–11/24 one cross-asset de-risking root | GCG27 $3,783.30 (12/04 vendor bar, MIRROR; no Hammerstone cross-check, non-decisive while latched); PRIMARY Treasury real 10Y 2.90% (12/04); GLD $346.91 (12/04, MIRROR); trust 1,027.88 t (11/25, issuer); COT 43.24% (as-of 12/01); PRIMARY WGC October central banks +40 t (KB-309) | Rule 3 above only: the three-week escalation; a rebound above $4,050 alone does not restore 4 |
| M2 | Silver / GSR | **4** | SLV trend red since 10/14, scored from the 11/2 close under WQ-352/368; no physical squeeze evidence | Monetary and industrial roots | SLV d200 −30.04% (12/04); GSR 82.35 (12/04, March pair GCH27/SIH27 under WQ-839 A, MIRROR closes $3,797.90 / $46.12; the December pair read 82.23); yellow on 11/20, 11/24, 11/25 on the December pair; COT 13.48% (as-of 12/01); CME registered 104.29 Moz, zero physical net (10/29) | Leaves red at d200 above −20% (state leg, MIDAS-19 at 12/31) |
| I1 | Copper / China | **1** | Price band ORANGE on 12/04 (HGH27 $5.66: QoQ −16.52% vs 9/04, −12.00% vs 200-day; it was RED on QoQ at −20.18% on 11/25); LME yellow +47.2% (343,825 t, 12/04); red conjunction not met; the only written upgrade step is the red conjunction (design question, OPEN_ITEMS item 9) | China/industrial root; 11/18–11/20 fall shares the risk-off root | LME 343,825 t (12/04, Westmetall MIRROR); HGH27 $5.66 (12/04, MIRROR); PRIMARY ICSG surplus ~104 kt 2026; Teck loss unknown | Copper −20% AND LME +100% |
| I2 | Platinum / palladium | **4** | Scored from the 11/2 close. PALL red (d200 −26.45% 12/04, 1.45 points from its −25% line); PPLT red since 11/16 (−22.86% 12/04); one root with silver; WPIC Q3 2026 surplus +468 koz, investment-driven (MIDAS-20 HIT) | Industrial plus precious/supply roots | PALL d200 −26.45%, PPLT −22.86% (12/04); COT Pt 4.04%, Pd −45.86% (as-of 12/01; MIDAS-21 MISS); PRIMARY Nornickel Q3 Pd/Pt 736/192 koz, guidance unchanged (10/26) | PPLT above −20% AND PALL above −25% makes I2 3; confirmed SA/Russia disruption rule |

**Composite: actual 11/20 (2+4+1+4), from 11/29 (M1 4 → 2 on the WQ-763 B instrument, 11/27 session). Re-graded 12/05 on the 12/04 closes, all unchanged: `shared/sources/2026-12-05_sweep_1204_bands/` (KB-315); before that 11/30 on the 11/27 closes.** It was 13/20 (4+4+1+4) from the 11/2 close through 11/29. Shared-root flag set: silver 10/14 and palladium 10/22 within 15 sessions, one root, so the two 4s are not independent escalations. I2 drops to 3 (composite 10) only when PPLT is above −20% and PALL above −25%; the earlier "PALL above −25%" alone was wrong while PPLT is red (corrected 12/05, KB-315).

| ETF (Dec 4 close, MIRROR) | d200 / T level | C dd252 | S level | Score |
|---|---|---|---:|---:|
| SLV | −30.04% / **4** | −60.49% (red level already reached, no deeper level) | 1 | **4** |
| PPLT | −22.86% / **4** (level 4 since 11/16) | −50.54% | 1 | **4** |
| PALL | −26.45% / **4** | −52.88% | 1 | **4** |

Trend legs are state legs and do not latch. C legs: each metal's deepest crash level was already crossed earlier and has decayed; no deeper level exists, so no new crash score (12/04). M2 = max(silver 4, GSR 1) = 4. I2 = max(Pt 4, Pd 4, supply trigger NOT-FIRED) = 4. Composite 11/20 (M1 2 since the 11/29 grade, WQ-763 B); one shared root. Dated producer: `shared/sources/2026-12-05_sweep_1204_bands/grade.py` (the 11/27 producer was `shared/sources/2026-11-30_sweep_1127_bands/grade.py`; the 11/20 producer was `gold/sources/2026-11-23_1120_grade/grade.py`); the boot watch does not compute these legs.

## Exit / invalidation — standing-rule-vs-state triad

**Kill rail re-derived: 2026-08-07.** *(Levels refreshed 2026-12-05 to the 12/04 closes, `shared/sources/2026-12-05_sweep_1204_bands/`. M1 leg 1 wording follows Will's WQ-758 A, 770 A and 771 A; no leg was re-derived, so the stamp is not restamped.)*

| Channel | Standing rule | Current state @ level | FIRED? |
|---|---|---|---|
| M1 (v2) | gold close < $3,317 with DFII10 < 2.6 (rule 5 above) · WGC central-bank buying < 100 t a quarter · gold re-decouples UP over 3 weekly intervals, endpoint to endpoint, Friday endpoints (KC#3, ruled 8/21; rule 3 above) | GCG27 $3,783.30 [12/04 session, MIRROR vendor, the WQ-770 A instrument on the rule-4 month], 14.1% above the shelf; not fireable: price leg not met, and PRIMARY real 10Y 2.90% (12/04) ≥ 2.6; PRIMARY WGC CB Q3 321.2 t (above 100 t; October +40 t, KB-309); 3 weeks 11/13 → 12/04 (Friday endpoints): real −1 bp, GLD −2.40%: endpoint test not met (weekly signs False/True/True, diagnostic) | **🔴 FIRED historically** (leg 3, 7/17 → 8/7, stands); legs 1–2 clear; no new fire |
| M2 | GSR > 95 sustained (risk-off) | GSR 82.35 [12/04 MIRROR, March pair, WQ-839 A], under the 85 yellow line | NOT-FIRED ⚠️ blind to a both-legs-down crash (SLV d200 −30.04% 12/04, scored separately on the band) |
| I1 | copper −20% AND LME inventory +100% | HGH27 $5.66 [12/04 MIRROR]: −16.52% QoQ, −12.00% vs 200-day (price leg not met; it was met on QoQ at −20.18% on 11/25); LME 343,825 t [12/04] = +47.2% vs median | NOT-FIRED (neither leg met on 12/04; the boot watch does not compute the price leg) |
| I2 | major SA/Russia PGM supply outage/sanction | Nornickel guidance unchanged (10/26); no outage evidence | NOT-FIRED |

**Fired-count: 1 of 4** (historical M1 leg 3, 7/17 → 8/7). **M1 flip history on the rule-2 price:** fired side 10/23, 10/26, 10/29 → 11/03 and every session 11/10 → 11/27 (first date of the current run 11/10, $4,030.20 vendor and Hammerstone, real 2.78%); above the line 10/27–10/28 and 11/04 → 11/09. Graded 11/29 on the 11/27 session ($3,639.60, real 2.79%): M1 = 2. History 10/23 → 11/09 is not re-graded (WQ-768 B). [Grade](gold/research/2026-11-29_WQ763-M1-grade.md).

## Held GLD and standing rails

**Position update 11/18 (PROME packet 11/16, found by TERRY):** **GLD 18 sh**, basis $6,730.67, per `FORGE/STATUS.md` line 25 (ANVIL reconcile of Will's 11/10 captures `c4022901e8`, re-confirmed by the 11/18 13:21 ET capture reconcile) — still the book's largest line per FORGE. The 25 sh (10/22 capture, FORGE `ec5a7058b`) I carried through 11/14 was a superseded vintage; no MIDAS conclusion depended on the count (classes are price-based). Broker/Will truth controls. Beta arithmetic from the October 11 vintage (17 shares) is archived.

Standing weekly rail (KC#3, rule 3 above): 11/13 → 12/04 real 10Y −1 bp (PRIMARY Treasury 2.91 → 2.90), GLD −2.40% (MIRROR 355.45 → 346.91): endpoint test NOT met; weekly signs False/True/True (diagnostic); historical 7/17 → 8/7 fire stays 1/4; next endpoint Friday 12/11 (base 11/20: real 2.77, GLD 322.87) (`shared/sources/2026-12-05_sweep_1204_bands/`, KB-314). $3,317 shelf (rule 5): gold 14.1% above it on the 12/04 GCG27 bar ($3,783.30, MIRROR), real 10Y 2.90% at or above 2.6, not fireable. Mark, for context only: 18 × $346.91 (12/04 close, MIRROR) = $6,244.38 against the $6,730.67 basis.

## Open on MIDAS — top 3 (summary; the list is `OPEN_ITEMS.md` § Open now)

1. **Fri 12/11:** weekly rail on 11/20 → 12/11 (base real 2.77, GLD 322.87; met if both close above the base); if met while gold is under $4,050 with real ≥ 2.40, M1 stays 2 (WQ-854 B). GSR now on the March pair (WQ-839 A, encoded 12/05). COT as-of 12/08 the same day. OPEN_ITEMS items 1–4.
2. **Waiting on prints:** theme reviews Mon 12/07; Fed 12/09; WQ-451 L2 at 6 of 10 equity-stress days; MIDAS-22 12/18, MIDAS-23 2027-01-08. OPEN_ITEMS items 5–7.
3. **Design questions that are not MIDAS's to settle:** whether a below-the-line rail pass carries forward once gold is back above $4,050 (item 3, returned to PROME 12/05); copper's score against its price bands (item 9). The GSR pair and the rule 1 / rule 3 combination were ruled 12/05 (WQ-839 A, WQ-854 B). FORGE's Yahoo client question closed by WQ-847 B (KB-319).

## Bottom line

**December 5, 22:01 ET (Saturday; Friday 12/04 session prices, vendor daily bars, MIRROR, not exchange settles; bands re-graded on these closes):** No score moved; the metals total stays 11 of 20. The weekly gold test that would lift gold's score did not pass on 11/13 → 12/04 (gold and real yields both slightly lower over the three weeks), but the last two weeks each had gold up with real yields up, and the next three-week window (11/20 → 12/11) starts at the late-November low, so it passes on Friday 12/11 unless gold falls about 7% or the real 10-year yield falls more than 13 bp by then; my estimate is about 85 to 90% (in 2026, 91% of five-session windows would have left both legs above such a base, `rail_odds.py` in the 12/05 bundle; shaded for the Fed on 12/09), not registered. If it passes with gold still under $4,050, gold's score stays 2 (Will's ruling of 12/05 23:29 ET, WQ-854 B: the $4,050 rule governs while its condition holds); on the 12/04 close gold was $3,783.30, 6.6% under the line. Silver, platinum and palladium stay red but are climbing toward their exits (palladium is 1.45 points from its line; platinum would have to clear too). Next: Gulf weekend events at the Sunday open, theme reviews 12/07, the Fed 12/09, the rail and COT on 12/11. The gold/silver ratio now reads the March pair (WQ-839 A): 82.35 on the 12/04 closes, benign.

Gold: **GCG27 Feb2027 $3,783.30/oz [Dec4 session, MIRROR]**, +3.13% vs the Nov27 close ($3,668.50). Driver: weak November payrolls and haven demand; real 10Y 2.90% (12/04), up 11 bp on the week, so not a falling-real-yield rally; October central-bank buying +40 t (WGC).
Silver: **SIH27 Mar2027 $46.12/oz [Dec4 session, MIRROR]**, +5.53% vs Nov27 ($43.702). Driver: rebound with gold; specs' net long 13.48% of OI (as-of 12/01). GSR 82.35 on the March pair (WQ-839 A; the December pair read 82.23), 12/04.
Platinum: **PLF27 Jan2027 $1,349.60/oz [Dec4 session, MIRROR]**, +2.83% vs Nov27 ($1,312.40). Driver: complex rebound; specs' net long 4.04% of OI (as-of 12/01). No supply news.
Palladium: **PAH27 Mar2027 $967.00/oz [Dec4 session, MIRROR]**, +8.53% vs Nov27 ($891.00). Driver: rebound against a deeper speculative short (−45.86% of OI, as-of 12/01); no supply news.

**Earlier bottom lines (12/04 and back):** moved verbatim to `analysis/STATUS_ARCHIVE_2026-12.md` (12/04) and `analysis/STATUS_ARCHIVE_2026-11.md` (11/30 and back).
