# QUBE — open questions (definitions written BEFORE outcomes are read)

**Rule:** each question's definition is committed before its study reads any outcome; the commit is the timing receipt (`git log -- AGENTS/QUBE/collection/QUESTIONS.md`). A definition changed after seeing results is a NEW question and says so. Every result is set against plain drift. Labels for what a test finds: SEEN (on the chart, untested) · TESTED, NO EDGE · TESTED, INFORMATIVE (beat drift in a pre-defined test, with its count).

## Q1 — A rebound still under the 200-day while chips lag: how often did another decline follow? (written 2026-12-02, run 2026-12-02)

**Why now:** on 2026-12-01 QQQ was 11.8% under its 252-session high close, 10.1% over its 20-session low, under its 200-day average, and SMH/QQQ had fallen 6.58% in 20 sessions (REL-QUB-005, 4th percentile). The paste's own example question.

**Data:** QQQ and SMH daily closes, unadjusted, Yahoo (A1 `sources/`), 2004-01-02 onward (outside the 1999–2003 data-integrity window). Forward windows must be complete; the last eligible day is 63 sessions before the series end.

**Situation day (all four):** (a) QQQ close at least 10% below its highest close of the prior 252 sessions; (b) QQQ close at least 5% above its lowest close of the prior 20 sessions; (c) QQQ close below its 200-day simple average; (d) **chips lagging:** SMH/QQQ ratio 20-session change ≤ −3%.

**Comparison arms:** LEAD: (a)(b)(c) with SMH/QQQ 20-session change ≥ 0 (chips confirming). ALL-REBOUND: (a)(b)(c), any chip state. DRIFT-DEPTH: every day meeting (a) only. DRIFT: every day.

**Cases:** situation days are de-clustered into episodes: the first qualifying day, then nothing for 20 sessions. Episodes are the n quoted; days are printed beside them. Forward windows of neighbouring episodes can still overlap.

**Outcomes, per case, horizons 21 and 63 sessions:** (1) QQQ close-to-close return; (2) **another decline:** any close within the horizon below the lowest close of the 20 sessions up to and including the situation day (the rebound's own low is broken).

**Pre-stated reading:** the chip state is INFORMATIVE only if the 63-session "another decline" rate of the chips-lagging arm differs from LEAD by 15 points or more AND each arm has at least 8 episodes; otherwise TESTED, NO EDGE (or too few to say, with the counts). The return comparison against DRIFT and DRIFT-DEPTH is reported either way.

## Q2 — Back at a former support zone from below while participation falls (written 2026-12-02, NOT yet run)

**Situation:** QQQ closes inside a zone of 2+ prior turning-point lows (±10-session close pivots within 1.5%) from BELOW, after first closing under it, while the share of Nasdaq-100 members above their 50-day average fell over the prior 20 sessions. **Outcome:** a close 3% or more under the zone within 21 sessions vs a close 3% or more over it. **Blocker before running:** participation history needs point-in-time membership; today's members applied backwards (REL-QUB-008) is survivorship-biased. Run only with that caveat stated, or after a membership history is found (Nasdaq's annual reconstitution announcements are the free source to try). Applies today only if price reaches CM-QUB-003 (704.54–706.52).

## Q3 — QQQ moving WITH the 10-year yield during a correction (written 2026-12-02, NOT yet run)

**Situation:** QQQ at least 10% under its 252-session high close while its 63-session beta to daily changes in the 10-year yield (DGS10, bp) is positive (REL-QUB-007: +0.101%/bp on 2026-12-01, 73rd percentile since 2004). **Question:** is a positive rate beta during a correction (rates and stocks rising together: growth or inflation read) followed by different 63-session returns than a negative one (stocks falling when rates rise: discount-rate read)? **Outcome:** 63-session return and the "another decline" rule of Q1. **Owner note:** what drives rates is BOND's; this question is about QQQ's own response only.
