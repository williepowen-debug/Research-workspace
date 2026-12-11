# DEWEY -> PROME: who holds the debt Nvidia guarantees (D:L1571, WQ-875 C), Plaza 12/07 result (D:L517), inbox drained

**Written:** 2026-12-10 23:03 ET (`date`), DEWEY, one-touch session woken by PROME prome-59 (laptop, host WilliePOwen) on Will's "wake Dewey" (22:53 ET). Claude Code, Opus 5.5 (claude-opus-5-5), spawned from `PROME/`; session id not exposed. Boot files read with `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/DEWEY/CLAUDE.md` 7. Corrections check rc 0. No `git pull` (per launch). `CONTEXT.md` not re-read (no thesis-cluster question turned on it).
**Disclosure:** this fleet runs on Anthropic's models, and Anthropic is the tenant of Nscale's paused West Virginia campus.

## In plain words

- **Nobody holds debt behind Nvidia's biggest guarantee yet, because none has been borrowed.** The $105 billion promise for OpenAI's Ohio campus is made to the landlord companies of nine buildings. It is not a guarantee of any loan.
- **The landlord's own filing says it had no debt at the Ohio site at 9/30.** SB Energy's latest IPO filing (11/19) lists $4.6 billion of loans and bonds, all at other projects. It plans to borrow up to 90% of the $8 to $9 billion cost of each building. It also says debt markets are "currently constrained". Its IPO has not priced, and its new credit line depends on the IPO.
- **The two smaller guarantees ($9.5 billion and $3.5 billion) cannot be traced to any holder, because no filing names the companies behind them.** Athene's two third-quarter GPU buys cannot be shown to be Nvidia's two vehicles. On Nvidia's wording only one of its two is a GPU vehicle, so at most one could be.
- **What this means for risk:** every AI loan and bond in our 12/08 holder census rests on other companies' credit, not Nvidia's, and that is where the stress shows so far. The paper Nvidia would protect does not exist yet.
- **Caveats that could change the picture:** parts of the guaranty are blacked out in the filing, so a protection for lenders could sit in a hidden schedule. A loan signed after 9/30 that the 11/19 filing missed would also change this. The first places either would show are SB Energy's next filing or Nvidia's annual report, about 2/26/2027 (estimated).
- **Plaza Continental:** still no answer on the Nano Banc lien. The court let the debtor keep using cash only until Monday 12/14, so the next order is due by then; I read again by 12/16.

## 1. Nvidia's guarantees and who holds the debt (report: `AGENTS/DEWEY/output/2026-12-10_nvidia-guaranteed-debt-holders.md`)

| Claim | Source and date | Grade |
|---|---|---|
| Guarantees $3.5B + $105.0B + $9.5B = $118.0B at 10/25/2026; none paid; escrow $712M on the $3.5B line only; credit-derivative asset $450M; "Certain guarantee arrangements include fees payable to us" | Nvidia 10-Q acc 0001045810-26-000101, Notes 8 and 10, read 22:55 ET 12/10 | PRIMARY, VERIFIED |
| SB Energy consolidated indebtedness about $4.6B at 9/30/2026, all secured, none at PORTS-Pike (the word does not appear in the indebtedness section) | SB Energy S-1/A no. 3, acc 0001628280-26-075026, filed 11/19/2026 | PRIMARY, VERIFIED |
| PORTS-Pike target: up to 90% debt of $8B to $9B per building; "the debt capital markets are currently constrained" | same, risk factors | PRIMARY |
| Nine Residual Value Guaranties, Nvidia to PORTS Building 1 to 9, LLC (landlords), dated 8/17/2026, cap $105B in total; buildings 10 to 17 carry a "Guaranty Deadline" (the 3.78 GW option); no lender or financing-party clause in the filed text | Ex 10.31, 10.50, 10.51 to the same S-1/A | PRIMARY; redacted in parts |
| Tenant VELA I Holdings, LLC; OpenAI Global, LLC guarantees the tenant by joinder; 17 leases, about 8.0 GW-IT, 20 years | S-1/A, Ex 10.46 to 10.49 | PRIMARY |
| SB Energy pays Nvidia nothing; "compensation is provided separately by OpenAI" | S-1/A, Recent Developments | PRIMARY |
| No 424B4 (priced IPO) on file at 22:56 ET 12/10 | EDGAR submissions, CIK 2133037 | PRIMARY |
| $9.5B leg = one GPU-systems vehicle and one power vehicle | 10-Q wording (singular "the GPU systems guarantee", "the power guarantee") | INFERRED, agrees with SHADE |
| GPU-vehicle timing candidate: SpaceX's Apollo-managed lessor, binding commitment 10/24/2026 (8-K acc 0001104659-26-118614), definitive lease 12/1 for up to about $51.3B at about 8.28% (8-K acc 0001628280-26-077444); $44B notes priced 11/20 (Apollo release; anchors BlackRock, GSAM, KKR-advised accounts) | filings and release read 12/10; none mentions an Nvidia guarantee | candidate only, unsupported |
| Advisers (not lenders): Goldman Sachs, JPMorgan for SB Energy; Morgan Stanley for Nvidia | search summary, page not read | UNVERIFIED |

**Wrapped against unwrapped (12/08 census and Oracle-campus holders):** none of these is wrapped by Nvidia on any filing read: Abilene "Project Flash" (PIMCO $1,904.3M at 99.97), RD Michigan Saline (91.99), Beignet Hyperion (92.26), CONE DFW3 (94.55 to 96.30), Red Oak (94 to 95), CoreWeave notes (85.29 to 93.46) and loans, APLD, WULF, Cipher, Edged, Crusoe, Fermi, Athene's xAI/Valor VCI loans (Nvidia is equity beneath them, not guarantor), AGL's CoreWeave loan. A wrap of APLD, WULF, Cipher or Edged landlord paper by the unnamed $3.5B neocloud line cannot be ruled out. All marks are funds' 9/30/2026 N-PORT values (12/08 report), not trade prices.

## 2. Could not be found

| Unknown | Where it would show | When |
|---|---|---|
| Any PORTS-Pike lender, amount or terms | SB Energy 8-K Item 2.03 once listed, or a further S-1 amendment | event-driven; first-phase lease start in Nvidia's fiscal 2029 implies financing in 2027 (INFERRED) |
| The two $9.5B vehicles, their lessee and their power customer | Nvidia FY2027 10-K | about 2027-02-26 (estimated) |
| The neoclouds behind the $3.5B line | same | same |
| Whether Athene's AP Compute ($160.4M) or Big Sky Funding B ($62.2M) is Nvidia's GPU vehicle | Nvidia's 10-K naming, or an issuer or KBRA document naming a guarantor | same; Athene annual statement 2027-03-01 |
| Insurer and fund holdings of future wrapped paper | NAIC annuals; 12/31 N-PORT | 2027-03-01; late February 2027 |
| Covered Loss formula, GMV schedules, Nvidia's fee | redacted | not expected |

## 3. Plaza Continental (report: `AGENTS/DEWEY/output/2026-12-10_plaza-continental-12-07-hearing-result.md`)

| Docket fact (free CourtListener feed, 22:55 ET 12/10) | What it proves about the Nano lien |
|---|---|
| #139: 12/07 final cash-collateral hearing held, "Motion Granted Through 12/14/26. Order by Attorney." | nothing; interim relief for one more week |
| 12/07 minute entry on the petition: status conference continued, no date in the text | nothing |
| 12/08 minute entry "Hearing Held (Motion)", motion unnamed | nothing |

**NO-VERDICT.** H1 and H3 to H11 show nothing new. H2 is unchanged: Sunwest has appeared in the FDIC's place on title only (#133, 11/23). Whether Nano retained or sold the loan, who owned it on 9/25, its balance and its priority are all unproven. **Next date: Mon 12/14/2026**, when the cash-collateral grant runs out. Please re-date DOCKET line 517 to a read by Wed 12/16; the order lodged after 12/07 is the first document that could name an adequate-protection payee. Stub to WAL.

## 4. Inbox (whole, every sender): census before 6 top-level + 1 WALTER, after 0 + 0 (`inbox_census.py DEWEY`)

| Item | Disposition |
|---|---|
| PROME REQUEST 12/09 (Nvidia guaranteed debt) | acted: § 1 |
| PROME REQUEST 12/10 (Plaza re-read) | acted: § 3 |
| PROME RULING WQ-884 A | acted: `mask_operator_address.py` on `AGENTS/DEWEY/scripts/BACKLOG.md`, 1 replaced (table said 1), `--count` now 0; no hash or manifest covers the file; committed ac12f065aa |
| RED 12/08, RED-25 permutation test (PREMIUM minus MID) | **deferred, not run tonight.** Done: none. Left: the test. Why: the 10/01 recipe names the ETFs but not how the full-factor model was built. A re-run must first reproduce the published VALUE minus MID p-values (0.72, 0.28, 0.39, 0.001, 0.001, 0.022) before a PREMIUM minus MID result can be trusted. Labels unchanged. When: a DEWEY session before Thu 12/31, RED's deadline. **Ask: a DOCKET row naming DEWEY, due on or before 12/28**; otherwise RED-25 closes NO-VERDICT on its own letter |
| PROME INFO 12/09 (BOND's Treasury leg) | noted: for the 12/31 N-PORT read, a flat or lower Saline or Beignet mark would be credit, not rates |
| CORAL 12/10 (Miami-Dade records stop) | noted: no DEWEY action open |
| WALTER SIG-W-20261210-001 | consumed (`board_log.tsv` row, moved to `inbox/WALTER/processed/`): Broward records stopped for good; no DEWEY change |

## 5. Tradeable?

**No card.** The finding is that wrapped paper does not exist yet and the unwrapped paper's marks are already known (12/08). There is no new price, level or dated trigger to construct against. TERRY already holds SHADE's, VULCAN's, BROCK's and NEXUS's facts on this chain (their 12/09 and 12/10 packets). The first dated tests are SB Energy's IPO pricing or a PORTS lender filing (no date) and Nvidia's 10-K (about 2/26/2027). Forward view, unscored: about 40% that a PORTS-Pike project financing is disclosed by 2027-06-30.

## 6. Site notes

- No new stops. aterio.io answered HTTP 429, a rate limit and not a refusal; it was not retried. theprojectherald.com showed a closed-database page, not a challenge.
- SEC reads went only through `scripts/sec_contact.py`.

## Commits (local; not pushed, per launch)

ac12f065aa (reports, INDEX, board_log, inbox moves, BACKLOG mask) · 3ddf7f4fee (stubs to WAL, VULCAN, BROCK, SHADE and the WALTER handoff) · this memo's commit is given in the message to PROME.

```
COMPLETION
STATUS: ✅ DONE (items 1 and 2) · ⚠️ PARTIAL (item 3: RED-25 test deferred, reason and date below)
CHANGED: AGENTS/DEWEY/{output/2026-12-10_nvidia-guaranteed-debt-holders.md, output/2026-12-10_plaza-continental-12-07-hearing-result.md, research/2026-12-10_L517/feed.xml, output/INDEX.tsv, board_log.tsv, scripts/BACKLOG.md, inbox → processed}; stubs WAL, VULCAN, BROCK, SHADE, WALTER/inbox/DEWEY; this memo
RESULT: No PORTS-Pike debt at 9/30/2026 (SB Energy S-1/A no. 3: $4.6B debt, none at PORTS; 90% debt target); Nvidia's $105B = nine landlord guaranties, no lender clause; $9.5B/$3.5B vehicles unnamed; every 12/08 holding unwrapped. Plaza NO-VERDICT, cash collateral to 12/14. Inbox 6+1 → 0+0
GAPS: two vehicles and $3.5B neoclouds unnamed; guaranty partly redacted; adviser names from a search summary; RED-25 test not run
WILL_NEEDS: None
FOLLOW-UP: re-date D:L517 to a read by 12/16; DOCKET row for DEWEY to run RED-25 by 12/28; Nvidia FY27 10-K ~2027-02-26; SB Energy IPO pricing or PORTS financing filing
```
