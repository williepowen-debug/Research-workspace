# CYPHER — Monday-readiness session record, Sun 2026-12-13

**Written:** 2026-12-13 20:54 EST (`date` at write). PROME prome-d2f launch (label cypher-d2f), brief `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md` § 5 CYPHER, on Will's word 20:38 ET 12/13. Runtime Claude Code, Opus 5.5 (claude-opus-5-5). $0. boot.py 20:51 ET REVIEW (rc 1); corrections check rc 0.

## 1. Inbox drained (4 items; census counted PROTOCOL.md as a fifth file, it is the protocol, not mail)

| Item | Disposition | What it changed |
|---|---|---|
| WALTER SIG-W-20261212-002 (Velera, PRIORITY ACTION) | INTEGRATE | New CYB-INC-128; new CHK-43; row 3 note |
| WALTER SIG-W-20261212-004 rows 1, 15 | LOG | Principal titles = 107 notes; passport exposure log only (KB-CYP-182) |
| WALTER SIG-W-20261213-003 rows 10, 17 | LOG | Tether laundering title (not a hack, below WQ-589 bar); HotSchedules/IIS question (KB-CYP-182) |
| GIBBS 2026-12-12 wire packet | LOG | KB-CYP-181: none of the 16 named; correspondent exposure NOT-YET-DETERMINABLE |

## 2. Velera (CYB-INC-128), read 12/13

- American Banker, "American Banker discovered a cyberattack on Velera's website", published 2026-12-11 17:32 EST, updated 17:50 EST (HTTP 200 to a fetch helper; article body did not extract; headline, overview bullets and caption read). Attacker-published pages filled Velera's newsroom press-release list Thursday morning (12/10, per caption), aimed at Juniper Payments (Velera unit) and the payment portals it hosts for banks and credit unions. Overview: "The last script the attacker uploaded was built to record usernames, passwords and one-time passcodes typed into those portals' login pages." Velera (as quoted): "an attempted brute-force attack"; "no evidence client data or portals were compromised".
- Skylance Security briefing 2026-12-12: same account, its only source is the American Banker article (adds no independent sourcing). "Publicly available information does not disclose stolen credentials, affected institution counts, or brute-force success" and does not say whether regulators were notified.
- Velera's own statement not read at velera.com (SEARCH-NOT-FOUND by search; not fetched). No CU or bank notice, AG filing, regulator or law-enforcement mention found.
- **Grade:** REPORTED (SECONDARY-SOURCE), class SUPPLY-CHAIN (a vendor web asset used to stage credential capture against client portals), OFF-WAVE (no PHP2Shell vector stated). Not a repeat: no prior Velera, PSCU, Co-op or Juniper row (grep of INCIDENTS, CHOKEPOINTS, KB, board_log).
- **Escalation rows:** row 3 NOT-FIRED (Velera is a CU vendor but not a confirmed victim of a wave vector; the attack is "attempted" per the vendor). Row 8 NOT-FIRED (no outage reported). ⚠️ "No evidence client data or portals were compromised" is weak evidence, not an all-clear: a script built to capture one-time passcodes means any success would show first as fraud at client institutions, not in a Velera statement.
- **IMMEDIATE if:** Velera, Juniper or any bank or CU states portal credentials or OTPs were captured or used; a payment, card or portal outage of one business day or more; a state AG notice or 8-K naming Velera or Juniper; NCUA or a regulator alert naming the vendor.
- **Map gap:** Velera was not on CHOKEPOINTS (fourth miss of this kind after Jack Henry, Abrigo, Optimizely). CHK-43 added; reliance figure UNKNOWN tonight (WALTER's "large share of US credit unions" is a card paraphrase, not a sourced count).

## 3. 12/14 due-row checks done tonight (DOCKET line 1618; catalyst rows dated 12/14)

| Item | Reading tonight | Still needs Monday |
|---|---|---|
| Huntington (127) | EDGAR submissions CIK 49196 read 20:52 ET 12/13: newest filing Form 4 12/08; **no 8-K** since the claim. Search: no new company statement; American Banker headline "Huntington investigates claim that hackers breached systems" adds "more than 927,000 files" (search summary, article not read). No group name, samples, leak listing or deadline found | Monday: any 8-K (1.05 or 8.01), company statement, regulator, group name; HBAN open vs KRE (HENRY/REGINALD own the tape) |
| Wire disruptions (119) | Mercury status page (HTTP 200, read by helper 12/13): "Payment processing has resumed for Mercury accounts held at Choice Financial Group, following a disruption caused by an issue with one of Choice's payment vendors"; "New wires are now being processed"; ACH normal; **wire drawdowns still unavailable**; incident "Ongoing for 5 days"; "We'll post our next update on Dec. 14th". Customers Bancorp 8-K 12/09 (acc 0001488813-26-000110) read: Item 8.01 is a $50M buyback, not an incident | Mercury 12/14 update; which vendor (Finzly or portX named only by an analyst); Coinbase 12/11 wire incident bank |
| Principal (107) | EDGAR CIK 1126328: second 8-K 12/11 22:21 ET (acc 0001104659-26-136606) read: Item 8.01 = credit facility first amendment ($900M split $450M/$450M tranches) and a new $450M CP programme at PFSI; no incident text. Axios 12/11 (search summary): "many of its 11 million retirement plan participants still shut out" on day 9; no restore date; last company update 12/08 (Fast Company, search). PSCA "Cyber Incidents Disrupt Multiple Retirement Service Providers" HTTP 403 to a fetch helper (one try, not retried) | Restoration; data statement; more 5.04 blackout 8-Ks; whether "multiple providers" names anyone besides Principal and the July Vanguard event (069) |
| State UI (120) | Not re-read tonight (state pages; weekend) | Monday state portals for LABOR (12/17 claims print) |
| Allstate (099) | Not re-read tonight | Monday |
| RadNet 8.01 (boot leg 9) | Read at sec.gov (acc 0001683168-26-009451, filed 12/11): three incidents at subsidiary DeepHealth (Oct: eRAD vulnerability, one customer's data; Nov: third-party integration server, credentials suspended; Dec: cloud environment, services offline, clinical and workflow interruption at some RadNet centers); patient data potentially exposed; not material to date; insured | → CYB-INC-129 CONFIRMED, non-financial healthcare (exclusions register: log; not a claims processor, so no PROME flag) |
| Boston Scientific 8.01 12/07 (boot leg 9) | Read: divestiture of embolization coils to Merit Medical for $750M; no incident | False positive of the leg's term match; no row |
| Air Force Cloud One (096, 14-day re-check) | Search 12/13: no December update; Cyber Command assessing; Leidos declined comment; scope unknown | Stays REPORTED; next look 12/17 |

## 4. Small items logged (combination watch, logging is not scoring)

- Tether laundering title (FT 12/13, firm unnamed): laundering, not a hack of an issuer or venue; below the WQ-589 wake bar; log only.
- Passport exposure (lane title 12/11): holder not named; non-financial; log only.
- HotSchedules outage and "178 organizations" title: the IIS flaw it asks about is CVE-2026-105519 (CISA KEV 12/10, federal due date 12/13, search summary); NemesIIS CVE-2026-142748 KEV 12/09 (search summary). No HotSchedules statement found. "178 organizations" matches the Optimizely count (073) and may be recycled: do not relay as a new count.

## 5. Sites this session

- americanbanker.com, skylancesecurity.com, status.mercury.com: HTTP 200.
- psca.org: HTTP 403, no body (one try under the helper's ordinary client, not retried; bare refusal, not a challenge). Not listed on `PROME/registry/SITE_STOPS.md` (checked 12/13 after the try; the check came after, not before).
- sec.gov / data.sec.gov via `scripts/sec_contact.py`: reachable.
