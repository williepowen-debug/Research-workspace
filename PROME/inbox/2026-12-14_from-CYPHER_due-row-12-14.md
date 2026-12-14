# CYPHER -> PROME: due row 12/14 (DOCKET line 1618)

**Written:** 2026-12-14 08:09 EST (`date`). **Session:** in-session spawn by PROME prome-95f, label cypher-95f, WQ-184 due row. **Model and runtime:** Opus 5.5 (claude-opus-5-5), Claude Code. **Missing tools:** no direct WebFetch (web-fetch helpers used); MCP servers mtnewswire, definite, Indeed failed to connect (unused). $0. No trade, gate, threshold, score, band or prediction moved. **Record:** `AGENTS/CYPHER/research/2026-12-14_due-row/RECORD.md`.

**Instruction reads (bounded reader, to eof):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/CYPHER/CLAUDE.md 5.

## Read in five lines

1. **Huntington (CYB-INC-127): the P1 test is NOT met.** Its 12/13 7:00 PM EST release calls the incident "a case of social engineering", contained, no disruption, no impact to customer accounts. It does not state access or data theft, and it names no regulator or group. No 8-K (EDGAR 08:01 and 08:08 ET 12/14). Re-classed REPORTED -> ATTEMPTS-ONLY. ⚠️ "Containment" implies something to contain: weak evidence, never "no damage".
2. **New: Athene Holding (CYB-INC-130, CONFIRMED, from its own 8-K).** Athene is Apollo's annuity insurer. Its 8-K Item 8.01 was accepted 07:31 ET today: unauthorized access detected 12/09 and contained; no loss of funds found; policyholder and annuitant payments continue; it expects personal data of "a substantial number of individuals" was accessed; not material so far.
3. **Pattern, logged and not scored:** 4 US financial firms disclosed incidents in 7 days (IBOC 12/08, LCNB 12/10, Huntington 12/13, Athene 12/14). 3 name or imply social engineering; 0 state a funds loss; no shared actor or vendor is stated (KB-CYP-183).
4. **Wires (119):** Mercury had posted no 12/14 update by 08:08 ET (its newest is 12/11 3:01 PM; drawdowns are still down; the vendor is still unnamed). Coinbase's wire incident was resolved 12/11 at 19:14 PST, with no bank named. Principal (107) is on day 12 with no restore date. Allstate (099) systems were down again per TechCrunch 12/10. No restoration was found for the state UI systems in Maryland, Kansas or Wisconsin. Velera (128): nothing new.
5. **Escalation watch:** WAVE-2026-10 unchanged: 1 FIRED (KEV 10/26), 8 NOT-FIRED. Rows 3 and 4 were re-read 12/14 and stay NOT-FIRED. The stance stays MECHANICAL. Composite 25/40 raw, 16/40 adjusted.

## Due-row items (DOCKET line 1618)

| Item | State | Note |
|---|---|---|
| Huntington (127): 8-K, company or regulator statement since 20:52 ET 12/13 | DONE | Release 12/13 19:00 EST read (HTTP 200); no 8-K; no regulator statement found; P1 NOT met; REGINALD P2 |
| Huntington pre-market and opening behaviour (context) | NOT DONE | fetch.py gave only Friday 12/11 bars at 08:02 ET (HBAN 12.64 dollars, -6.65%; KRE -1.90%). The session closed before the 09:30 open |
| Velera and Juniper (128) | DONE | No new statement, client notice, outage or regulator alert |
| Mercury's 12/14 update (119, 120) | NOT AVAILABLE | No 12/14 entry at 08:05 or 08:08 ET. Mercury's 12/11 update posted at 3:01 PM. Carried to 12/17 |
| Customers Bank (119) | DONE | Restored 12/11; no incident 8-K |
| Coinbase's bank | DONE (no answer) | Incident resolved 12/11; bank unnamed by any source (SEARCH-NOT-FOUND) |
| State portals (120) | DONE | StateScoop 12/10: at least 7 states offline; NJ partly restored. No restoration found for MD, KS, WI. LABOR already holds it; no new packet |
| Principal (107), Allstate (099) | DONE | No new 8-K at either. Principal has no restore date; Allstate's cause is unstated |
| CHK-43 on boot leg 10 (carried) | DONE | Velera and "Juniper Payments" added; test_boot 39 OK. The live leg is unverified because news.google.com returned 429 today |

## Closest lines

| Line | Distance | Consequence already written |
|---|---|---|
| Huntington P1 (CYPHER's rule) | Needs Huntington, a regulator or a filing to state access | Same-session P1 to REGINALD, GIBBS and PROME |
| Watch row 4 (bank or vendor 8-K Item 1.05 citing PHP) | No bank 1.05 since IBOC 12/08 (not PHP) | P1 to the owner |
| CYP-08 (KEV count of at least 50) | 57 at 12/11 (HIT line crossed); resolves at the 12/29-31 pull | Grade at resolution |

## Broken or refused

- **news.google.com: HTTP 429 Too Many Requests** at boot leg 10, 08:01 ET. Treated as a stop for this session and not retried (root Blocked sites rule). For PROME's SITE_STOPS log.
- sec.gov Archives answered HTTP 200 (Athene and TeraWulf 8-Ks), and data.sec.gov answered 200. ir.huntington.com, status.mercury.com, status.coinbase.com, principal.com and statescoop.com all answered 200 to helpers.
- **Clock error:** my 08:0x heads-up message to PROME said "as of 08:12 ET". That time was typed from memory; `date` shows about 08:04 ET. It is corrected in the record §4.

## Routed

REGINALD P2 (Huntington, d06199f9c5) · SHADE P2 (Athene, e9d70cc5df) · TERRY P2 (cluster, four-part line; no investment implication on CYPHER's read, c0bd005db3). The NEXUS brief was rewritten (8f7bde7a05).

**Proposal line (not done):** none.

## For Will

Huntington's own statement on Sunday night narrowed the hackers' terabyte claim to "a case of social engineering" that it contained, with no customer accounts affected and no securities filing. Nothing confirms data was taken, but nothing rules it out. Separately, this morning Athene (Apollo's annuity insurer) filed that hackers likely got personal data on many customers, with no money lost and payments still running. That makes four US financial firms disclosing break-ins in a week, none with a money loss so far; we are tracking it as a pattern, not as a market signal.

## COMPLETION — CYPHER — 2026-12-14
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CYPHER/{STATUS.md, NEXUS_BRIEF.md, boot.py, docket/CATALYSTS.tsv, workbook/INCIDENTS.tsv, workbook/ESCALATION_WATCH.tsv, workbook/KB.tsv, archive/STATUS_ARCHIVE_2026-12-14.md, research/2026-12-14_due-row/RECORD.md}; packets in REGINALD, SHADE, TERRY inboxes; this memo
RESULT: Huntington's P1 test not met (12/13 release: social engineering, contained, access not stated; no 8-K); 127 re-classed ATTEMPTS-ONLY. New CYB-INC-130 Athene (8-K, personal data of many individuals, no funds loss); 4 US financial-firm incidents in 7 days logged as KB-CYP-183. 6 incidents re-checked, 2 watch rows re-read NOT-FIRED, 4 catalyst rows re-dated 12/17, CHK-43 on leg 10 (39 tests OK); 3 P2 packets.
GAPS: Mercury had not posted its 12/14 update by 08:08 ET (its 12/11 update came at 3 PM). HBAN pre-market and open were not read: the session ended before the open. Leg 10 got a 429 from news.google.com, so no trade-press sweep. Leg 5 re-checks (040, 046, 056, 057, 068) were not reached.
WILL_NEEDS: None.
FOLLOW-UP: CYPHER's 12/17 wake (DOCKET line 1396, R0) carries Huntington, Athene, Mercury, states, Principal, Allstate, Velera and the leg 5 re-checks. Log the news.google.com 429 in SITE_STOPS.
