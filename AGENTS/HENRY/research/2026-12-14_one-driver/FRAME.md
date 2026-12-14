# FRAME, written before any number was pulled: one driver or several? (11/27 close to 12/14 close)

**Written:** 2026-12-14 17:15 EST (`date`), HENRY session henry-95f (PROME spawn prome-95f), Claude Code, Opus 5.5. **Authority:** Will's word in PROME's chat, 17:11 ET 12/14 (brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § "HENRY, second task"). **UNSCORED.** This moves no score, letter, gate, threshold, forecast or card term.

## Question
Did banks, junk credit and the AI-funding names fall for ONE reason in the 11 sessions from 11/30 to 12/14 (base: the 11/27 close), or for two or three separate reasons?

## Series, sources and bases (fixed before pulling)
| Group | Series | Source and basis |
|---|---|---|
| Banks | KRE (primary), KBWB | vendor daily closes (yfinance via the fleet tools); Nasdaq historical for KRE where posted. Ex-dividend dates inside the window are checked; a fund's move across its ex-date is not a return |
| Junk credit | ICE BofA US HY OAS (FRED BAMLH0A0HYM2), change in bp | FRED, by observation date. **On days FRED has not posted (12/14 at least), HYG's daily price return is a PROXY, labelled as one** (it carries Treasury duration, so a rate rally can hide spread widening) |
| AI funding | ORCL, SMH, QQQ | vendor daily closes |
| Market | SPY | vendor daily closes |
| Rates | 2-, 10- and 30-year | Treasury par yield CSV (home.treasury.gov); FRED DGS where Treasury has not posted |
| Vol | VIX | FRED VIXCLS where posted, else vendor ^VIX bar (PROVISIONAL) |
| Dollar | ICE dollar index (DX-Y.NYB) and dollar-yen (JPY=X) | vendor daily bars (not official fixes) |
| Priced hike odds | ORACLE's dated reads only | quoted, never pulled by HENRY |

## Day definitions
- A group **FELL** on a day if: banks: KRE return ≤ −0.10%; credit: HY OAS change ≥ +2bp (proxy day: HYG ≤ −0.10%); AI: at least 2 of ORCL, SMH and QQQ ≤ −0.10% AND their equal-weight average ≤ −0.10%.
- **TOGETHER day** = all three groups fell. **APART day** = at least one group did not.

## Candidate-driver fingerprints (a day can fit more than one; all fits are recorded)
| Code | Candidate | Fingerprint on that day |
|---|---|---|
| F | January hike odds and the front end | 2-year up ≥ +3bp AND 2-year change ≥ 10-year change (the front end leads); supporting, not deciding: dollar up |
| L | Long yields and term premium | 30-year up ≥ +3bp AND 30-year change ≥ 2-year change + 1bp (bear steepening) |
| R | Equity-led risk-off | SPY ≤ −0.50% AND VIX up ≥ +0.75 points AND 10-year change ≤ 0 (no rates selloff behind it); supporting: dollar-yen down (yen bid) |
| B | Bank-specific or year-end balance sheets (cannot be told apart on price data; the label is a CANDIDATE) | KRE minus SPY ≤ −1.0 percentage point AND 2-year change < +3bp AND not R |
| N | None | no fingerprint fits |

## The answer, by rule
- **ONE DRIVER (name it):** TOGETHER on at least 7 of 11 days, AND one fingerprint fits at least 5 of the TOGETHER days, AND no other fingerprint fits more than 2 of them, AND for each group at least half its window move came on TOGETHER days.
- **TWO OR THREE STORIES:** TOGETHER on at most 4 of 11 days, OR for at least two groups, 2 of their 3 largest down days came on APART days, OR the fingerprints on the largest down days differ by group (e.g. banks' biggest days B, AI's biggest days R or L).
- **CANNOT TELL:** anything else, or 3 or more of the 11 days missing for a group.

## Context window
The same daily changes over the 60 sessions before the window (through the 11/27 close): pairwise correlations of daily returns (KRE, KBWB, HY change, ORCL, SMH, QQQ, SPY, 2Y, 10Y, 30Y, VIX, DXY, USDJPY) and the base rate of TOGETHER days. **n = 11 is a small sample:** a correlation of 0.5 on 11 points has a 95% interval of about −0.1 to 0.85, so the 11-session correlations are shown as TOO FEW TO SAY; the day counts carry the answer, set against the 60-session base rate.

## Causes
A named cause stays a CANDIDATE unless its timing matches AND a primary source supports it: ESTABLISHED, CANDIDATE or UNKNOWN. UNKNOWN is a complete answer.
