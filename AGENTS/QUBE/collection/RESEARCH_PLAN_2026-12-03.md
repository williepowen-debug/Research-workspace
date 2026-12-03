# QQQ historical patterns and relationships — scouting and plan (2026-12-03 12:27 ET)

**Asked by:** Will, this window, 2026-12-03 12:26 ET: *"I would like to research historical patterns and relationships QQQ has. Can you do some scouting and brainstorm a plan for what might be worth looking into vs not?"* **Status:** PROPOSAL. Nothing here is run until Will says go. Every study is defined in `QUESTIONS.md` and committed before its data is read (charter § THE PROGRAM).

## How each idea was judged

1. **Does it bear on a live call?** That means QUB-01 (a 1/15 close at or above 650, 65%), the 640–700 range, and the December event box.
2. **Is it testable?** It needs a pre-stated condition, at least 8 cases per arm, and a comparison against plain drift.
3. **Is the data free and reachable** from this machine? Cboe is blocked; intraday history is about 60 days at most.
4. **Is it new, and is it QUBE's?** Implied volatility belongs to VIOLET, rates to BOND, the AI thesis and Mag7 concentration to VULCAN.

**An honest prior:** of the 6 pre-defined tests run so far (P2, P3, Q3, 4B calendar, 4G troughs, 3B event days), 5 found nothing. The one effect that held was that payroll days move QQQ more (3B). Most new tests will also find nothing. That still has value, because it keeps false patterns out of the view. Each extra cut raises the odds that one passes by luck (4B: 1 of 38 passed). So the plan has a budget of about 6 to 8 tests, and every result is reported with the number of tests tried.

## Already done (not to be redone)

| Done | Result |
|---|---|
| V-rebound base rate (P3), first-session re-run | 83% vs 83%: NO EDGE |
| Chips lagging in a rebound (Q1, P2) | NO EDGE |
| Rate link sign in a correction (Q3, P5) | NO EDGE |
| Calendar windows (4B) | 1 of 38, chance level |
| Event days (3B) | payroll days move QQQ more (p<0.0001); CPI, FOMC, NVDA and MU earnings do not |
| Rate beta, up vs down days (3C); relationship stability (Q5) | descriptive |
| Episodes of 10%+ falls since 1986 (3A); breadth before repairs (Q6) | TOO FEW TO SAY |
| Sister funds (4G), liquidity (4D), holders (4C), overnight vs session (4H), reconstitution (4A) | descriptive or frozen |

## Worth looking into: ranked

**Wave 1: bears directly on the current view; data already held or free.**

| # | Question | Why it matters now | Data | Expected n |
|---|---|---|---|---|
| W1 | **Tail odds, not just the share up:** from today's state (10–15% under the high, rebound under way), how often did QQQ fall a further 10% (or make a new low) within 3 months? | "83% up" hides the left tail. LIT-26 found the crash odds carry the information while the mean does not. This is the number behind QUB-01's 35% alternative | saved ^NDX 1985– and QQQ (ex-1999–2003) | hundreds of days; about 30–60 episodes |
| W2 | **Trailing 12-month return bins** beside distance from the high (Goetzmann and Kim 2017) | The literature's only weak contradiction of the main base rate. QQQ is +8.46% over 252 sessions [12/02, 4G] while 12% under its high: a deep drop inside a positive year | saved ^NDX, QQQ | large |
| W3 | **Credit at the rebound:** does a rebound with credit stress widening (HYG falling vs QQQ) fail more often than one with credit calm? | Both of TERRY's panic-bounce losers were credit-led (2008-09, 2020-02); 2008 was also Q3's worst cluster. QQQ–HY correlation is −0.75, its strongest in 3 years (REL-QUB-019) | HYG from Yahoo 2007– (FRED's HY spread serves only 3 years) | perhaps 15–30 episodes: may be TOO FEW |
| W4 | **Real yield vs inflation expectations:** split the 10-year link into its real-yield part (DFII10) and its inflation part (T10YIE). Does either sort outcomes when the total sign does not? | Q3 found the sign cannot tell growth-fine from growth-breaking; this split is the literature's way to tell them apart (LIT-32). QQQ's side only; rates are BOND's | FRED, 2003– (expected reachable, not yet checked) | as Q3: about 85 episodes |

**Wave 2: useful, less urgent.**

| # | Question | Note |
|---|---|---|
| W5 | **Reconcile TERRY's two handover studies on one frame:** panic-bounce (+6.0% at 20 sessions, n=17) vs −5% days (−2.2% at 20, n=11). They point opposite ways | already owed (STATUS next-session). Rebuild both with saved scripts, same data, same horizons, then test the overlap |
| W6 | **QQQ vs SPY relative momentum:** does a 63-session QQQ/SPY lag (17th percentile now) tend to reverse or persist? | cheap, large n; bears on "chips correction, not market correction" (P4) |
| W7 | **Realized volatility path after a low:** when RV21 falls from the top decile, what do returns do? | 4F: volatility fell after 26 of 34 lows; returns conditional on that are untested. Realized only (implied is VIOLET's) |
| W8 | **Trend state** (bull / correction / bear / rebound from 12-month and 2-month returns), returns after each against drift | LIT-27/28; partly overlaps W2, so W2 runs first |

**Wave 3: data-limited; describe, don't test yet.**

- **Up-volume vs down-volume in the rebound** (TERRY's open question). Daily bars only give a crude split; it is noisy and the n is small.
- **Cap drag and concentration** (LIT item 8). Descriptive tracking of the capped index vs its uncapped counterfactual. The concentration series itself is VULCAN's.
- **Dotcom 2000–2002 as the AI-era analog.** It is n=1, QQQ and ^NDX disagree in that era (RESEARCH.md § 1), and the narrative pull is strong. Worth a descriptive side-by-side on ^NDX only, labelled as a story rather than a test.

## Not worth it now

| Idea | Why not |
|---|---|
| More calendar effects (day of week, turn of month, pre-holiday, election or Fed cycle) | 4B already ran 38 windows: chance level. Election and Fed cycles give n under 10 |
| Chart-shape patterns (head and shoulders, flags, Fibonacci levels as signals) | no pre-definable test that avoids hindsight; the chart ledger already tests QUBE's own markings forward |
| Gamma and 0DTE last-30-minute tests (LIT items 5, 6) | need years of intraday data and dealer positions; free intraday reaches about 60 days; Cboe is blocked. Revisit if a data source appears |
| Leveraged-ETF rebalancing estimate | needs daily TQQQ and SQQQ assets history; not reachable free in a clean form |
| Implied-volatility cheap/rich tests | VIOLET's domain (ask, don't build) |
| More V-shape or chip-lag variants | two NO EDGE results already; re-cutting them is data-mining |
| Point-in-time breadth (Q2) | needs a membership history; costly. Defer until the annual-notice route is tried |

## Proposed order

Run W1 → W2 → W4 → W3 (W3 last in wave 1 because its n may be too small), then W5. For each: definition committed first; result labelled with its n and the running count of tests tried; STATUS § Patterns forming updated; anything that passes goes to TERRY for a tradeability read the same session. Each takes about 15–30 minutes on saved data; W3 and W4 need one new download each.
