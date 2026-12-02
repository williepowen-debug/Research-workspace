# Do more written-off subprime auto loans end with no car recovered in border states? Loan-level test, 2023–2026 (OTTO "Invisible Exit")
**Date:** 2026-12-02, run 01:15–01:19 ET (`date`) | **Mode:** Thesis | **Confidence:** High on the registered verdict and on the instrument finding (counts read from primary filings, author-tested, synthetic positive and null controls); Low on anything about borrower behaviour. No independent read yet.
**Commission:** Will, DEWEY chat 2026-12-02 00:45 ET (*"A Run it"*); registered as WILL_QUEUE 805 A (PROME record `PROME/proposals/2026-12-02_wq805-806-RULED.md`, `d80a0f9a59`). Design fixed before any study pull: `research/2026-12-02_otto-loan-level-feasibility/DESIGN_DRAFT.md` (v2 `b3cc735044`, ruling `042108fd60`, addenda A1 `6b4d7df5cc`, A2 `082d73d1b8`).

## Key Finding
**Registered verdict: NO VERDICT.** Across 9 public subprime trusts (Exeter, Santander, Bridgecrest), border states' share of written-off loans with no car recovered 6 months later rose **+2.21 percentage points more** than other states' between write-offs of 2023-07–2024-12 and 2025-07–2026-04, with a 95% interval of **−1.54 to +6.25** (CONSISTENT needed ≥ +3.0 with the interval above 0; INCONSISTENT needed ≤ +1.0 or an upper end below +3.0). Under OTTO's mapping fixed before the data (Will-accepted), **nothing moves**.

**⚠️ The more important finding is about the instrument:** at **Exeter and Bridgecrest the repossession flag was not being filled in for most of the "before" period** (Exeter files to February 2025, Bridgecrest to September 2024), so for those two lenders the registered contrast compares a near-empty field with a working one. **Only Santander's flag is usable across the whole window**; on Santander alone (exploratory, not graded) the contrast is **+5.47 pp, interval −0.04 to +10.28**: also no verdict, and its sensitivity checks run from −0.62 to +9.79. The test as registered cannot answer OTTO's question for two of the three lenders.

## Evidence

**Data** `[PRIMARY: SEC EDGAR, Form ABS-EE Exhibit 102, every monthly filing for each trust, pulled 2026-12-02 00:47–01:13 ET]`: 397 monthly loan files for the 9 graded trusts (EART 2022-2, 2022-3, 2023-1, 2024-1; SDART 2022-6, 2023-1, 2024-1; BLAST 2023-1, 2024-1), plus 46 for AmeriCredit 2023-1 (dropped before any outcome, addendum A1). 150,803 write-offs identified; 89,802 fall in the two graded periods with a 6-month follow-up file. Per-file accession, period, loan count, bytes and sha256: `research/2026-12-02_otto-loan-level-feasibility/manifest_2026-12-02.tsv` (453 rows; 10 are identical re-downloads by parallel workers, same sha256).

**Gate G1 (does the flag update after write-off?): PASS.** Of April 2026 write-offs, the share flipping from not-repossessed to repossessed by the October file: Exeter 22–37 per trust, Santander 29–58, Bridgecrest 195–234 of 290–342; reverse flips at most 1 per trust (≤0.4%).

**Graded contrast** (`results_graded.json`; reweighted to the "before" mix of credit-score band × loan age × quarter of year, within issuer):

| Issuer (weight) | Border before → after | Other before → after | Contrast |
|---|---|---|---|
| Exeter (41,086) | 79.9% → 31.1% | 80.2% → 31.7% | −0.36 pp |
| Santander (30,767) | 34.4% → 35.1% | 40.7% → 35.9% | +5.47 pp |
| Bridgecrest (17,949) | 22.7% → 23.1% | 24.8% → 22.7% | +2.52 pp |
| **Pooled** | | | **+2.21 pp [−1.54, +6.25] → NO VERDICT** |

Cells: border before 15,363 · after 7,852; other before 44,752 · after 21,835 (all above the 300 floor). 2,000 resamples, none failed. ⚠️ Loans with no matching score × age × quarter cell in the other period were dropped: 23–42% per issuer-group (Bridgecrest highest), so the reweighted shares rest on the overlapping part of each book only.

**The instrument break** (share of a trust's written-off loans flagged repossessed, file by file):

| Trust | Before the change | Change | After |
|---|---|---|---|
| EART 2022-3 | 86% (07/2022) falling steadily to 6% (01/2024–02/2025) | March 2025 file: 64% | 62–71% to 10/2026 |
| BLAST 2023-1 | 7–33% (10/2023–09/2024) | October 2024 file: 64% | 64–75% |
| SDART 2022-6 | 46–64% | none | 59–66% |

By write-off quarter, read 6 months later: Exeter 96–99% "not repossessed" for 2023Q1–2024Q2 write-offs, then 35% (2024Q4) and 19–33% after; Bridgecrest 99–100% for 2023Q4–2024Q1, then 19–27%; Santander 31–40% throughout. An all-but-100% unrecovered rate is not credible as behaviour; it is the field not being populated, then populated (and older loans backfilled in later files, which is why the October 2026 file shows 71% repossessed across all Exeter 2022-3 write-offs).

**Reported lines (fixed before the run, ungraded):**

| Line | Result |
|---|---|
| Calendar-matched periods | +2.32 pp (Bridgecrest −3.55, Exeter −0.89, Santander +9.79) |
| 2022–2023 trusts only | **−5.24 pp** (Bridgecrest −17.44, Exeter −4.97, Santander −0.62) |
| Florida vs non-border states | −5.01 pp (Bridgecrest +2.0, Exeter −8.34, Santander −4.73) |
| Santander raw shares (the clean instrument) | border 32.7% → 32.4%; other 39.2% → 36.7%; Florida 31.1% → 26.4%; all 37.5% → 35.6% |
| Months from first 30+ days late to write-off (median) | roughly doubled for every group (e.g. Exeter border 7 → 15, other 8 → 17); border ≈ other. Mechanical: "first time ever 30+ late" grows with loan age, and the "after" write-offs come from older loans. Uninformative |
| Bridgecrest 6 vs 12 months ("before" write-offs) | 39.1% vs 21.7% not repossessed (n 10,055), but inside its broken window: not readable |

## Counter-Evidence
- **Against the hypothesis:** at Santander, the one clean instrument, border-state write-offs end unrecovered **less** often than other states' in both periods (32.7% vs 39.2% before; 32.4% vs 36.7% after); the overall unrecovered share fell slightly (37.5% → 35.6%); Florida fell (31.1% → 26.4%). On the older trusts alone the contrast is negative (−5.24).
- **For it, weakly:** Santander's pooled contrast is +5.47 and +9.79 on matched calendar months, both positive, driven by "other" states improving while border states stayed flat. The interval touches zero, and the 2022–2023-only check (−0.62) does not reproduce it.
- **What the design cannot separate even where the flag works** (stated in advance): bankruptcy, insurance total losses, lender policy changes that hit border states harder, state law, repossession-agent capacity. The borrower's state does not identify immigrant borrowers.

## Source Quality Assessment
Primary filings, every monthly file, reconciled at feasibility to each trust's 10-D (balances to the cent, delinquency buckets exact). Code tested on synthetic data with known answers (+10/0/+5 recovered as +9.06/+1.34/+5.20); one bug, found on the first real run and fixed before any outcome was computed, is recorded with a regression test (`CONTROL_TEST.md`, `cf17fc4f67`). **The gap:** Gate G1 checked flag behaviour only on 2026 data, so it could not see that the field was unpopulated in 2023–2024 at two lenders; the break was found by inspecting the results, after the graded number existed. It does not change the registered verdict; it changes what the verdict can mean. Santander drops 7–9% of its write-offs from the follow-up file (1,015–1,406 per trust), cause not established.

## Forward view (Will 11/19)
- **Expectation (DEWEY's judgment, about 70%):** no border-specific rise of 3 points or more in unrecovered write-offs appears on public shelves once tested on valid data. Why: the one clean lender shows border states flat and below other states, and Florida falling.
- **Meaningful alternative (about 30%):** a rise concentrated in 2026 write-offs that a 2025-based window dilutes.
- **Horizon and the test that would settle it:** all three lenders' flags work from early 2025, so a fresh pre-registered test comparing write-offs of 2025-07–2026-04 with 2026-07–2027-04 becomes readable in about November 2027 (6-month follow-up). A Santander-only test over the existing window could run now, but it would be designed after seeing these numbers and should be labelled so.
- **What would change this view:** a Santander or post-2025 contrast at or above +3 pp with an interval clear of zero, or a lender disclosing skip or unrecovered-vehicle counts by state.

## References
- SEC EDGAR submissions and archives for trust CIKs 1920761, 1931330, 1964225, 2005087, 1943670, 1959826, 2004812, 1993328, 2006743 (and 1963240, not graded), accessed 2026-12-02; per-file list in `manifest_2026-12-02.tsv`.
- Design, ruling and addenda: `research/2026-12-02_otto-loan-level-feasibility/DESIGN_DRAFT.md`; feasibility: `READOUT.md` there; OTTO's read: `inbox/processed/2026-12-02_from-OTTO_loan-level-design-read.md`.
- Results: `results_graded.json`, `results_exploratory_santander_only.json` in the same folder. Code: `fetch_extract.py`, `analyze.py` there.

## Process Report
**Pulls:** 453 SEC loan files (about 65.6 GB streamed, never stored raw; compact extracts at `~/dewey_data/loanlevel_2026-12/` on the laptop, outside the repo), one submissions page per trust per worker and one index per filing (counts not logged). Two transient errors (an IncompleteRead, a 502), both retried successfully; no refusals. Four parallel workers; first single-worker attempt stopped for speed.
**Data gaps:** repossession flag unpopulated at Exeter (to 02/2025) and Bridgecrest (to 09/2024); Santander's 7–9% follow-up drop unexplained; GM Financial not graded.
**Source frustrations:** none at SEC. The instrument problem was in the data, not the access.
**Confidence:** High that the registered result is NO VERDICT and that two lenders' flags broke; Low on any behavioural reading.
**If I had more time/tools:** a flag-stability check over the whole window should have been part of Gate G1; it is the first thing any rerun's design should include.
**Suggestions:** promote `fetch_extract.py` to `scripts/` (needs Will's word under the build gate) if a forward test is commissioned; OTTO's SDT is unaffected (it reads Exeter's 10-D recovery rate, a different source).
