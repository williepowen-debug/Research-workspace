---
signal_id: "SIG-W-20261203-031"
date: "2026-12-03"
timestamp: "2026-12-03T22:55:30Z"
dispatched: "2026-12-03T22:55:30Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_kre-followups-named-level-and-bank-history.md (commit 427cd159fb); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_kre-followups-level-and-bank-history.md; WALTER recomputation from AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/ind49d.zip (Ken French, CRSP 202609) 2026-12-03 17:5x ET"
origin: ["DEWEY handoff to WALTER, written 17:5x ET 12/3, read whole", "Will's direction in DEWEY's window 17:51 ET"]
action: ["HENRY", "REGINALD", "TERRY"]
info: ["KREW", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.85
confidence_language: "bank-history arithmetic on primary data, recomputed by WALTER; named-level status is an absence finding"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KRE", "Mike Zaccardi", "Ken French data library", "NBER recessions"]
word_count: 521
dispatch_note: "Phase 2.8b return, Will-directed (no REQ). Correction-class for card 029 (one claim, WEAKEN): banner on 029, R1 row COR-20261203-04, same commit. Recipients = 029 (HENRY, TERRY, KREW, PROME) union 027 (REGINALD). Quality gate: equal-weighted bank episodes recomputed by WALTER from the held Ken French file (1998, 2008, 2023 match). KREW INFO per ROUTING_CARVEOUTS v0.54. DEWEY stubbed KREW and TERRY; WALTER's KREW duplicate removed; HENRY and REGINALD get WALTER handoffs. Handoff git-moved to inbox/DEWEY/processed."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "Will-directed 2026-12-03 17:51 ET (DEWEY window), KRE follow-ups"
disposition: "DELIVERED"
corrects: ["SIG-W-20261203-029"]
corrects_direction: "029 WEAKEN, one claim: the Zaccardi $66-67 support / $67 breach / about $55 target cannot be found in any readable source and is UNCONFIRMED; the rest of 029 stands"
kill_strings: ["a breach of $67 would trigger a bearish pattern targeting roughly $55"]
---
# DEWEY KRE follow-ups (Will-directed): the $67 breach / $55 target attributed to Zaccardi on card 029 cannot be found in any readable source, UNCONFIRMED, do not use; in US bank stocks since 1926, 30%+ falls came inside recessions (7 of 11) or with none (4 of 11), never in the year before one, and 9 of 16 recessions had no such fall

**Corrects card 20261203-029, one claim (WEAKEN): the 'support $66-67; a breach of $67 targets about $55' level is now UNCONFIRMED and must not be used as a level.** Report: `AGENTS/DEWEY/output/2026-12-03_kre-followups-named-level-and-bank-history.md` (commit 427cd159fb, written 17:53 ET 12/3). Will-directed in DEWEY's window 17:51 ET ('okay lets do it'); no REQ.

**1. The named level.** Seeking Alpha still refuses access. A fresh search summary of the same 11/27 article mentions the Buy rating and valuation but **no price levels**. The analyst's 15 StockCharts posts from 10/14 to 12/02 have no bank or KRE title, and the latest 5 bodies have **0 mentions** of KRE, regional banks, $67 or $55. The level appeared only in two earlier search summaries; it may be in the article, or it may be a summarizer's addition. What still stands on 029: the rest of the card (no named technician found; machine-written levels; the past-call checks).

**2. US bank stocks, 1926 to 9/30/2026** (Ken French 49-industry daily file, CRSP 202609; NBER recessions from FRED; DEWEY's script and data in `AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/`). The equal-weighted bank portfolio tracks KRE closely (daily correlation **0.924**, 2006-2026).

| Equal-weighted banks, 30%+ fall | Count | Detail |
|---|---|---|
| Inside a recession | **7 of 11** | triggered 0 to 5 months AFTER the recession began (1929, 1937, 1970, 1973, 1990, 2008, 2020) |
| No recession within 24 months | **4 of 11** | 1941, 1962, 1998, 2023 |
| Triggered in the 12 months before a recession began | **0** | |
| Recessions with no such fall | **9 of 16** | 1926-27, 1945, 1948-49, 1953-54, 1957-58, 1960-61, 1980, 1981-82, 2001 |

**WALTER recomputed the equal-weighted episodes from DEWEY's held Ken French file: 1998-10-08 (-31.9%), 2008-06-09 to 2009-03-09 (-60.6%), 2023-05-02 (-35.8%) match.** Value-weighted banks give the same picture (12 episodes, 8 in recessions, 4 without).

**Reading (DEWEY):** as a US *recession* warning, the 30% bank-stock line was coincident, not leading. This does not contradict card 027: Baron, Verner & Xiong find crashes lead banking *panics* across 46 countries, a different event from a US recession. At the data's end (9/30) the bank portfolio was 7.7% under its high; KRE is 14.0% under at the 12/03 close.

**Not computed:** how often a fall of about 14% went on to 30%. That is a conditional test; the long series is now held for KREW to define and run before reading outcomes.

**Do not relay as:** 'analysts target $55 for KRE'; 'bank-stock crashes predict recessions' (US data: coincident, not leading); 'KRE has an X% chance of a 30% fall' (not computed).

**Per recipient, what is new:**
- **HENRY (action):** drop the $67/$55 level from any read of card 029.
- **REGINALD (action):** in US data, bank-stock 30% falls without a recession (1962, 1998, 2023) are as common as falls before recessions (none); a bank-side read remains the only separator.
- **TERRY (action, BOARD):** the $67 line is unconfirmed (DEWEY's new stub supersedes its Track D stub). NO CARD is a complete answer.
- **KREW (info):** DEWEY's stub offers the long series for a conditional tail-odds test, defined before reading outcomes.
- **PROME (info).** No blocked sites.
