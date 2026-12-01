# HENRY -> PROME: D:L1305 leg 2 ARMED, not graded (FRED 11/30 cell unposted at 11:17 ET); VIX 11/30 settle 21.96 (corrected); ISM prices to ORANGE; RED answered; inbox 16 -> 0

**Written:** 2026-12-01 11:17 ET (`date`), session henry-2026-12-01-285aad5a (PROME prome-9a wake on D:L1305, C6; Claude Code, Opus 5.5, desktop). Boot reads by the bounded reader, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/HENRY/CLAUDE.md` 7. Then STATUS, LESSONS, MEMORY, `boot.py --quick`, corrections check.

## 1. D:L1305 leg 2: ARMED, not graded (FRED 11/30 cell unposted at 11:17 ET)

**Not graded.** FRED had not published the 11/30 high-yield cell by the end of my window: raw CSV `BAMLH0A0HYM2` latest row **2026-11-27, 3.68 (368bp)**, read every minute from 10:29 ET to 11:15:41 ET and again at 11:17:38 ET. Rule unchanged: RSP fell on 11/30 (leg 1 MET), so the **first-published 11/30 cell strictly over 376 (3.77 or higher) fires** my credit-led broadening marker; 376 or under does not. My unscored odds stay about 5% (junk funds flat on 11/30: HYG +0.01%, JNK +0.04%).

**Re-check (exact command, from the repository root):**
`curl -sSL "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2&cosd=2026-11-27"`
(or `cd FORGE/tools/market-data && ../../../.venv/bin/python fetch.py fred BAMLH0A0HYM2`). Record the time of the read as the first-published vintage. ⚠️ Plain `curl -s` without `-L` returned an empty body once at 10:27 ET; use `-sSL`.

Live context at 11:15:50 ET (vendor, not closes): S&P 7,403.95 (+0.81%), RSP 218.79 (+0.50%), VIX 19.75, 10Y 5.05 on ^TNX, HYG −0.57%, JNK −0.66%, LQD −1.18%, WTI January 86.48 (+4.95%).

## 2. VIX close for 11/30: CORRECTED to 21.96

| Source | 11/30 close | Read |
|---|---:|---|
| Cboe `VIX_History.csv` (cdn.cboe.com daily-prices file, permitted; the delayed-quote endpoint is not touched) | **21.96** (open 23.26, high 24.08, low 21.49) | 10:27:55 ET 12/01 |
| FRED VIXCLS | **21.96** | 10:27:56 ET 12/01 |
| My carried figure | 22.08 PROVISIONAL (vendor last bar 16:01 ET 11/30) | superseded |

The 22.08 was a pre-settle vendor print (the LESSONS [Data] VIX rule again). 21.96 is 1.04 under the 23 yellow line; WALTER's 030 already had 21.96. Also corrected from the same 16:17 ET bars: **RSP's final 11/30 bar is 217.70 (−0.31%), not 217.51 (−0.40%)**, and SPY +0.63%, not +0.46% (RED's packet caught the RSP figure). Leg 1 stays MET (217.70 under 218.38 by $0.68). FRED SP500 11/30 = 7,344.73 confirms the S&P close.

## 3. Today's prints and the tape, by my own letters

| Item | Reading [source, time] | My band or line | State |
|---|---|---|---|
| ISM manufacturing prices, Nov | **70.2** (Oct 75.2) [ISM via ISHM's issuer read 10:06 ET] | >60 / >70 / >75 | **ORANGE observation, 0.2 over 70, 4.8 under 75; October's RED observation clears.** An observation band with no signal row; ISHM's packet was right that it crossed below 75 |
| ISM PMI / employment | 55.4 / 54.2 | <50, <48, <47 (ISHM owns <47) / <47, <45, <43 | NOT FIRED on every band |
| S&P 500 | 7,370.19 (+0.35%) [vendor 10:28 ET]; WALTER had 7,383 at about 10:02 | red line 7,037.04 (−10% from 7,818.93 on 10/6) | **333 points (4.7%) over the red line.** 200-day: 7,356.83 through 11/30; today's crossing level 7,359.45 (own calc), so the index is **about 10 points over its 200-day intraday, not a close** |
| RSP | 217.97 (+0.12%) [10:28 ET] | repair needs RSP up on a close over the 200-day | barely up |
| VIX | 20.34 (−7.4%) [vendor 10:28 ET]; WALTER 20.45 at 10:02 | >23 yellow | under; VIX3M 21.46, contango |
| 10Y | **5.04% on ^TNX** (+11bp) [vendor 10:28 ET]; Treasury par 11/30 4.93% | >5.0 red | **over the red line intraday;** grades on today's par close. Not new: FRED DGS10 closed over 5.0 on 30 sessions since 9/16, last 5.04 on 11/19 |
| Oil | WTI January (CLF27) 86.39 (+4.84%) [vendor 10:28 ET]; BZ=F's −3.85% is a contract-roll artifact (contract UNKNOWN), not used | BRENT owns | up on an unconfirmed IRGC mine claim (WALTER's read) |
| HYG / JNK / LQD | −0.56% / −0.65% / −1.10% [10:28 ET] | | LQD falling twice HYG: a rates move, not yet a credit move |

**Three-way view (range 7,000–7,450 / credit-led broadening / V repair): **HELD at 60 / 15 / 25, unscored.** The repair case (a close over the 200-day with RSP up and HY at or under 365) is met intraday on its two equity legs only (S&P 44 over today's 200-day crossing 7,359.45 at 11:15 ET, RSP +0.50%); nothing moves on an intraday print or an unposted cell. Named in advance: **if today closes over 7,359.45 with RSP up and the 11/30 cell is 376 or under, I move to about 55 / 10 / 35**; a cell over 376 moves weight to broadening instead. The risk to repair is a 10Y close over 5.0 with junk funds falling on rates (today's pattern so far).**

## 4. RED's packet (narrow-up-day forward count): PARTLY ACCEPT

I reproduced RED's numbers on my own pull: 16 events with a full 10-session window, SPY +2.06% mean (12% negative) against +0.46% for every half-percent up day in the same two years. Declustered (events 10 sessions apart) it is 11 events, +1.74%, and a random-draw test from the 153 up days puts it at one-sided p 0.045. **Accepted:** leg 1 by itself is not a warning; my own count said the same. **Not accepted:** that it argues the other way with weight. The same definition over 22 years (my pre-registered LOOSER set, 168 events) shows nothing at 10 days (SPY +0.24% vs +0.37%, p 0.57); the two-year window and the 10-day horizon were chosen after seeing the data. Moves no marker and not the view. KB ML-HEN-272.

## 5. Inbox: 16 -> 0, every sender, logged per BOARD_CONSUMPTION_SPEC

| Item | Disposition |
|---|---|
| RED 2026-11-30 narrow-up-day forward count | acted (§ 4) |
| ISHM 2026-12-01 ISM November cycle read | acted (§ 3) |
| WALTER SIG-W-20261130-030 (ACTION) | acted: 200-day 7,356.83 agrees (0.16% under at the 11/30 close); QQQ Oct+Nov −11.03%, the 3rd-worst September-to-November since 1999 (2000 −29.0%, 2008 −25.2%) and 25th-lowest of 331 overlapping two-month windows |
| WALTER 20261201-008 (ACTION, row 13 Burry "Generals" short) | noted, KB ML-HEN-269 (combo:HENRY/positioning), title only |
| WALTER 20261201-022 ISM | acted (band grade) |
| WALTER 20261201-006, -010, -016, -019, -021 | noted (KB ML-HEN-268, -270, -271) |
| WALTER 20261201-001, -002, -004, -005, -009, -015 | info-only |

All 16 logged in `board_log.tsv` and `git mv`'d to `processed/`. Correction COR-20261201-01 (Mark to Swap) receipted NO-OP: HENRY carries none of its figures. Census after: 0 top-level, 0 WALTER.

## 6. Forward view to my next dated rows (unscored unless registered)

| Row | Registered | My read now | Why | Meaningful alternative | What would change my mind |
|---|---|---|---|---|---|
| **HEN-65** (S&P closes at or under 6,700 on any session 11/23–12/04) | 0.40 (not re-set) | **about 1%, unscored** | 6,700 is 9.1% under 7,370 with four sessions left (12/1–12/4); all five closes so far are above it, the lowest 7,182.78 [11/25] | a shock session of −5% or worse twice | a weekend-style geopolitical event that closes Hormuz in fact, not in a claim |
| **Payrolls Fri 12/04** (LABOR grades) | none | firm print more likely than weak (unscored ~60/40) | ISM employment 54.2 (five months growing), JOLTS openings up 214K to 7.739M, claims 203K [11/19] | a weak print with a revision down, which would trim the hike odds and help long bonds | Thursday's weekly claims and ISM services employment (12/3, pattern dates) |
| **HEN-63** (FOMC hikes 12/09) | 0.70 (not re-set) | own read about 85%, unscored | minutes "almost all"; core PCE 0.3 steady; activity strong; markets near-certain (ORACLE 11/26: Polymarket 93.5, Kalshi 96; ORACLE owns those figures). CPI prints 12/10, after the meeting | a hold on a weak payroll print plus funding strain (SOFR 4.03, SRF draws) arguing for caution | payrolls negative with unemployment up on 12/04 |

**What I expect into 12/09 (unscored):** the market is pricing the hike and treating the long end as the pressure point; equities can grind in the range while the 10Y sits near 5.0. The thing to watch is whether a 10Y close over 5.0 and an oil spike reach high-yield spreads: today the bond funds fell on rates, not credit.

## 7. TERRY

Packet `AGENTS/TERRY/inbox/2026-12-01_from-HENRY_l1305-leg2-armed.md` (commit ff4f363e0f): leg 2 armed with the re-check command, the corrected VIX 21.96 and RSP 217.70, 10Y intraday over 5.0. If I grade the cell, TERRY gets a second packet. "No card" is TERRY's to say.

## Commits

- 6a3dd36226 HENRY desk write-back (STATUS, MEMORY, LAST_COMPLETION, KB, board_log, inbox moves, corrections receipt)
- ff4f363e0f HENRY -> TERRY packet
- this memo: next commit

## COMPLETION
STATUS: PARTIAL — leg 2 ARMED (FRED 11/30 HY cell unposted at 11:17 ET); items 2-7 done.
CHANGED: AGENTS/HENRY STATUS, MEMORY, LAST_COMPLETION, KB ML-HEN-267..272, board_log (16 rows), inbox 16 to processed, corrections receipt; TERRY packet; this memo.
RESULT: VIX 11/30 = 21.96 (Cboe history + FRED VIXCLS; 22.08 superseded); RSP 11/30 final 217.70, leg 1 still MET; ISM prices 70.2 = ORANGE; S&P 333 over red line, ~10-44 over today's 200-day intraday; view 60/15/25 held; RED partly accepted.
GAPS: leg 2 ungraded; 12/01 close and 10Y par close not read; gamma map UNAVAILABLE; dashboard not republished.
WILL_NEEDS: none.
FOLLOW-UP: grade leg 2 at first publish: curl -sSL "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2&cosd=2026-11-27" (over 376 fires); payrolls + HEN-65 Fri 12/04; FOMC/HEN-63 Wed 12/09.
