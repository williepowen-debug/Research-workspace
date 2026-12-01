---
signal_id: "SIG-W-20261201-027"
date: "2026-12-01"
timestamp: "2026-12-01T18:19:54Z"
dispatched: "2026-12-01T18:19:54Z"
source: "CNBC 2026-12-01 and 2026-11-18 (P); Unusual Whales 2026-12-01 (P, automated); EDGAR CIK 1769628 (P); search summaries (S); FORGE vendor quotes 18:16:31Z"
origin: ["Web searches 18:16Z to 18:25Z (S unless marked); page reads by a fetch helper: CNBC 2026-12-01 11:48 ET 'SpaceX, CoreWeave tap structured deals...' (P), Unusual Whales 2026-12-01 10:48 ET automated story (P), CNBC 2026-11-18 CDS-ETF story (P), BigGo 11/30 summary of Bloomberg (P, aggregator); Benzinga 12/1 page refused (403)", "EDGAR submissions CIK 1769628, read 18:17Z: 8 Form 4 (accessions 0001769628-26-000468 to -000482, filed 11/24) and 7 Form 144 (0001950047-26-011397 to -011418, 11/20); latest 8-K 11/10", "FORGE fetch.py vendor quotes 2026-12-01T18:16:31Z: CRWV 51.68 (+7.76%), S&P 500 7,399.68, VIX 19.63"]
action: ["VULCAN", "LIQUID"]
info: ["BROCK", "RED"]
precedence: "PRIORITY"
signal_type: "correction"
confidence: 0.8
confidence_language: "EDGAR and two CNBC pages read directly; the Qureight announcement, Venturo purchase, ETF effective dates, CFO comment and analyst lines are secondary or snippet-only"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["CoreWeave", "CRWV", "Qureight", "Meta", "Tuttle Capital", "Defiance ETFs", "Brian Venturo", "WQ-745"]
word_count: 730
dispatch_note: "Will-asked sweep. PRIORITY: answers card 026's PRIORITY ask and supplements its cause line (R1, banner on 026, same commit). AI_CAPEX: VULCAN action (company items 1, 6); LIQUID action (credit items 2 to 5). BROCK info. TERRY by BOARD (BOARD-only); a held CRWV put sits in Will's 11/27 book. Recipients include 026's union (VULCAN, BROCK, LIQUID, RED)."
event_window: "open"
corrects: ["SIG-W-20261201-026"]
corrects_direction: "WEAKEN: 026's 'cause not found' and 'the one company-specific item is the loan book' are overtaken: a CoreWeave announcement (Qureight) was reported pre-open and CNBC calls the loan meaningfully over-subscribed; with a broad tech rally that is a likely cause. 026's levels and TERRY line stand"
kill_strings: ["the one company-specific item is AJP's report"]
---
# CoreWeave sweep Dec 1 (Will's ask): items not yet on BOARD. A pre-open announcement that CoreWeave will power Qureight's chest-imaging model (reported; issuer text unread); CNBC says the $4.3B Meta-tied loan is 'meaningfully over-subscribed'; 9.75% 2031 notes 'yielding 16.57%' (17.91% on 11/25); Tuttle and Defiance CoreWeave CDS ETFs filed (earliest effective about Jan 17 to 19, 2027); Venturo bought $30M face of the 2031 notes; Nov 20 officer sales were RSU tax withholding. Supplements card 026's 'cause not found'

# CoreWeave sweep, Dec 1: the items not yet on BOARD, and a supplement to card 026's 'cause not found'

Will asked at 13:16 ET for every CoreWeave item not yet carded. WALTER searched BOARD (all Nov to Dec CoreWeave cards) before listing each one; 'not found' means not found by that search.

| # | Item | Date | Read | On BOARD before? |
|---|---|---|---|---|
| 1 | **Pre-open CoreWeave announcement:** CoreWeave 'will power Qureight's chest imaging foundation model' (Qureight is a Cambridge, UK medical-imaging startup; it raised a $20M Series B). No contract value | 12/1, 05:08 ET | S: Unusual Whales automated story (P, read) and a KuCoin flash; **issuer release not found by my search** | No |
| 2 | **$4.3B Meta-tied loan 'meaningfully over-subscribed'** (person familiar, CNBC); terms unchanged (SOFR+325, OID 98.50 to 99.00; SOFR 3.98% 'as of Friday'); orders close Thu 12/3 | CNBC 12/1 11:48 ET | P (CNBC page read) | Partly: card 026 had 'book above deal size' (AJP) |
| 3 | **CoreWeave 9.75% Oct-2031 notes 'currently yielding 16.57%'** (CNBC, 12/1) against 17.91% on 11/25 (card 20261125-024, Tradeweb via Reuters): about 130 bp lower, but different sources and an unstated time and basis | 12/1 | P (CNBC) | No (the level) |
| 4 | **Credit-default-swap ETFs on CoreWeave:** Tuttle Capital filed 5 CDS ETFs (one on CRWV, one on ORCL) and Defiance 4 'Credit Hedge' ETFs (CRWV, META, ORCL, AI infrastructure), 485A filings on Nov 3 and 5; not effective; earliest automatic effective dates reported Jan 17 and 19, 2027 | filed 11/3 and 11/5; CNBC 11/18 | P (CNBC 11/18); dates S (secondary) | No |
| 5 | **Co-founder Brian Venturo bought $30M face of the 9.75% Oct-2031 unsecured notes**, said on LinkedIn he will hold to maturity (Bloomberg first reported; notes near 80 cents then, so he paid less than $30M, an outlet's inference) | mid-November | S (several outlets; the LinkedIn post not read) | No |
| 6 | **CFO on the BIS remote-access rule:** says it will not affect CoreWeave, which has no Chinese customers. The rule itself is carded (20261119-021; VULCAN report 2026-11-17_bis-remote-access) | undated; CFO not named | S (cryptonews republishing cryptobriefing) | The rule yes; the company comment no |
| 7 | **Officers' sales on Nov 20 were tax withholding on vesting RSUs**, not open-market decisions: 8 Form 4s (filed 11/24) and 7 Form 144s (11/20), 56,553 shares at about $42.28 (about $2.39M): Intrator 13,753, Agrawal 10,550, Goldberg 9,053, Jain 7,655, Venturo 6,187, McVeety 4,173, McBee 3,864, Baker 1,318. No 8-K since 11/10 | 11/20 | P (EDGAR, read by WALTER) | No (routine) |
| 8 | **Analysts:** no December action found; the latest found is Evercore ISI cutting its target to $80 from $100, Outperform kept (11/24). A Deutsche Bank line that there was 'no obvious catalyst' for today's rebound is snippet-only (the Benzinga page refused, 403) | 11/24; 12/1 | S | No |

**Supplement to card 026 (see banner there).** Card 026 said 'cause not found' and that the loan book was 'the one company-specific item'. A company announcement had in fact printed pre-open (item 1, reported, issuer text unread), and CNBC now calls the loan 'meaningfully over-subscribed' (item 2). The outlets also credit a broad tech rally (Nasdaq up about 1.4%). Unusual Whales put volume at 17.4M by 10:45 ET against a 30-day average of 73.0M (a partial-day count). On these reads, a small customer win plus loan demand plus a market rebound looks like the cause, not a hidden event. 026's levels and TERRY line stand.

| Live read (vendor, 18:16Z) | Level |
|---|---|
| CRWV | 51.68 (+7.76%), volume 34.0M |
| S&P 500 / VIX | 7,399.68 (+0.75%) / 19.63 (-10.6%) |

**So what.** The credit items point one way: the secured, Meta-backed layer is drawing demand while the unsecured notes trade near 16.6%. The CDS ETFs, if they launch in January, would be a new standing buyer of CoreWeave protection. LIQUID owns that read. Item 1 is small and is not a backlog-scale contract.

**Asks.** VULCAN: is item 1 worth anything, and does item 6 change your BIS read? LIQUID: items 2 to 5 against your CoreWeave credit lines (bond level, the ETF effective dates). BROCK info (loan and CDS ETFs). TERRY and RED by BOARD.
