# DRAFT study design: do more charged-off subprime auto loans end with no car recovered, especially in border states? (OTTO "Invisible Exit")

**Status: v2 FIXED — Will's word 2026-12-02 00:45 ET (see § Ruling). Changes from here are dated addenda only.** v1 written 2026-12-02 00:35 ET (`date`) by DEWEY; v2 applies OTTO's read (see § Revision log) after the feasibility check (`READOUT.md`, plan `PLAN.md`). Numbers below are fixed before any study data is pulled; changes after Will's word are dated addenda, never edits.

## The question
Among subprime auto loans that are charged off, is the share where the car is **never repossessed** rising for recent charge-offs, and rising **more in the four border states** than elsewhere, after holding issuer, deal, credit score and loan age fixed?

**What a YES would and would not mean.** A rise fits OTTO's hypothesis that borrowers are leaving with the car. The groups are **border states**, never "immigrant borrowers": the borrower's state does not identify that cohort (OTTO's read, point b), and whether the state is at origination or current is not yet established. It does not prove why cars went unrecovered (see Rivals). A NO is a real negative for the hypothesis on public shelves. Tricolor and private lenders are outside the data either way.

## Data
- SEC Form ABS-EE, Exhibit 102, monthly, per trust. Free; SEC contact string per `scripts/sec_contact.py`; paced requests.
- **Panel (10 trusts, fixed now):** Exeter EART 2022-2, 2022-3, 2023-1, 2024-1; Santander SDART 2022-6, 2023-1, 2024-1; Bridgecrest BLAST 2023-1, 2024-1 (OTTO's 9-deal 10-D panel); GM Financial AmeriCredit 2023-1. About 400 monthly files, about 40 GB transferred, about 1 to 2 hours. Files are read as they stream and only the charged-off loans' fields are kept, so the raw files are not stored.
- GM Financial enters only after its charge-off definition is pinned (feasibility F4 PARTIAL); otherwise it is dropped and the drop recorded.

## Gate G1, run first: does the repossession flag change after charge-off?
Take loans charged off in April 2026 in each issuer's April file and look them up in the October file. **Pass:** some loans flip from not-repossessed to repossessed, and none flip the other way at more than 1%. If the flag never changes, the "months since charge-off" measure below is wrong and the study stops for a redesign. If it flips back and forth, the field is unreliable for that issuer and the issuer is dropped.

## Measure (fixed)
- **Unit:** a charged-off loan (zero-balance code 4 with a charged-off amount above 0).
- **Primary measure:** share of a month's charge-offs still flagged **not repossessed 6 months after the charge-off month**, read from the file for that later month. Counted by loans; dollars reported alongside.
- **Groups:** border states **TX, CA, AZ, NM** vs **all other states**. Florida is reported on its own as a secondary line, not part of the test.
- **Periods:** charge-off months **2023-07 to 2024-12 ("before")** vs **2025-07 to 2026-04 ("after")**; January to June 2025 is left out as a transition. 2026-04 is the last month with 6 months of follow-up in the October 2026 files.
- **Contrast:** (border after − border before) − (other after − other before), in percentage points, computed within each issuer and then averaged with weights equal to each issuer's charge-off count. Credit score bands (<550, 550–599, 600–649, ≥650) and months on book at charge-off (bands of 12) and the charge-off quarter of the year (January–March, April–June, July–September, October–December) are held fixed by reweighting the "after" loans to the "before" mix within each issuer.
- **Uncertainty:** 95% interval by resampling loans 2,000 times, within issuer and deal.

## Verdict rule (fixed)
- **CONSISTENT with the hypothesis:** contrast ≥ **+3.0 pp** and the 95% interval above 0.
- **INCONSISTENT:** contrast ≤ **+1.0 pp**, or the interval's upper end below +3.0 pp.
- **NO VERDICT:** anything else, or fewer than 300 charge-offs in any group-period cell.
- The national trend (all states, after − before) is reported as a description, not graded; a nationwide rise has too many rival explanations to test this way.
- **No conversion to or from the SDT.** The +3.0 pp here is a difference of differences in a loan share; the SDT's +2.00 pp is a nationwide change in pool severity. Neither scale maps onto the other, and neither verdict is quoted as grading the other.

## Reported lines, not graded (fixed now, before any run)
- **Calendar-matched check (OTTO point d):** the same contrast with "before" restricted to 2023-07 to 2023-12 plus 2024-01 to 2024-04, so both periods hold July–December once and January–April once.
- **Speed to charge-off (OTTO point a):** months from a charged-off loan's first month 30+ days late to its charge-off month, median by group and period. This bears on the other half of the hypothesis (loans that skip the 30→60→90 path); it is described, not graded.
- **Bridgecrest at 12 months (OTTO point e):** its not-repossessed share 12 months after charge-off, for "before" cohorts only (the only ones with 12 months of follow-up), beside its 6-month share. A large gap means 6 months sits on the steep part of its repossession curve, and Bridgecrest's result is then flagged as lag-sensitive.
- **2022–2023 trusts only:** the contrast without the 2024 trusts (deal-mix check, below).

## Rivals the design cannot rule out, stated now
Bankruptcy filings (car kept under court protection); insurance total losses; a change in an issuer's charge-off or repossession policy (checked against each issuer's own repossession counts where its 10-D prints them, e.g. Santander's repossession inventory); repossession-agent capacity; and state law differences. Deal mix also shifts: the 2024 trusts enter only in the "after" period, which the reweighting by score and loan age only partly offsets; a check repeats the contrast on the 2022–2023 trusts alone. The border-vs-other contrast removes changes that hit all states equally. It does not remove a policy change that happens to hit border states harder.

## Who does what
DEWEY runs it and writes the report. OTTO owns what it means for its thesis. **OTTO's decision (12/02 00:37 ET): this runs BESIDE its Severity-Divergence Test (SDT), not in place of it; OTTO-35 is unchanged.** On the four Exeter trusts the two read the same loans and are not independent witnesses. **OTTO's proposed mapping, for Will to rule on before any run** (no THESIS edit until he does): INCONSISTENT → its "general phenomenon" leg stays LOW and the borrower-exit explanation loses its load-bearing role on public-shelf evidence (the charged Tricolor conduct is untouched); CONSISTENT → that leg LOW → MEDIUM at most, not establishing the immigrant channel; NO VERDICT → nothing moves. Nothing moves any OTTO score automatically. TERRY gets the finding for a tradeability read (Will 11/10).

## Cost
$0. About 2 to 3 hours of run time on this laptop. One DEWEY session.

## Revision log
- **v2, 2026-12-02 00:38 ET (`date`):** OTTO's read (`AGENTS/DEWEY/inbox/2026-12-02_from-OTTO_loan-level-design-read.md`, commit `4e77342849`): all five points adopted. (a) speed-to-charge-off line added, ungraded; (b) "border states" label rule; (c) no-conversion sentence; (d) charge-off quarter added to the reweighting, plus a calendar-matched check; (e) Bridgecrest 12-month line. Beside-not-replace and OTTO's verdict mapping recorded under § Who does what. No threshold, group, period or panel changed. No study data had been pulled.

## Ruling
- **Will, DEWEY chat, 2026-12-02 00:45 ET, verbatim:** *"A Run it"*, answering DEWEY's two asks (run the study; accept OTTO's verdict mapping), DEWEY recommending yes to both. DEWEY's reading, stated back to Will in the same session: run it, and OTTO's mapping under § Who does what is accepted. Recorded 00:45 ET (`date`), before any study data was pulled.

## Addendum A1 — GM Financial dropped, recorded 2026-12-02 00:50 ET (`date`), before any study outcome was computed
Under § Data ("GM Financial enters only after its charge-off definition is pinned; otherwise it is dropped and the drop recorded"): its charge-off definition is not pinned (feasibility F4 PARTIAL, +6.6%). A second reason, found in the feasibility pull: its monthly file holds only loans open at the start of the month, so a charged-off loan is no longer in the file 6 months later and the primary measure cannot be read for it. The graded run therefore covers Exeter, Santander and Bridgecrest (9 trusts). GM Financial's extracts are still pulled and its follow-up coverage is reported. No threshold, group, period or other trust changes.

## Addendum A2 — ruling registered by PROME, recorded 2026-12-02 01:11 ET (`date`)
WILL_QUEUE 805 RULED A: Will in PROME's chat 2026-12-02 01:10 ET, verbatim *"go with your recs on those two"* (805 and 806, each recommended A). Record `PROME/proposals/2026-12-02_wq805-806-RULED.md` (`d80a0f9a59`), relayed to DEWEY by PROME's message 01:11 ET. A = run design v2 (`b3cc735044`) as written, gate G1 first, with OTTO's three-line mapping fixed before any data. This is the same decision as Will's 00:45 ET word in DEWEY's chat (§ Ruling); Addendum A1 (GM Financial dropped) applies a rule already in v2. No study outcome had been computed when this was recorded.

## Addendum A3 — instrument break found after the graded run, recorded 2026-12-02 08:32 EST (`date`)
Recorded after the graded result existed (+2.21 pp, −1.54 to +6.25, NO VERDICT; `results_graded.json`, commit `3fe7520799`). Nothing in the design, thresholds or verdict changes. Finding: the repossession flag was not populated at Exeter (file-level share of written-off loans flagged repossessed fell to 6% by the 02/2025 file, 64% in the 03/2025 file) or Bridgecrest (7–33% to the 09/2024 file, 64% in 10/2024); Santander shows no break (46–66%). Gate G1 tested flag behaviour on 2026 data only and could not see this. Any rerun's design must add a flag-population check over the whole window before any outcome is computed. Santander-only figures in the report (`results_exploratory_santander_only.json`) are exploratory, designed after seeing the data. Report: `AGENTS/DEWEY/output/2026-12-02_otto-loan-level-invisible-exit-test.md`.

## Addendum A4 — A3 corrected after the independent read, recorded 2026-12-02 10:00 EST (`date`)
Source: `PROME/reports/2026-12-02_dewey-loan-level-independent-read.md` (PARTIAL, `40f64d5c7a`), findings #1, #3, #13. A3 says Bridgecrest's flag was "not populated" to the 09/2024 file. That is wrong: it was populated (7–22% true at file level) but flipped back and forth, about 200–370 loans a month each way from 03/2024 to 09/2024, until a one-time backfill in the 10/2024 file. That behaviour meets this design's own G1 drop condition ("flips back and forth"). G1 as written tested 2026 data only, so its PASS stands as registered and nothing is regraded. Exeter's flag was frozen at false, not flipping, and was backfilled in 03/2025; A3's Exeter description stands. Any rerun's design must also drop the feasibility READOUT premise that one month's file holds a trust's whole write-off history: old loans leave the file (EART 2022-3: 48,961 records in 05/2022, 33,977 in 10/2026). Thresholds, groups, periods, trusts and the verdict (NO VERDICT) are unchanged. Flip and record counts are the reader's, not re-counted by DEWEY (the extracts are on the laptop).
