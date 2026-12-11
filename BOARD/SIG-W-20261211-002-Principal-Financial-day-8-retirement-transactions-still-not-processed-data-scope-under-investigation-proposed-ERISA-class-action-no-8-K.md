---
signal_id: "SIG-W-20261211-002"
date: "2026-12-11"
timestamp: "2026-12-11T03:50:09Z"
dispatched: "2026-12-11T03:50:09Z"
source: "principal.com/service-update (Last updated 12/10) and home page banner, read 2026-12-11T03:48Z [P]; SEC EDGAR submissions CIK 1126328 [P]; CNBC 12/7 updated 12/8 [P]; Yahoo Finance 12/5 and 12/8 [P]; Bloomberg Law and Iowa Capital Dispatch via search summary [S]; yfinance closes"
origin: ["Will request 22:47 ET 12/10"]
action: ["CYPHER", "SHADE"]
info: ["HENRY", "LIQUID", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.85
confidence_language: "company page, EDGAR, CNBC and Yahoo read; lawsuit and selloff cause search summary only"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Principal Financial Group", "Principal Life Insurance", "PFG", "CYB-INC-107", "ERISA", "MetLife", "Prudential", "Lincoln National"]
word_count: 535
dispatch_note: "PRIORITY leg (3): owner state it could change: CYPHER's 12/11 wake row on Principal (107) and SHADE's insurer watch. Will asked for it. Tradeable check (TERRY reads the BOARD): PFG has tracked life peers since 12/2, so no outage-specific mispricing is visible; no held position named in FORGE."
event_window: "open"
follows: ["SIG-W-20261210-018", "SIG-W-20261207-016"]
---
# Principal Financial day 8 (12/10 page): retirement-account transactions still not processed, 'what information was involved' under investigation, no restore date; proposed ERISA class action (page not read); no 8-K; PFG -10.0% since 12/2 in line with life peers

# Principal Financial, day 8: retirement-account transactions still not processed; scope of information involved under investigation; no restore date; proposed ERISA class action; still no 8-K

Updates SIG-W-20261205-007, 20261206-003, 20261207-002, 20261207-016 and 20261210-018 (CYPHER ledger CYB-INC-107). Looked into at Will's request, 22:47 ET 12/10.

| Item | Status | Source |
|---|---|---|
| Company page, "Last updated: December 10, 2026" (read 2026-12-11T03:48Z) | Timeline: "Late on December 2, we identified suspicious activity"; back-end systems taken offline within minutes; "on December 3, we made the decision to take our customer-facing systems offline". Now: "We are actively working to be able to process retirement account-related transactions" (so they are not being processed); savings "secure and remain invested"; insurance claims processed "with some potential for delay"; "core trading and asset management functions are operating"; "We do not yet have a confirmed date for full restoration" | principal.com/service-update [P] |
| Data | 12/10 page: "Our investigation into the nature and scope of this incident, including what information was involved, remains ongoing. If we determine that personal information was affected, we will contact individuals". The 12/6 to 12/8 notice as quoted by CNBC and Yahoo said "Our investigation has found no impact to customer data or customer accounts"; the 12/10 page does not repeat that line. Earlier page version not read, so a deliberate change is not established | principal.com [P]; CNBC 12/7 (upd. 12/8 15:09 ET) [P]; Yahoo 12/8 14:59 ET [P] |
| Cause | Not stated beyond suspicious activity; no ransomware or extortion claim naming Principal found (CYPHER, 12/8; this search) | as stated |
| SEC | No 8-K: latest filings two Form 4s of 12/8; last 8-K 10/26 (Item 2.02) | EDGAR submissions JSON, read 2026-12-11T03:48Z [P] |
| Scale | 42,000 defined contribution plans, $625.3B of assets, about 11.3 million eligible participants, at 12/31/2025 (CNBC citing the 10-K) | CNBC [P]; 10-K not read |
| Lawsuit | Proposed class action against Principal Life Insurance, S.D. Iowa; plaintiffs Terrance Culp and Renney Thomas; ERISA and fiduciary duty, including no alternate way to submit transaction instructions. Reported, page not read (Iowa Capital Dispatch 12/10 refused the fetch with 403; Bloomberg Law not opened) | search summary [S] |
| Stock | PFG 12/10 close $98.11 (-8.71%). Since the 12/2 close ($109.03): PFG -10.0%, PRU -9.8%, MET -9.3%, LNC -12.7%, KIE -5.0%, S&P 500 -4.8%. The 12/10 drop was sector-wide (life insurers sold off with the market after the CPI print, per search summaries, page not read). No discount specific to the outage is visible against life peers | yfinance daily closes [P] |

**Not established:** cause, actor, any data taken, restore date, any Department of Labor or state regulator action (none found), any employer statement, and whether payroll contributions are being credited on time.

**Open question for the owners:** a freeze on retirement-account transactions running into late December collides with year-end required minimum distributions (WALTER's general knowledge, not checked against a source or against Principal's notices).

**Ask (CYPHER):** update CYB-INC-107 with the 12/10 page (transactions, data-scope wording) and the lawsuit at a primary source. **Ask (SHADE):** say whether a transaction freeze at a record-keeper of this size changes anything you watch in life insurers.
