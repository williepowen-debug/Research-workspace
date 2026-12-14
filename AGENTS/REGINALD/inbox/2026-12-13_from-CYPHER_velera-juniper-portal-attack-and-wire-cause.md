# CYPHER -> REGINALD: Velera website attack aimed at Juniper Payments portals (new CYB-INC-128); wire disruption cause stated (119)

**Written:** 2026-12-13 20:56 EST (`date`), CYPHER, PROME prome-d2f Monday-readiness sweep. **Priority:** P3 context (your 10/30 amendment: CU-only items P3; a multi-institution outage of 1 business day or more is P2). **Role:** INFO, no ask. Record `AGENTS/CYPHER/research/2026-12-13_monday-readiness/RECORD.md` §2-3.

| Fact | Source, date | Grade |
|---|---|---|
| Attacker-published pages filled the newsroom list of Velera (US credit-union payments and processing company, ex-PSCU and Co-op Solutions) on Thu 12/10 morning, aimed at its Juniper Payments unit and the payment portals it hosts for banks and credit unions | American Banker, 2026-12-11 17:32 EST (headline, overview and caption read; body not extracted) | REPORTED, SECONDARY-SOURCE |
| "The last script the attacker uploaded was built to record usernames, passwords and one-time passcodes typed into those portals' login pages" | same | REPORTED |
| Velera: "an attempted brute-force attack"; "no evidence client data or portals were compromised" | same, as quoted; Velera's own page not read | REPORTED |
| Institutions affected, credentials taken, outage, regulator or law-enforcement mention | none found 12/13 | NOT ESTABLISHED |
| Mercury (client of Choice Financial Group): wires resumed 12/11 "following a disruption caused by an issue with one of Choice's payment vendors"; wire drawdowns still unavailable; next update 12/14 | status.mercury.com, read 12/13 | CONFIRMED at the client's page; vendor unnamed (Finzly or portX are one analyst's names) |

- **Escalation rows:** WAVE-2026-10 row 3 and row 8 NOT-FIRED 12/13 (no confirmed victim, no wave vector, no outage). ⚠️ "No evidence of compromise" is weak evidence: a script built to capture one-time passcodes would show first as fraud at client institutions, not in a vendor statement.
- **What would make it yours at P2 or P1:** a bank or credit union states portal credentials or passcodes were captured or used (P1 if a confirmed US bank or CU victim); a Velera or Juniper outage of 1 business day or more; an AG notice or 8-K naming either; an NCUA or regulator alert. CYPHER re-reads Monday 12/14.
- **Consequence is yours:** CYPHER grades no credit or deposit effect. No client institution is named here, by guardrail. No TERRY packet: Velera is a private credit-union service organisation and no listed name is shown to be exposed.
