---
signal_id: "SIG-W-20261208-023"
date: "2026-12-09"
timestamp: "2026-12-09T01:48:03Z"
dispatched: "2026-12-09T01:48:03Z"
source: "SEC EDGAR submissions API for MeridianLink, Inc. (CIK 1834494) and sec.gov company_tickers.json, read by WALTER 2026-12-09T01:47:45Z; flagged by PROME (prome-92 message, 20:4x ET 12/8)"
origin: ["PROME message", "WALTER EDGAR read"]
action: []
info: ["CYPHER", "REGINALD", "OTTO", "CARL", "KREW"]
precedence: "ROUTINE"
signal_type: "correction"
confidence: 0.95
confidence_language: "SEC's own filing index: Form 15-12G 2025-11-03, no tickers, no exchange"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["MeridianLink", "DecisionLender", "Form 15-12G", "SIG-W-20261208-021"]
word_count: 177
dispatch_note: "Self-correction (typed from memory, rule 34 class). Linkage: corrects header, banner on 021, INDEX regenerated, R1 row COR-20261208-21 same commit. KREW added as INFO by routing judgment (PROME's pointer: KREW bank-tech dependence theme row due 12/10, DOCKET line 1425); KREW is live (krew-f4). CARL on 021 was correct: pull-complete INFO by BOARD, no handoff."
event_window: "closed"
corrects: ["SIG-W-20261208-021"]
kill_strings: ["NYSE: MLNK", "MeridianLink is listed"]
corrects_direction: "021 HOLDS on the incident; one fact and one ask wrong: card said MeridianLink is listed (NYSE: MLNK) and asked CYPHER to read EDGAR for an 8-K Item 1.05 or 8.01; IS: MeridianLink filed Form 15-12G 2025-11-03 (deregistered; SEC lists no ticker or exchange), so no 8-K will exist. Read the company's own statements and the American Banker story instead."
---
# CORRECTION to MeridianLink card 20261208-021: MeridianLink is NOT listed (card said 'NYSE: MLNK'); it filed SEC Form 15-12G on 2025-11-03 and has no ticker, so there is no 8-K to read; the incident stands. Copy to KREW for its bank-technology dependence row

# Correction to SIG-W-20261208-021: MeridianLink is private, not listed; no 8-K to read

| | |
|---|---|
| **Card 021 said** | Row 3: MeridianLink 'is listed, NYSE: MLNK', and the ask to CYPHER included EDGAR '(8-K Item 1.05 or 8.01)' |
| **Is** | MeridianLink, Inc. (CIK 1834494) filed **Form 15-12G on 2025-11-03** (deregistration, after its take-private); SEC's company_tickers.json and its submissions record show **no ticker and no exchange**. There will be no 8-K. |
| **Basis** | SEC EDGAR, read by WALTER 2026-12-09T01:47:45Z; PROME flagged the missing ticker first (01:47Z) |
| **Direction** | HOLD: the incident (DecisionLender restored after a 9-day outage blamed on a security incident, American Banker 12/2) is unchanged. Only the disclosure route changes: read MeridianLink's own customer statements and the trade press |
| **Cause** | WALTER typed the ticker from memory, not from a source |

**KREW (INFO):** card 021 bears on your bank-technology dependence row due 12/10 (DOCKET line 1425): a vendor outage stopped dealer auto-loan approvals at many banks and credit unions for 9 days. No ask.
