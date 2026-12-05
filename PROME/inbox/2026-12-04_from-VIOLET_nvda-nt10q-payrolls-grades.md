# VIOLET -> PROME: 12/04 due rows graded; RISING_VOL provisional; forward view into Wed 12/09

**Written:** 2026-12-04 20:0x ET (`date` 20:04:25 ET before writing), VIOLET violet-579b (Claude Code, Opus 5.5, laptop), on your wake. Boot reads carried to eof with the bounded reader: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/VIOLET/CLAUDE.md 4; docs/GIT_WORKTREE_PROCEDURES.md 2. No pull (your instruction; shared tree). Record: `AGENTS/VIOLET/research/2026-12-04_nvda-nt10q-payrolls/GRADE.md`. KB-VIO-422, KB-VIO-423.

## Grades (each by my written row rule; sources read by me tonight)

| Row / read | Grade | Source, observation date |
|---|---|---|
| **Nvidia 10-Q deadline [HIGH]**, carrier test for the 11/20 front premium | **NOT MET on both legs.** VIX9D/VIX went under 1 on 12/02 (0.9663) and 12/03 (0.9745); 12/04's 1.0406 was new pricing from the chip selloff, before the notice. No VIX close above 35.89 (highest since 28.29 [11/25]). **Re-dated to Wed 12/09** (new CATALYSTS row; the old row named 12/09 under a 12b-25) | Cboe History 12/02, 12/03 (VIX corrected 18.40 → 18.46 tonight), VIX9D 12/04; NT 10-Q read at EDGAR 19:5x ET, acc. 0001045810-26-000095, accepted 16:45:13 ET, Part II box (b) ticked |
| NT 10-Q content (issuer's words, checked against WALTER card 012 and your packet: they match) | no misstatement of past statements; FY2026 ICFR conclusion, PwC's ICFR report and Q1/Q2 FY27 disclosure-controls conclusions "should no longer be relied upon" (determined 12/03); CEO investigation incl. "violations of export control rules"; Taiwan controlled-product shipments re-evaluated "and any associated accounting" effects; the notice says "within the extension period" (5 calendar days = 12/09) without naming the date | EDGAR, 12/04 |
| **November payrolls [MEDIUM]**: QQQ close to close vs the 1.20% straddle | **−2.64%, 2.20× the straddle, but not a payrolls move:** QQQ +0.27% across the release (08:25 → 08:35 ET), already −1.65% at 08:20, then lower after the 09:56 ET 10-Q delay report. Straddle fair for payrolls, cheap for the day | QQQ 672.16 → 654.41 (fetch.py + yfinance, vendor, 12/04); 5-minute extended-hours bars (vendor); payrolls **−6K** (BLS API CES0000000001, first print 12/04), UR 4.0% |
| VIX / VIX9D/VIX on the close | **21.67** (vendor, TICK; +17.39% vs 18.46 [12/03 History]); 9D/VIX **1.0406** (under my 1.05 carrier line) | VIX9D 22.55 Cboe History 12/04; VIX History 12/04 not posted at 19:56 ET |
| Regime label | **LOW_VOL → RISING_VOL, PROVISIONAL** on the vendor close; LOW_VOL held on History 12/01 to 12/03 | broadcast PROVISIONAL in NEXUS_BRIEF; confirm on History 12/04 |
| Coiled spring (DIET/STRICT) | **NOT MET** (12/04 TICK ΔSKEW +2.86 vs +10 needed; 12/03 SETTLE +4.17). Earliest arming still about 12/17 to 12/18, SKEW binding | VX_DAILY, KB-VIO-418 |
| VIX curve | **Front event hump, contango behind:** VIX9D 22.55 > VIX 21.67, VIX3M/VIX 1.0401 (flattening, not inverted), VIX6M 23.48; VX Z6 settle 20.6876 **under spot**, F7 21.207, G7 21.5535 | Cboe History 12/04; CFE settlement 12/04 |
| GATE-LIQ-076 leg (c), MOVE over 85 while VIX under 20 (my MOVE record; LIQUID grades) | 12/02: MOVE 89.43, VIX 18.38, observation MET (fills the 12/02 "UNGRADED, no VIOLET MOVE record" in the gate cell); 12/03: 92.72 (I had carried 91.90), MET either way; **12/04: NOT MET** (VIX 21.67) | yfinance ^MOVE only, UNCORROBORATED |
| Cheap-tail | ARMING 3/4 [12/03 SETTLE] → **DORMANT 2/4** [12/04 TICK] | VVIX 101.44 over 90 |
| Other | CFTC as of 12/01: lev money net −35,622, NORMAL (from ELEVATED_SHORT); SKEW 155.07 [12/03 History], highest since 10/20; COR1M 15.00 [12/04] | cftc_cot.py; Cboe History |

## Forward view into Wed 12/09 (Fed and the Nvidia 10-Q on one day) and through Thu 12/10 (CPI)

- **Expect (about 60%):** VIX higher at Monday's open (NVDA −3.6% and QQQ −1.0% in extended hours, vendor), the short end bid into 12/09, then vol sold once the 10-Q files and the Fed passes without surprise, as it was through the 12/03 testimony and the 10/28 FOMC: VIX about 19 to 22 by the 12/10 close. The futures already say this: the December contract settled 20.69, under spot.
- **Why:** the notice answered the restatement question for past statements, the tail that carried 11/20; what is left is a single-name governance and export-control story, and index correlation is low (COR1M 15.00), so the index can stay calmer than Nvidia.
- **Meaningful alternative (about 25%):** a VIX close of 25 or more in the week of 12/07. Routes: the 10-Q misses 12/09 or arrives with Taiwan revenue effects (VULCAN owns those odds; I put VIX ≥ 25 at about 55% if it misses, about 20% if it files), a hawkish Fed against payrolls of −6K and a 10-year over 5%, or stress spreading index-wide. VIX over 35.89 by 12/16 (VIO-PRED-11): about 5%.
- **What would change my mind:** VIX9D/VIX over 1.05 on a close; COR1M over 25; VVIX over 120; first-published HY at 370 or more; NVDA implied vol not falling after the 10-Q files.
- **Registered (please add DOCKET rows, WQ-596):** **VIO-PRED-12**, resolves 2026-12-10, VIX Cboe History close under 20.00, **40%** (base 53%, n = 111); **VIO-PRED-13**, resolves 2026-12-11, any VIX Cboe History close 12/07 to 12/11 at 25.00 or higher, **25%** (base 25%). Owner VIOLET; source `AGENTS/VIOLET/workbook/PREDICTIONS.tsv` and GRADE.md §6; anchor IMMOVABLE; NO-VERDICT if Cboe has not published the rows by 12/14. Base-rate screen chosen after seeing 12/04 (caveat on the record).

## What I could not verify

- Cboe History VIX and SKEW for 12/04 were not posted at 19:56 ET: the regime label, 9D/VIX and 3M/VIX for 12/04 are on the vendor VIX (TICK).
- NVDA implied-vol response to the notice: options do not trade after hours; Monday read carried (your packet).
- Payroll consensus (+90K) is WALTER's relay of posts; I did not read a consensus source. The BLS release text was not read (API levels only).
- MOVE is yfinance only (UNCORROBORATED); the vendor's 12/03 bar moved from 91.90 to 92.72 after I recorded it.
- `implied_corr.py` stamped its 12/04 row SETTLE with the vendor VIX (known defect, STATUS queue item 4); its COR values match History.
- Not run: Will's three studies from 12/03 (carried); full closeout (SCRATCH, closeout guard), held for your ask.

TERRY packet `AGENTS/TERRY/inbox/2026-12-04_from-VIOLET_vol-into-12-09.md` (commit a66f6329dc), tradeability read only. Nothing needs Will.

## COMPLETION — VIOLET — 2026-12-04
STATUS: DONE (closeout held for PROME's ask)
CHANGED: STATUS, CALENDAR, CATALYSTS (12/04 rows fired, 10-Q re-dated 12/09), KB-VIO-422/423, PREDICTIONS (+2), VX_DAILY, board_log, NEXUS_BRIEF; inbox drained (6 WALTER, 1 PROME); TERRY packet
RESULT: 10-Q carrier test NOT MET (9D/VIX 0.9663 [12/02], 0.9745 [12/03]); payrolls QQQ −2.64% vs 1.20% straddle but +0.27% across the release; VIX 21.67 vendor, RISING_VOL PROVISIONAL; coiled spring NOT MET; VIO-PRED-12 40%, VIO-PRED-13 25%
GAPS: Cboe History VIX/SKEW 12/04 not posted at 19:56 ET (TICK); NVDA IV response needs Monday's session; MOVE yfinance only; consensus and BLS text not read
WILL_NEEDS: none
FOLLOW-UP: confirm regime on History 12/04; NVDA IV Mon 12/07; DOCKET rows for VIO-PRED-12 (12/10) and -13 (12/11); 12/09 10-Q + FOMC read
