# CYPHER record, Friday 2026-12-11: wire follow-up, FSOC readout, state systems, Principal day 9, inbox drain

**Session:** PROME prome-5b one-touch wake (DOCKET L1360, class C6), launched about 11:11 ET; boot.py 11:12 ET (REVIEW, rc 1); corrections check rc 0. Runtime Claude Code, Opus 5.5; WebSearch, curl, SEC through `scripts/sec_contact.py`; one `web-fetch` helper (two pages). $0.
**Boot reads (bounded reader, all to eof):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/CYPHER/CLAUDE.md` 5.
**Basis labels:** `[P]` read at a primary by CYPHER this session · `[R]` relayed (secondary, search summary or an unread primary) · `[I]` CYPHER's inference. UTC times are as the source printed them; ET = UTC-5.

---

## 1. Wire disruptions at Choice Financial Group and Customers Bank (CYB-INC-119), day 4

### 1.1 Read at source, 2026-12-11 about 16:13-16:15Z (11:13-11:15 ET)

| # | Fact | Source | Basis |
|---|---|---|---|
| 1 | Mercury incident still "identified" (not resolved). Update 2026-12-11 15:59Z (the 11:00 ET update): outgoing domestic wires "processed most of the backlog ... including those submitted before 6 PM ET on December 10"; new outgoing wires still manual, first in first out; incoming wires "worked through most of the backlog and expect to clear the remainder today"; check payments from 12/08 sent for printing, 12/09 onward still processing; **"Wire drawdowns for today, December 11, can't be processed while our partners' systems are down. Any drawdown request that reaches Choice during the disruption will be rejected"**. ACH unaffected. No cause or vendor named. Next update "by 3pm ET Dec. 11th" | status.mercury.com `/api/v2/incidents.json` | [P] |
| 2 | Kraken "US Dollar (USD) - Domestic Funding Delays via Customers Bank": **resolved 2026-12-11 14:14Z** (opened 12/09 18:03Z; about 44 hours) | status.kraken.com `/api/v2/incidents.json` | [P] |
| 3 | Bullish USD wire delays: **resolved 2026-12-11 14:54Z** ("Transactions are now processing normally"; opened 12/09 15:56Z) | status.bullish.com `/api/v2/incidents.json` | [P] |
| 4 | **New:** Coinbase (retail) "Degraded Performance - Wire Transfers and Direct Deposit", opened 2026-12-11 07:53 PST (10:53 ET), investigating; Coinbase Exchange "Degraded Performance - Wire Deposits and Withdrawals", opened 07:54 PST. No bank or cause named. The 12/08 Coinbase Exchange incident stays resolved (12/10 09:43 PST) | status.coinbase.com, status.exchange.coinbase.com `/api/v2/incidents.json` | [P]; link to 119 NOT established |
| 5 | **New, lead only:** Kraken "USD Wire Funding - Cross River Bank Account Setup Issues", 12/11 09:52Z, investigating: "Our banking partner, Cross River Bank, is currently experiencing issues preventing US retail clients from setting up USD wire deposits and withdrawals for the first time"; existing set-ups unaffected | status.kraken.com | [P] for the notice; link to 119 NOT established (a set-up issue, not a processing stop) |
| 6 | Fed: all 15 listed services and access channels "Normal Operations" (15 service icons plus the 3-icon legend = 18 alt tags: 16 Normal, 1 Issue, 1 Disruption, the last two being legend only); General Notifications "There are no notifications at this time" | app.frbservices.org/app/status/serviceStatus.do, 16:14Z | [P]. The 12/10 record said 16 services; today's count of rows is 15 (the 16th Normal tag is the legend) |
| 7 | Customers Bancorp: no 8-K since the 12/09 buyback 8-K (0001488813-26-000110, Item 8.01, no incident, read 12/10); latest filings two Form 4s of 12/07 | EDGAR submissions JSON (CIK 1488813), 16:13Z | [P] |
| 8 | Customers Bank website (news page and investor relations): no statement on wires, a third party or a security incident | customersbank.com/news/, /investor-relations/, 16:14Z | [P] absence |
| 9 | Finzly newsroom: no incident or outage statement | finzly.com/newsroom, 16:14Z | [P] absence |
| 10 | Prices 11:18 ET (vendor, intraday): CUBI $70.73 (-0.86%), COIN $99.23 (-1.35%), KRE $63.37 (-0.60%) | `FORGE/tools/market-data/fetch.py price` | [P] vendor |

### 1.2 Relayed, and what checking it found

| Claim | Where it came from | What CYPHER found |
|---|---|---|
| "Customers Bank's own statement describes a temporary disruption ... after a security incident involving a third-party payments provider"; "says its rails work" | Two WebSearch summaries 12/11, which cited tokenpost.com (73225) and wisevoter.com | **Not supported.** A `web-fetch` helper read both pages (HTTP 200): neither carries any sentence attributed to Customers Bank or a spokesperson; Customers appears only inside Coinbase's and Kraken's notices; wisevoter's piece is a rewrite of TokenPost. Customers' own pages carry nothing. SEARCH-NOT-FOUND at the cited pages and the bank's site; the summary manufactured an attribution |
| Ransomware at Finzly | cryptotimes.io (on the fleet stop list, not opened) and aggregators repeating it | No Finzly, bank, Fed or regulator statement; unconfirmed |
| Network operators suspended Finzly's access after fraud; Fed spokesperson "would respond later" | Jason Mikula, via search summaries | Fed status page shows no notice; no Fed statement found. Unconfirmed |
| Choice's processor may be portX, not Finzly | Mikula, still checking (search summary) | Unconfirmed; if true, the two banks' disruptions may not share a vendor at all |

### 1.3 Grade, by the band's own letter (VX-CYP-02)

The vector scores an **"Operator-confirmed outage at a US dollar payment or market-infrastructure operator: a bank or credit union ..."**. RED reads: **"Outage at a central payment system, CCP or Treasury-clearing participant, or multi-institution outage of one business day or more"**; ORANGE: **"Operator-confirmed outage of one business day or more at a single listed operator ..."**.

- Neither operator (Choice Financial Group, Customers Bank) has confirmed an outage. The confirmations are the banks' clients' (Mercury, Kraken, Bullish, Coinbase). No Fed or regulator statement; no Customers Bancorp incident 8-K. The one reported bank statement does not exist at the pages cited (1.2).
- **VX-CYP-02 HELD at 3 (YELLOW).** The facts reported by clients would meet the RED letter's duration and count; the vector's operator-confirmation condition is not met. Same hold as 12/10, now with one more check behind it.

### 1.4 State and reading

- Customers Bank side: restored at Kraken and Bullish on 12/11 morning (about 44 and 47 hours), after Coinbase Exchange on 12/10. Choice side: **day 4 and still down** at the 11:00 ET update, with Mercury saying its partners' systems "are down" and drawdowns rejected today. Cause still UNKNOWN at every primary.
- Coinbase's new wire incident (10:53 ET) is unexplained; it may be a third bank, a relapse at Customers, or unrelated. Logged in 119's Notes as a lead, no new row.
- Escalation rows 3 and 8: NOT-FIRED (no PHP2Shell tie). FL-CYP-04 and FL-CYP-22 unchanged (cause unknown; one shared vendor not established and now in question).

### 1.5 Forward view (material finding; TERRY, REGINALD, KREW, LIQUID, GIBBS packets)

- **Base case, about 70% (was 65% on 12/10):** Choice's wires fully restored by Fri 12/18; any stated cause is a vendor or connectivity problem; no customer funds reported lost; no Customers Bancorp incident 8-K. Why: the Customers side came back on its own in about two days with no bank statement, and Fedwire stayed normal throughout.
- **Alternative, about 20%:** Choice's disruption runs past 12/18, or a cause naming fraud or a compromise at the shared vendor is stated, or a third bank is named.
- **Tail, about 10%:** a loss large enough for an 8-K at Customers Bancorp, or a regulator action on the vendor.
- **What changes my mind:** a Fed, OCC, FDIC or North Dakota statement; a Customers Bancorp 8-K; Mercury or Coinbase naming a cause or a bank; a second bank's own funds taken.
- **Horizon:** through Fri 12/18. Unscored (no registered row); this is an outlook, not a prediction.

---

## 2. FSOC meeting of 12/10 (WAVE-2026-10 row 5; DOCKET L1360)

| Fact | Source | Basis |
|---|---|---|
| Treasury's FSOC council-meetings page lists "December 10, 2026 · Readout - 12/10/2026 · Public Session - 12/10/2026" | home.treasury.gov/policy-issues/.../fsoc/council-meetings, 16:14Z | [P] |
| Readout (dated 12/10): in executive session "the Council received an update from member agencies on their efforts to promote crisis preparedness. The update addressed Council member agencies' work on super intelligence initiatives, third-party risk management, cyber insurance, and a recent tabletop exercise." Also: Treasury market resilience, SEC on central clearing, Fed on eSLR, quarterly monitor ("the financial system continues to be resilient"); open session approved final nonbank-designation guidance (rescinding the 2023 framework) and the 2026 annual report | home.treasury.gov/system/files/261/FSOC_20261210_Readout.pdf (HTTP 200, 209,655 B, read 16:14Z) | [P] |

- **Row 5 test** ("FIRES on a statement that reports exploitation or compromise at regulated entities, sets a deadline, imposes a reporting/attestation duty, or demands exam evidence"): the readout reports no compromise, sets no deadline, imposes no duty. **NOT-FIRED, State_As_Of 2026-12-11.**
- The meeting date (12/10) is now confirmed at Treasury; Politico's single-source date was right. The cyber content is one clause: third-party risk management, cyber insurance and a tabletop exercise under crisis preparedness. Logged to KB-CYP-177; the catalyst row is retired (consumed).
- Not read: the 2026 annual report itself (approved 12/10; it may carry a cyber section) and the public-session webcast. Lead for the 12/17 pass.
- Context [R]: House Financial Services Democrats' 12/08 letter to FSOC asks for a summary of agency AI efforts by 12/22 (search summary, letter not opened).

---

## 3. State unemployment systems (CYB-INC-120), for LABOR

Read at source 2026-12-11 16:13Z (11:13 ET):

| State | Page says | Source | Basis |
|---|---|---|---|
| Maryland | BEACON "temporarily offline in response to a cybersecurity incident"; "Temporarily, the system will not accept new claims"; claimant phone line 8 a.m. to 4 p.m. weekdays | beacon.labor.maryland.gov (HTTP 200) | [P], unchanged from 12/10 |
| Kansas | KDOL: suspicious activity noticed Mon 12/07; public access to the UI benefits website disabled Tue 12/08; "The website remains unavailable to the public at the time of this release"; "we do not see any evidence that the system has been compromised"; plans to reopen "when we are certain that there is no risk"; "aware of similar cyber incidents occurring in other states"; in contact with US DOL | getkansasbenefits.gov (HTTP 403 carrying the agency notice) | [P], unchanged |
| New Jersey | "our online application portal is temporarily unavailable. **You can still certify for benefits online**"; new applications, reopenings and updates by phone, 7 days a week | myunemployment.nj.gov (HTTP 200) | [P]; the continued-claims distinction is new in this record |
| Wisconsin | "The UI Claimant Portal is currently down due to maintenance" | my.unemployment.wisconsin.gov (HTTP 403 carrying the notice) | [P], unchanged |

- None of the four has restored. Maryland and Kansas cannot take new claims online (Maryland states no new claims at all); New Jersey takes initial claims by phone only, continued claims online; Wisconsin's portal is down. WebSearch found no December restoration report for Maryland or Kansas (SEARCH-NOT-FOUND, 11:13 ET).
- LABOR P1 packet sent (counts and dates for the 12/17 claims card).

---

## 4. Principal Financial (CYB-INC-107), day 9

| Fact | Source | Basis |
|---|---|---|
| Page "Last updated: December 11, 2026": still "actively working to be able to process retirement account-related transactions"; investigation of "what information was involved" ongoing; no restoration date. New on this read: custody business running under continuity procedures with "ACH and wire transactions processing as scheduled"; pension and annuity payments going out "with automated ACH processing restored across all three systems"; payments needing paper checks delayed "due to our current inability to print and mail checks". Cause: "We do not have additional details to share about the nature of the activity at this time" | principal.com/service-update (HTTP 200, 16:15Z) | [P] |
| No 8-K at PFG (latest two Form 4s of 12/08; last 8-K 10/26 Item 2.02); none at ALL since 11/19 (Item 7.01) | EDGAR submissions JSON, 16:13Z | [P] |
| No ransomware or leak-site claim naming Principal found | WebSearch 11:15 ET | SEARCH-NOT-FOUND |
| PFG $92.48 (-5.74%) at 11:18 ET vs PRU -1.65%, MET -1.14%, LNC -2.36%, KIE -0.60%, SPY +0.75%. Since the 12/02 close ($109.03, WALTER's card): PFG -15.2% | `fetch.py price` 11:18 ET (intraday) | [P] vendor |

- **New:** the stock now shows a move of its own. Through 12/10 PFG tracked life peers (SHADE, WALTER); this morning it is down about 4 points more than the peers. Equity and insurer consequence are HENRY's and SHADE's; packets sent (SHADE P2, HENRY P2, TERRY P2). Culp v. Principal Life (WALTER's read of the complaint; RMD deadline 12/31 per IRS pages as WALTER quoted them) added to 107's Notes as WALTER's read; CYPHER did not re-read the complaint.
- SHADE's four facts (no PFG 8-K; no peer cyber 8-K; the broker-dealer's 24-hour continuity goal; Principal Bank offline, title only) are recorded in 107's Notes with SHADE's basis.

### 4b. Five Item 5.04 blackout 8-Ks (WALTER SIG-W-20261211-007, arrived about 11:21 ET during this session)

| Filer | Read by | Key words |
|---|---|---|
| American Express (acc 0000004962-26-000450) | CYPHER at EDGAR [P] | blackout from 12/04 "due to a temporary service disruption following a recent security incident at the Plan's third-party recordkeeper"; expected to continue "until the Plan's recordkeeper safely restores its systems"; recordkeeper not named; officers' window opens Feb 2, 2027 (WALTER) |
| Fidelity National Financial (acc 0001331875-26-000160) | CYPHER at EDGAR [P] | "Principal Financial Group, the Plan's recordkeeper ... had imposed a blackout period"; detected suspicious activity 12/02, systems taken down 12/03 |
| McCormick; First Community Bankshares (bank holding company, plan sponsor only); Casey's | WALTER at EDGAR | Principal named at McCormick and First Community; Casey's unnamed recordkeeper |

- These are the first disclosed downstream effects at listed companies. First Community Bankshares appears as a plan sponsor, not as a compromised bank: escalation row 3 does not fire. Amex's Feb 2 trading-window date is the sponsor's choice, not a Principal restore estimate; WALTER's inference that the outage runs "for weeks" is labelled as inference and CYPHER carries it that way.
- The count (5) is a floor from WALTER's four full-text queries.

---

## 5. Microsoft IIS flaw and the 12/09-12/10 KEV additions (card SIG-W-20261210-018)

| Fact | Source | Basis |
|---|---|---|
| CVE-2026-105519 (Microsoft Windows, "Improper Resolution of Path Equivalence"), dateAdded 2026-12-10, due 2026-12-13, ransomware use Unknown. Also 12/10: JetBrains TeamCity CVE-2026-136858, Fortinet FortiAnalyzer/FortiManager CVE-2026-147577 (due 12/13), Palo Alto PAN-OS signature verification CVE-2026-0342 (due 12/24). 12/09: .NET Framework CVE-2026-142748 (ransomware use **Known**), F5 BIG-IP APM CVE-2026-145717, Cisco Secure Email Gateway CVE-2026-131530, Linux kernel, WhatsApp, F5 AI Guardrails | CISA KEV JSON catalog v2026.12.10 (1,825 entries), pulled 16:14Z | [P] |
| MSRC's own blog wording ("Critical", "aware of active exploitation") | WALTER's card | [R] (MSRC page not read by CYPHER) |

- **Chokepoint match:** the perimeter-appliance class (CHK-32) gains three exploited flaws in two days (FortiAnalyzer/FortiManager, PAN-OS, BIG-IP APM) plus Cisco's mail gateway; IIS is a web server every Windows estate can run. None is a WAVE-2026-10 root CVE; no bank, vendor or victim is named. VX-CYP-06's bands are keyed to the wave root, so no score moves. CHK-32 Notes updated; KB-CYP-178 (`combo:supplier-route-to-banks`).
- Not established: whether IIS exploitation touches any bank or vendor (WALTER's open question stays open).

---

## 6. Other 12/11 items the row carries

| Item | Finding | Basis | Row |
|---|---|---|---|
| Standard Chartered (108) | Services "largely restored" per a spokesperson to Bloomberg 12/08; bank frames the shutdown as precautionary security work; no cause or shared provider stated | [R] search summary | 108 Notes; stays CONFIRMED (outage) |
| LG Energy Solution (109) | 13 of 15 plants restarted per company release (KJD); last two "after safety inspections", no date; LG CNS VDI intrusion not tied publicly to LGES; no leak confirmed | [R] search summary | 109 Notes |
| Avaloq (116) | Repository access detected 11/26; held public third-party software, compiled packages, retired material; company: no source code or client data, independent specialist says no component altered; entry route and dwell time not disclosed; no bank named | [R] finews.com, netzwoche.ch via search | 116 Notes |
| NHN Cloud (118) | Company has not named the CVE. NVIDIA published a Linux GPU driver bulletin 12/07 (CVE-2026-65152, 8.8 per a secnews.gr report) without linking it to NHN; not in KEV v2026.12.10 | [R] search; [P] KEV absence | 118 Notes; identifier still UNKNOWN |
| Allstate (099) | CEO (internal podcast, per press) called the 11/23 shutdown intentional, part of resilience plans; threat unnamed; no 8-K | [R]; [P] EDGAR | 099 Notes |
| Columbus McKinnon 8-K 8.01 (12/10, leg 9) | Detected 12/03 unauthorized access; files and data with commercially sensitive information exfiltrated; operations and orders not affected; not reasonably likely material | [P] EDGAR 0001005229-26-000075 | New CYB-INC-126 (non-financial issuer, CYPHER-checked) |
| 14-day re-checks due (005, 019) | 005: no December statement linking the Japan incidents (SEARCH-NOT-FOUND); 019: no December report of a loss from third-party AI agents (SEARCH-NOT-FOUND). Third consecutive no-change re-check each | [R] search | **RECHECK-STOP notes applied** to both (§7) |
| Not reached | SHIFTS (110), Greece (113), Transnet (114), Air Force Cloud One (096), HashiCorp primary (124), Hargreaves Lansdown lead, n0n (081), Equinor (080) | — | Re-dated to 12/17 |

---

## 7. DAEDALUS stop-note packet (2026-12-09)

- Built 12/10 (8231c29487): token, Notes form, leg-5 alert and listing, charter sentence, INCIDENTS header, T1-T3. Steps 1-4 and 6 done (12/10 memo named the commit). Step 5 (which rows get a note) was open: **today CYPHER applied the first two stop notes**, CYB-INC-005 and CYB-INC-019, each after three consecutive no-change re-checks (11/06, 11/26, 12/11), no named source that could confirm or refute in the desk's channel, and not refuted. Neither has a live money channel.
- **Open, found today:** `scripts/test_boot.py` fails 7 of 39 drills (clean-case drills expect rc 0 and get rc 1). Cause: the drill copy's leg 1 runs the fleet `ledger_staleness` check against the real desk, which today reports `PREDICTIONS.tsv` 36 days behind STATUS. That is a test-isolation defect present since the drills were written (it shows whenever a real ledger is stale), not a stop-note defect. Real-world fix this session: `PREDICTIONS.tsv` given a real data refresh (CYP-08 interim count, §8). The isolation defect itself is NOT fixed: carried as a GAP and a follow-up (a drill should not inherit the live ledger's staleness).

---

## 8. Predictions (data refresh, no re-mark)

- **CYP-08** (KEV additions dateAdded 11/06-12/28 ≥ 50 = HIT, priced 45% on HIT, desk's contrarian lean MISS): live catalog v2026.12.10 holds **57** entries dated 11/06-12/10 (42 in November, 15 in December), 35 of the 53 days. The HIT line is already crossed; only catalog removals before the 12/29-12/31 pull could undo it. Status stays OPEN (resolution is at the registered pull); the contrarian MISS lean is, on this count, wrong. No confidence re-mark written: the row resolves on its own instrument in 18 days.
- CYP-07 (named PHP2Shell victim by 12/31): none named as of the 12/10 row-1 pass; no change today.
- CYP-01 interim count not taken: the EDGAR full-text query in boot.py's shape returned HTTP 500 once (not retried); an items-filtered query returned 2 Item 1.05 8-Ks filed 11/01-12/11 (IBOC 12/08, AGCO 12/07), which disagrees with boot leg 8's 13 over 08/13-12/11 only in window, not established as a count. Left for the 1/01-1/08 resolution search.

---

## 9. Inbox drain (whole inbox, every sender; census 2 top-level incl. PROTOCOL.md, 4 WALTER lane)

| Item | Disposition |
|---|---|
| SIG-W-20261210-018 (PRIORITY, ACTION) | acted: IIS KEV + 12/09-12/10 KEV cluster -> CHK-32 note, KB-CYP-178; Mercury -> 119; Finzly ransomware -> stays relayed; Principal -> 107 |
| SIG-W-20261211-001 (ROUTINE, ACTION) | acted: Mercury 11:00 ET update read at source; Finzly October context in 119/CHK-33; drawdown cancellations |
| SIG-W-20261211-002 (PRIORITY, ACTION) | acted: 107 updated with the 12/11 page (transactions, data-scope wording, custody, pensions, check printing); lawsuit via -003 |
| SIG-W-20261211-003 (ROUTINE, INFO) | logged: Culp complaint (WALTER's read) and RMD rules into 107 Notes; no new ask |
| SHADE 2026-12-10 principal-day8 packet (P3 info) | logged: four facts into 107 Notes |
| `inbox/PROTOCOL.md` | standing protocol file, not a packet |

---

## 10. Packets sent (carve-out ①)

| To | What | Priority |
|---|---|---|
| LABOR | Four state UI portals still down 12/11 11:13 ET; Maryland no new claims; NJ continued claims online, initial by phone; Kansas site off since 12/08 | P1 |
| REGINALD, LIQUID, GIBBS | 119 day 4: Customers side restored at Kraken and Bullish; Choice still down; new Coinbase wire incident; no bank, Fed or regulator statement; VX-02 held; the "Customers Bank statement" is not at its cited pages | P1 (cluster watch) |
| TERRY, KREW | Four-part line on 119 (and the PFG move, TERRY only) | P2 |
| SHADE, HENRY | PFG's own move 12/11 (-5.74% vs peers -0.6% to -2.4% at 11:18 ET); Principal's 12/11 page | P2 |

---

## 11. Gaps

- `test_boot.py` drill isolation defect (§7), not fixed.
- CYP-01 interim count not taken (EDGAR 500).
- FSOC 2026 annual report and webcast not read.
- MSRC blog not read by CYPHER (WALTER's quote stands).
- Items in §6 "Not reached".
- No new site stop this session: every host answered (two 403s carried the agencies' own notices, as on 12/10).

---

## 12. Late arrivals during the session (drained)

| Item | Disposition |
|---|---|
| WALTER SIG-W-20261211-006 (ROUTINE, INFO; rows 18-19 for CYPHER) | logged: FSOC titles already covered (§2); Australia cyber reassurance title only, board_log note; row 10 Missouri UI claims resume (KMOV title, LABOR's row) into 120 Notes, not confirmed by CYPHER's search |
| LIQUID 2026-12-11 packet (wire delays vs plumbing) | logged into 119 Notes: nothing at LIQUID's aggregates; operational, not liquidity |
| Filing note | The first filing commit (9732ed01f7) named only destination paths; the deletion side was committed separately (85e1886808). No content lost; noted so a reader of the history is not misled |
