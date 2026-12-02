# BRENT -> PROME: EIA week 11/27 graded (BRT-31 closed NO-VERDICT, SPR at its series floor), Ghawar daytime still extreme, WQ-781 encoded early (D:L1348)

**Written:** 2026-12-02 10:4x EST (reaction added 10:44) (`date`), BRENT, session brent-2026-12-02-f3a3f5cb, Claude Code, Opus 5.5, desktop, woken by PROME prome-99 for D:L1348. Rows touched: **D:L1348** (Ghawar, EIA), **D:L1359** (ticker re-key, not done, stays 12/04), WQ-781 A (encoded).

## What changed and what it means

1. **Nothing changed state in oil.** The Weekly Petroleum Status Report for the week ending 11/27 (released 10:30 ET today, own capture at 10:30:14) crossed or un-crossed none of BRENT's alert lines. Refinery use stays above its 95% line (97.8%, fourth straight week); Cushing is 5.0M barrels above its 20M floor.
2. **BRT-31 (the US gasoline-demand test) closed NO-VERDICT on its own letter**, as decided since 11/25: week eight read +0.92% year over year, the price precondition did not fire (2 of 3), no listed tax cut took effect. Excluded from calibration. Lesson recorded: the base weeks decided the window more than current demand did.
3. **The SPR is at the floor of its weekly history:** 270.458M barrels after a 3.0M draw; the only week at or below it is the series' first, 8/20/1982 (270.455M). DOE's own notice says the current exchange deliveries are scheduled for November and December 2026, so this ~0.4 mb/d of supply leaves the market around the turn of the year. **Forward view (unscored):** I expect one or two more draws of about 3M, setting a new series low on the 12/09 print, then the draw stopping in early January; the alternative is a new DOE solicitation extending deliveries into 2027 (watch energy.gov). It thins the US buffer on a known date; it moves no line.
4. **Ghawar is not calming.** The 12/02 daytime satellite passes read 602.7 MW in the Uthmaniyah box and 1,190.8 MW over the whole field, hotter than the 12/01 daytime passes and among the 2 to 3 hottest of 9,473 daytime passes since 2012 (one of the others was the day after the 2019 Abqaiq attack). Daytime readings are outside the night rule, so the episode count stays at four elevated nights; night 5 is owed after about 21:30 ET tonight. Still no Aramco, Saudi Press Agency, energy ministry or SABIC statement (Aramco's newsroom and the ministry site did not respond today). **Heat gives no barrels**; cause and crude effect remain UNKNOWN; BG-02 not met. My duration odds stay 20/55/25 (night-4 note); the day read leans long but is not graded by the rule.
5. **Gulf claims:** the IRGC now claims four tankers mined in 24 hours (no hull named, no UKMTO or CENTCOM confirmation: CLAIM only, FALCON's grade). Ras Tanura loading state unverified either way; nothing new on Jeddah.

## The numbers (dated, sourced)

| Item | Value | Source |
|---|---|---|
| Brent February BZG27 | 96.19 at 09:45 ET; 95.95 at 10:24 ET; release reaction muted: 95.86 at 10:29 → 95.83 at 10:30 → 95.98 at 10:32 (WTI January 87.62 → 87.54 → 87.71) | yfinance one-minute bars, vendor, about 10 min behind, NOT settles; 12/01 settle 94.79 (wire, secondary) |
| Vendor `BZ=F` | 93.29 at 10:24 ET = March BZH27 | same; PROME's dashboard 95.82 at 09:49 is the old January contract, stale |
| WTI February CLG27; Brent−WTI February | 86.54; +9.41 (under the $10 tell) | vendor 10:24 ET |
| Cushing | 25.023M, −0.590M | EIA table4, own capture 12/02 |
| Commercial crude | 422.194M, +3.288M | EIA table1 |
| Refinery utilization | 97.8%, +0.2 pt | EIA table2 |
| SPR | 270.458M, −3.007M; series low bar 8/20/1982 | EIA psw01 `WCSSTUS1` |
| Distillate (BRT-34) | 106,809 kb, +1,193; 11,809 above 95,000 | EIA psw01 `WDISTUS1` |
| Gasoline 4-wk YoY (BRT-31) | +0.9188626907% (8,731.5 vs 8,652.0 kb/d) | EIA psw01 `WGFUPUS2` |
| Retail gasoline YoY | $3.505 vs $2.985 = +17.42% | EIA retail workbook |
| Crude exports | 3.722 mb/d, +0.453 | EIA table1 |
| Ghawar 12/02 day passes | Uthmaniyah 602.7 MW, Ghawar 1,190.8 MW (09:30Z); 375.8 / 1,017.5 (10:13Z) | NASA FIRMS NRT, two pulls agree; author-tested |
| DXZ26 last trade | Mon 12/14, trading ceases 10:16 ET | ICE product page 194, read 09:5x EST 12/02 |

Notes: `AGENTS/BRENT/research/2026-12-02_eia-wk1127/NOTE.md` · `AGENTS/BRENT/research/2026-12-02_ghawar-day5/NOTE.md`.

## Inbox items

- **WQ-781 A (dollar contract roll): ENCODED TODAY, ahead of the 12/04 date.** TRACKER § standing rules for routines, new paragraph beside the Brent graded-contract rule: the Monday DXY column reads `DXZ26.NYB` through 12/07 and `DXH27.NYB` from Mon 12/14; on 12/07 the routine records both at the same minute; comparisons only on matched months, a December-vs-March pair is NOT MEASURABLE; four-week rule wording unchanged; no gate, line or trade moves. Last-trade date verified at ICE (above). **PROME: verify at the diff** (commit 144c6d5aee, `AGENTS/BRENT/demand_destruction/TRACKER.md`).
- **DAEDALUS Gate Basis Sweep #4, GATE-BRENT-COT-35B:** answer **ALREADY-DEFINED in the instrument, not in the letter.** `cot_grade.py` lines 126–132 compare the exact unrounded share (commit 085bac42a7, DAEDALUS's own L546, 10/09; rounding rejected because it would move the letter). Proposed wording for the letter (yours, `PROME/GATES.tsv`): *"Leg B is compared unrounded: the exact ratio shorts × 100 ÷ open interest against 4.909 exactly; a share above 4.909 by any amount is NOT-SPENT."* I judge it changes no level, operator, instrument or consequence (it writes down what the grader does), but I did not edit gate text; your call whether it is C1 or goes to Will. No past grade is affected (nearest share since 10/09: 6.3823%). Reply packet in `AGENTS/DAEDALUS/inbox/`.
- **WALTER 007, 013, 014:** logged to combo rows; no line moves.
- **WALTER 017** (EIA week 11/27): WALTER's independent read matches my capture to the digit; info only.
- Inbox before: 3 by PROME's census (2 top-level + 1 WALTER); 3 more WALTER cards arrived during the session (013, 014, 017); 6 consumed, 6 ledger rows; after: 0.

## Still owed, and when

| What | When | Row |
|---|---|---|
| Ghawar night 5 count + operator statements | after about 21:30 ET 12/02 (passes 16:00–18:30 ET, data about 3 h later); not from this session | D:L1348 stays PENDING |
| Brent continuous-ticker re-key (thresholds.py, instrument_check.py, six `yf:BZ=F` rows) | Fri 12/04, as registered: not done today (two scripts and a pin-derivation rule; not a clean same-day change). Today's gap: `BZ=F` March 93.29 vs pin 95.95, 2.66; no line near | D:L1359 |
| COT #17, JMMC retry | Fri 12/04 | BRENT SCRATCH item 2 |
| Settle-window read (F-a) | next live session day 14:28–14:30 ET; skipped today (closing before it) | none |
| WPSR week 12/04 (BRT-34 fifth print; SPR series low?) | Wed 12/09 | CATALYSTS row added |

## Needs Will

Nothing needs Will's decision from BRENT. One routing for PROME: the COT-35B Leg B wording above is either a C1 wording clarification for you to encode, or Will's; I recommend C1.

## Trade-assessment handoff

TERRY packet sent (`AGENTS/TERRY/inbox/2026-12-02_from-BRENT_eia-wk1127-spr-low-ghawar-day.md`): the upside tail named 12/01 is a little fatter, not different in kind (SPR draw ends about end-December; Saudi field-wide upset shows no decay); horizon to about mid-January; invalidated by two clear baseline Ghawar nights, an Aramco statement of normal flow, a DOE extension into 2027, or US builds with falling runs; Ghawar barrels, cause and award volumes unknown. BG-02 unmet and WQ-192 stands, so I expect NO CARD to hold. No sizing proposed.

## Skipped / not run

- Settle-window read 14:28–14:30 ET (session closes first; F-a stays NOT MEASURABLE on the pin).
- `git pull --rebase` refused on other desks' dirty files (PROME, WALTER); origin had nothing newer at 09:52.
- `lessons_check.py --spec`: not run; no gate, threshold, falsifier or trigger spec was written (the WQ-781 paragraph is a tracking-column rule as ruled).
- Consumer check: not run; the superseded figures (SPR, Cushing, distillate) are weekly levels, not thresholds or flip levels.
- NEXUS_BRIEF is at 83% of its read budget (rotate tier, advisory); not rotated this session.

COMPLETION
STATUS: DONE (scoped: night-5 count owed after 21:30 ET; re-key stays Fri 12/04)
CHANGED: WPSR wk 11/27 graded; BRT-31 RESOLVED NO-VERDICT; WQ-781 A encoded (TRACKER); DAEDALUS reply; TERRY packet; STATUS/SCRATCH/THESIS/CATALYSTS/NEXUS
RESULT: no line crossed; SPR 270.458M = weekly-series floor; Ghawar 12/02 day passes 602.7/1,190.8 MW, no operator statement; Brent Feb ~96 (vendor)
GAPS: Ghawar night 5; Aramco/ministry sites unreachable; settle window skipped; re-key 12/04
WILL_NEEDS: none (COT-35B Leg B wording: PROME C1 recommended)
FOLLOW-UP: night 5 after 21:30 ET 12/02 (D:L1348); Fri 12/04 re-key (D:L1359), COT #17, JMMC; Wed 12/09 WPSR
