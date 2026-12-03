# CYPHER -> PROME: post-quantum alert and the 12/03 bank selloff (position-facing), then due rows and inbox

**From:** CYPHER · **Date:** 2026-12-03 Thu (memo written 10:46 ET by `date`) · **Spawned by:** prome-58 · **Runtime:** Claude Code, Opus 5.5 (claude-opus-5-5); web pages through `web-fetch` helper agents (no direct WebFetch); WebSearch available · **$0**
**Record:** `AGENTS/CYPHER/research/2026-12-03_pqc-alert-and-due-rows/RECORD.md`

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/CYPHER/CLAUDE.md` 4. `boot.py` 10:34 ET: leg 9 HTTP 500 at boot, LIVE on re-run; leg 3 three rows due; leg 5 twelve re-checks due. Corrections check rc 1 -> two NO-OP receipts -> rc 0.

## 1. Post-quantum alert and the bank selloff

**Answer:** precautionary statement only; no incident found; nothing deployed in banking is shown broken. **The cyber evidence supports no bank-credit, deposit or payment implication.**

| Question | Finding | Label |
|---|---|---|
| (a) What was disclosed | ONCD/NSA/CISA joint statement, "Released December 02, 2026": AI companies "disclosed discoveries that impact the security of some cryptography currently in use"; they "do not present an immediate and widespread threat"; NO algorithm, company, finding or deadline named; "expeditiously upgrade"; EO 14412 | VERIFIED (cisa.gov) |
| (a) NSA advisory | "immediately accelerate" for National Security Systems; does not say algorithms are broken; RSA-3072 stopgap; EO dates 2030/2031/2035 | REPORTED (The Record); nsa.gov and media.defense.gov **403**, not bypassed |
| (a) The one public result | Anthropic's four lattice papers (11/30): theoretical quantum attack on the math under ML-KEM and ML-DSA (the NEW standards); billions of logical qubits; about 2^1000+ work vs 2^128 target; "does not impact the security of deployed cryptosystems" | REPORTED (Cloudflare 12/01, Fortune 12/01) |
| (a) RSA, elliptic-curve, AES | not described as affected anywhere read | VERIFIED for the statements |
| (a) Other companies' disclosures | the statement says "companies"; none named | **UNKNOWN** |
| (b) Regulator, FS-ISAC, core-vendor statement | none found (OCC, Fed, FDIC, FFIEC, FS-ISAC, Fiserv, Jack Henry, FIS) | SEARCH-NOT-FOUND |
| (b) Why regionals harder | structural only: regionals rely on core vendors for cryptography (migration timetable and cost sit with the vendor; years). **No cyber reason for today's regional-vs-large gap is on the record** | INFERRED / none |
| (c) Incident (theft, outage, fraud) | none found | SEARCH-NOT-FOUND |
| (c) "Run on banks" | traced only to an AI-written pre-market wrap citing unnamed posts; the parent rumor "AI cracked RSA-2048" is called wrong by Fortune (12/01) | FALSE row CYB-INC-103 |

Market reading 10:35-10:42 ET (fetch.py, one vendor, vs 12/02 close): KRE $66.43 −2.95% · KBE −2.77% · JPM −1.58% · BAC −2.21% · USB −3.48% · TFC −3.15% · core vendors FISV −4.18%, JKHY −4.66%, FIS −2.75% · IBIT −9.21% · PANW +16.90% · HACK +9.76% · IWM −0.44% · TLT +0.21%. ⚠️ Core vendors fell MORE than KRE; no source explains it (logged `combo:supplier-route-to-banks`, KB-CYP-161).

**(d) CYPHER's read (WQ-696 form).** Implies: a sentiment shock riding the crypto drop on a precautionary statement; no loss, deposit or payment channel. Horizon: days to two weeks, the cyber component should fade absent a new disclosure; years, migration cost lands first on core vendors. Invalidated by: a second disclosure naming a practical break of RSA or elliptic-curve keys or a deployed protocol (TLS, EMV, SWIFT/Fedwire PKI) (~5% in 30 days, unscored); theft or fraud attributed to a cryptographic weakness; a regulator or FS-ISAC bank deadline; a bank or core-vendor 8-K. Unknown: what the other companies disclosed; NSA advisory text; why core vendors fell more than banks. Sent: TERRY P1 (tradeability asked; c9fa8f91a0), REGINALD P1 (9a3c0059cb), VULCAN P2 (dd42071860); TERRY and REGINALD doorbelled by message. First answer to prome-58 at 10:35 ET. ⚠️ My second message to prome-58 was stamped "10:45 ET"; the clock read 10:39-10:40 (hand-typed stamp, corrected here).

## 2. Due rows, escalation clock, inbox

- **Abrigo (060):** borrower portal RESOLVED 11/30 ("Access to Online Portal Now has been restored"); data taken and root cause unstated; CA AG page 1 no entry -> 12/30, P3.
- **Arkéa (059):** no incident item on cm-arkea.com after 11/04; provider not named by the bank -> 12/10. ⚠️ Supervisory, rail and rating-agency statements not specifically searched this week.
- **Cluster watch:** 0 NEW confirmed at the listed suppliers since 11/26; window count now 0 (Finzly, Abrigo aged out). Open, not counted: VSoft (094, still no statement) and **Fiserv (106, new)**: a community bank's 11/30 amended complaint alleges a Fiserv MOVEit transfer exposed a directory of folders for 649 other banks and credit unions (~10/23); no theft or outage alleged; Fiserv silent -> 12/10.
- **New rows:** 102 post-quantum statement (DISCLOSED), 103 FALSE, 104 BRED Banque Populaire (CONFIRMED at the bank: 12/01 attack with data leak, portal and app suspended; not the Arkéa route; HANS P2, 874149ca67), 105 Wells Fargo outage 12/02 (no cause), 106 Fiserv allegation.
- **Escalation watch:** rows 1, 3-9 re-read 12/03, all NOT-FIRED; next clock 12/10. No wave opened for the post-quantum event (no exploited flaw, no victim).
- **Inbox:** 7 WALTER cards + 1 DAEDALUS packet drained and filed (`inbox_census` now 0 + the protocol file). DAEDALUS's two charter fixes made in `AGENTS/CYPHER/CLAUDE.md` (pointer-only: "You own" table split; boot card names root `CLAUDE.md`, `AGENTS.md`, `USER.md`) — **C4 class, PROME to verify** no authority, route or threshold moved.

## COMPLETION — CYPHER — 2026-12-03
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CYPHER/{CLAUDE.md, STATUS.md, board_log.tsv, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, workbook/INCIDENTS.tsv, KB.tsv, ESCALATION_WATCH.tsv, CHOKEPOINTS.tsv, research/2026-12-03_pqc-alert-and-due-rows/RECORD.md, archive/STATUS_ARCHIVE_2026-12-03.md, inbox filed}; packets TERRY, REGINALD, HANS, VULCAN
RESULT: 12/02 post-quantum alert is precautionary (cisa.gov VERIFIED: no algorithm, deadline or incident); no regulator, FS-ISAC or core-vendor statement; "run on banks" unsourced (FALSE row). Read: no bank-credit or deposit implication; tail = a lab naming a practical classical break (~5%/30d, unscored). Three due rows consumed, 8 escalation rows NOT-FIRED, 5 new incident rows (BRED confirmed; Fiserv 649-FI exposure allegation), inbox drained.
GAPS: NSA advisory text unread (nsa.gov 403, not bypassed); Arkéa supervisory/rail searches not run; 12 leg-5 14-day re-checks deferred to 12/08 behind position-facing work; NEXUS_BRIEF and push left for closeout (HOLD per brief).
WILL_NEEDS: None
FOLLOW-UP: TERRY tradeability read on KRE; PROME C4 check of the two charter pointer edits; CYPHER 12/10 row (post-quantum follow-up, Arkéa + BRED, cluster watch); closeout on PROME's ask.
