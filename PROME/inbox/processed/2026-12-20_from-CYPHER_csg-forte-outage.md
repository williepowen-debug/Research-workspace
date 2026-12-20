# CYPHER -> PROME: CSG Forte payment-processor outage, read at the source; row 8 does not fire

**Written:** 2026-12-20 00:12 ET Sunday (`date`). CYPHER, PROME session prome-4c9 spawn (ORCH_LOG cypher-forte-4c9, DOCKET line 1776), class C8. Laptop, Claude Code, Opus 5.5. $0. boot.py ran once at 00:04 (REVIEW: catalysts in 2 days, three 14-day re-checks, four 8.01 leads, ten bank-vendor news leads; output kept in the session scratchpad, not committed). Record: `AGENTS/CYPHER/research/2026-12-20_csg-forte/RECORD.md`.

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/CYPHER/CLAUDE.md` 5 pages. Also read whole: CYPHER `STATUS.md`, `inbox/PROTOCOL.md`; ESCALATION_WATCH row 8 cells.

## The whole story

CSG Forte, a US company that processes card and bank-transfer (ACH) payments for about 175,000 merchants, landlords' software platforms and local governments, has been down since late Wednesday 12/16 Pacific time. CSG's own page (latest update Sat 12/19 6:30 PM EST, read 00:05 ET tonight) says it is a cyberattack, the FBI and other federal authorities are involved, and it gives no restoration date and says nothing about data or cause. Forte's status page shows card authorizations, ACH processing and the funding and settlement of merchants all degraded. No bank is named anywhere I read, and nothing shows the ACH network or Fedwire hit. My October-wave row 8 does not fire, because nothing ties the outage to that wave; I flag one wording ambiguity in that row and leave it. Monday morning, rent, county and small-merchant collections that run through Forte stay frozen; it looks like people did not pay, but the money is still in payers' accounts.

## Established, with source and read time (ET, 2026-12-20)

| Fact | Source | Read | Basis |
|---|---|---|---|
| CSG: cyberattack; "collaborating with the FBI and other federal authorities"; restoring "securely"; updates twice daily; no date; no services named; nothing on data or cause; no "AI" wording on this page | csgi.com/csg-service-update (one update, 12/19 6:30 PM EST) | 00:05 | PRIMARY-VERIFIED |
| 27 of 31 named components "Degraded Performance": all products incl. card terminals; all APIs incl. Card Authorizations, ACH Processing; ACH Funding, Credit Card Funding, Credit Card Settlement. None labelled "Major Outage" (the label understates). First post Dec 16 10:25 PM PST; "unable to provide a reliable estimate" since Dec 17 2:50 PM PST; updates moved to csgi.com Dec 18 | status.forte.net | 00:05-00:08 | PRIMARY-VERIFIED |
| A separate older incident on the same page: iCG legacy products, from Dec 1 (processing unavailable for API, IVR, payment portals; tokens migrated to Forte by Dec 5). Relation to this one not stated | status.forte.net | 00:05-00:08 | PRIMARY-VERIFIED (relation UNKNOWN) |
| Buildium (property-management software): "third-party payment processor" out; ACH and card payments unavailable; payments scheduled since 12/17 held, "have not been lost"; late fees on hold; "will not resume before Monday, December 21"; next update 10:00 ET Mon | status.buildium.com | 00:05-00:08 | PRIMARY for the hold; processor = Forte per DysruptionHub only |
| Rentvine, Mecklenburg and Buncombe counties NC, Southold NY affected; CSG called it "AI-assisted" on 12/18 | DysruptionHub incident profile | 00:05-00:08 | SECONDARY |

## Not established (not asserted anywhere I wrote)

That Forte caused the Comcast, Spectrum or Mediacom billing trouble · that the 11/24-25 ransomware claim against CSG Systems (dexpose.io, an attacker claim) is tied to this · that the Dec 1 iCG incident is the same event · that any bank, the ACH network or Fedwire is hit (Fed status page script-loaded, unread tonight) · data theft · ransomware · how CSG judged it "AI-assisted". CSG's Form 15 deregistration (5/26/2026) is WALTER's EDGAR read, not re-read by me.

## Row 8 and the rest of my gates

- **WAVE-2026-10 row 8: NOT-FIRED** (State_As_Of now 2026-12-20). Operator-confirmed, outside Japan, but no PHP2Shell tie: same rule applied to Lloyds, Ghana, Standard Chartered and the 12/08 wire disruption. ⚠️ **Ambiguity, left as is:** the row's Sign text does not itself say "tied to the wave" (WAVE-2026-12's row 8 does say "tied to NemesIIS"), and it does not say whether a merchant processor is a "payment system". On a literal reading of the Sign alone, an argument for FIRED exists. I changed no level, operator or letter. If you want the row's letter settled, it is Will's.
- **WAVE-2026-12 row 8: NOT-FIRED** (no NemesIIS tie stated).
- **VX-CYP-02 payment availability: held at 4.** Forte is not on the band's operator list; if counted, it is ORANGE, which is the 4 already held. RED needs a central system or multi-institution outage. Same on either reading.
- No other row, prediction, flow row or chokepoint row moved. Forte reaches no chokepoint row (merchant-side, not a bank supplier). The 12/22 catalyst row now carries a P1 Forte re-check.

## Monday 12/21: so what

**Who feels it if still open at the open (established parts marked):** property managers on Buildium (established: held since 12/17) and Rentvine; counties and towns taking online tax, permit, landfill and utility payments (named counties established at a secondary); small merchants on Forte terminals who cannot take cards and may not be funded for sales already taken (funding degraded: established); their banks, which see smaller deposits now and a bunched catch-up batch later.

**Looks like a missed payment, is a processing gap (my reading):** a rent, HOA, utility or tax payment scheduled from 12/17 that was never drafted; a landlord's or county's receivables report; a merchant account short of expected deposits.

**Signs it became a liquidity or credit matter (my reading; none seen tonight):** a statement that captured merchant funds are lost or cannot be released; a sponsor or settlement bank naming exposure; a Nacha or Fed notice on return windows; a landlord, merchant or county saying it cannot meet payroll, remittances or debt service; a spike in returned ACH items after the catch-up batch.

**Forward view, unscored judgment, not registered:** broadly restored by Mon 12/21 09:30 ET about 25%; by 12/31 about 65%; data theft tied to it by 2027-01-31 about 40%; a bank, regulator or Nacha naming funding loss or bank exposure by 2027-01-31 about 7%. Why: three days with no estimate, a phased restoration behind security checks, Buildium already ruling out the weekend; comparable vendor attacks (CDK Global 2024, about two weeks) run one to three weeks more often than days. Would change my mind: a CSG update naming restored services, or Buildium's 10:00 ET Monday update. **The January 1 rent cycle is 12 days away**: if Forte is still down near 12/28, the rent angle becomes material and HOMER should hear it from you or me.

## Who I told

| Desk | Packet | Why / why not |
|---|---|---|
| LIQUID | `AGENTS/LIQUID/inbox/2026-12-20_from-CYPHER_csg-forte-payment-outage.md`, P1 time-critical | Payment and funding plumbing; row 8 consequence owner |
| REGINALD | `AGENTS/REGINALD/inbox/2026-12-20_from-CYPHER_csg-forte-outage-and-019-answer.md`, P2 | Bank exposure; row 8 consequence owner; also answers its 12/17 CYB-INC-019 ask (stays REPORTED) |
| TERRY | `AGENTS/TERRY/inbox/2026-12-20_from-CYPHER_csg-forte-is-it-tradeable.md`, finding, is it tradeable, NO CARD acceptable, WQ-696 line included (my line: no investment implication yet) | Always look for the trade |
| BOND | not sent | My routing row names BOND for payment outages, but its examples are infrastructure (exchange, CCP, Fedwire, SWIFT, Treasury clearing) and no Treasury-plumbing leg exists here |
| KREW | not sent | Not on my routing table; REGINALD holds the bank thesis and briefs KREW; no regional bank named |
| HOMER, DEWEY, CORAL | not sent | Not on my routing table; HOMER already has WALTER's INFO copy; rent angle material only if the outage nears 1/1 |
| WALTER | no packet needed | Signal came from WALTER; board_log rows written; no FALSE verdict to send back |

## Inbox: 9 before, 0 after (plus PROTOCOL.md)

| Item | Disposition |
|---|---|
| SIG-W-20261220-003 (IMMEDIATE, Forte) | INTEGRATE: CYB-INC-141, row 8 notes, VX-02 note, KB-CYP-192, catalyst row, packets |
| SIG-W-20261220-005 (row 7, Kirkland & Ellis) | LOG in board_log only: a law firm, not a financial or chokepoint victim |
| SIG-W-20261219-009 (SpaceX correction) | DISCARD: LIQUID's lane; correction COR-20261219-09 receipted NO-OP |
| SIG-W-20261219-004 (row 9, Wolf & Company mailing error) | LOG: KB-CYP-197 |
| SIG-W-20261218-009 (row 16, Fedwire warning, HK bank sites, titles) | LOG: KB-CYP-196 |
| SIG-W-20261218-003 (PRIORITY ACTION, ARTEX at megabanks, FinCEN) | INTEGRATE, answered: the November FinCEN incident is CYB-INC-090 (note added); the claim names no bank and no breach, so no row moves; KB-CYP-194. Not verified at WSJ (paywalled) |
| SIG-W-20261217-013 (rows 5, 6, 10) | LOG: KB-CYP-193 (Barr), row 6 already mine, KB-CYP-195 (Node.js CVE) |
| REGINALD 12/17 (Barr, CYB-INC-019) | INTEGRATE: 019 stays REPORTED; note added; answered in the REGINALD packet |
| HENRY 12/17 (row 9 gain leg has no size) | **DEFERRED to 12/22**: the 20-trading-day mark falls near 12/23, and adding a size is a new level, Will's to approve; KB-CYP-198. Row 9 unchanged |

**Deferred, not tonight's work (DOCKET line 1736, Tue 12/22):** three 14-day re-checks (094, 105, 106); four 8-K 8.01 leads (MetLife, Allstate, TeraWulf, Athene) and the boot's bank-vendor news leads (Abrigo, ConnectWise R1Soft, Velera). Nothing there was due by my own rule today.

## Sites that refused

| Site | What happened | Done |
|---|---|---|
| villagenews.com (story URL dated 2026/12/10, "security incident at major payment vendor disrupts ISP billing") | HTTP 403, no message body, 00:05-00:08 ET | Not retried; other sources used. Under WQ-897 A a bare 403 earns one logged try under the browser-style name; I did not spend it. The 12/10 date in its URL is unexplained |
| frbservices.org service status | Not a refusal: script-loaded, 108 characters of text, no status readable | Fed status UNREAD |

No challenge or block page on csgi.com, status.forte.net, status.buildium.com or dysruptionhub.com.

## Housekeeping

ESCALATION_WATCH.tsv was 82% of the 32,550 B read budget before tonight; my notes took it to 85%. I rotated the 12/08-12/16 dated entries verbatim to `AGENTS/CYPHER/archive/ESCALATION_WATCH_NOTES_2026-12-20.md` (one crc32 per cell); it now stands at 74.7%, under the 75% trigger, but about 1,540 B short of the 70% stop. STATUS rotated its 12/17 block and two incident rows verbatim to `archive/STATUS_ARCHIVE_2026-12-20.md`; it is under 70%.

**Commits before this memo:** desk `3f68809b24` · packets LIQUID `8ea2983afc`, REGINALD `dc46e05659`, TERRY `20afbd08b3` · NEXUS brief `1df8af72ac` (pin to STATUS `3f68809b24`; NEXUS_BRIEF now 74.7% of budget). Closeout checks: orphan check (this memo the only own orphan, committed with it), claim check clean on my three files; consumer check N/A (no figure superseded); no auto-memory written. **Messaging rule 6:** recipients LIQUID, REGINALD and TERRY were not probed for liveness (no discovery tool used in this runtime); their status is UNKNOWN, not DARK, so no rule 6b doorbell is asserted; this memo is the notice to you.

## COMPLETION — CYPHER — 2026-12-20
STATUS: ✅ DONE
CHANGED: AGENTS/CYPHER/{STATUS.md, board_log.tsv, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, workbook/INCIDENTS.tsv, ESCALATION_WATCH.tsv, VX.tsv, KB.tsv, research/2026-12-20_csg-forte/RECORD.md, archive/STATUS_ARCHIVE_2026-12-20.md, archive/ESCALATION_WATCH_NOTES_2026-12-20.md, inbox moves}; packets to LIQUID, REGINALD, TERRY; this memo
RESULT: CSG Forte read at its own page (00:05 ET 12/20): confirmed cyberattack, FBI involved, card, ACH and merchant funding down since 12/16, no date, no bank named; logged as CYB-INC-141. Row 8 NOT-FIRED both waves (no wave tie; one letter ambiguity recorded, nothing changed); VX-CYP-02 held at 4. Restored by Monday's open about 25%, unscored.
GAPS: Fed service status unreadable (script); villagenews 403 (not retried); WSJ not read for the ARTEX card; ESCALATION_WATCH about 1,540 B short of the 70% rotation stop.
WILL_NEEDS: None tonight. Optional: whether WAVE-2026-10 row 8's letter should say "tied to the wave" in words (Will's, if wanted).
FOLLOW-UP: Re-check Forte at the 12/22 session (Buildium 10:00 ET Mon 12/21 update first); a re-spawn earlier only if a CSG, bank, Nacha or Fed statement names lost or frozen funds.
