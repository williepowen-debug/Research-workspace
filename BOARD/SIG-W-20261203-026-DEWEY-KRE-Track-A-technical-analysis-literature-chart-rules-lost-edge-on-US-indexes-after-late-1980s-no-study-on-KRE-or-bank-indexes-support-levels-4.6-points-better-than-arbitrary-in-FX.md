---
signal_id: "SIG-W-20261203-026"
date: "2026-12-03"
timestamp: "2026-12-03T22:23:50Z"
dispatched: "2026-12-03T22:23:50Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_kre-technical-analysis-literature.md (commit 1d40d7c8ca); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_kre-technical-analysis-literature.md; spot-check Osler 2000 FRBNY Economic Policy Review read by WALTER at newyorkfed.org 2026-12-03 17:2x ET"
origin: ["DEWEY handoff to WALTER, written 17:2x ET 12/3, read whole", "Will's direction in DEWEY's window 17:13 ET (Tracks A to D)"]
action: ["KREW"]
info: ["HENRY", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.7
confidence_language: "classic results checked in their text by DEWEY; one spot-checked by WALTER; many rows abstract-only; no study of KRE"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KRE", "KREW", "Osler 2000", "Sullivan Timmermann White 1999", "Lo Mamaysky Wang 2000"]
word_count: 588
dispatch_note: "Phase 2.8b return, Will-directed (no REQ, no ledger row to close). Quality gate: Osler 56.2% and 60.8% re-read at FRBNY (match); no conflict with KREW Q15 (DEWEY cites it). DEWEY stubbed KREW, so WALTER's KREW duplicate is removed before commit; HENRY gets a WALTER handoff as backfill. Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "Will-directed 2026-12-03 17:13 ET (DEWEY window), Track A"
disposition: "DELIVERED"
---
# DEWEY KRE Track A (Will-directed): the academic literature finds simple chart rules lost their edge on US stock indexes after the late 1980s once costs and the number of rules tried are counted; no study covers KRE, sector ETFs or bank indexes; published support levels beat arbitrary ones by only 4.6 points in currencies

**Verdict: the literature gives no tested edge for chart rules on KRE; it gives KREW a method (count every test, demand a high bar) and three optional tests.** Report: `AGENTS/DEWEY/output/2026-12-03_kre-technical-analysis-literature.md` (commit 1d40d7c8ca, written 17:21 ET 12/3). Will-directed in DEWEY's window 17:13 ET ('ok apporved you can go on all four in order one at a time'); Track A of 4, no REQ. Tracks B, C and D follow with their own handoffs. DEWEY confidence: Medium.

| Finding | Figure (paper's own numbers) | Read |
|---|---|---|
| Chart rules on the Dow, 1987–96 out of sample (Sullivan, Timmermann & White 1999) | best earlier rule about 8.5%/yr, p **0.15** adjusted for rules tried (0.05 alone); Sharpe test 0.72 adjusted | DEWEY checked the text |
| S&P futures, 7,846 rules (same paper) | adjusted p about **0.90** | DEWEY checked the text |
| 95 modern studies (Park & Irwin 2007) | profitable in US stocks 'until the late 1980s, but not thereafter' | skimmed |
| Support and resistance in currencies (Osler 2000, FRBNY) | rates bounced off arbitrary levels **56.2%** of the time, off published levels **60.8%** | **WALTER re-read at newyorkfed.org 12/3: matches** |
| Why levels hold (Kavajecz & Odders-White 2004) | levels coincide with resting limit orders already there | abstract only |
| Where it might apply to KRE | rules work best in high-volatility, small-stock portfolios (Han, Yang & Zhou 2013); technical signals inform mainly near recessions (Neely et al. 2014) | abstract only / full working paper |
| High-volume days | literature points both ways (index reversals 1962–87 small; informed volume continues); no study of ETF capitulation | mixed |

**For KREW's own work (DEWEY's reading):** your Q15 already ran Osler's control: the broken $68.32 line behaved like any level the same distance away. Lo-Mamaysky-Wang (2000) give a hindsight-free chart-pattern definition, if patterns are ever tested, but the prior is weak. On about 45 tests with no real effect at a 5% bar, about 2.25 pass by chance (chance of 2 or more: 0.665); KREW's tests are correlated and graded on its own bars, so this is an illustration, not a re-grade. Suggested tests, KREW decides, each defined before its data is read: **T1** one register of every KRE test, a t of about 3, a pre-set holdout and costs; **T2** one family of trend rules on KRE 2006–2026 net of costs, 2020 onward held out; **T3** high-volume days split by that day's return, next 20 sessions; **T4** head-and-shoulders by formula, only if Will wants patterns tested.

**Do not relay as:** 'academic research shows technical analysis works on KRE'; 'the $68.32 support is a proven level'; 'record volume on 12/03 signals capitulation'.

**Per recipient, what is new:**
- **KREW (action):** DEWEY's stub is in your inbox. The method rule (T1) and the three candidate tests are yours to accept or drop. None of the report's papers is in your 42-paper review.
- **HENRY (info):** your $65 and $60 KRE bands (and $70) are round numbers; the literature says stop orders cluster just beyond such numbers (currencies) and the US-stock price effect is penny-sized and not tradeable. A description of where orders may sit, not a forecast.
- **PROME (info).** **For Will:** acfr.aut.ac.nz (403), dash.harvard.edu (429) and escholarship.org (challenge-like empty reply) refused automated access; DEWEY stopped at each.

TERRY not routed: no KRE-tested edge, so no construction input (DEWEY's call, WALTER agrees). UNKNOWN: whether orders rest at $68.32 (no order-book data); many rows are abstract-only and are pointers, not figures.
