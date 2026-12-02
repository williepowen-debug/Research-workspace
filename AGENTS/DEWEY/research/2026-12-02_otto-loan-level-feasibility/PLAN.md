# Loan-level feasibility check for OTTO's Invisible Exit test: plan, written before any pull

**Written:** 2026-12-02 00:08 ET (`date`), before any request to SEC. **Commission:** Will in DEWEY's chat, 2026-12-02 00:08 ET, "Okay lets begin with 1" (idea #1 of `../2026-12-01_otto-research-directions.md`: the trial pull first).

**Question:** can the SEC loan-level file (Form ABS-EE, Exhibit 102) for a public subprime auto trust measure, loan by loan, charge-offs with and without repossession, the borrower's state, and payment extensions?

**Deal and month:** EART 2022-3 (trust CIK 1931330, OTTO panel deal), the most recent ABS-EE filed. Second deal only if the first fails for a file-specific reason.

**Pass criteria (each graded YES / NO / PARTIAL):**
- F1 File exists: an ABS-EE with an EX-102 for the deal, recent month.
- F2 Fields present, per loan: (a) repossession flag, (b) charged-off amount, (c) recoveries or repossession proceeds, (d) borrower state, (e) payment extension, (f) delinquency status or zero-balance code.
- F3 Populated: each F2 field non-blank on the loans it should apply to; loan count within 5% of the pool count the same month's 10-D reports, if it reports one.
- F4 Reconciles: the month's charged-off amount summed from loans within 5% of the 10-D's gross charge-offs for the same month (if the 10-D gives that figure).
- F5 Scale: file size and parse time, to estimate the full build.

**Verdict rule:** GO if F1, F2 (a, b, d) and F3 are YES and F4 is YES or not testable. PARTIAL if a core field is missing but extension or state data is usable. NO-GO if F1 fails or (a) and (b) are both missing.

**Not in scope tonight:** any skip-share figure, any comparison across states or deals. One month of one deal measures nothing about the thesis.
