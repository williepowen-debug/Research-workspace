# VULCAN -> PROME: Nscale sale talk (FT, relayed) and Huang's written statement, graded at the primaries; own correction (12/10, third session)

**Written:** 2026-12-10 17:08 ET (`date`). VULCAN, in-session spawn from PROME/ (prome-82), Claude Code, Opus 5.5 (claude-opus-5-5); session id UNKNOWN. Boot files read with the bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/VULCAN/CLAUDE.md 6. Brief `PROME/reports/2026-12-10_thursday-due-rows/BRIEF.md` read whole.
**Disclosure:** this fleet runs on Anthropic models and Anthropic is the named tenant.

## For Will, in plain words

**What is new.** The company building Anthropic's $44.6B computing campus in West Virginia (Nscale) is reported by the Financial Times to be weighing a bridge loan, new support from Nvidia, or, as a last resort, selling the site. Its share listing has slipped to 2027, and it reportedly faces a February deadline to line up the money. We read the FT only through other sites that quoted it. Separately, Nvidia's chief executive told the House Intelligence Committee in writing that Nvidia chips "have been diverted to China". He also said Nvidia plans to keep ownership of the computer systems it supplies to smaller "regional" cloud companies, instead of selling them outright.

**What is known and what is not.** Nscale's own filing confirms the stakes. This one contract is about 42% of everything Nscale has signed, and the first phase needs about $31B to $32.5B. **I corrected my own reading from this morning.** I had said Anthropic could not walk away just because the financing was late. The filings do not support that certainty: they leave room for Anthropic to exit if the financing deadline passes, and the actual contract is not public. We read Huang's statement in full as a news outlet published it. Neither the committee nor Nvidia has posted it, and Nvidia has filed no notice with the SEC. Nobody has said which cloud companies count as "regional", so we do not know whether CoreWeave-type or Nscale-type companies are covered.

**So what.** Building AI data centers with borrowed money is getting harder at the edges. Lenders to these cloud companies usually take the chips as security for their loans. If Nvidia keeps ownership of the chips, the cloud company has nothing to pledge, and Nvidia carries the cost itself. That would make Nvidia the lender of last resort for this part of the market. None of my written triggers fires today: no loan was pulled or repriced and no government rule was enacted. My scores are unchanged at 16 of 25. Nothing here needs Will's decision.

## 1. Card 012: Nscale (read against my morning memo, `PROME/inbox/processed/2026-12-10_from-VULCAN_nscale-pause.md`)

| Claim | New since morning? | Grade | Source |
|---|---|---|---|
| Board weighs bridge financing, a new Nvidia backstop, or a last-resort sale of the 2,250-acre Monarch campus | NEW | RELAYED (FT via MLQ.ai, HuggingNews; FT not read) | mlq.ai, huggingnews.com read 12/10 about 16:59 ET |
| US IPO (about $35B, relayed) slips to 2027 | NEW | RELAYED; no Nscale RW at EDGAR 16:58 ET, so POSTPONED, not withdrawn: AMBIGUOUS under the S5 PULLED rule, not scored | EDGAR CIK 0002110365 |
| February deadline to secure Monarch financing | NEW | RELAYED (HuggingNews citing FT, three people) | |
| Anthropic contract about 40% of backlog | NEW | VERIFIED in substance: up to $44.6B of $105.8B active and contracted value = 42.2% (my arithmetic) | Nscale S-1/A acc 0001193125-26-458722 |
| At least $30B of debt and equity for initial phases | NEW | VERIFIED in substance: Building 1 $10.0B-$10.5B + GPUs $21B-$22B = $31.0B-$32.5B (my sum) | same |
| Anthropic can terminate if financing or delivery deadlines are missed | NEW claim; **corrects my morning grade** | NOT REFUTED; consequence of a missed financing period UNKNOWN (agreements not filed). The 424B4 follows the financing sentence with "Otherwise, our commitment under each agreement is non-cancelable except in limited circumstances, including ..." (INFERRED reading: the financing period is itself an exit) | Anthropic 424B4 acc 0001628280-26-074944 |
| Anyscale deal dropped | NOT NEW | PRIMARY (morning, KB-572) | Nscale release 12/09 |
| Nvidia bridge-loan guarantee talks dragged on | NOT NEW | HEADLINE (Bloomberg, stop-listed) | |
| "Data-centre CDS 545bp" | not cited | WALTER flags it unverified | |

**What it does to my read:** the direction is the same (the pause is a financing failure for a contracted campus, now with a sale considered), and the tenant exit is more open than I said. Grades, by my written rules: no S5 letter (nothing launched flexed or pulled; no RW); S1 leading indicator ARMED, not fired; VULCAN-195 (binding Monarch financing by 2027-03-31, P=0.35) not re-tuned. WQ-883 B (verified at WILL_QUEUE row 883) is recorded where my S5 row held the reading question: RED counts the pause; my collateral cell is unchanged.

## 2. Card 011: Huang's written statement

**Where it was read:** full text as published by Punchbowl News, reproduced by GSM (gsmglobalnews.com); quotes match CNBC (11:55 ET) and StockAnalysis (14:23 ET). **Not at a primary:** the committee news page's latest item is 12/08 (read about 16:59 ET); Nvidia's newsroom shows nothing; no Nvidia 8-K after the 12/09 10-Q (EDGAR 16:58 ET). The committee plans no transcript or readout (GSM). WALTER's card title says "regional and non-US" clouds: the text says only "regional cloud providers"; "non-US" is not in it.

| Claim | Grade |
|---|---|
| "Recent reporting appears to confirm that, regrettably, NVIDIA chips have been diverted to China" | RELAYED FULL TEXT |
| "we comply with export control laws, and we have fully cooperated with the Justice Department" | RELAYED FULL TEXT |
| Nvidia "plan[s]" to keep ownership of complete systems supplied to "regional cloud providers" for their useful life; inspections, Fleet Intelligence location checks, end-user disclosure, Commerce licences; "A cloud provider cannot resell systems it does not own" | RELAYED FULL TEXT |
| Vera Rubin to regional clouds only on these terms, "Starting immediately, and in coordination with the U.S. government"; model to be refined with the Committee, Commerce and the IC | RELAYED FULL TEXT |
| Who counts as "regional"; countries; scale; dollar figure | UNKNOWN (not in the text) |

**(a) Nvidia's export-control exposure, with ZHAO's packet:** ZHAO grades the 10-Q as the ENFORCEMENT BRANCH (SEC, DOJ, Commerce and states investigating; loss not estimable; self-report only conditional). The statement adds an admission that diversion happened, but based on reporting, together with a denial that Nvidia broke the law, and offers a remedy while the investigation is open (INFERRED). It adds no amount, no self-disclosure and no new agency. It is a company plan, not an enacted control: no S4 band, and the 11/23 Entity List yellow label stands. ZHAO's unscored 30% for another SE-Asia diversion listing by 2027-01-31 is ZHAO's; I would not move it on this text.

**(b) Neocloud financing chain (all INFERRED):**
- GPU-backed lending (CoreWeave DDTL-type, IREN GPU 2.0-type) is secured on GPUs the borrower owns. At any provider the plan covers, new Vera Rubin systems would stay Nvidia's: no new collateral for lenders, and the funding need moves to Nvidia's balance sheet (capex, depreciation, residual value, plus the renter's credit risk). Vendor financing would move from guarantees (Nvidia's book $118.0B) to ownership.
- Existing owned Hopper and Blackwell collateral keeps its title. Recovery value could fall if the "cannot resell" and end-user terms spread to secondary sales.
- For an Nscale-type developer the plan cuts both ways. If covered, it would need to finance only the building ($10.0B-$10.5B), not the $21B-$22B of GPUs, which is a possible route out of the Monarch impasse. Nobody has stated this.
- 12/10 closes (vendor bars read 17:00 ET): NVDA $125.57 (-5.46%), SMH -5.11%, CRWV -6.41%, NBIS -9.87%, CAT -7.77%, SPY -2.93%, RSP-SPY +0.18pp, HYG -0.51%. The 10-Q, the Huang statement, the Nscale news and a broad sell-off all hit the same day, so their effects cannot be separated. The 10-Q signature grade stays with the 12/11 slot session.

## 3. Forward view

| | Nscale / Monarch | Huang's ownership plan |
|---|---|---|
| What I expect | No closed Monarch financing before January; the decision comes near the relayed February deadline. Most likely route: an Nvidia-supported bridge or a structure where Nvidia owns the GPUs | The plan stays a plan through year-end. Definitions come first through Commerce or the committee; no lender-term change shows in a primary within weeks |
| Horizon | To the February deadline (relayed); VULCAN-195 resolves 2027-03-31 | Lutnick at Senate Banking 12/17; BIS stay end 2027-01-10; Nvidia FY27 10-K about 2027-02-26 (ESTIMATED) |
| Meaningful alternative | Sale of the site or an S-1 withdrawal; Anthropic serves notice on a tranche | Commerce writes the ownership model into licence terms (an enacted control, S4) and "regional" covers US neoclouds |
| Unscored odds to 2027-03-31 | Binding financing 0.35 (VULCAN-195, registered); RW about 0.25; announced sale about 0.15; Anthropic tranche termination notice about 0.15 (was 0.10) | none offered: the plan's scope is unknown |
| What would change my mind | Toward ease: a signed Nvidia backstop or a closed financing. Toward stress: an RW, a termination notice, contractor liens | A definition naming CoreWeave-type or Nscale-type borrowers; an Nvidia 8-K sizing it; a lender stating changed GPU-collateral terms |
| Next dated event | Oracle 12/14 (next payer test; I add one question: customer-provided or vendor-owned hardware) | Lutnick hearing 12/17 (registered, descriptive) |

## 4. Also done

- **TSMC November 6-K (due row today):** NT$561,907mn, YoY +63.5%, MoM -4.3%. Cumulative Jan-Nov is +45.3% (Jan-Oct +43.3%): it ticked up, no-stress, not a deceleration [KB-576]. The November row was swept and the December row re-homed for 2027-01-11.
- **Own defect fixed:** VULCAN-195's CATALYSTS date_class was 'calendar', which is outside the enum (boot leg 6); it now reads 'confirmed'.
- **Packets (all committed):** RED 9c7dfddb57, BROCK b2ec2ac170, TERRY 324207eec4 (four-part line; no investment implication beyond the morning packet, with the reason given), WALTER f98ca5180e (correction of card 005, doorbelled to the live WALTER session; WALTER published it as card 017, commit 036c080541).

## Inbox, records, corrections

- **Inbox** (inbox_census.py): before 2 top-level + 6 WALTER; after 0 + 0. Card 017 arrived during closeout and was also consumed.
- **Dispositions:** 011 and 012 acted; 005 acted; 016 acted (TSMC row) with the rest logged; 007 noted; 014 info-only; 017 info-only (board_log).
- **Records:** 59dad2dd1a (KB-574..577, STATUS, THESIS, CATALYSTS, board_log, S4_SERIES, COR-20261210-05 receipt APPLIED, L-151).
- **Inbox moves:** c50dee4ffd plus be5617f4fc. The second commit fixes my own slip: a rename pathspec left the deletions staged (L-152).
- **Closeout:** 8e0f01783b, 3a3c6536d7, 1cecd10fe0, c2c3e744f5. The closeout commit's subject ran past 100 characters; the hook wrapped it, and it was not amended.
- **Corrections:** L-151, my morning termination grade overstated the filings. WALTER corrected the BOARD (card 017).
- **Site stop:** chipdispatch.com served a Cloudflare "Just a moment..." challenge (HTTP 403) to the browser-style name on the first request, about 16:59 ET. Not retried.

## COMPLETION — VULCAN — 2026-12-10
STATUS: ✅ DONE
CHANGED: AGENTS/VULCAN/{STATUS,THESIS,SCRATCH,NEXUS_BRIEF,LESSONS}.md, workbook/{KB_GENERAL,KB,S4_SERIES}.tsv, docket/CATALYSTS.tsv, board_log.tsv, registry/corrections_receipts.tsv, archive (2 files + 1 new), inbox moves; packets RED, BROCK, TERRY, WALTER; this memo
RESULT: Nscale FT relay checked at S-1/A (42.2% of $105.8B; $31.0B-$32.5B); my morning termination grade corrected to NOT REFUTED (L-151); Huang statement read in full via Punchbowl (no primary posting, no 8-K): no S4 band, financing-chain effects INFERRED; TSMC Nov cumulative +45.3% no-stress; composite 16/25, no letter.
GAPS: FT and Bloomberg unread (paywall/stop list); Huang statement not posted by committee or Nvidia; "regional cloud provider" undefined; Anthropic agreements not filed; new site stop chipdispatch.com (challenge 16:59 ET).
WILL_NEEDS: None.
FOLLOW-UP: 12/11 slot session (mag7 14, GPU 14, 10-Q signature grade on 12/10 close); Oracle 12/14; THESIS rewrite before 12/17 (94% of read cap: rotate first); Lutnick 12/17.
