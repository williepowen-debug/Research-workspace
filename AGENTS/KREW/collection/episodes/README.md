# SET 3A, run 2026-12-02: the KRE episode ledger (every swing decline of 10% or more since 2006)

**Rule:** `EPISODES.tsv` header and `collection/QUESTIONS.md` § 3A, committed 11512196fe **before** the table was built. Script `build.py`; output `EPISODES.tsv` (64 rows), `RESULT.txt`. Events at the lows: `events_at_low.tsv` (sourced by a KREW research agent from pages it read, or UNKNOWN; merged into the ledger by `build.py`).

⚠️ Read before using any figure: one vendor (Yahoo; State Street for shares; FRED for yields); unadjusted KRE closes; **forward returns from the LOW are hindsight** (the low is known only after a 10% rally), so the TRIGGER-day columns are the fair ones; **the class is also hindsight** (it uses SPY over the whole fall), so returns by class after the trigger are partly true by construction; breadth from 2016-03 only and survivorship-biased.

## The ledger in numbers

64 episodes: 63 complete, 1 OPEN (the present: high 2026-08-14 77.93, low so far 2026-11-20 68.32, −12.33%). Classes: BANK-LED 34, MARKET-WIDE 18 (17 complete), MIXED 12.

| Group (complete episodes) | n | From the trigger day: 21 / 63 / 126 sessions, median (share up) | From the low (hindsight): 63 sessions |
|---|---:|---|---|
| BANK-LED | 34 | +4.04% (68%) / +3.52% (65%) / +10.92% (68%) | +10.62% |
| MIXED | 12 | +8.39% (75%) / +4.20% (67%) / +11.75% (75%) | +7.62% |
| MARKET-WIDE | 17 | **−9.01% (29%) / −9.60% (24%) / −9.99% (18%)** | +12.29% |
| All pooled (reference only) | 63 | +2.83% (59%) / +0.59% (54%) / +6.10% (56%) | +11.43% |
| **Baseline, every day** | ~5,000 | +0.69% / +1.13% / +3.18% | — |

**Plain words:** once KRE is 10% off a high, what follows depends on whether the whole market is falling too. When it fell mostly on its own (bank-led), it was more often higher a month to six months later than an ordinary day. When the whole market was falling (2008, 2020, 2025), it usually kept falling. ⚠️ That split is drawn with hindsight: whether a fall is "market-wide" is known only at its low.

## The present episode against the past

The present fall (8/14 → 11/20) is, by the rule written in advance, **MARKET-WIDE**: SPY fell 10.93% over the same dates. Its other features: the 2-year yield +46 bp and the 10-year +24 bp over the fall; KRE's daily correlation with 10-year changes −0.18 (rates-led); breadth at the low 5.4%; **KBWB, the large-bank fund, fell more (−17.62%) than KRE (−12.33%)**; the share count fell 28.61% to its 11/20 trough (it has since refilled, P-01).

**The similarity rule written before looking** (depth 10–20%, not market-wide, rates-led; breadth 20% or under where held) selects 3 episodes: EP-KRW-54 (low 2022-12-19, −13.2%), EP-KRW-58 (2024-04-16, −15.0%), EP-KRW-60 (2025-01-10, −15.4%), all BANK-LED. From the trigger: 21 sessions median +2.97% (2 of 3 up); 63 sessions −3.04% (1 of 3 up). **TOO FEW TO SAY.** ⚠️ The rule's "not market-wide" test excludes the present episode's own class: the rule was written expecting a bank-led fall, and the data say the present one was market-wide on its 11/20 low. Both are recorded; neither is averaged away.

**Post-hoc, labelled as such (not the pre-stated rule):** complete MARKET-WIDE episodes of 10–20% depth: 3 (2008-10-27 low: 63 sessions after the trigger −30.8%; 2015-08-25: +14.5%; 2022-09-30: 0.0%). Too few and too mixed to say anything.

## What this does not show
Which way the present episode ends; anything about bank credit (REGINALD's); a forecast. No call is registered from it.

## Events at the lows (merged 2026-12-02 23:18 ET)
`events_at_low.tsv`, by a KREW research agent working deepest first with a budget of about 60 lookups: **25 SOURCED, 12 UNKNOWN, 27 NOT SEARCHED.** Every SOURCED row cites a page fetched in that run; KREW re-read one (EP-KRW-61, CBS 2025-04-08: afternoon reversal on the 104% China tariff from Wednesday 4/9, S&P 500 −1.6%) and it holds. Cautions from the agent: four rows (EP-KRW-01, -10, -16, -52) rest on the St. Louis Fed crisis timeline or a page that states no price move; EP-KRW-27 is tied to European banks (Dexia); EP-KRW-37 (Brexit) uses the sell-off day; most 2008–09 UNKNOWN rows were checked only against that timeline; the present episode (EP-KRW-64, 11/20 low) was NOT SEARCHED. Refused: Washington Times, Business Standard (403), CNN Money (503), Star Tribune (429), NPR (timeouts).

**Unsearched lows (PROME's note, 2026-12-02 23:19 ET):** the 27 NOT SEARCHED rows, including the present episode, are kept as not known; no event is filled in from memory.
