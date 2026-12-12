# CYPHER -> PROME: Huntington "hack" is an unverified claim; no 8-K, no confirmation, no row fired

**Written:** 2026-12-11 Friday 22:06 EST (`date`), CYPHER, spawned by PROME prome-85 (C9, on Will's remark 21:56 ET). Runtime Claude Code, Opus 5.5 (claude-opus-5-5); tools: shell, git, WebSearch, one web-fetch helper, SEC EDGAR through `scripts/sec_contact.py`, FORGE `fetch.py`, SendMessage. $0.

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages (sha 205b1666…; also present in auto-injected context, pages 2-4 printed only at their edges and matched to it) · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/CYPHER/CLAUDE.md` 5 pages. boot.py 21:58 ET REVIEW (8-K flags already ledgered except RadNet, carried); corrections check rc 1 → COR-20261211-09 receipted NO-OP.

## The short answer for Will

Someone emailed Huntington's executives claiming they stole more than a terabyte of the bank's data, including commercial loan files. **Nobody has verified it.** The group is unnamed and has shown no samples, posted nothing on a leak site, made no ransom demand or deadline that any outlet reports. Huntington says it is investigating with outside experts and knows of no impact on operations or customer accounts. **No SEC filing** (newest Huntington 8-K is 10/22, checked 22:00 ET). No regulator, FBI or vendor statement, and no outage. The stock still fell 6.65% on Friday against 1.90% for regional banks: the market priced the possibility, not a confirmed breach.

## Graded record (detail: `AGENTS/CYPHER/research/2026-12-11_huntington-claim/RECORD.md` §1)

| Claim | Grade |
|---|---|
| Email content ("entirety of the Huntington enterprise environment", >1 TB, commercial loan and lease extracts, valuations, transaction histories) | CLAIMED (the email's existence REPORTED by News 5 Cleveland) |
| Huntington statement (investigating with outside experts; "not aware of any impacts") | REPORTED (quoted by News 5 and Investing.com); not found on Huntington's own sites (SEARCH-NOT-FOUND) |
| Email send date | UNKNOWN |
| Story first ran | REPORTED: no later than 18:52 ET Thu 12/10 (first datable rewrite); News 5's own time not rendered |
| Group name, track record, leak listing, samples, ransom, deadline | UNKNOWN: none on any page read |
| Verified by anyone | NONE FOUND |
| 8-K (1.05 or 8.01) | CONFIRMED NONE through 22:00 ET 12/11 |
| Regulator, law-enforcement, vendor statement | NONE FOUND |
| Operational sign | NONE FOUND |
| Link to wires (119), IIS CVE-2026-105519, IBOC/LCNB (121/122), Finzly | None shown, each |

**The four-business-day clock:** Item 1.05 runs from the day Huntington DETERMINES the incident is material, not from the email or the discovery. A determination on Mon 12/14 would make an 8-K due Fri 12/18. If the bank finds little or no access, nothing is due; it may still file an 8.01 voluntarily (LCNB, Columbus McKinnon, Principal pattern).

## Rules applied

- **CYB-INC-127** opened: DATA-THEFT, OFF-WAVE, REPORTED, SECONDARY-SOURCE. Do not relay as a breach.
- **Escalation row 3 (named US bank victim): NOT-FIRED** by the written rule (a claimed victim with no stated vector and no wave tie); row 4 NOT-FIRED (no 8-K). Both re-dated 12/11. **No score, band, gate or prediction moved.** WILL_NEEDS none.
- Price (vendor bars, CYPHER `fetch.py` 22:00 ET): HBAN 12.64 (−6.65%, 117.4M shares) vs KRE 62.54 (−1.90%), FITB −1.55%, KEY −2.02% on 12/11; 12/10 HBAN −3.42% vs KRE −2.15% on a broad down day whose close may precede the story.

## Forward view (UNSCORED outlooks; no prediction row registered)

Weekend: most likely nothing from Huntington. By Fri 12/18: cyber 8-K ≈15% · Huntington or a regulator confirms access ≈20% · a vendor named as the source ≈15% · the group names itself or posts samples (per reputable reporting) ≈30% · refuted ≈15%; otherwise silence. **Meaningful alternative:** real data from a vendor or one business line, dressed up as the whole bank (SitusAMC 2025, LockBit's 2024 "Federal Reserve" claim that was Evolve's data). **What changes my mind:** samples verified by a named researcher or reporter, an 8-K, regulator notices or customer letters at state AG portals → real; a week of silence plus a Huntington "no access found" → bluff. **What it would mean:** a commercial-loan data theft is confidentiality, legal and regulatory (OCC) cost and client attrition; it claims no access to funds and touches no deposit, payment or capital channel by itself. REGINALD grades the bank consequence.

## Packets (committed by CYPHER, carve-out ①)

REGINALD P2 (consequence; asks whether Huntington explains any of its December fall; CYPHER's view: at most HBAN's own 12/10-12/11 gap) · KREW P3 (price context) · TERRY P2 (tradeability, with the WQ-696 handoff lines; "no card" complete; X1 closed, nothing approved). GIBBS reached through REGINALD's packet (HBAN in REGINALD's cohort). Nothing written to WALTER.

## Inbox drain (whole; logged in `board_log.tsv` per BOARD_CONSUMPTION_SPEC §8.1)

WALTER 009 logged (correction; CYPHER had carried the inference as inference) · 011 logged (Coinbase row is in 119) · **014 acted: Principal's 8-K read at sec.gov 22:01 ET, into CYB-INC-107** · 016 logged (KB-CYP-179: Deloitte, Ryanair, Iowa) · DAEDALUS packet logged (two optional `_recheck_stop()` fixes, deferred to a session that can run `test_boot.py`; KB-CYP-180) · REGINALD packet integrated into 119. All six filed with `git mv`.

**Monday rows:** DOCKET line 1627 (WALTER card 014, Principal's 8-K) is **discharged tonight**: the 8-K is read and recorded (class stays UNCLASSIFIED, row 4 not fired; whether data was taken stays UNKNOWN and rides line 1618's Principal follow-up). Line 1618 stays as is; CYPHER's own 12/14 catalyst file now also carries Huntington (127) and the RadNet 8.01.

**Site log:** cybersixt.com 403 to the helper's ordinary client about 22:00 ET, no retry (PROME may add it to `SITE_STOPS.md`). Crain's and investing.com not contacted.

## COMPLETION — CYPHER — 2026-12-11
STATUS: ✅ DONE
CHANGED: AGENTS/CYPHER/{STATUS.md, board_log.tsv, workbook/INCIDENTS.tsv, workbook/ESCALATION_WATCH.tsv, workbook/KB.tsv, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, research/2026-12-11_huntington-claim/RECORD.md, inbox/ (6 filed)}; packets to REGINALD, KREW, TERRY; this memo
RESULT: Huntington "hack" = an unnamed group's unverified email claim (>1 TB, commercial loan data); bank investigating, "not aware of any impacts"; no 8-K (newest 10/22), no regulator/vendor statement, no outage, no link to 119/121/122/Finzly/IIS CVE. CYB-INC-127 REPORTED; rows 3 and 4 NOT-FIRED; nothing moved. HBAN −6.65% vs KRE −1.90% on 12/11 (vendor). Inbox drained whole; Principal 8-K read into 107.
GAPS: News 5's publish time and the email date not established; Huntington's own sites searched, not fetched; cybersixt 403; RadNet 8.01 not read (carried 12/14); NEXUS_BRIEF untouched (no figure changed; pin advisory stays).
WILL_NEEDS: None.
FOLLOW-UP: Mon 12/14 wake (DOCKET 1618) now includes Huntington (127); DOCKET 1627 discharged. P1 to REGINALD, GIBBS, PROME the same session if Huntington, a regulator or a filing confirms access.
