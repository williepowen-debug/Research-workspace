# KREW — base case on KRE the instrument, the evidence ladder, and how the odds move

**Scope:** KRE as a traded instrument: direction, horizon, levels, odds. Bank fundamentals and every bank-stress trigger stay REGINALD's; construction stays TERRY's. Created 2026-12-03 18:52 ET (`date`) on Will's word in KREW's window ("Okay lets create this please", 18:51 ET 12/03). **This file owns the odds and the rules that move them; `INSTRUMENT_VIEW.md` and `STATUS.md` restate them and never set them.**

## 2. The evidence ladder (written before its first application)

| Rung | What | Weight on an odds line | Why |
|---|---|---|---|
| **0. Anchor** | KRE's own unconditional rate since 2012-01-01: from the latest settled close, how often a close reached the level within the horizon (sessions). Script `collection/odds/base_odds.py`; a volatility-matched rate (21-session realized volatility within ±25% of today's) printed beside it as a check | the starting number | the only figure that is KRE, recent, and many-sampled |
| **1. KRE test** | a question in `collection/QUESTIONS.md`, defined before its outcome, on KRE's own data, labelled TESTED, INFORMATIVE | w = 0.5 | same instrument, but one study chosen among many: half its measured effect |
| **2. Proxy test** | the same, on a longer or broader series that is not KRE (e.g. Q21's 100 years of bank stocks) | w = 0.25 | more history, wrong instrument |
| **3. Positioning** | volume, puts, creations and redemptions, open interest | 0 | logged and named in "unknown"; no test has shown it moves odds (Q9 TOO FEW) |
| **4. Desks' reads** | REGINALD's cause and `REG-T-01`; HENRY's bands; WALTER's cards | 0 on odds; sets the REGIME | a bank-specific event (REGINALD) suspends these odds: the view says they do not cover it |
| **5. Published views and media** | named analysts, chart levels, explanations in the press | 0 | saved as REPORTED-ONLY; saving is not accepting |

**Applying a test (rungs 1–2):**
- **Match:** a test moves a line only if its outcome is the same kind of move (a close beyond a threshold within ±2 points of the line's distance) over a horizon within ±50% of the line's. Otherwise it is described in the view and moves nothing (e.g. Q3's 63-session NAV outcome does not move a 19-session line).
- **Effect:** the test's odds ratio, situation against its own all-days base, taken from its HOLDOUT period when it has one, else its whole sample.
- **Adjustment:** new odds = anchor odds × (odds ratio)^w.
- **Fragile halves w:** a result is fragile if removing ONE hit from its situation arm (in the period that sets the label) would change its label. Q3's label already says fragile.
- **Several tests on one line:** apply only the largest single adjustment, unless they use different data AND different conditioning, then multiply.
- **Cap:** the combined adjustment stays within ×0.5 to ×2 of the anchor odds unless a rung-1 test also passes the stricter standard (t ≥ 3 with a holdout, pending Will).
- **NO EDGE, TOO FEW TO SAY, SEEN, descriptive:** weight 0.
- **Rounding:** nearest 1 point under 20%, nearest 5 points at 20% and above.

**When the odds are recomputed:** at each settled close that the view is graded against; when a level in the view breaks; when a new rung-1 or rung-2 result lands. **A new version** is written when a line moves 2 points or more under 20% (5 points or more above), or the direction, horizon or an invalidator changes. Each version gets one line in § 6 with the evidence that caused it.

**Disclosure for the first application:** this ladder was written after Q21's numbers were seen (18:0x ET). Its weights are generic and set for every future result, but its first application, to Q21, is not blind.
