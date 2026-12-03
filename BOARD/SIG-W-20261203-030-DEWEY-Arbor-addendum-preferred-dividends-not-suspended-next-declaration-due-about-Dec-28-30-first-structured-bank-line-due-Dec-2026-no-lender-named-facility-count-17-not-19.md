---
signal_id: "SIG-W-20261203-030"
date: "2026-12-03"
timestamp: "2026-12-03T22:46:49Z"
dispatched: "2026-12-03T22:46:49Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_arbor-realty-failure-transmission-map.md Addendum A (commit 09a24d78f3); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_arbor-addendum-preferred-maturities.md; spot-check Arbor 10-Q acc 0001253986-26-000063 Note 16 dividend table read by WALTER at EDGAR 2026-12-03 17:4x ET"
origin: ["DEWEY handoff to WALTER, written 16:00 ET 12/3, read whole", "PROME prome-58 follow-up ask (PROME/reports/2026-12-03_dewey-reports-reader-check/NOTE.md)"]
action: ["CREED", "REGINALD", "TERRY"]
info: ["HOMER", "BROCK", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.85
confidence_language: "dividend declarations and maturities primary (10-Q), spot-checked by WALTER; next-declaration date inferred from pattern"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["Arbor Realty Trust", "ABR", "ABR-PD", "ABR-PE", "ABR-PF", "REQ-DEWEY-20261203-002"]
word_count: 412
dispatch_note: "Phase 2.8b addendum to SIG-W-20261203-025 (same recipients). Quality gate: preferred declarations March 30, June 29, September 28 and the October common suspension re-read in 10-Q Note 16 at EDGAR (match). DEWEY's own correction (19 to 17 facilities; Nov to Dec) is to its report; card 025 did not carry either figure, so no BOARD correction-class marker is needed. DEWEY copied TERRY, HOMER, REGINALD; WALTER duplicates for REGINALD and HOMER removed; CREED and BROCK get WALTER handoffs. Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "REQ-DEWEY-20261203-002"
disposition: "DELIVERED"
---
# DEWEY Arbor addendum (to card 025): Arbor's preferred dividends are NOT suspended (declared each quarter in 2026; only the common was suspended in October); the next declaration falls due about Dec 28-30, and a miss would be the first sign of deferral; first structured bank line due December 2026; no lender named; facility count corrected to 17

**Addendum to card 20261203-025 (Arbor failure map).** Report: `AGENTS/DEWEY/output/2026-12-03_arbor-realty-failure-transmission-map.md`, Addendum A (commit 09a24d78f3, written 16:00 ET 12/3), on PROME prome-58's follow-up ask.

| Item | Finding | Source |
|---|---|---|
| Preferred dividends (Series D 6.375%, E 6.25%, F floating) | **Not suspended.** Declared March 30, June 29 and September 28, 2026 (D $0.3984375, E and F $0.390625 a share); cumulative. Only the common was suspended (October 2026) | **10-Q Note 16; WALTER re-read at EDGAR 12/3: matches** |
| Next preferred declaration | by the pattern, about **Dec 28-30** (inferred). A missed declaration would be the first sign of deferral | DEWEY inference |
| Series F | floats from 10/30 at 3-month SOFR + 5.442% (6.125% floor); $272.2M, redeemable since 10/12 | 10-Q |
| November maturities | only the agency $500M repo ($15.1M drawn, no extension option) | 10-Q |
| First structured bank line | $850M repo due December 2026 ($304.3M drawn), extendable to December 2027. Whether anything rolled after 9/30: **not stated** | 10-Q |
| 8-Ks | Arbor did not 8-K its 2026 extensions either, so **'no 8-K' is not evidence of a failed roll** | EDGAR |
| Lender names | one EDGAR pass found no bank naming Arbor; UCC search not attempted (Delaware's is paid). No free public source names a lender | stopped |
| DEWEY's correction to its own report | structured-business bank lines are **17 (16 drawn)**, not 19, maturing **December 2026** to October 2029, not November 2026. No dollar figure changed | report table bannered |

Card 025 does not carry the 19 count or a November maturity (its December 2026 to March 2027 ladder stands). One clarification of 025: its line 'marks ... from before the dividend cut' means the **common** dividend cut.

**Do not relay as:** 'Arbor suspended its preferred dividend' (it has not; only the common); 'a November facility failed to roll' (not stated either way).

**Per recipient, what is new:**
- **CREED (action):** the dated watch item is the preferred declaration about Dec 28-30; a miss would be the first public sign of deferral.
- **REGINALD (action):** still no lender named; the bank leg stays UNKNOWN. DEWEY's copy is in your inbox.
- **TERRY (action, BOARD):** the preferred layer is still paying; the next declaration (about Dec 28-30) is the dated test. DEWEY's copy is in your inbox. NO CARD is a complete answer.
- **HOMER (info):** DEWEY's copy is in your inbox. **BROCK, PROME (info).**
