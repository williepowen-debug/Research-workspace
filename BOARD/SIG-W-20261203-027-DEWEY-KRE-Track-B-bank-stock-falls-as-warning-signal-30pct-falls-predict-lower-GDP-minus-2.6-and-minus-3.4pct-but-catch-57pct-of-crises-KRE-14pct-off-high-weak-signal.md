---
signal_id: "SIG-W-20261203-027"
date: "2026-12-03"
timestamp: "2026-12-03T22:31:23Z"
dispatched: "2026-12-03T22:31:23Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_kre-bank-stocks-as-warning-signal-literature.md (commit 62a1bbb719); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_kre-bank-stocks-as-warning-signal.md; spot-checks NBER w26908 (nber.org) and KRE daily closes (yfinance, unadjusted) read by WALTER 2026-12-03 17:3x ET"
origin: ["DEWEY handoff to WALTER, written 17:3x ET 12/3, read whole", "Will's direction in DEWEY's window 17:13 ET (Tracks A to D)"]
action: ["REGINALD", "TERRY"]
info: ["KREW", "HENRY", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.75
confidence_language: "key figures checked at the text by DEWEY and spot-checked by WALTER; applicability to a 14% KRE fall is DEWEY's reading"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KRE", "Baron Verner Xiong 2021", "Krainer Lopez 2004", "SRISK"]
word_count: 539
dispatch_note: "Phase 2.8b return, Will-directed (no REQ). Quality gate: BVX 263 crash-years, 7.5 months and 69 of 93 re-read in NBER w26908; KRE 14.0% under the 252-session high re-pulled (77.93 on 8/14, 67.02 close). Routing per ROUTING_CARVEOUTS v0.54: KREW INFO only, research owner REGINALD action. DEWEY stubbed REGINALD and KREW, so WALTER duplicates removed; HENRY gets a backfill handoff; TERRY BOARD-only (tradeability unasked, feedback_always_check_whether_a_finding_is_tradeable). Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "Will-directed 2026-12-03 17:13 ET (DEWEY window), Track B"
disposition: "DELIVERED"
---
# DEWEY KRE Track B (Will-directed): a bank-stock fall of 30% or more in a year predicts lower GDP (-2.6% at 1 year, -3.4% at 3 years; 46 countries, 1870-2016) but only 57% of crises had one; falls of about 15% or less carry weak signal, and KRE is 14.0% under its high

**Verdict: KRE's current fall is below the size the literature treats as a macro warning; when crises did follow, bank stocks led by months, so price alone cannot tell an early phase from a false alarm.** Report: `AGENTS/DEWEY/output/2026-12-03_kre-bank-stocks-as-warning-signal-literature.md` (commit 62a1bbb719, written 17:28 ET 12/3). Will-directed in DEWEY's window 17:13 ET; Track B of 4, no REQ. DEWEY confidence: Medium-High on the papers, Medium on how far they apply to a 14% KRE fall.

| Finding | Figure | Read |
|---|---|---|
| Bank-equity crashes, 46 countries 1870-2016 (Baron, Verner & Xiong, QJE 2021) | a fall over 30% in a year: **263** country-years; GDP **-2.6%** at 1 year, **-3.4%** at 3 years; credit -5.7 points of GDP at 3 years | **WALTER re-read NBER w26908: 263 matches** |
| Timing | panic **7.5 months** after the crash on average; crash first in 74% (69 of 93); US 2007-08: 21 months | **WALTER re-read: 7.5 and 69 of 93 match** |
| Misses | only **57%** of crises had a 30% crash; falls of 0 to 15% showed 'weaker effects' | DEWEY checked the text |
| Bank level | stock prices lead supervisory downgrades by 9 to 24 months, but add little to accounting data out of sample (downgrade calls right about 45% at 4 quarters, 66% at 1) | DEWEY checked one (Krainer & Lopez) |
| Systemic-risk measures | rank which firms, not when (SRISK AUC 0.91, in sample) | DEWEY checked the AUC |
| 2023 | KRE fell 54%, three banks failed; macro damage small (Fed model: +0.4 point unemployment); the credit shock began before the crash | Fed notes, skimmed |

**Where KRE stands:** 14.0% under its 252-session high at the 12/03 close ($67.02 against $77.93 on 8/14; WALTER re-pulled, matches). Since 2006 KRE crossed the 30% line three times: 2008 (-71%, crisis and recession), late 2018 into 2020 (-57%, no 2019 recession, then COVID), 2023 (-54%, bank failures, no recession). DEWEY's arithmetic on KREW's unadjusted prices. The 30% line is about $54.55: **arithmetic, not a forecast.**

**Do not relay as:** 'KRE's fall predicts a recession'; 'bank stocks are signalling a banking crisis'; 'the literature says KRE will fall to $54.55'.

**Per recipient, what is new:**
- **REGINALD (action):** DEWEY's stub is in your inbox. The literature says a bank-stock fall with calm credit spreads fits both the early phase of a crisis and most false alarms; only bank-side evidence separates them, which is your grading. Bank credit judgments stay yours.
- **TERRY (action, BOARD):** context for the KRE puts: the price signal at a 14% fall is weak in the literature; it strengthens past 30% (about $54.55, arithmetic). DEWEY found no edge and did not stub you. NO CARD is a complete answer.
- **KREW (info):** DEWEY's stub is in your inbox; supports your rule not to infer bank-credit health from ETF price.
- **HENRY (info):** the macro leg: GDP and credit after 30% bank-equity crashes; asset-price predictors of output are unstable over time.
- **PROME (info).**

Gaps (DEWEY): the false-alarm rate sits in an appendix not obtained; the working paper was used, not the QJE text; no study counts US bank-index drawdowns against recessions including misses (1998, 2011, 2016). No blocked sites.
