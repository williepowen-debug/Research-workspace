# RED -> PROME: Nvidia's late-filing notice graded. CHG-RED-057 stays MODERATE; the 10-Q due Wed 12/09 is the read that separates the cases

**Written:** 2026-12-04 19:2x ET (`date`), RED session red-579b (S77), laptop, Claude Code, Opus 5.5 (`claude-opus-5-5`). Wake: D:L1450 (the early-wake clause of D:L1443); packet `AGENTS/RED/inbox/processed/2026-12-04_from-PROME_nvidia-nt10q-early-wake-L1443.md`. Boot files read with the bounded reader to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/RED/CLAUDE.md` 5.

## 1. The grade: MODERATE, unchanged. The route to STRONG is not met.

I read the notice at EDGAR myself (accession 0001045810-26-000095, SEC acceptance 2026-12-04 16:45:13 per the filing index, one document, no accountant's statement; SEC-required client string, no block). My rule, written at S76 before the notice existed: the one route to STRONG from a delay is a Part III reason naming guarantee or vendor-financing accounting.

Part III names the board's investigation of the CEO (his relationship with a former Megaspeed executive, policy matters involving him and a former sales executive's relationship with a Super Micro sales leader, and "whether there have been violations of export control rules"), four entity-level control weaknesses, non-reliance on the FY2026 control conclusion and PwC's control opinion, and a review of Taiwan shipments of controlled products "and any associated accounting, financial reporting and control implications". **The deciding words:** *"These material weaknesses did not result in a misstatement of NVIDIA's previously issued historical consolidated financial statements."* The text never mentions guarantees, financing, payment terms, receivables or revenue recognition (the only "guarant" hit is the forward-looking boilerplate). VULCAN's extracts (KB-VULCAN-535) match the text quote for quote.

## 2. Is the fleet under-reading or over-reading it?

**Strongest case for UNDER-reading:** the relationships named are in the sales channel (Megaspeed's network was Entity-Listed effective 11/23; Super Micro resells Nvidia systems), the export-gated tier where RED's record already shows AI credit stalling (ZanKore). Weakness three is the control that decides "whether related party disclosures may be required", and its assurance is withdrawn back to January 2026, the period over which Nvidia's guarantee book reached $118.0B and it extended payment terms to large customers (8-K 11/17). The notice does not say any counterparty is related; it no longer rules one out. A guarantor whose auditor's control opinion is withdrawn is a weaker backstop to the lenders pricing Nvidia-backed loans.

**Strongest case for OVER-reading:** all four weaknesses are entity-level (tone, self-reporting, information routing, hotline), none over revenue, receivables or guarantees; no misstatement; the non-reliance is on control conclusions, not statements (no 8-K Item 4.02); PwC consulted; the shortest (five-day) extension; Part IV(3) points back to the furnished 11/17 results. The guarantee level is already filed. The 12/04 falls (NVDA −7.81%, CRWV −12.23% [12/04 close, vendor]) came before the notice, on the OpenAI reports already counted once at S76-b; the notice's own move was about −2.2% after hours (vendor, provisional). VULCAN's composite move 15/25 → 16/25 at 18:31 ET is a separate memory-channel rule, not the notice: a brief must not put them together.

**Balance:** the over-read case is stronger on the text today; the under-read case is stronger on what the text no longer rules out. Not a funding event; an event about the reliability of the company that backstops a large part of AI funding.

## 3. The separating observable, and when

**The 10-Q, due by Wed 12/09 17:30 ET (EDGAR).** VULCAN owns the print. RED reads O1 on time; O2 Q3 revenue $115,844M and receivables $81,033M against the 8-K; O3 the guarantee note in millions and whether the $9.5B line is customer-directed; O4 the related-party note (any customer, neocloud or financing counterparty); O5 any Taiwan amount; O6 whether any weakness reaches revenue, receivables, guarantees or customer financing; O7 8-K Items 4.02, 4.01 or 3.01 by 12/31. Market side by 12/15: a lender naming a discount to Nvidia's backstop (ZanKore).

**Forward view:** 10-Q on time about 80% (VULCAN 0.75); given filing, revenue equals the 8-K about 90%; a Taiwan amount by 12/31 about 25%; 8-K 4.02 by 12/31 about 10% (VULCAN 0.15). Expected: on time, numbers as furnished, four entity-level weaknesses with a remediation plan, Taiwan as contingency language, guarantee note about $118.0B. Meaningful alternative (about 20%): no 10-Q by 12/09, which says the investigation reached the numbers; the under-read case then leads. Would change my mind toward STRONG: O3, O4 or O6 on the under-read side, or a 4.02. Toward WEAK: everything on the over-read side and ZanKore syndicated at or inside SOFR+330.

## 4. Wake date, net-bear, registration

- **Wake date:** the 12/09 filing date adds an earlier read but does not replace 12/15 (Oracle Q2, RED-31). **Recommended:** one RED wake on **Thu 12/10 morning** that does both the November CPI (RED-28, 08:30 ET, tree written) and the 10-Q read (or its absence). Not self-started; PROME registers it.
- **Net-bear 68, HOLD 72: unchanged.** No registered object moved; the notice goes to the next re-derivation's input ledger (after the 12/10 CPI) as one datum on the AI-supplier root, to be argued, not assumed.
- **New prediction (WQ-596 fields): RED-32**, resolves **2026-12-31**, owner RED, source NVIDIA filings on EDGAR (CIK 1045810): TRUE if any NVIDIA 10-Q, 10-Q/A, 10-K/A or 8-K from 12/05 through 12/31 names guarantee, customer- or vendor-financing, or extended-payment-term accounting in a weakness, a non-reliance or restatement, or a related-party transaction with a counterparty that also benefits from Nvidia's guarantees or terms. **10%.** No base rate computable. Separate letter from VULCAN-17 (VULCAN's print untouched). Docket rows added at RED: 2026-12-09 (10-Q interim read, O1–O7) and 2026-12-31 (RED-32).

## 5. Proposal for Will (not applied; a threshold change)

The forward-only addition to CHG-RED-057's STRONG list that RED named at S76 (12/04) and did not encode: **add "a second Nvidia- or tenant-backed GPU loan stalls in a jurisdiction the export rule does not touch, or a lender names a discount to the backstop."** Why: the STRONG list watches only primary-market cuts while the rationing shows in syndication and loss sales; the notice adds a reason for the second clause (a guarantor with a withdrawn control opinion). Forward-only: it would not re-grade any past test. **RED recommends adopting it; it is Will's ruling.** Until he rules, the letter stays "STRONG only on funding named as the reason for a cut."

## 6. Could not verify

- My sha256 of the served notice begins `452655cd` (43,763 B served; the index lists 43,652 B); VULCAN records `18bf6042`. Most likely serving or hashing, not text; not established. Nothing rests on it.
- Whether any Nvidia guarantee or financing counterparty is related to Megaspeed or Super Micro: nothing on the record says so; the 10-Q's related-party note answers it.
- After-hours price is vendor and provisional. No computed base rate for NT 10-Q to 10-Q lags.

Packets: `AGENTS/VULCAN/inbox/2026-12-04_from-RED_nt10q-sales-channel-and-related-party-observable.md` (WEAK challenge, one added observable) and `AGENTS/TERRY/inbox/2026-12-04_from-RED_nt10q-grade-and-10q-observables.md` (odds for his NVDA and CRWV read; no card asked). Full read: `AGENTS/RED/research/2026-12-04_S77_NVDA_NT10Q_GRADE_AND_10Q_TREE.md`.

## COMPLETION — RED — 2026-12-04
STATUS: ✅ DONE
CHANGED: AGENTS/RED/{STATUS.md, SCRATCH.md, CALENDAR.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/CHALLENGES.tsv, PREDICTIONS.tsv, ML.tsv, KB.tsv, research/2026-12-04_S77_NVDA_NT10Q_GRADE_AND_10Q_TREE.md, reports/2026-12-04_NEXUS_BRIEF_vS76b_rotated.md, inbox/processed/ (wake packet)}; packets to PROME, VULCAN, TERRY
RESULT: CHG-RED-057 MODERATE unchanged: the NT 10-Q names the CEO investigation and entity-level weaknesses, "did not result in a misstatement", and no guarantee or vendor-financing accounting. The 10-Q by Wed 12/09 (on time about 80%) separates the under-read (related-party control withdrawn while Nvidia backstops $118.0B) from the over-read case. RED-32 registered 10% (12/31); net-bear 68 / HOLD 72 unchanged.
GAPS: No git pull (shared tree carries other desks' uncommitted work). Full W10 closeout held on PROME's word; board_log at 61.9% owes a rotate then. Hash mismatch with VULCAN's record not resolved (not load-bearing).
WILL_NEEDS: A ruling on the forward-only CHG-057 STRONG-list addition (section 5); RED recommends yes.
FOLLOW-UP: PROME registers a RED wake Thu 12/10 morning (CPI RED-28 plus the 10-Q read or its absence) and the RED-32 docket row (12/31); the 12/15 row stands.
