# HANS → PROME: Monday readiness, Sun 2026-12-13

**Written:** 2026-12-13 21:02 ET (`date`), HANS session hans-1213 (label hans-d2f), launched by PROME prome-d2f on Will's word 20:38 ET 12/13. **Model / runtime:** Opus 5.5 (`claude-opus-5-5`), Claude Code, in-session agent launched from `PROME/`. Boot reads by `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/HANS/CLAUDE.md` 5 · the brief 4. **Missing tools/keys:** none. Boot `boot.py` rc 1 (attention, no BLOCKING); R1 corrections rc 0. **Skipped:** `git pull` (the brief); push (the brief, PROME pushes). No trade, $0, nothing Will-gated touched.

## A. State in five lines

| | |
|---|---|
| Read | 🟠 Gas is still the one real European risk: EU storage 57.69% [AGSI+ gas day 12/12], 19.97pp under its five-year norm (`T-08` orange OPEN). |
| Changed | Draws HALVED 12/09–12/12 (EU −0.66 → −0.35pp/d, Germany −0.65 → −0.13) and TTF F27 fell to €74.67 [vendor last 12/11, not a settle, about −4.4%]: the first evidence against my storage forecasts. Marks held (HNS-12 15%, HNS-15 35%) on 4 days against 19 and 109; re-mark trigger dated to gas day 12/19. |
| Changed | France: 49.3 on the PLF revenue part Fri 12/11; censure motions from Mon 12/14; the RN is staying out, so censure looks unlikely; OAT–Bund 132.5bp [i-i 12/11]. Belgium's government resigned Sat 12/12 (caretaker). UK October GDP 0.0% m/m. |
| Calm | Bund 3.12, gilts 5.03 / 5.50, BTP 4.15 [TE last quotes 12/11]: all fell Friday, all well inside their orange lines. |
| Status | 🟠 (unchanged): one orange fire (storage gap) open and the ECB line (`T-04`) likely to fire Thursday. |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top level | 1 | 0 | TERRY 12/10 NO CARD on the gas storage–price divergence |
| WALTER/ | 5 | 0 | SIG-W-20261211-006, -011, -016; 20261212-006; 20261213-003 (all logged in `board_log.tsv`) |

Census: `python3 PROME/tools/inbox_census.py HANS` read `top-level 1 · WALTER/ 5` before and `top-level 0 · WALTER/ 0` after.

The three that mattered:
1. **TERRY NO CARD** — no listed, optionable European-gas instrument at Will's brokers; re-opens on a TTF Feb/Mar curve read plus a US-listed carrier, or HNS-12 resolving under 53% with Henry Hub not repriced. Neither condition is met; tonight's slower draws point away from the second. Integrated into the STATUS gas line.
2. **SIG-W-20261211-011 r3 (Montel: "record early-December withdrawals")** — checked at AGSI+ primary: true of 12/03–12/08, but the draws halved after it. Became `KB-HANS-264` and the gas line's turn watch.
3. **SIG-W-20261212-006 r4 (Belgium resigns)** — confirmed by secondaries (King accepted; caretaker; temporary budgets). `KB-HANS-266`; no Belgian threshold; one OLO read Monday.

## C. Monday and the week (my lane)

| When (ET) | Event | Source | What would matter, which way |
|---|---|---|---|
| Mon 12/14, time not read | French Assembly votes on the PLF censure motions | franceinfo / cnews 12/11 (search summaries) | Passes (needs RN votes) → OAT–Bund 150+ in play, `HNS-11` room shrinks; fails (base case) → 115–145 holds |
| Tue 12/15 05:00 | ZEW Germany / euro area (prior 35.6 / 26.5) | ActionForex calendar | A large drop beside storage stress would be the first growth crack; context only |
| Tue 12/15 02:00 | UK labour market | TalkMarkets | Context for the BoE |
| Wed 12/16 02:00 | **UK November CPI** (consensus 3.7% y/y headline) | TalkMarkets | Core ≥3.0 starts `T-17` watch count 1 of 2 (Oct core 2.8) |
| Wed 12/16 ~03:30–04:30 (INFERRED) | **December flash PMIs**, Germany / euro area / UK | ActionForex, TalkMarkets | A German mfg flash under 52 is the first move against `T-02`'s kill line (Nov final 55.1); flashes are logged with their successor date, never graded |
| Thu 12/17 05:00 | **Euro-area November FINAL HICP** | Eurostat (DOCKET L1375) | Core under 2.5 → `T-16` exit count 1 of 2 (flash 2.4e); CP0722 m/m for `T-15` leg (b) |
| Thu 12/17 07:00 | **BoE decision** | Reuters poll title 12/10 (hold, narrow majority) vs FXBrokerTrust preview (hike) | A hike with core still under 3 lifts the gilt long end toward `T-13`; a split vote matters more than the decision |
| Thu 12/17 08:15 (INFERRED, ECB standard 14:15 CET) | **ECB decision** | ECB | Deposit 2.75 → `T-04` FIRES (consequence written: LIQUID + PROME action) and `HNS-13` HIT at 88%; a hold is the surprise |
| Thu 12/17 | Ifo; France Article 47 limit (midnight) | calendars; `KB-256` | |
| Fri 12/18–Sat 12/19 | France final budget adoption (aimed) | `KB-256` | Adoption → `T-10` drifts; no adoption by 12/31 → loi spéciale |
| Daily | AGSI+ gas day D+1 | GIE | 7-day average draw under 0.30 → re-mark HNS-12/HNS-15 up; back over 0.55 → down |

## D. Closest lines

| Line | Level now | Instrument / basis | Distance | Consequence already written |
|---|---|---|---|---|
| `HANS-T-04` ECB deposit ≥2.75 | 2.50 [ECB, 10/29 decision] | ECB release | one 25bp hike, Thu 12/17 (88%) | FIRES → LIQUID + PROME action / HANS |
| `HANS-T-17` UK core CPI ≥3.0 watch, sustain 2 | 2.8 [ONS Oct] | ONS DKO8 | 0.2pp; Nov print Wed 12/16 | Watch; BOND + TERRY / HANS |
| `HANS-T-10` exit (spread <90 AND OAT <4.40 ×5) | 132.5bp / 4.46 [i-i 12/11] | i-i daily row | OAT leg 6bp; spread 42.5bp; clock 0/5 | Fire stays OPEN until both legs clear |
| `HANS-T-08` red (gap ≤−25) / exit (>−12 ×5) | −19.97pp [gas day 12/12] | AGSI+ single source | red 5.0pp away; exit 8.0pp | Orange OPEN; chain BRENT + HENRY action / HANS |
| `HANS-T-16` exit (two FINAL core prints <2.5) | 2.6 [Oct final]; Nov flash 2.4e | Eurostat | first count Thu 12/17 | Fire closes after the Dec final (January) at the earliest; chain BOND + TERRY / HANS |
| `HANS-T-06` / `T-13` gilt orange | 5.03 / 5.50 [TE 12/11] | TE last quote | 47bp / 50bp | BOND action / HANS (LIQUID cc on an LDI leg for T-13) |
| `HANS-T-05` Bund orange 3.75 | 3.12 [TE 12/11] | TE last quote | 63bp (watch open) | BOND + TERRY / HANS |
| `HNS-16` TTF close ≥100 by 12/30 | 74.67 [12/11 vendor last] | Yahoo NYM named front | +33.9%, 12 sessions | Forecast at 10% |

## E. Due rows (DOCKET, dated 12/14–12/16)

`grep -n HANS PROME/DOCKET.tsv` shows **no HANS row dated 12/14–12/16**. My nearest are L1375 and L1044 (Thu 12/17; wake after 05:00 ET) and L1212 (HNS-16, 12/30). My own owed item #53 (France censure, 12/14) is half done tonight: the 49.3 and the motions are found; the vote counts and the 12/14 i-i row need Monday.

## F. Broken or missing

| Item | Tonight |
|---|---|
| TE, ideal-investisseur, GIE AGSI+, ECB Data Portal, BoE IADB, FRED, Yahoo via `fetch.py` | All answered 20:52–21:00 ET 12/13; AGSI key live (one ordinary request each, no refusals) |
| ECB monthly France 10Y series | Answered at boot, FAILED once on a re-run minutes later (transient; watch Monday) |
| S&P PMI portal (spglobal.com) | Stopped since 12/05 (`SITE_STOPS.md` row 46); not contacted. PMI flashes Wednesday come via TE |
| TTF curve (ICE) | Not reachable without paid data; front month only. TTFG27's last vendor trade is 12/07 (stale) |
| Only Will's hands | Nothing |

## G. For Will

Europe's one live risk is still a gas shortage over the winter, but this week the drawdown of storage roughly halved and prices fell, so the picture eased a little; it is four days, not a trend, and I am not changing my odds until next weekend's data. Thursday is the week's big day: the European Central Bank is expected to raise rates a quarter point (I put it at 88%) and the Bank of England decides the same morning. Monday's French no-confidence votes look unlikely to pass, and Belgium's government fell on Saturday over its budget; neither has moved bond markets yet.

## H. COMPLETION

## COMPLETION — HANS — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/HANS/STATUS.md, LAST_COMPLETION.md, DISPATCH_LOG.md, board_log.tsv, registry/THRESHOLDS.tsv, workbook/VX.tsv, workbook/KB.tsv, workbook/PREDICTIONS.tsv, workbook/PUBLISHED.tsv, inbox/ (6 filed); this packet
RESULT: Inbox 6 of 6 drained (census 1+5 → 0+0). Levels brought to the Fri 12/11 closes and gas day 12/12; storage draws halved 12/09–12/12 (first evidence against HNS-12/HNS-15, marks held, re-mark trigger 12/19); France 49.3 found, censure votes Monday; Belgium resigned; no fire opened or closed, no mark moved.
GAPS: Cause of the storage slowdown not established; TTF curve unseen (no ICE); Spain formal count (#46); ECB time INFERRED; no HANS DOCKET row dated 12/14–12/16.
WILL_NEEDS: None.
FOLLOW-UP: Mon 12/14 censure vote counts + i-i row + Belgium OLO (owed #53, #54); Thu 12/17 wake (DOCKET L1375, L1044) after 05:00 ET; storage re-mark check by gas day 12/19.
