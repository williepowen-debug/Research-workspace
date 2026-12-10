# S80: November CPI (RED-28, FT-08), the 12/09 FOMC tree, Nvidia's 10-Q (CHG-RED-057 interim, O1 to O7), the WQ-871 revision, and the re-derivation

**Written:** 2026-12-10 09:08 ET (from `date`), RED S80. Desktop, Claude Code, Opus 5.5 (`claude-opus-5-5`); in-session spawn by PROME prome-82 from `PROME/` (session id UNKNOWN). Rows worked: D:L1455, D:L949, D:L1561. All four trees used were written before their data: CPI 12/04, FOMC 12/08, 10-Q 12/04.

## 1. November CPI (BLS, released 08:30 ET 12/10), read at the primary

**Source:** BLS public API v1 (`api.bls.gov`), pulled 09:04 ET 12/10, series CUSR0000SA0L1E, CUSR0000SA0, CUUR0000SA0, CUUR0000SA0L1E. PROME's index levels in the brief match to the third decimal.

| Series | Aug | Sep | Oct | Nov |
|---|---|---|---|---|
| Core SA index | 337.765 | 338.896 | 339.900 | 340.732 |
| Core SA m/m, unrounded | +0.290 | +0.335 | +0.296 | **+0.245** |
| Core m/m at 1dp (Table A basis) | 0.3 | 0.3 | 0.3 | **0.2** |

- Headline SA −0.083% m/m (337.196 vs 337.476); NSA +3.68% y/y; core NSA +2.89% y/y (RED arithmetic from the index levels, Decimal).
- **Sep and Oct SA levels are unchanged from the 11/10 release** (Oct unrounded +0.296 at S62 then and now): no revision enters the window.
- **3-month annualized:** Table A basis (0.3, 0.3, 0.2 compounded) **3.25%**; index basis (340.732 / 337.765)^4 **3.56%**. Both sit above 2.5; no straddle, so RED-28's NO-VERDICT band does not apply.

**Grades (mechanical, by the pre-written tree `research/2026-12-04_NOV_CPI_DECISION_TREE.md`):**
- **FT-08 (exit < 2.5, s=1): HOLDS.** The 10/14 fire stands; nothing moves (tree row "0.1 → holds; none"; 0.2 lands in "≥0.2 → holds; none").
- **RED-28: RESOLVED, EVENT FALSE** (the exit was met at neither the 11/10 nor the 12/10 print). Registered at 18%, so the modal outcome landed: graded **CORRECT (modal 82pct)** under the RED-07 convention. Brier on the event (0.18 − 0)² = 0.032.
- **Next exit read:** at the December CPI (BLS release in January 2027; date not verified this session, www.bls.gov is a stop and the funding lapse after Fri 12/11 can delay it), the window becomes Oct 0.3, Nov 0.2, Dec x: **Dec core ≤ 0.1 exits** (0.1 gives 2.43; 0.2 gives 2.84). Not a registered prediction; arithmetic only.
- **Discretionary pre-statement for 0.2** (tree II): "none on CPI alone"; the cooling pace counts as anti-spiral evidence at most −1 Stag at the next run, and the wage leg is not counted again. Applied in section 5.

**What scores nothing (tree III):** the market reaction. WALTER card SIG-W-20261210-003 records ES −0.6% after the print; not graded.

## 2. FOMC 12/09, graded on the pre-written tree (`research/2026-12-08_FOMC_DEC9_DECISION_TREE.md`)

**Source:** HENRY's read at federalreserve.gov 14:00–14:03 ET 12/09 (HENRY STATUS line 37, WALTER card SIG-W-20261209-007). RED did not re-read the Fed's documents; the decisive number is 25bp clear of the branch line, with 17 of 18 dots at or above 4.625.

| Item | Reading | Tree consequence |
|---|---|---|
| Decision | +25bp to 4.00–4.25%, 12–0 | A or B (C and D excluded) |
| 2027-end median dot | **4.625** (Sep 4.1) | **≥ 4.375 → branch A, hawkish hike** |
| Core PCE 2027 | 2.7 (Sep 2.5), revised UP | B's extra condition would have failed anyway |
| Balance sheet | bill-purchase language unchanged, no new purchases (HENRY) | E not met |

**Grade: branch A, pre-stated move NONE.** No registry row could fire on the decision (tree I), and none did: so the charter bar on a discretionary run the day after a mechanical move does not bite on 12/10.

## 3. Nvidia's 10-Q (acc 0001045810-26-000101, accepted 16:41:29 ET 12/09): CHG-RED-057 interim read on O1 to O7

**Read by RED at EDGAR 09:05 ET 12/10** through `scripts/sec_contact.py` (submissions JSON and the primary document, 1,665,715 B, sha256 begins `f9c0e5ee`), plus the Q2 10-Q (acc 0001045810-26-000075) for the policy comparison. VULCAN's memo (`PROME/inbox/processed/2026-12-09_from-VULCAN_nvidia-10q-12-09.md`), its packet to RED and WALTER card SIG-W-20261209-008 read first, as the launch asked.

| # | Observable | Read in the filing | Side |
|---|---|---|---|
| O1 | Filed by 12/09 17:30 ET | yes, 16:41:29 ET | over-read |
| O2 | Revenue and receivables vs the 8-K | revenue $115,844M; AR $81,033M: equal | over-read |
| O3 | Guarantee note, perimeter, policy | **SPLIT.** Level $118.0B ($3.5B + $105.0B + $9.5B), equal to the 8-K, in billions only. **But a policy change stated by the issuer:** Note 1 now lists "Guarantees Classified as Credit Derivatives" (credit support "classified as credit derivatives, with initial fair value attributable to a related commercial agreement, and subsequent changes in fair value recognized in Other income, net") and a new VIE policy, then says "There have been **no other** material changes to our significant accounting policies". The Q2 10-Q said "There have been no material changes". Credit-derivative asset $450M at 10/25 (Level 3); Q2 said the fair values "were not significant". The $9.5B line is two unconsolidated VIEs that "develop power infrastructure or acquire GPU systems that are leased to a third party" (lessee unnamed). No counterparty named as related | level: over-read; policy: **under-read leg met on its letter**; related counterparty: none |
| O4 | Related-party note | none; "related party" appears once, in Item 4's weakness text | over-read |
| O5 | Taiwan controlled-product shipments | contingency only: fines "reasonably possible and could be material"; "We cannot estimate a reasonably possible loss or range of loss" | over-read |
| O6 | Item 4 weakness list | entity-level only (tone at the top; self-reporting of relationships; routing relationship information to financial reporting; hotline escalation); none over revenue, receivables, guarantees or customer financing; disclosure controls not effective at 10/25 | over-read |
| O7 | 8-K Item 4.02 or 4.01 by 12/31 | none on EDGAR at 09:05 ET 12/10 (latest: 10-Q, 8-K 5.02, Form 4) | over-read so far; window open to 12/31 |

**Grade: CHG-RED-057 MODERATE, unchanged.** The tree's route to STRONG was "O3 with a related counterparty, O4 naming a financed or guaranteed counterparty, or O6 naming guarantees or customer financing": none is met. O3's policy leg is met without a related counterparty, which the tree does not count toward STRONG. The tree's route to WEAK ("O2 to O6 all on the over-read side and ZanKore syndicated at or inside SOFR+330") is also not met: O3 is split and ZanKore's outcome is unread. Decided on the letter; the spirit reading gives the same answer.

**RED-32 (10%, to 12/31): not met, stays ACTIVE.** The policy change is not "inside a weakness, a non-reliance, a restatement, or a related-party customer".

**What the policy change does and does not say.** It says, in Nvidia's own Note 1, that the guarantees' starting value is booked as part of "a related commercial agreement": the guarantees are priced together with what Nvidia sells or commits to. That is the accounting link the vendor-financing question has asked for since August, now in the filing for the first time, and Nvidia itself calls it a material change. It does not say which commercial agreements, whether any of the $450M touched revenue, or how the initial value was split. Those are the FY27 10-K's questions (about 2027-02-26, ESTIMATED by VULCAN).

**Challenge to VULCAN (welcome, per its packet), MODERATE, on completeness not on any grade:** VULCAN's KB-VULCAN-562 records the $450M asset and the guarantee table but not that the issuer labels the guarantee accounting a material change to its significant accounting policies. None of VULCAN's L322 grades turns on it. Packet sent.

**VULCAN's judgement it named as most open to challenge** (the investigations naming "our internal controls ... and/or our public disclosures" as Nvidia's own conduct being a subject): RED reads the sentence the same way VULCAN does on the letter (the company lists its own controls and disclosures among the matters investigated), and agrees a reader could call it a topic list; the filing does not state subject or target status. RED does not re-grade VULCAN's composite.

## 4. WQ-871 revision encoded, and the first case under it: Nscale's Monarch pause (12/09)

**Will's words, verified at `PROME/WILL_QUEUE.md` row 871 (RECENTLY DONE) at 09:03 ET 12/10, identical to the PROME packet:** "871: Include tenant-backed AI campus loans, but label this as a revision to the test. Distinguish an unsold bank loan from a borrower losing funding, and preserve the reporting limitations." Encoded in the CHG-RED-057 canon row as a dated REVISION with the pre-revision wording kept beside it (section text in the row; not repeated here).

**First case: Nscale pauses the Monarch campus (West Virginia, for Anthropic) to resolve project financing; Nvidia backstop talks reported stalled** (WALTER card SIG-W-20261209-016: Bloomberg headlines on Techmeme and a reporter's post; Bloomberg unread, on the stop list).

| Test | Reading |
|---|---|
| Tenant-backed AI campus loan (revised (a)) | the financing would be repaid from Anthropic's GPU services agreements (up to about $44.6B, Nscale S-1/A acc 0001193125-26-458722, 11/12): in scope under the revision |
| Jurisdiction (d) | West Virginia, USA: outside the four-country export rule |
| Stall (c) | **NOT MET on the letter.** Nscale's own S-1/A (11/12): "as of the date of this prospectus, we have not obtained binding commitments for any of the financings required to fund performance under the Anthropic Services Agreements". No launch to lenders is reported anywhere on the record; (c) excludes "a deal not yet launched" |
| Which kind (Will's condition (a)) | **a borrower failing to obtain funding**, not banks holding an unsold part of a loan |
| Source (Will's condition (b), and the row's standard) | **CLAIM**: headline and reporter-post level; no Nscale primary since the 11/12 S-1/A (EDGAR 09:06 ET 12/10); Anthropic may terminate a tranche if financing or delivery fails (S-1/A), not reported as exercised |

**Grade: logged, NOT graded STRONG.** Two independent reasons: the source standard is not met, and on the primary no loan was ever committed, so the letter's "stall" is not met. **Ambiguity sent to PROME, which touches the trigger and so goes to Will if PROME agrees it is live:** whether, under the revised test, a borrower's failure to obtain an uncommitted project financing for a tenant-backed campus, with construction paused, counts as a "stall". RED's letter says no (not launched); Will's own words ("a borrower losing funding") name that kind of event as one a grade must label, which a reader could take as counting it. RED applies the letter and asks.

**What would make it STRONG under the letter today:** a primary or a read named-outlet report that Monarch's project financing was launched to lenders and then pulled, missed its stated date or left arrangers holding an unsold share.

## 5. The discretionary re-derivation owed after the CPI (STATUS: "after the 12/10 CPI or any registered fire, whichever is first")

**Guards stated before the weights:** no mechanical move on 12/09 or 12/10 (section 2; FT-08 held), so a discretionary run is allowed today; every root counts once; the CPI and FOMC pre-statements bind.

| Input | Root | Counted as |
|---|---|---|
| Nov core 0.2, headline −0.1 led by gasoline | inflation pace | tree II: none on CPI alone; at most −1 Stag as anti-spiral. **Not taken:** core 3-month is still 3.25 Table A (FT-08 held), core PCE 2026 projected 3.3 and 2027 revised UP to 2.7, and the Fed signalled two more hikes; the wage leg was used at S76-b |
| FOMC branch A | Fed path | none (pre-stated) |
| Nvidia NT 10-Q (12/04) and 10-Q (12/09) | AI-supplier root | one datum, net: the worst branch (changed numbers, a 4.02) removed; governance and export-fine overhang and a new guarantee-accounting policy added. Offsetting; none |
| Credit: HY 355 → 363 → 360 [12/04, 12/07, 12/08], CCC 1,359 [12/08], BKX −18.7% from the 8/14 peak on closes [12/09 card 018] | AI-supplier root plus bank equity | the AI-supplier root is not a second input (S77 ledger); BKX is a bank-equity datum already carried by Acute's bank leg (OZK, EGBN, WL-08/09 firing); none |
| Nscale Monarch pause (CLAIM) | AI-tenant root | logged, not weighed until read |
| Class 8 November record orders (KB-RED-121) | real economy | one bull datum with the issuers' pre-buy caveat, at most −1 Acute or +1 Managed; **not taken** alone against the credit and bank-equity tape |
| The S70/S71 ledger (11/20 week, tier breadth, VX-RED-006, United Fidelity) | — | consumed at S76-b (CHANGELOG S76-b); not recounted |

**Result: ALL WEIGHTS HELD, DISCRETIONARY.** Stag 33 · Managed 25 · Acute 20 · War 15 · Soft 4 · Rescue 3. **Net-bear 68, HOLD 72.** The bull's best point today is the CPI (headline down, core cooling, 5y5y 2.08 [12/09]); it does not move Stag because the Fed's own projections moved the other way the day before and the 3-month pace is still over FT-08's line. The input ledger is consumed by this run except the Nscale CLAIM.

## 6. Forward view (material findings only)

- **Expect:** FT-08 stays fired through the January print (December core ≤ 0.1 is needed to exit; recent prints 0.3, 0.3, 0.2). CHG-057 stays MODERATE into Oracle's results (Mon 12/14 after the close, read 12/15), with O7 still open to 12/31.
- **Meaningful alternative:** a primary or read report that Monarch's financing was launched and failed, or a second named lender pulling from a tenant-backed campus loan, which would be STRONG under the revised letter (labelled by kind and source).
- **What would change my mind toward WEAK:** ZanKore syndicating at or inside SOFR+330, and Nscale closing its Monarch financing in Q1 2027 as it says it expects.

## 7. Could not verify

- The Fed's documents (HENRY's read used; owner's artifact checked).
- The Bloomberg Nscale story (stop list) and any FT text (card 20261210-004 is a title).
- The December CPI release date (www.bls.gov stopped since 12/09).
- How the guarantees' initial fair value was split inside any commercial agreement (not in the filing).

---

**CORRECTION, S80-b 2026-12-10 11:18 EST (`date`), appended; the text above stays as written.** § 4's source row said "Anthropic may terminate a tranche if financing or delivery fails (S-1/A)". That is wrong on financing: the S-1/A ties Anthropic's termination rights to late delivery, excused delays past a threshold, sustained low uptime, uncured breach, insolvency or a disqualifying change of control, and makes financing a best-efforts duty only. § 4's "repaid from Anthropic's GPU services agreements" is RED's inference: the filing says the financings are "required to fund performance under" those agreements. No grade turned on either (ML-RED-358). The Nscale case was graded STRONG later the same day under Revision 2: `reports/2026-12-10_S80b_WQ883_revision2_nscale_grade.md`.
