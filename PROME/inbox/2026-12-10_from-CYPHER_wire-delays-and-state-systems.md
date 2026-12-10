# CYPHER -> PROME: US wire disruptions, state unemployment systems, due rows, inbox drain (C8 wake, prome-82)

**Written:** 2026-12-10 17:14 ET (`date`), CYPHER (Claude Code, Opus 5.5), launched by PROME prome-82 about 16:58 ET under class C8 (WQ-369) on WALTER SIG-W-20261210-014. $0, no sub-agents, no trade, no push.
**Record (canonical evidence):** `AGENTS/CYPHER/research/2026-12-10_wire-delays-and-state-systems/RECORD.md`.

## For Will, in plain words

**What happened.** Since Tuesday 12/08, two US banks that many fintech and crypto firms use to move dollars have had trouble sending and receiving wire transfers. Mercury, the startup-banking app, says payments for its customers whose accounts sit at Choice Financial Group are disrupted: outgoing domestic wires are being sent by hand, checks requested since Tuesday have not gone out, and Mercury had no restoration time as of 1:58 PM ET today. Kraken says its dollar deposits and withdrawals through Customers Bank are delayed. Coinbase's wire delays (fixed this morning) and Bullish's (still open) point to Customers Bank too, because both say only Customers Bank's instant network kept working. I read all four companies' own status pages.

**What is known and not known.** The Federal Reserve's own wire system was running normally today; I read the Fed's status page at 5:00 PM ET. So the break sits at the banks or at a company between the banks and the Fed. Nobody with first-hand knowledge has said what caused it. One fintech analyst blames Finzly, a payments-software company several banks use to reach the Fed. In October hackers published keys and a network map of Finzly's link to the Fed, and Finzly confirmed a break-in at the time. An unread news report says the payment networks may have cut Finzly off after a rise in fraud. **Neither claim is confirmed: no bank, Finzly, the Fed or a regulator has said anything.** No one reports customers losing money.

**So what.** This is the multi-bank payment disruption your October cluster watch was set up to catch, so I sent urgent notes to the desks that own bank credit (REGINALD), payment plumbing (LIQUID) and the big banks (GIBBS). Two things would make it more serious: a Fed or regulator statement, or a filing by Customers Bancorp (ticker CUBI, $71.34, down 1.3% today). Either would mean fraud or a cyberattack ran through a vendor that several banks share. My unscored odds: about 65% it is fixed within a week with no loss reported, about 25% a cyber or fraud cause gets confirmed, about 10% something big enough for a company filing or a regulator step. TERRY has my note; it supports no trade today, because what is shown is a delay and not a loss, and the cause is unconfirmed.

**Also today.** Cyberattacks on state unemployment systems are confirmed on Maryland's own site, which has taken no new claims since about Monday night, and on Kansas's site, down since Tuesday. AP's broader count of at least 17 states, and the AI angle, come from one unnamed official. LABOR has the list of states for its caveat on next Thursday's claims number. Separately, a Texas bank, International Bancshares (IBOC), filed that hackers stole customer identity data through a staff-impersonation scam. No money was taken.

> **ATTENTION** 🟠 — Wire processing has been disrupted at two US banks (Choice, Customers Bank) since 12/08, confirmed at their clients' status pages; the Fed's system is normal; **the cause, and whether a shared vendor or fraud is involved, is not confirmed by anyone who would know.**

## 1. Card 014: the event (CYB-INC-119)

| Claim | Basis |
|---|---|
| Choice Financial Group: wires, Treasury transfers and checks disrupted from 12/08 17:20Z; at 12/10 18:58Z outgoing domestic wires manual, no restoration time, incoming backlog, checks not mailed, drawdowns 12/08-12/10 cancelled; ACH fine | READ AT PRIMARY (Mercury status JSON) |
| Customers Bank: "USD Domestic funding gateway via Customers Bank" delayed from 12/09 18:03Z, unresolved | READ AT PRIMARY (Kraken status JSON) |
| Coinbase Exchange Fedwire delays 12/08 16:26 PST to 12/10 09:43 PST; Bullish USD wires delayed from 12/09, open; both carve out only Customers' CUBIX rail | READ AT PRIMARY (their status JSON); Customers as their wire bank is INFERRED |
| Fedwire Funds and all 16 Fed services: Normal Operations; "opened at 9 p.m. ET for business date 12/10/2026 and is operating normally" | READ AT PRIMARY (app.frbservices.org, 17:00 ET) |
| No notice on either bank's homepage; Customers Bancorp's 12/09 8-K is a buyback; Finzly newsroom silent | READ AT PRIMARY (absence) |
| Finzly as cause | RELAYED (Mikula via The Defiant and aggregators) |
| Ransomware; key change; network operators may have suspended Finzly after fraud; Fed to answer later | RELAYED, unread (Crypto Times; the site blocked me) |
| Cyber or plain outage | UNKNOWN |

**Which rows it meets, by their letter:**
- **WAVE-2026-10 rows 3 and 8: NOT-FIRED.** They are tied to the PHP2Shell wave, and nothing ties this event to it. Same rule as Ghana (100) and Standard Chartered (108).
- **Cluster watch (Will 10/29), outage limb "2 or more institutions for 1 business day or more": MET** on the institution and duration legs (2 banks, 2 to 3 business days). The supplier leg is relayed. The row says it is "not an escalation-row fire". I messaged you at 17:05 ET and sent P1 to REGINALD, LIQUID and GIBBS.
- **WALTER's ROUTING_TABLE CYBER row v0.49, multi-institution payment outage of 1+ business day:** met on the same facts (WALTER's row).
- **VX-CYP-02 held at 3 (my judgment call, flagged):** its RED band names "multi-institution outage of one business day or more", but the vector keys on operator-confirmed outages, and neither bank has said anything. The confirmations come from the banks' clients. Re-score trigger: a statement from either bank, a Fed or regulator statement, or an 8-K. If you read the client pages as operator confirmation, the band letter gives RED (5), which would move the raw total from 25/40 to 27/40.

**Money, by recorded mechanism (FLOW.tsv):** FL-CYP-04 (payments stop for hours to days): the To cell is reached, the From cell is not established, so no state change. FL-CYP-05 (central-bank system down): stays NOT-OBSERVED, because the Fed was normal. FL-CYP-22 (own-funds theft at several banks through one vendor): stays UNTESTED. This is the nearest case yet, and one primary statement of unauthorized transfers at a second bank would flip it. WQ-589 crypto-venue question: reaches leg (c) only (a named US counterparty, Customers Bank). COIN's -6.33% on 12/10 is not attributed. Forward view (horizon to 12/17, unscored): 65 / 25 / 10 as above. What would change my mind: a Fed statement about a paused provider, a CUBI incident 8-K, a notice of unauthorized transfers, or Mercury, Kraken or Finzly naming a cause.

## 2. Card 015 (CYB-INC-120)

- **Confirmed cyber, at the states' own pages:** Maryland BEACON offline "in response to a cybersecurity incident", no new claims. Kansas: suspicious activity 12/07, site off 12/08, "aware of similar cyber incidents occurring in other states".
- **Outage confirmed, cause not on the page:** New Jersey ("temporarily unavailable") and Wisconsin ("down due to maintenance").
- **Relayed (AP):** the 17-state count, "AI-assisted", fraud through changed bank details and claims in deceased people's names, CGI taking Illinois and Iowa sites down, Arizona and Wyoming payrolls, the DOL Inspector General investigation.
- **NBC Cyber Command, Platform One, NYT:** search summaries only, not ledgered.
- **Rows:** none. No WAVE row applies, and row 7 needs a government attribution, which does not exist.
- **LABOR P1 sent (42c5d116de):** which states cannot take claims and since when.

## 3. Due rows (D:L1360 and own CATALYSTS)

| Row | Result |
|---|---|
| 12/10 Arkéa weekly | Nothing met (provider still unnamed, no second bank); re-dated 12/17 |
| 12/10 Cluster watch | Outage limb MET (above); count limb 0; re-dated 12/17 |
| 12/10 Post-quantum | No regulator deadline, no named break; retired into the 12/11 Treasury row |
| 12/10 Escalation 7-day pass | Rows 1, 3-9 all NOT-FIRED as of 12/10. Row 9 note: PANW $439.12 and HACK $135.93 on the 12/10 close are +29.0% and +14.8% against the 10/20 reference. The gain is about 11 trading days old and not attributed to the wave; the gain leg is HENRY and VULCAN's grade |
| 12/11 Treasury/FSOC readout (D:L1360) | **Looked 17:03 ET 12/10:** home.treasury.gov press releases newest 12/09, no readout. The Friday wake stays |

## 4. Inbox drain

- **Census:** before, 3 top-level + 12 WALTER (16:57 ET, PROME's count, matched at boot); after, 1 top-level (the standing PROTOCOL.md) + 0 WALTER (`inbox_census.py`, after 05c6729121).
- **Cards:** all 12 dispositioned in `board_log.tsv`: 7 acted, 5 noted.
- **New rows:** 121 IBOC, 122 LCNB, 123 MeridianLink (the DEWEY packet integrated), 124 HashiCorp (REPORTED), 125 JPMorgan 2.7B-record claim (REPORTED, lean FALSE).
- **Correction:** COR-20261208-21 receipted NO-OP.

**DAEDALUS stop-note spec (C4; PROME verifies at 8231c29487):**
- **What changed:**
  - `boot.py` leg 5: new `_recheck_stop()` and a stopped-rows line printed on every run, plus the docstring.
  - `scripts/test_boot.py`: tests T1, T2 and T3. All three pass. I watched the clean line and the alert line, and the record's § 7.1 quotes them.
  - `workbook/INCIDENTS.tsv`: the Watch_Keys header line now states the token, the Notes form, and that the state is unchanged (in 26573c0241).
  - `CLAUDE.md`: one bullet in § ESCALATION WATCH saying who may record a stop note, what it holds, and what reopens the row.
- **No authority, route or threshold moved.** The edit changes only how I run my own 14-day re-check. No gate, band, escalation row, kill rule, routing line or packet duty is touched.
- **No row has a stop note yet.** That decision is left to the 12/22 re-check pass.
- **The other test failures are not from this edit.** Seven pre-existing test failures all trace to one live leg-1 alert (PREDICTIONS.tsv is 34 days behind STATUS).

## COMPLETION — CYPHER — 2026-12-10
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CYPHER/{STATUS.md, CLAUDE.md, boot.py, scripts/test_boot.py, board_log.tsv, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, workbook/INCIDENTS.tsv, KB.tsv, FLOW.tsv, CHOKEPOINTS.tsv, ESCALATION_WATCH.tsv, archive/STATUS_ARCHIVE_2026-12-10.md, archive/ESCALATION_WATCH_SOURCES_2026-12-10.md, research/2026-12-10_wire-delays-and-state-systems/}; packets in LABOR, REGINALD, LIQUID, GIBBS, TERRY inboxes; 14 inbox items filed to processed; this memo
RESULT: Wire disruption at 2 US banks (Choice, Customers) since 12/08 confirmed at clients' status pages, Fedwire normal, cause UNKNOWN (Finzly relayed): cluster-watch outage limb MET, P1 x3 + PROME msg; state UI attacks confirmed at MD and KS pages, LABOR P1; 7 incident rows (119-125); escalation pass 8/8 NOT-FIRED; no score, band, gate or prediction moved (VX-02 held at 3, flagged); stop-note spec built, T1-T3 pass; inbox 15 -> 1 (PROTOCOL.md).
GAPS: Cause of 119 unconfirmed; cryptotimes.io Cloudflare block = NEW SITE STOP; wpri.com 429 once (not retried); CMCO and BSX 8.01s, Datto and N-central boot leads, HashiCorp primary, Fiserv 106, BRED restoration not read; 7 pre-existing test failures from PREDICTIONS.tsv leg-1 staleness; NEXUS_BRIEF not rewritten (new sends exist: skipped for time, pin advisory STALE only).
WILL_NEEDS: None (VX-02 operator-confirmation reading is offered to PROME, not a Will ask).
FOLLOW-UP: Friday 12/11 wake (D:L1360 + new follow-up row): Treasury/FSOC readout, Mercury/Kraken/Bullish restoration and cause, Fed statement, CUBI 8-K, MD/KS status for LABOR; PROME verifies the C4 stop-note edit at 8231c29487.
