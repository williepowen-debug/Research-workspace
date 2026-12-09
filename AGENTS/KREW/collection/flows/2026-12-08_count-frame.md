# Reading State Street's 12/08 KRE share count: the frame, written before the count

**Written 2026-12-08 22:3x ET (`date` 22:32), Will's word in KREW's window 22:31 ET ("Can you enact it now?"), BEFORE State Street posts the 12/08 count** (re-checked 22:03 and 22:31 ET: latest row 12/07, 45,652,585 shares, NAV 65.63618; file sha256 3dea1df49d5e35cb...). The commit of this file is the timing receipt. Report shape: CATO via PROME (`inbox/processed/2026-12-08_from-PROME_cato-next-work-after-the-count.md`): interpretation, odds, unknowns, kept apart.

**What this fixes:** THESIS § 3 says the exit leg completes if the 12/08 count stays "near 45.5M or falls further with price". "Near" was never given a number. It is given one here, before the count, so the reading cannot bend to the result. This is the desk's own view invalidator, not a gate, trigger or prediction, and it moves no odds line.

## 1. Interpretation (the outcome classes, fixed now)

Base: 12/07 count 45,652,585. Price leg: State Street NAV 12/04 66.815461; KRE settled 65.63 on 12/08, so price is down over the two counts unless the 12/08 NAV is above 66.82 (it cannot be far from 65.63).

| 12/08 shares | Class | What KREW will say |
|---|---|---|
| 47.02M or lower (within +3% of 12/07, or down) | **NO REFILL: exit leg COMPLETE** | Two counts after a 13.0M redemption with no refill while price fell: consistent with persistent net redemptions from the fund, the form P-01 named and the view's invalidator. It does not say who redeemed or why, and it says nothing about bank credit (REGINALD's) |
| above 47.02M, under 52.15M | **PARTIAL REFILL: leg NOT complete** | Some money back, less than half the 13.0M. Read the 12/09 count (posted ~12/10) before calling it either way |
| 52.15M or higher (half or more of the 13.0M back) | **REFILL: leg FAILS** | The 11/20 form again (that drop refilled within two counts): two-way swings around a low, not an exit. The invalidator is not met |

The +3% band is set from the 11/20 episode: its first refill count was +11.9%; a rise under 3% is the size of ordinary day-to-day creation noise around these levels (12/07: +0.33%). The half-way line is a round, pre-stated cut, not fitted.

## 2. Odds (what can move, and what cannot)

- **Mechanical:** the 12/09 close re-anchors the three lines at the new price with 15 sessions left (THESIS § 2, recomputed at each settled close). That happens whatever the count says.
- **On evidence: nothing from the count.** Flows are rung 3, weight 0 (THESIS § 2); Q3 (a big share drop inside a 10% decline) failed the research standard (z +1.05). A COMPLETE exit leg changes what the view SAYS (the invalidator is met; INSTRUMENT_VIEW to TERRY the same day) and is re-read by the rule, never raised by judgment. KREW will state the odds lines with the anchor beside them so the mechanical part is visible.

## 3. Unknowns (what the count cannot settle)

- **Who redeemed and why:** a single holder, a hedge unwind, or dealer and share-lending activity look the same in a share count.
- **The 12:26 ET 12/08 print (19.95M shares, about $1.3B, OBS-KRW-106; one vendor, its own totals inconsistent):** a trade on the exchange is not itself a creation or redemption. Test, fixed now: a 12/08 count change of 15M shares or more either way is consistent with the print being tied to a creation or redemption that day; a change under 5M means it did not move the share count that day (an ordinary secondary trade, a print that settles into a later count, or a vendor error), and it stays unverified; 5M to 15M is UNDECIDED. Even a match would not show the print's purpose.
- **Bank credit:** not shown by any outcome (REGINALD's domain).

## Addendum, 2026-12-08 22:5x ET, still BEFORE the count (PROME's review, `inbox/processed/2026-12-08_from-PROME_count-frame-short-covering-reading.md`; accepted)

**A second reading of a low count, carried beside the first in every class that names an exit.** Shares short were 72.58M at FINRA's 11/13 count (OBS-KRW-082) against 45.65M shares outstanding on 12/07: if the short position were unchanged, about 159%, level with the 10/15 record. When a fund is shorted beyond its share count, many of its shares exist because dealers created them to lend. If shorts covered after the 12/03 break and returned the borrowed shares, a dealer no longer needing that lending inventory can redeem it: the share count falls with no holder leaving.

| Reading | What it is | What would show it |
|---|---|---|
| **A. Holders leaving** (the frame's first reading, P-01's bearish form) | money exiting the fund | FINRA shares short flat or higher at the first settlement after 12/04 (published about 12/23–24): the short ratio then sits near its record on a smaller fund |
| **B. Lending inventory unwound** (short covering) | hedges taken off; shares returned and redeemed | FINRA shares short down by roughly the redemption's size (about 13M) at that settlement |

The mechanism in B is reasoning from how ETF shares are lent and redeemed (PROME's, checked by KREW against the mechanics: covering buys shares in the market and returns them to the lender; it is the lender's or dealer's later redemption that shrinks the count). It is not a sourced fact about 12/04. The ~12/09 FINRA count (11/28 settlement) is the before-break baseline only; it cannot separate A from B.

**What changes in the NO REFILL class:** THESIS § 3's invalidator ("shares falling with price and KBWB without refilling") is met **by its letter**. What it means is reported as **A or B, not yet separable**, never as "an exit" alone. TERRY gets both readings, labelled, until FINRA's late-December count speaks. Odds: unchanged by this addendum (rung 3, weight 0).

**Candidate question (not committed, not run; PROME's suggestion to Will):** over the 214 FINRA readings since 2017, how closely does the change in shares outstanding track the change in shares short over the same window? If closely, the daily share count is mostly a read on the short position, and "exit" is the wrong word for a fall.

## Note after Q33, 2026-12-08 23:0x ET, still BEFORE the count (State Street file unchanged at 23:05 ET, sha256 3dea1df4…)

Q33 (`studies/2026-12-08_Q33/`, defined b5893028bb before its run): **NO LINK** between KRE's share-count changes and its short-position changes since 2017 (R² 0.003; SPY placebo 0.073). In the 22 largest share falls between two FINRA reports, shorts fell by a similar size in 2 of 22 (2020-03, 2023-09); in 15 they rose. By Q33's mapping, fixed before its run: in the NO REFILL class **reading A (holders leaving) is said first, as the usual case; reading B (lending unwind) is named as possible, uncommon on the record (2 of 22)**, and FINRA's late-December count still settles 12/04. Odds: unchanged.

## Correction after Q34, 2026-12-09 00:5x ET, still BEFORE the count (State Street file unchanged at 00:49 ET, sha256 3dea1df4…)

Q34 (`studies/2026-12-09_Q34/`, defined aacf1f0452 before its run): **a count dated D carries the orders of the prior trading session** (size of the change links to volume on D−1 at ρ +0.314 against +0.105 on D; difference +0.209, 95% interval +0.180 to +0.241; both halves; 14 of the 20 largest changes). So:
- The 12/04 count's −13.0M is the orders of **12/03**, the break day (relative volume 2.93).
- The 12/07 count (+0.15M) is the orders of 12/04; the **12/08 count is the orders of 12/07**. The refill test still reads "two counts after the redemption", unchanged.
- **The 12:26 ET 12/08 print test above is misdated:** a creation or redemption tied to a 12/08 trade would appear in the count dated **12/09** (posted about 12/10), not 12/08. The print test moves to that count with the same cuts (a change of 15M or more either way consistent; under 5M not; between UNDECIDED). The 12/08 count says nothing about the print.

## Note after K6, 2026-12-09 00:5x ET (still before the count)

The 12:26 ET 12/08 print is **NOT ON THE TAPE** (OBS-KRW-114: Nasdaq 36.34M and Yahoo daily 34.47M for 12/08; FINRA off-exchange 11.35M). The print test in § 3 and its re-dating after Q34 are **retired**: no count needs reading for it. On the redemption itself, overnight round 1 adds (OBS-KRW-116): ordered on 12/03; KBE redeemed on the same orders; short selling high on the break; no price footprint in the underlying stocks. None changes the outcome classes in § 1 or the odds.

## The count, read 2026-12-09 01:18 ET (State Street file sha256 045b3f3f…, saved in `../2026-12-09_count-1208/source/`)

**12/08: 53,552,585 shares (+7,900,000, +17.3%; NAV 65.575959). Class: REFILL, leg FAILS** (≥ 52.15M). Ordered 12/07 (Q34), on a −1.57% day; about $519M; 99.8th percentile of one-day changes since 2012. The 11/20 form again: two-way swings around a low, not an exit. Readings A and B (§ addendum) apply to falls and are not needed. KBE, the other State Street bank fund, did not refill (20.40M → 20.10M). OBS-KRW-119; THESIS v7.

**How the frame carries REFILL after Q40 (2026-12-09 01:2x ET):** REFILL names what the share count did, the wrapper coming back; it does not by itself show money returning to bank stocks. Q40 found no buying footprint specific to KRE's banks on the refill days (weak evidence: the test also misses two of three redemption days). Read REFILL as "not an exit from the fund", never as "buyers back in banks".
