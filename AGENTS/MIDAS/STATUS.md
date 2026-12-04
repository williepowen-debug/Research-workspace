# MIDAS — STATUS

**As of 2026-12-04 ~15:50 ET (PROME's WQ-184 wake): MIDAS-21 graded MISS, WGC October graded, contract-map review run (gold rules now read GCG27), COT 11/24 and 12/01 read, inbox drained. Channel scores and band levels below are still those graded on the Friday 11/27 closes; they were not re-graded on 12/04 data, which is intraday.** The one action list is `OPEN_ITEMS.md` § Open now. Session history: `analysis/STATUS_ARCHIVE_2026-11.md` (and `_2026-10.md`). Mechanisms: `THESIS.md`.

## Current state

| Channel | Score | In one line |
|---|:---:|---|
| M1 gold / real rates | **2** (latched) | Gold has lost its premium over real yields: December gold below $4,050 with the real 10Y ≥ 2.40% every session since 11/10 |
| M2 silver / GSR | **4** | SLV 34.7% under its 200-day average (red since 10/14); GSR 84.3, out of yellow |
| I1 copper / China | **1** | Price band ORANGE (−17.2% in three months); LME stocks +44.9% (yellow); the red conjunction is not met |
| I2 platinum / palladium | **4** | PPLT and PALL deep red (−26.8%, −33.2% vs 200-day); no supply outage |

**Composite 11/20 (2+4+1+4).** One shared root: silver (10/14) and palladium (10/22) fired within 15 sessions, so the two 4s are not independent.

### Gold (M1) rules in force — stated once here; full text in `THESIS.md` § Standing rules; rulings are Will's
1. **Flip to 2:** a December COMEX gold daily close below **$4,050** while the 10-year real yield (DFII10, Treasury real par curve) is at or above **2.40%** (FIRED; run since 11/10).
2. **Which price counts:** the Yahoo daily bar read after the session, cross-checked against a Hammerstone/eOption "settle" figure where one exists, carried as MIRROR (a vendor copy, not an exchange record). A bar read after the evening reopen belongs to the next session (WQ-763 B, 11/29).
3. **Way back up (the latch):** once 2, M1 stays 2 until gold rises while real yields rise over three weekly intervals, judged endpoint to endpoint (GLD close and PRIMARY real 10Y, Friday to the Friday three weeks later, both up). The three weekly signs are printed as a diagnostic, not the test. A price rebound above $4,050 alone does not restore 4 (WQ-768 B). This is the same shape as kill condition #3 below: it kills the "premium is gone" reading that M1 2 expresses, which is why the same event lifts the score. Latest: 11/06 → 11/27, real +16 bp, GLD −10.23%, not met; next endpoint Fri 12/04.
4. **Contract:** **February gold (GCG27.CMX) grades from the 12/04 contract-map review** (datum: GCG27 144,623 lots against GCZ26 1,076 on 12/01, vendor volumes; KB-310). December gold graded through the 12/03 session. Same levels, no adjustment for the price gap between months (WQ-769 A; "at the 12/04 review" is MIDAS's reading of the ruling's "next review 12/04"). The next review moves it again when another month leads.
5. **Kill line:** a gold close below **$3,317** with DFII10 **under 2.6%**, on the same vendor pair (rule 2) and the same contract month (rule 4, now GCG27) (WQ-758 A, 770 A, 771 A). A fall through it with real yields at or above 2.6% reads as rate-driven and does not fire. GCG27's 12/03 bar ($3,770.90) is 13.7% above it, with PRIMARY real 10Y 2.95% (12/03).
6. **Not settled:** the gold/silver ratio pair after December (DOCKET L1303, 12/11); whether copper's price bands should move I1 (OPEN_ITEMS item 9).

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
| M1 | Gold / real rates | **2** (flipped 11/29 on the 11/27 session; latched) | Re-coupled to real rates: December gold below $4,050 with real 10Y ≥ 2.40 every session 11/10 → 11/27. Off its rate model on the daily classes: 11/19–11/20 LIQUIDATION (issuer tonnes), 11/23 UNEXPLAINED-UP, 11/24 UNEXPLAINED-DOWN, 11/25 RATE; MIDAS-17 MISS; three-month lean NEUTRAL (trust line crossed 11/20) | Monetary root shared with M2; 11/18–11/24 one cross-asset de-risking root | GCZ26 $3,639.60 (11/27 half-day vendor bar, MIRROR; no Hammerstone settle figure 11/27; 11/25 $3,535.80 agrees to the cent); PRIMARY Treasury real 10Y 2.79% (11/27); GLD $334.40 (11/27, MIRROR); trust 1,027.88 t (11/25, issuer); COT 40.74% (11/17); PRIMARY SAFE October +25.82 t | Rule 3 above only: the three-week escalation; a rebound above $4,050 alone does not restore 4 |
| M2 | Silver / GSR | **4** | SLV trend red since 10/14, scored from the 11/2 close under WQ-352/368; no physical squeeze evidence | Monetary and industrial roots | SLV d200 −34.72% (11/27); GSR 84.31 (11/27, December pair, back under the 85 yellow line; yellow 11/20–11/25); COT 14.88% (11/17); CME registered 104.29 Moz, zero physical net (10/29) | Leaves red at d200 above −20% (state leg, MIDAS-19 at 12/31) |
| I1 | Copper / China | **1** | Price band ORANGE on 11/27 (HGH27 $5.60: QoQ −17.16% vs 8/28, −13.08% vs 200-day; it was RED on QoQ at −20.18% on 11/25); LME yellow +44.9% (338,325 t, 11/27); red conjunction not met; the only written upgrade step is the red conjunction (design question, OPEN_ITEMS item 9) | China/industrial root; 11/18–11/20 fall shares the risk-off root | LME 338,325 t (11/27); HGH27 $5.60 (11/27, MIRROR); PRIMARY ICSG surplus ~104 kt 2026; Teck loss unknown | Copper −20% AND LME +100% |
| I2 | Platinum / palladium | **4** | Scored from the 11/2 close. PALL red (d200 −33.16% 11/27); PPLT red since 11/16 (−26.75% 11/27); one root with silver; WPIC Q3 2026 surplus +468 koz, investment-driven (MIDAS-20 HIT) | Industrial plus precious/supply roots | PALL d200 −33.16%, PPLT −26.75% (11/27); COT Pt 7.13%, Pd −40.80% (11/17); PRIMARY Nornickel Q3 Pd/Pt 736/192 koz, guidance unchanged (10/26) | PALL above −25% makes I2 3; confirmed SA/Russia disruption rule |

**Composite: actual 11/20 (2+4+1+4), from 11/29 (M1 4 → 2 on the WQ-763 B instrument, 11/27 session; M2, I1 and I2 re-graded 11/30 on the 11/27 closes, all unchanged: `shared/sources/2026-11-30_sweep_1127_bands/`).** It was 13/20 (4+4+1+4) from the 11/2 close through 11/29. Shared-root flag set: silver 10/14 and palladium 10/22 within 15 sessions, one root, so the two 4s are not independent escalations. PALL above −25% would make it 10.

| ETF (Nov 27 close, MIRROR) | d200 / T level | C dd252 | S level | Score |
|---|---|---|---:|---:|
| SLV | −34.72% / **4** | −62.69% (red level already reached, no deeper level) | 1 | **4** |
| PPLT | −26.75% / **4** (level 4 since 11/16) | −52.56% | 1 | **4** |
| PALL | −33.16% / **4** | −56.56% | 1 | **4** |

Trend legs are state legs and do not latch. C legs: each metal's deepest crash level was already crossed earlier and has decayed; no deeper level exists, so no new crash score (11/27). M2 = max(silver 4, GSR 1) = 4. I2 = max(Pt 4, Pd 4, supply trigger NOT-FIRED) = 4. Composite 11/20 (M1 2 since the 11/29 grade, WQ-763 B); one shared root. Dated producer: `shared/sources/2026-11-30_sweep_1127_bands/grade.py` (the 11/20 producer was `gold/sources/2026-11-23_1120_grade/grade.py`); the boot watch does not compute these legs.

## Exit / invalidation — standing-rule-vs-state triad

**Kill rail re-derived: 2026-08-07.** *(Levels refreshed 2026-11-30 to the 11/27 closes, `shared/sources/2026-11-30_sweep_1127_bands/`. M1 leg 1 wording follows Will's WQ-758 A, 770 A and 771 A; no leg was re-derived, so the stamp is not restamped.)*

| Channel | Standing rule | Current state @ level | FIRED? |
|---|---|---|---|
| M1 (v2) | gold close < $3,317 with DFII10 < 2.6 (rule 5 above) · WGC central-bank buying < 100 t a quarter · gold re-decouples UP over 3 weekly intervals, endpoint to endpoint, Friday endpoints (KC#3, ruled 8/21; rule 3 above) | GCZ26 $3,639.60 [11/27 half-day session, MIRROR vendor, the WQ-770 A instrument], 9.7% above the shelf (GCG27 $3,668.50, 10.6%); not fireable: price leg not met, and PRIMARY DFII10 2.79% (11/27) ≥ 2.6; PRIMARY WGC CB Q3 321.2 t (above 100 t); 3 weeks 11/06 → 11/27 (Friday endpoints): real +16 bp, GLD −10.23%: endpoint test not met (weekly signs False/False/True, diagnostic) | **🔴 FIRED historically** (leg 3, 7/17 → 8/7, stands); legs 1–2 clear; no new fire |
| M2 | GSR > 95 sustained (risk-off) | GSR 84.31 [11/27 MIRROR, December pair], under the 85 yellow line (yellow 11/20–11/25) | NOT-FIRED ⚠️ blind to a both-legs-down crash (SLV d200 −34.72% 11/27, scored separately on the band) |
| I1 | copper −20% AND LME inventory +100% | HGH27 $5.60 [11/27 MIRROR]: −17.16% QoQ, −13.08% vs 200-day (price leg not met on 11/27; it was met on QoQ at −20.18% on 11/25); LME 338,325 t [11/27] = +44.9% vs median | NOT-FIRED (neither leg met on 11/27; the boot watch does not compute the price leg) |
| I2 | major SA/Russia PGM supply outage/sanction | Nornickel guidance unchanged (10/26); no outage evidence | NOT-FIRED |

**Fired-count: 1 of 4** (historical M1 leg 3, 7/17 → 8/7). **M1 flip history on the rule-2 price:** fired side 10/23, 10/26, 10/29 → 11/03 and every session 11/10 → 11/27 (first date of the current run 11/10, $4,030.20 vendor and Hammerstone, real 2.78%); above the line 10/27–10/28 and 11/04 → 11/09. Graded 11/29 on the 11/27 session ($3,639.60, real 2.79%): M1 = 2. History 10/23 → 11/09 is not re-graded (WQ-768 B). [Grade](gold/research/2026-11-29_WQ763-M1-grade.md).

## Held GLD and standing rails

**Position update 11/18 (PROME packet 11/16, found by TERRY):** **GLD 18 sh**, basis $6,730.67, per `FORGE/STATUS.md` line 25 (ANVIL reconcile of Will's 11/10 captures `c4022901e8`, re-confirmed by the 11/18 13:21 ET capture reconcile) — still the book's largest line per FORGE. The 25 sh (10/22 capture, FORGE `ec5a7058b`) I carried through 11/14 was a superseded vintage; no MIDAS conclusion depended on the count (classes are price-based). Broker/Will truth controls. Beta arithmetic from the October 11 vintage (17 shares) is archived.

Standing weekly rail (KC#3, rule 3 above): 11/06 → 11/27 real 10Y +16 bp (PRIMARY Treasury), GLD −10.23% (MIRROR): endpoint test NOT met (both must rise); weekly signs False/False/True (diagnostic); historical 7/17 → 8/7 fire stays 1/4; next endpoint Friday 12/04 (`shared/sources/2026-11-30_sweep_1127_bands/`). $3,317 shelf (rule 5): gold 9.7% above it on the 11/27 GCZ26 bar ($3,639.60, MIRROR), real 10Y 2.79% at or above 2.6, not fireable.

## Open on MIDAS — top 3 (summary; the list is `OPEN_ITEMS.md` § Open now)

1. **Next session:** grade the weekly rail on the 12/04 closes (11/13 → 12/04; armed, KB-310) and re-grade the bands on the 12/04 closes. Gold/silver ratio pair: MIDAS recommends the March pair GCH27/SIH27 (silver's lead month for both legs; KB-311); the decision is Will's or PROME's by class (DOCKET L1303, 12/11). OPEN_ITEMS items 1–3.
2. **Waiting on prints:** COT as-of 12/08 (Fri 12/11); WQ-451 L2 at 6 of 10 equity-stress days; Fed 12/09; MIDAS-22 12/18, MIDAS-23 2027-01-08; theme reviews 12/07. OPEN_ITEMS items 4–7.
3. **Design questions that are not MIDAS's to settle:** the GSR pair (L1303); copper's score against its price bands (item 9); FORGE's browser-imitating Yahoo client (PROME, item 8).

## Bottom line

**December 4, ~15:50 ET (Friday; intraday vendor prices, MIRROR; no band re-graded):** No score moved; the metals total stays 11 of 20. Palladium speculators added to their short position into the bounce: their net short reached 45.9% of open interest on 12/01, so MIDAS-21 (a call that shorts would cover to above −30%) is a MISS. Central banks bought a net 40 t of gold in October (WGC), between the letter's lines, so that test neither supports nor weakens. Gold's rules now read February gold (GCG27), which carries almost all the volume; it is below $4,050 with real yields at 2.95%, so M1 stays 2. Gold has rallied about 4% since 11/27 and silver 6%, after a weak November payrolls print (−6K, per PROME). Next: the weekly rail and band re-grade on the 12/04 closes, the gold/silver ratio pair decision (L1303, 12/11), the Fed 12/09, COT as-of 12/08 on 12/11.

Gold: **GCG27 Feb2027 $3,808.70/oz [Dec4 15:34 ET intraday, MIRROR]**, +3.82% vs the Nov27 close ($3,668.50). Driver: payrolls miss and falling yields today (title-level; WALTER 12/04 card 010 row 7); October central-bank buying 40 t (WGC).
Silver: **SIH27 Mar2027 $46.28/oz [Dec4 15:34 ET intraday, MIRROR]**, +5.90% vs Nov27 ($43.702). Driver: rebound with gold; specs' net long fell to 13.48% of OI (12/01, 28th pct). GSR on the December pair 81.51 (12/03 close).
Platinum: **PLF27 Jan2027 $1,352.40/oz [Dec4 15:34 ET intraday, MIRROR]**, +3.05% vs Nov27 ($1,312.40). Driver: complex rebound; specs' net long down to 4.04% of OI (12/01, 6.65th pct). No supply news.
Palladium: **PAH27 Mar2027 $969.00/oz [Dec4 15:34 ET intraday, MIRROR]**, +8.75% vs Nov27 ($891.00). Driver: rebound against a deeper speculative short (−45.86% of OI, 12/01); no supply news.

**Earlier bottom lines (11/30 and back):** moved verbatim to `analysis/STATUS_ARCHIVE_2026-11.md`.
