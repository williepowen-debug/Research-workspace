# CYPHER due-row session, Monday 2026-12-14 (DOCKET line 1618)

**Written:** 2026-12-14 08:05 EST (`date` at write). **Session:** PROME prome-95f in-session desk spawn, label cypher-95f; WQ-184 due row. Runtime Claude Code, model Opus 5.5 (claude-opus-5-5). $0. No direct WebFetch in this runtime; fetches went through `web-fetch` helpers (each HTTP outcome below). Brief: `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md`.

## 1. Boot

| Step | Result |
|---|---|
| Instruction reads (bounded reader, to eof) | root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/CYPHER/CLAUDE.md 5 |
| git pull | SKIPPED: brief §2.1 (shared tree; PROME fetched 07:56 ET, 0 behind) |
| boot.py (08:01 ET) | REVIEW. Leg 3: four 12/14 catalyst rows due. Leg 5: five REPORTED rows >14 days (040, 046, 056, 057, 068), not reached today (carried to 12/17). Leg 8: IBOC, AGCO (both already ledgered, 121, 111). Leg 9: TeraWulf and Athene (new today, read below), RadNet (129), LCNB (122), Columbus McKinnon (126), BSX (read 12/13, divestiture). **Leg 10 FAILED: news.google.com HTTP 429 Too Many Requests**: a refusal, so the site is a stop for this session (root Blocked sites rule); not retried. |
| corrections_boot_check | rc 0, PASS (0 unreceipted NAMED rows) |
| Inbox | top level PROTOCOL.md only; WALTER/ lane 0 (inbox_census.py). Nothing to drain. |

## 2. EDGAR, submissions JSON (data.sec.gov, SEC contact string from the local setting), read 08:01 ET

| Issuer | Newest filing | Reading |
|---|---|---|
| Huntington Bancshares (CIK 49196) | Form 4, 2026-12-08 | **No 8-K** (VERIFIED at the submissions JSON) |
| Customers Bancorp (1488813) | 8-K 8.01/9.01 12/09 (buyback, read 12/13) | No incident 8-K |
| Principal Financial (1126328) | two 8-K 8.01 on 12/11 (incident 21:56Z, read 12/11; credit facility and CP 22:21Z, read 12/13) | Nothing new |
| Allstate (899051) | Form 4 12/10; last 8-K 11/19 Item 7.01 (pre-outage) | No incident 8-K |
| Coinbase (1679788) | Form 3 12/01; 8-K 5.02 11/30 | Nothing on wires |
| **Athene Holding (1527469)** | **8-K Item 8.01, accepted 2026-12-14T12:31:02Z (07:31 ET), 0001527469-26-000095** | **New incident, read at sec.gov Archives, HTTP 200** (§3) |
| TeraWulf (1083301) | 8-K 7.01/8.01/9.01 12/14 07:25 ET | Item 8.01 is a 5.25B dollar senior secured notes offering (Raylan Finance); cyber term is risk-factor boilerplate. **Not an incident** (leg 9 false positive) |

## 3. Athene Holding, new CYB-INC-130 (PRIMARY-VERIFIED, 8-K read)

Quoted from the 8-K Item 8.01: "On December 9, 2026, the Company detected unauthorized activity on certain of its information technology systems." It took "certain systems offline as a precautionary measure"; business "continues to operate, make policyholder and annuitant payments, accept and process applications, and pay commissions, substantially all in the ordinary course"; "has not found any evidence that the incident has resulted in any loss of Company or customer funds"; "implemented enhanced verification procedures for requests for information or system access"; "believes that the unauthorized access has been contained"; retained external experts, "reported the activity to law enforcement and notified relevant regulatory agencies"; "anticipates that the incident has resulted in unauthorized access by the threat actor to personal information relating to a substantial number of individuals"; not material so far, no conclusion it is reasonably likely to be. The CEO (Grant Kvalheim) says "Agentic artificial intelligence is changing the cybersecurity landscape" and that attacks "can now move with unprecedented speed and scale" (**a company claim, not a measurement**). The filing opens by citing "an increasing level of cyber-related incidents" across banking, insurance and their service providers "over the past few months".

- Class DATA-THEFT (personal information, company's own expectation). Off-wave (no PHP or product named). Not a bank, so watch rows 3 and 4 do not apply; not Item 1.05.
- **INFERRED, not stated:** "enhanced verification procedures for requests for information or system access" is the help-desk and identity-verification fix that usually follows social engineering. The filing does not name the method.
- Context: Apollo (Athene's parent) disclosed a separate social-engineering breach of cloud platforms in July 2026 (search summaries of TechCrunch 8/21 and others; SECONDARY, not re-read). No link between the two is stated.
- News search 08:0x ET: no press coverage yet beyond the filing (SEARCH-NOT-FOUND).
- APO 110.85 dollars, -1.24% on the 12/11 close (fetch.py, vendor, stale tag; Monday pre-open, no live print). Athene's listed preferreds not pulled.
- Consequence: SHADE (insurer; Athene is on SHADE's watch), with BROCK context (insurer wrapper of private credit) through SHADE; HENRY for APO equity. Packet SHADE P2 (no insured-loss figure, so not the P1 line).

## 4. Huntington, CYB-INC-127: company statement 12/13, P1 test NOT met

- **Huntington press release, 12/13/2026 7:00 PM EST** (ir.huntington.com release 1037, helper read HTTP 200; quotes limited by the helper): investigating "with third-party experts"; the investigation is focused on "a case of social engineering"; took "immediate containment measures"; "no disruption to our systems and operations related to this incident and no impacts to customer accounts"; investigation ongoing. It does **not** state unauthorized access, data theft, a regulator, law enforcement, a vendor or a group.
- EDGAR 08:01 ET: no 8-K (§2).
- Class action filed 12/11 in S.D. Ohio by plaintiff firms (search summary of hallattorneys.com; SECONDARY, not read).
- Price: HBAN 12.64 dollars, -6.65% on 12/11 on 117.4M shares (fetch.py vendor close, as on 12/11); one search summary says "closed down nearly 3%": **conflict, vendor close carried, summary not**. KRE 62.54 dollars, -1.90% 12/11. Pre-market and opening behaviour NOT available from fetch.py at 08:02 ET (Friday bars, stale tag); not read.
- **Re-class: Event_State REPORTED -> ATTEMPTS-ONLY** (header enum: "attempts confirmed, no successful compromise confirmed"). The company now confirms an incident (social engineering) that needed containment; success, access and data theft are not stated; the group's 1 TB / 927,000-file claim stays CLAIMED. ⚠️ ATTEMPTS-ONLY is weak evidence, never "no damage": "containment measures" implies something to contain (INFERRED).
- **P1 test (DOCKET 1618; CYPHER's own rule): Huntington, a regulator or a filing confirms access -> NOT MET.** Watch row 3 NOT-FIRED (not a wave vector, as IBOC and LCNB); row 4 NOT-FIRED (no 8-K). REGINALD P2 update (GIBBS informed via REGINALD, HBAN outside GIBBS's 16).
- PROME told by message about 08:04 ET (the message's own "08:12 ET" was typed from narrative, not `date`: wrong by about 8 minutes; corrected here).

## 5. The social-engineering cluster at US financial firms (combination watch)

| Date | Firm | Primary | Method stated |
|---|---|---|---|
| 12/08 | International Bancshares (121) | 8-K 1.05 | social engineering, data extortion |
| 12/10 | LCNB (122) | 8-K 8.01 | employee computer, files |
| 12/13 | Huntington (127) | press release | "a case of social engineering", contained |
| 12/14 (detected 12/09) | Athene (130) | 8-K 8.01 | not stated; enhanced verification for access requests (INFERRED social engineering) |

Four US financial firms disclosed intrusions or incidents in seven days, three naming or implying social engineering; **no funds loss stated by any**. Logged as a combination theme (KB-CYP-183). It moves no score, band or row: no shared actor, vendor or vector is stated, so the four are NOT counted as one wave and NOT as four independent confirmations of anything.

## 6. Other due items

| Item | Reading (12/14, ET) | State |
|---|---|---|
| Mercury / Choice (119) | Status page (helper, HTTP 200) newest entry Fri 12/11 3:01 PM, Monitoring, "Ongoing for 5 days"; drawdowns unavailable; next update promised 12/14; **no 12/14 entry at about 08:05 ET** | Owed: re-check at the end of this session (§8) |
| Customers Bank (119) | restored 12/11 (as 12/11 record); CUBI no incident 8-K | unchanged |
| Coinbase wires (119) | status.coinbase.com incident "Degraded Performance - Wire Transfers and Direct Deposit" **Resolved 12/11 19:14 PST** (helper, HTTP 200); no bank or vendor named. Coinbase's bank remains UNKNOWN (Cross River is the SWIFT intermediary in Coinbase's help pages; no source ties it to this incident) | DONE: resolved; bank SEARCH-NOT-FOUND |
| State UI systems (120) | StateScoop 12/10 (helper, HTTP 200): at least 7 offline (Kansas, Missouri, New Jersey, Pennsylvania, Wisconsin, Texas, Maryland; KS, PA, WI not confirmed cyber); NJ adjudication restored 12/9, 112 people's data compromised, "no bank account information was exposed"; no vendor, attacker or federal statement; "leveraged by AI" is commentary, unsourced. Search: no restoration found for MD, KS, WI through 12/13 (SEARCH-NOT-FOUND) | unchanged; LABOR holds it |
| Principal (107) | principal.com homepage (helper, HTTP 200), undated: "continue to make progress in restoring services... including processing insurance claims and payments"; no restore date; latest dated update in press is 12/11 (search). No new 8-K | unchanged, day 12 |
| Allstate (099) | TechCrunch 12/10 (search summary): website and many internal systems down again, eAgent down; CEO called the 11/23 shutdown intentional; no 8-K (EDGAR 08:01) | REPORTED, cause unstated |
| Velera (128) | No new statement; Credit Union Daily and Skylance repeat American Banker (search); no client notice, outage or regulator alert found | REPORTED, unchanged |
| CHK-43 on boot leg 10 | **DONE**: 'Velera' and '"Juniper Payments"' added to BANK_VENDORS; scripts/test_boot.py 39 tests OK. Live leg not run (news.google.com stop today) | IMPLEMENTED · TESTED; live run UNVERIFIED |

## 7. Not done today, carried

- Leg 5 re-checks 040, 046, 056, 057, 068 (last 11/29): to 12/17.
- Leg 10 bank-vendor news (429): no hand search of American Banker, Banking Dive, CU Times beyond the items above.
- Athene: AG notices (Maine, California), APO and ATH preferred reaction at the open.

## 8. End-of-session re-check

Run 2026-12-14 08:08 EST (`date`):
- Mercury incident page (helper, HTTP 200): newest entry still Fri 12/11 3:01 PM, status Monitoring ("Partial outage"), drawdowns unavailable; **no 12/14 entry**; cause still only "an issue with one of Choice's payment vendors", vendor unnamed. Mercury's 12/14 update is therefore NOT read today: carried to 12/17 (it posted its 12/11 update at 3:01 PM; a same-day afternoon update would land after this one-touch session).
- EDGAR submissions (08:08 ET): Huntington, Customers, Principal, Allstate unchanged (no new 8-K); Athene newest still the 12/14 8.01.
