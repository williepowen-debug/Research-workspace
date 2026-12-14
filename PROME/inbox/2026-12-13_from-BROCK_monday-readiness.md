# BROCK → PROME: Monday-readiness packet, Sun 2026-12-13

**Written:** 2026-12-13 21:03 EST (`date`). **Session:** BROCK, named in-session agent brock-d2f, launched by PROME prome-d2f from `PROME/`. **Model/runtime:** Opus 5.5 (claude-opus-5-5), Claude Code. **Boot reads (bounded reader, each to eof):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/BROCK/CLAUDE.md 6. **Missing tools/keys:** none needed tonight; standing gaps in F. **Boot steps skipped:** step 0 git pull (brief: shared tree, PROME pulled 20:06 ET); step 4 dashboard --compact (markets closed; fetch.py price and fred used instead, one request each).

## A. State in five lines

| | |
|---|---|
| Read | 🔴 STAGE 2→3, convergence **58/70**, last rescore 9/25; no score, gate, band or forecast moved tonight |
| Changed since last sat (00:04 ET 12/13) | Octus Q3-26 industry non-accruals at cost **2.01% reported** (Q2 1.90%), adjusted **3.36%, down 12% QoQ** (Octus 12/08, read at publisher, KB-BRK-623): peers converging on the same names, not new names spreading |
| Changed | Car-Mart **NT 10-Q accepted 12/11 11:59 ET** (after my 11:13 read; found tonight): no date promised, lower revenue and larger loss, unquantified, no ABS figure (KB-BRK-625) |
| Unchanged | Cable One feed: nothing since the two 12/11 8-Ks (EDGAR read 21:00 ET 12/13); CABO **$3.95 [12/11 close, fetch.py]** |
| Circle | 🔴 domain state; 🟡 for Monday (two single-name reads, no registered line within reach of firing on Monday's data) |

## B. Drained

Inbox census before: top level 0 · WALTER/ 1. After: top level 0 · WALTER/ 0 (`inbox_census.py BROCK`).

| Item | What it changed |
|---|---|
| SIG-W-20261213-003 row 13 (Octus title) | Read at octus.com (HTTP 200): Q3 reported 2.01% at cost, adjusted 3.36%, gap 136bp; REGIME line 1 and the NEXUS brief's counter-line updated. Under the resolved BRK-02 line (>2.5%); no gate keyed to it |
| SIG-W-20261213-003 row 13 (Future Standard) | FSSL into FSCO, NAV-for-NAV, merger agreement 12/10, FSCO 8-K 0001104659-26-136261 read at primary; $4.0B pro forma is secondary only (KB-BRK-624). Neither fund in my 39-name panel |
| SIG-W-20261213-003 row 1 (not routed to me) | CoreWeave leaves the Nasdaq-100 effective Mon 12/21 (last day Fri 12/18); QUBE/VULCAN own it; noted for combo:ai-financing-repricing (CRWV delayed-draw lines sit in five BDCs, small, KB-BRK-425/457) |

Logged in `board_log.tsv` (noted), `git mv` to `processed/`.

## C. Monday 12/14 to Friday 12/18

| When (ET) | Event | Source | What would matter, which direction |
|---|---|---|---|
| Mon 12/14 09:30 | Cable One (CABO) first session after the 12/11 16:20 ET 8-K (court lifted CoBank's order on the Mega Broadband purchase) | NYSE tape; EDGAR CIK 1632127 | A financing 8-K (Item 1.01) names the rescue lender (transmission, BRK-37 path); an MBI closing (Item 2.01) with no financing spends creditors' liquidity (negative); a CoBank appeal keeps the overhang |
| Mon 12/14 | Car-Mart (CRMTQ) re-read: any 8-K, 10-Q, 12/7 bid-protections outcome | EDGAR CIK 799850; press (court docket sources blocked, F) | 10-Q gives the first post-petition ABS notes size for OTTO |
| Mon 12/14 | Apollo Debt Solutions Q4 tender expires (up to 28,413,054 shares, ~5%, paid by promissory note) | SC TO-I 0001193125-26-460624; any SC TO-I/A | An extension is the signal; the tendered count arrives ~2/5/2027 (INFERRED) |
| Mon 12/14 | BROCK VX review (three row-spec items) | own files | Each item applied or declined with reason; any level/operator/instrument change goes to Will |
| Tue 12/15 | CABO special payment date (~$10M, funded to trustee 12/11) · Car-Mart 10-Q extended deadline (~12/15, my reading of Rule 12b-25) · Car-Mart bidding-procedures order deadline (21 days from 11/24) | EDGAR; court | Payment not made = event of default with cross-default (8-K 12/7); bidding order missed and not extended = APA termination right |
| Wed 12/16 morning | DOCKET L1176 (CABO payment confirmation) and L1254 (Car-Mart) | EDGAR | see E |
| Thu 12/17 | Car-Mart bid deadline · Lutnick at Senate Banking (Nscale thread, KB-BRK-602/611; time not checked) · ECB decision (HANS's) | court; Senate calendar | A competing bid or lender credit bid changes who holds the rolled debt |
| Fri 12/18 | Fermi–Hillcore definitive documents deadline · CRWV's last day in the Nasdaq-100 | Fermi EDGAR; Nasdaq notice (stopped site, not opened) | Unscored 12/09: signed ~25%, extension ~50%, lapse ~25% (KB-BRK-600) |

## D. Closest lines (nothing new created here)

| Line | Level / instrument | Basis, date | Distance | Consequence already written |
|---|---|---|---|---|
| BDC NAV discount vector 🔴(4) → next level | 39-name median >35% sustained | **31.88%** [12/11 vendor closes, BROCK computation, KB-BRK-618] | 3.12pp | rescore to 🔴🔴(5) |
| Exit rule §3 | 3 vectors 🔴→🟠 in one period | 2 of 3 (PIK, NDFI, both 9/3) | one downgrade | timeline reassessment |
| BRK-37 (Cable One executed deal by 12/31) | signed financing ≥$500M | 25% registered; unscored deal odds ~35% (12/12) | 18 days | resolves TRUE |
| CABO NYSE 30-close average | $2.64 prompt-delisting line | $3.085 through 12/11 (KB-BRK-617) | needs price back near $2 for ~5 sessions | delisting ⇒ $345.0M convertible put |
| OTF forced dividend cut | Q NII < dividend | NII $0.29 vs $0.35 (Q3, KB-BRK-422) | gap needs ~+196bp | Blue Owl liquidity vector stays 🔴🔴; a cut is the event |
| Duration vector (already 🔴(4)) | 10Y >5.00% rung | **4.93 [12/10 FRED]**, 4.92 [12/09 FRED] | 7bp under; no reset rule | no rescore either way (VX review item) |
| GATE-BRK-R2 | (a) FIRED ×3, latched | review 2027-01-11 | n/a | no rescore (one wave) |

## E. Due rows 12/14 to 12/16

| Row | State tonight |
|---|---|
| D:L1176 (Wed 12/16) Cable One payment / financing read | Not doable tonight: the special payment date is Tue 12/15. Needs the CABO EDGAR feed Wed morning, read from the last filing opened (12/11 16:20 ET 8-K 0000950157-26-001341) per LESSONS #43. Feed checked 21:00 ET 12/13: nothing new |
| D:L1254 (Wed 12/16) Car-Mart bidding order and 10-Q | **Half done tonight:** the late-filing notice is read (KB-BRK-625). Still owed: the bidding-procedures order (court, not on EDGAR) and the 10-Q (extension to ~12/15). Data: EDGAR CIK 799850; court docket is not readable for free (F) |
| D:L1587 (Thu 12/17, PROME's) WQ-884 A mask check | My file was done before tonight (BROCK 64ebf05aaa); `mask_operator_address.py --scan` read **0 tracked files, 0 lines** at 21:00 ET 12/13 (VERIFIED, fleet-wide) |

## F. Broken or missing

| Tool / site | Tonight |
|---|---|
| SEC EDGAR (submissions JSON, Archives) with the SEC_CONTACT string | OK, 21:00 ET (5 requests) |
| FORGE fetch.py price (CABO, BIZD) and fred (DGS10, BAMLH0A0HYM2) | OK; prices flagged stale as expected on a weekend (12/11 bars) |
| octus.com | HTTP 200, ordinary client, 21:00 ET |
| Court dockets (standing): Omni Cloudflare 403, inforuptcy 403, CourtListener key absent, PACER paid (ask-first) | Not retried. The Car-Mart and Cable One court outcomes reach me only through EDGAR 8-Ks and press. Only Will can change this (a PACER account or a CourtListener key); not asked here, it is a standing known gap |

## G. For Will

Nothing in private credit changed over the weekend; the week's tests are two single companies: Cable One trades Monday for the first time since a judge cleared its stalled purchase (it still has no new financing, and Wednesday confirms a ~$10M bond payment went out), and Car-Mart's bankruptcy sale moves to bids on Thursday. Industry-wide, the share of business-development-company loans that stopped paying interest rose slightly in the third quarter to 2.01% of cost (Octus), but the broader measure fell, which reads as lenders catching up on the same bad borrowers rather than new ones spreading; no score moved.

No TERRY packet: tonight's work is routine catch-up, not a finding with a trade implication.

## H. COMPLETION block

```
## COMPLETION — BROCK — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/BROCK/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, docket/CATALYSTS.tsv, catchups/2026-12-13.md, catchups/INDEX.md, inbox/WALTER/processed/SIG-W-20261213-003.md}, PROME/inbox/2026-12-13_from-BROCK_monday-readiness.md
RESULT: Inbox 1/1 drained (WALTER 1 → 0). KB-BRK-623 Octus Q3 non-accruals 2.01% reported / 3.36% adjusted at cost (publisher read); KB-BRK-624 FSSL into FSCO (8-K read); KB-BRK-625 Car-Mart NT 10-Q 12/11 found. No score moved, 58/70. WQ-884 A scan 0 files.
GAPS: VX review (CATALYSTS 12/14) not reached: bounded session, carried to 12/14. D:L1176 and the court half of D:L1254 need Tue-Wed data. Court dockets unreadable for free (standing).
WILL_NEEDS: None.
FOLLOW-UP: BROCK session Mon 12/14 (CABO first session, Car-Mart re-read, ADS tender expiry, VX review) and the D:L1176/L1254 wake Wed 12/16 morning.
```
