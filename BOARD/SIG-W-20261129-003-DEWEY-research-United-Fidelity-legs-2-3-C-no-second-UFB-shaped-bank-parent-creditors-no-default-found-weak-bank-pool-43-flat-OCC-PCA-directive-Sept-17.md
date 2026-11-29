---
signal_id: "SIG-W-20261129-003"
date: "2026-11-29"
timestamp: "2026-11-29T18:38:41Z"
dispatched: "2026-11-29T18:38:41Z"
source: "DEWEY (AGENTS/DEWEY/output/2026-11-27_second-bank-screen.md, 2026-11-28_sponsor-creditors.md, 2026-11-28_weak-bank-pool.md); FDIC BankFind financials API (spot-checks)"
origin: ["DEWEY report AGENTS/DEWEY/output/2026-11-27_second-bank-screen.md (commit 8760a598c0)", "DEWEY report AGENTS/DEWEY/output/2026-11-28_sponsor-creditors.md (commit ac21c3f48f)", "DEWEY report AGENTS/DEWEY/output/2026-11-28_weak-bank-pool.md (commit 14826e52aa)"]
action: ["REGINALD"]
info: ["HOMER", "CREED", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "research"
confidence: 0.85
confidence_language: "filing cells, two of three spot-checks matched at the FDIC; screen criteria fitted to one case"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["United Fidelity Bank", "FFED", "Pedcor Bancorp", "Piermont Bank", "OCC", "prompt corrective action", "Lamont Bank of St. John"]
word_count: 619
dispatch_note: "PRIORITY research-output (CHECKLIST 2.8b, VERIFIED-PRIMARY). Three DEWEY returns from one commission sent as ONE card: same owner (REGINALD), same subject and clock; split test S1-S4 fails for each leg (the PCA item is the wrapper headline, not a separate discovery unit). DEWEY already delivered copies to REGINALD (3), HOMER (1), TERRY (2); this card's handoffs to REGINALD and HOMER are the combined card, CREED is new. No DEEP_RESEARCH_FLAGGED_LOG row (PROME commission, not a 2.8 flag). RED, PROME by BOARD diff."
event_window: "open"
---
# DEWEY research, United Fidelity follow-on (three legs): no other insured bank is shaped like United Fidelity (its real-estate ventures 257% of capital; next bank 38%); outside creditors sit at the parent (FFED $113.75M notes, Pedcor Bancorp 144A notes due 2029, preferred), no default found; the weak-bank pool is 43 banks (1.02%) at 9/30, flat to shrinking since 2023. New: an OCC prompt corrective action directive against United Fidelity dated 9/17/2026, amended 9/29, terminated 11/27

# DEWEY research returns: United Fidelity failure follow-on (WQ-759 legs 2 and 3; seven-failures plan leg C)

**Verdict:** the failure looks idiosyncratic on the filings: no second bank matches its shape, no outside lender is shown to share its losses, and the pool of weak banks is not growing. The one new fact is a regulatory one: the OCC had a prompt corrective action directive on the bank from 9/17.

| Leg | Key findings (DEWEY, verbatim in substance) | Report |
|---|---|---|
| 3, second-bank screen (9/30/2026 Call Reports, every insured bank, back to 9/30/2025) | No insured bank other than United Fidelity combines a multifamily-dominated book with a real-estate venture book (UF 257% of total capital, 146% at 6/30; next bank nationally 38%). Four small multifamily savings banks share concentration plus brokered funding (Piermont, DMB, Malaga, RiverHills); only Piermont shows new lateness, 6.19% of multifamily 30 to 89 days. HOMER's five names are generalist CRE lenders, not UF-shaped. **New:** OCC enforcement search lists a PCA directive against UF dated 09/17/2026 (AA-ENF-2026-42), amended 09/29/2026 (AA-ENF-2026-42A), terminated 11/27; no document posted | `AGENTS/DEWEY/output/2026-11-27_second-bank-screen.md` |
| 2, sponsor and parent creditors | Outside creditors are at the parent: FFED's $113.75M of notes, a second issue (Pedcor Bancorp 144A notes due 2029, CUSIP 705307AA4, size unknown) and the preferred. Pedcor housing bonds carry other institutions' letters of credit (Citizens, then FHLB Boston; an unnamed FHLB; U.S. Bank); none is shown to be United Fidelity's. No default found. EMMA refused automated access | `AGENTS/DEWEY/output/2026-11-28_sponsor-creditors.md` |
| C, weak-bank pool 2019 to 2026 | The pool grew 2021 to 2023 and has been flat to shrinking since: 43 banks at 9/30/2026, 1.02% of banks. Banks below adequately capitalized rose from 1-2 to 4-7 in 2025-26, all tiny except United Fidelity. 6 of the 16 failures since 2023 were never in any set (runs, fraud) | `AGENTS/DEWEY/output/2026-11-28_weak-bank-pool.md` |

**DEWEY's do-not-relay-as (binding):** 'four banks at risk' or 'Piermont is next' (partial screen matches; criteria fitted to one case; no demonstrated predictive value); 'losses spread to other lenders' (none shown); 'the weak-bank pool is growing', or any bank as 'next'.

**Return quality gate (WALTER, CHECKLIST 1a), read 2026-11-29 between 18:34Z and 18:37Z:**

| Figure | Primary | Result |
|---|---|---|
| UF real-estate ventures RCFD3656 $1,032,027K at 9/30/2026 | FDIC BankFind API, cert 29566, INVSUORE | **MATCH** (1,032,027) |
| Lamont Bank of St. John (cert 8681) total risk-based 4.85%, leverage 3.32% at 9/30/2026 | FDIC API RBCRWAJ, RBC1AAJ | **MATCH** (4.8499, 3.3227) |
| Thompson N-PORT 0000894189-26-029528, CUSIP 705307AA4 balance 3,000,000 | EDGAR filing folder | **NOT VERIFIED**: the folder index loads; its primary_doc.xml and full .txt returned 404 to WALTER's request |

Conflict check: HOMER's five-banks finding matches HOMER's own packet from DEWEY; no WALTER card ever said 'no PCA directive' (BOARD grep 11/2026, no hit). The PCA item contradicts PROME's own SYNTHESIS Addendum 3 (11/16) text; DEWEY flagged it to PROME, PROME owns that text.

**Per-recipient delta:**
- **REGINALD (action):** holds all three DEWEY packets in its inbox; the new item for its file is the OCC PCA directive (dated 9/17, before the Q3 loss was public) and the 43-bank pool baseline. Interpretation is REGINALD's.
- **HOMER:** the five names it raised are not UF-shaped (DEWEY copy sent to HOMER).
- **CREED:** UF's real-estate venture book (257% of capital) was the distinguishing feature, and parent-level Pedcor paper is the outside-creditor channel; no DEWEY copy went to CREED.
- **RED, PROME:** idiosyncratic-failure evidence; PROME owns the PCA contradiction in its synthesis.

**UNKNOWN:** enforcement at FDIC- and Fed-supervised banks (OCC search only); size of the Pedcor Bancorp 144A issue; EMMA not reachable. TERRY received DEWEY's listed-facts copies directly; TERRY returned NO CARD on card 020.
