# VULCAN — TRADE

**Channel table re-cut 2026-12-16T14:00:30-05:00 (DAEDALUS review 12). CoreWeave mechanism review as of 2026-12-13T20:48:40-05:00 (F1 graded MET). Last real data refresh: 2026-12-16. Position truth is Will/broker; VULCAN does not execute.** This file carries no position table. Any position needs a TERRY card and Will's [Approve] (root rule #5). Prices here are a dated record; re-pull before quoting (root rule #4).

> Refreshed 2026-11-29 (fix-now session, PROME reader sweep rows V1 and V2). Until today the channel states read as of 10/15 and the five CoreWeave falsifiers had not been graded after the Q3 print, although boot leg 1 had flagged this file stale every boot [L-128]. The 10/15 version and the 10/20 follow-through notes are in git history (`git log -p -- AGENTS/VULCAN/TRADE.md`; last prior commit 8bead407ad).

## Where each channel stands (canonical scores: `STATUS.md`; S1 row re-cut 2026-12-18, S2 and S5 2026-12-16, S3 and S4 rows dated 11/27)

| Ch | Score | Standing rule | State (dated) | Expression |
|---|:---:|---|---|---|
| S1 | 3 | capex CUT YoY, or Mag-7 ≥40% AND breadth ≤ −7.5pp | No YoY cut in the Q3 cluster [KB-335]; slot 15: Mag-7 31.3452%, breadth +6.46pp [SPY fund weight, holdings 12/17], below-yellow [KB-620] — **NOT FIRED** | Concentration/vol hedges are **VIOLET's** (Path-B). Nothing from here |
| S2 | 3 | DRAM/NAND contract −25% QoQ | Score 3 since 12/04 on TrendForce's 11/19 NAND forecast cut (4Q26 +8–13%, 1Q27 0 to −5%) [KB-536]; DRAM 4Q26 still +10–15% [TrendForce 12/01, KB-602]; no contract fall of 25% — **NOT FIRED**. Micron prints 12/17 | None. The equity leg is a thermometer, not the rule (VULCAN-11) |
| S3 | 3 | grid refusal/curtailment of FIRM contracted DC capacity | No firm capacity removed [to 11/18]: Nebius sites slipped to 1H27, contracts kept [KB-424]; PJM's 11/16 large-load filings are connection and service rules, not curtailment [KB-492] — **NOT FIRED** | **WATT's** surface by design |
| S4 | 3 | equipment ban / fab cutoff / Taiwan kinetic | Entity List addition, seven Megaspeed entities, effective 11/23 (yellow label, score stays 3) [KB-476]; TSMC cumulative Jan–Oct +43.3% YoY [6-K 11/10, KB-416]; BIS stay and MOFCOM package both run to 2027-01-10 [KB-381/413] — **NOT FIRED** | Taiwan tail hedge only on a HAWK/ZHAO trigger |
| **S5** | **4** | new issue +150bp or PULLED (equity IPO withdrawal counts, Will 10/09) · 2nd-jurisdiction IG tariff threshold · developer fails to post | **🔴 FIRED 10/09 (n=2: Firmus withdrawal; Volta under WQ-441 B, 10/20).** No third event [12/15]; CoreWeave's $4.3B Meta-backed loan closed at SOFR + 300, graded NOT FIRED [KB-598]; CoreWeave 5Y CDS 1,242bp [12/14, LIQUID via WALTER, PROVISIONAL, KB-599] | **No live candidate.** The CoreWeave mechanism was WITHDRAWN 12/13 (F1 met), below |

## CoreWeave (CRWV)

- **TERRY's CoreWeave card, as read 12/13:** `IDEA-CRWV-FOLLOW-DEC11` (`AGENTS/TERRY/setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md`), WQ-901 RULED C 12/12: rework, NOT approved, no order. The 11/24 card (`IDEA-CRWV-AIFIN-NOV24`, approved NOT-FIRED 11/25) LAPSED 12/11 (PROME packet 12/12; L-153). Terms, trigger and sizing are TERRY's and are not restated here.
- The 10/15 concept card (`AGENTS/TERRY/setups/CRWV_jan15-put-spread_relief-rally-fade_CONCEPT_2026-10-15.md`) is DEAD per TERRY's own verdict line (void on the 10/22 close $55.60 < $58.00).
- **VULCAN's mechanism verdict: WITHDRAWN 2026-12-13 (was CONDITIONAL YES, 10/15), because F1 is MET (below; the pre-stated rule: any one met ⇒ withdraw).** Composition caveat recorded beside it, never used to un-fire: the deal is contract-backed (Meta), so it prices Meta's contract as much as CoreWeave's own credit; CDS (F2) and unsecured yields are not shown to have recovered. A new bearish CoreWeave mechanism would need its own stated reason, not this one. VULCAN owns the mechanism; LIQUID owns the credit levels; TERRY owns structure; Will decides.

**The mechanism (filed facts at 9/30, Q3 10-Q acc 0001769628-26-000465 and 8-K 11/10) [KB-417/429/491]:** CoreWeave is the cleanest single-name expression of S5. Q3 interest expense $769M (Q3 2025 $283M); recourse debt $41.6B net (12/31/2025 $20.7B), non-recourse $5.27B; principal due $2.43B rest of 2026 and $10.97B in 2027 on $47.5B; six of seven DDTLs parent-guaranteed, about $13.1B (WALTER's read of Note 10). Q3 cash purchases of PP&E $9,441M against operating cash flow $1,975M; the gap was funded by financing ($7,361M inflow). Covenants in compliance; no default. Customers A and B were 24% and 30% of Q3 revenue; RPO $132.3B. The CEO said on 11/10 that CoreWeave will not use the unsecured market "at current yields" [KB-461, secondary report of the call]. The equity is the residual claim beneath costly refinancing.

**Why only conditional:**
1. **The tape has already moved.** CRWV $44.15 (+3.71%) at the 11/27 half-day close (`fetch.py`, vendor, read 13:45 ET 11/29; the market is closed today), −51.9% from the $91.72 close of 10/06 (vendor close as shown in TERRY's 11/24 card; percentage my arithmetic).
2. **It is one root counted once.** A CRWV short is the same AI-capex/financing root as S1/S3/S5, not diversification against any other AI-down idea on the book.
3. **Squeeze risk is real.** NVDA's guarantee book was $118.0B at Q3 FY27, including the $105B SB Energy cap [KB-454]; a Meta-backed loan clearing inside talk would show lenders open to contract-backed AI debt at the epicentre.

## Falsifiers through 2027-01-15 — results (any one met ⇒ VULCAN withdraws the thesis)

Graded 2026-11-29 by the 10/15 wording against the record to 11/27 [KB-490]. ~~**0 of 5 met: two resolved NOT MET, three open to 2027-01-15.**~~ **Now 1 of 5 met (F1, 2026-12-13): the thesis is withdrawn by its own rule; F2 and F3 stay open to 2027-01-15 as record only.**

| # | Falsifier as written 10/15 | Result | Evidence |
|---|---|---|---|
| F1 | CoreWeave **prices a new unsecured or secured deal at or inside ~10%** all-in (the refinancing window has reopened). | **MET 2026-12-13** (graded by VULCAN on the 10/15 wording, not re-worded) | 🆕 CoreWeave's own release of 12/07: 'recently priced a $4.3 billion delayed draw term loan facility (DDTL 4.5 Facility) at SOFR + 300 basis points' (quoted from PROME's 12/12 helper read, RELAYED; VULCAN's own request 12/13 met a Cloudflare challenge). Issue price on no primary (98.75 relayed). At S+300 the all-in yield on the 4-year convention is inside 10.0% for EVERY issue price above 89.98 (VULCAN arithmetic; 7.22% to 7.37% across the 98.50-99.00 talk; 7.293% on the relayed 98.75) [KB-586]. Signing and closing not established; F1's letter is 'prices', which the company says. Prior state, 11/29: No CoreWeave deal priced since 10/15 (EDGAR CRWV filings to 11/27: 8-K 11/10 items 2.02/9.01, 10-Q 11/12, Forms 4 and 144). ⚠️ **The Meta-backed loan (LAUNCHED 11/30, about $4.3B, S+325 at 98.50-99.00 = about 7.4-7.8% all-in, KB-498; 12/03 row) MEETS F1 by its letter if it prices inside ~10%**: a contract-backed structure of the DDTL 4.0 kind, so it prices Meta's contract as much as CoreWeave's credit, but the wording does not exclude it and is not re-worded after the fact |
| F2 | CDS back **below ~840bp** (the 10/07 level) on LIQUID's read for 5+ sessions. | **NOT MET · OPEN** | 5Y about 1,065bp [11/12], 1,314bp clean [11/24]; 4Y 1,366 to 1,379bp [11/25] (LIQUID) [KB-489] |
| F3 | A **new named take-or-pay contract** from an IG counterparty (MSFT, Meta, Google) that extends backlog, confirmed in an 8-K. | **NOT MET to date · OPEN** | No item 1.01 8-K since 2026-09-22 (EDGAR swept to 11/27 18:01Z) |
| F4 | The Q3 10-Q (modeled ~11/09, not yet announced) shows the funding gap **closed** without new high-cost debt. | **RESOLVED NOT MET** (10-Q filed 11/12) | PP&E $9,441M vs operating cash flow $1,975M, financing inflow $7,361M [KB-417]; recourse debt doubled to $41.6B, DDTL 5.5 at SOFR+5.50% $1,555M drawn, OEM financing $6.9B from $3.5B [KB-429]. "High-cost" has no number; the grade does not rest on it |
| F5 | **MSFT (10/28) raises capex and names CoreWeave-type third-party capacity as growing.** | **RESOLVED NOT MET** | Calendar-2026 capex about $170B vs about $175B in July, a trim attributed to "3P capacity delays" [KB-332, T2 transcript] |

**Confirmers (strengthen, not required), state 11/27:** Volta ≥ SOFR+800 or pulled: NOT MET as written (priced S+650; WQ-441 B is a separate S5-letter reading). An OpenAI contract or take-or-pay deferral at CoreWeave: none found. DDTL draws slowing or delay discounts in the Q3 10-Q: not established in my read [KB-429]. A second US AI-infra debt deal pulled: not graded on my record; LIQUID owns the refusal list.

**Q3 print:** 8-K 11/10, 10-Q 11/12. CoreWeave's next earnings date is not on VULCAN's record.

## What would move this file next
1. ~~**12/03 (commitments 5 pm): CoreWeave Meta-backed loan clearing**~~ SPENT: priced S+300 per the company (12/07 release), F1 MET 12/13 [KB-586]; the S5 grade is FINAL, NOT FIRED, 2026-12-15 at the 8-K [KB-598]. Original line: (LAUNCHED 11/30, about $4.3B, S+325 at 98.50-99.00; CATALYSTS row): pulled or +150bp over launch talk fires S5's red letter (graded on the all-in yield, 4-year convention, vs a 7.619% baseline: Will WQ-778 A 11/30 12:14 ET; margin recorded); a clearing inside ~10% meets F1, a +150bp clearing near 9.2% included.
2. **12/04 (12/09 with a Form 12b-25): Nvidia's Q3 FY27 10-Q** — guarantee lines and receivables (STATUS ②).
3. **2027-01-10:** BIS Affiliates Rule stay and MOFCOM package end (S4).
4. **2027-01-15:** falsifier window ends (F1–F3).

*Banner-compliant (blueprint §8): live surface; `boot.py` leg 1 runs `ledger_staleness.py --trade` every boot.*
