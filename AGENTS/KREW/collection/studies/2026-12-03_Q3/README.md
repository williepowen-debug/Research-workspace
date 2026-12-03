# Q3 — a big share-count drop inside a 10% decline: what followed (run 2026-12-03 09:43 ET)

**Definition:** `collection/QUESTIONS.md` § Q3, written 2026-12-02. Reading and implementation were added 2026-12-03 in commit **8ce7379323, before this run**. Disclosure carried from the definition: the unconditional version had already been seen in tranche A, so this question is partly informed by that result. Output: `OUTPUT.txt`, `arms.csv`. Data: State Street NAV and shares outstanding, 2011-10-24 to 2026-12-01 (NAV, not total return).

| Arm | Episodes (days) | NAV 5%+ lower within 63 | NAV 5%+ higher within 63 | Median NAV 21 | Median NAV 63 | Up at 63 |
|---|---|---|---|---|---|---|
| SITUATION: shares −15%+ in 5 sessions, NAV 10%+ under its 252-session high | 10 (27) | **70.0%** | 70.0% | **−1.6%** | +5.8% | 60% |
| DEPTH: same depth, no big drop | 97 (1,557) | 52.6% | 76.3% | +3.3% | +3.9% | 71% |
| DRIFT: every day | 3,738 | 56.7% | 65.7% | +1.2% | +2.3% | 60% |

**Reading: TESTED, INFORMATIVE**, at the edge of the rule. The further-fall rate is 17.4 points above DEPTH, against a bar of 15, with 10 episodes against a minimum of 8. ⚠️ Fragile in four ways:
- One fewer fall among the 10 gives +7.4 points, which is NO EDGE.
- 4 of the 10 episodes are in 2020 (6/15, 8/21, 10/15, and 3/27).
- The episodes overlap in time with the market's own large falls.
- It is a single question, chosen after a related result was seen.

**What it says in plain words:** after a big exit from the fund during a deep decline, the next three months were rougher, not simply weaker. A further 5% fall came more often (7 of 10), the median over the next month was lower (−1.6% against +3.3%), and yet the three-month median was higher (+5.8% against +3.9%).

**The present case.** 11/19, 11/20 and 11/23/2026 qualify: shares −32.0% to 11/20, NAV −12.3% from its high. Their windows are incomplete, so they are excluded from every count. A further 5% fall from the 11/20 NAV of $68.32 would be a NAV of about $64.90 within 63 sessions, by about 2/23/2027. On 12/03 at 09:38 ET KRE traded at $66.50 (intraday price, not NAV). P-01 (the 11/20 drop refilled in two sessions) is a reason this case may not behave like the 10: the share count is above its 10/30 level again.

**Episodes (situation day, share change, NAV from high, NAV 63 sessions later):** 2014-10-07 −32.4%, −12.7%, +3.9% · 2016-01-22 −15.9%, −22.1%, +14.0% · 2016-03-31 −23.4%, −18.0%, −0.3% · 2020-03-27 −18.5%, −43.7%, +7.7% · 2020-06-15 −20.7%, −32.5%, −3.9% · 2020-08-21 −15.6%, −36.2%, +27.6% · 2020-10-15 −17.2%, −33.6%, +48.6% · 2023-03-24 −30.9%, −39.9%, −7.8% · 2025-03-18 −16.6%, −17.3%, −2.0% · 2025-10-17 −22.5%, −14.2%, +13.4%.

Rebuild: `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q3/run.py`. Descriptive of KRE's own record; it says nothing about bank condition.
