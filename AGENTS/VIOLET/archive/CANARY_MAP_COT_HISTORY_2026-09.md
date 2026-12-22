# CANARY_MAP: how the COT staleness rule was got wrong three times (September 2026)

Moved verbatim 2026-12-22. The live rule stays in CANARY_MAP.md; the lesson is KB-VIO-243.

> ## ✅ **2026-09-04 — FIXED IN CODE, AT THE THIRD ATTEMPT. The diagnosis below is kept verbatim; the two REMEDIES that followed it were both wrong and are recorded as such.**
>
> **The diagnosis (AM, below) was right: a `>9d` age rule false-DARKs a current ledger every Friday.** What followed:
> - **v2** — a fixed Tue-report / Fri+3d-release lag, certified *"zero free parameters, self-calibrating."* **WRONG:** federal holidays delay releases.
> - **v3** — added a holiday model asserting a **Monday** holiday slips the **report date** Tue→Wed. **WRONG, AND FABRICATED** — CFTC shows Tue 2024-09-03 and Tue 2023-09-05 straight after Labor Day, and **`COT_VIX.tsv` itself holds `2026-05-26`, a Tuesday directly after Memorial Day.** The falsifying evidence was in the ledger this guard reads.
> - **v4 (LIVE)** — **no calendar synthesis at all.** Observed cadence + grace, on the ledger's own dates: **0 = nothing owed · 1 late = 🟡 PENDING · 2+ = 🔴 DARK.** No holiday table, no release arithmetic.
>
> 🔑 **All three wrong versions passed their own selftests, because the tests were written from the same model as the code — a selftest cannot falsify the premise it was derived from.** The count went 14 → 24 while the premise got *more* wrong. **When a guard models an external schedule, test it against OBSERVED HISTORY first.** → **KB-VIO-243**
>
> ⚠️ **If precision is ever needed, ingest CFTC's published release calendar. Do NOT re-derive one — this desk has now tried twice.**
>
> ---
>
> ## 🔴 **2026-09-04 (AM) — DIAGNOSIS AS WRITTEN AT THE TIME: THE COT `>9 days` LINE IS MIS-SPECIFIED AND FIRES A FALSE DARK EVERY SINGLE WEEK.**
>
> `closeout_guard.py` blocked this session on *"COT VIX lev-money: COT_VIX.tsv last row 2026-08-25 = 10d old (contract: DARK >9d, weekly)."* **The measurement is correct. The threshold is wrong.**
>
> **Why it is structural, not incidental.** CFTC TFF report dates are **always Tuesdays**, released the **following Friday at 15:30 ET** — a fixed **+3-day publication lag**, verified against every report date in `COT_VIX.tsv` (`07-07 · 07-14 · 07-21 · 07-28 · 08-04 · 08-11 · 08-18 · 08-25`, all Tuesdays). The contract measures the age of the newest **report date**, so the age of a perfectly current ledger cycles:
>
> | When | Newest report date | Age | Contract verdict |
> |---|---|---|---|
> | Fri 15:30 → Sat | Tuesday, 3d prior | **3d** | 🟢 fresh |
> | Wed | Tuesday, 8d prior | **8d** | 🟢 fresh |
> | **Thu** | Tuesday, 9d prior | **9d** | 🟡 exactly on the line |
> | **Fri, before 15:30** | Tuesday, **10d** prior | **10d** | 🔴 **DARK — every Friday morning, forever** |
>
> ⇒ **A fully up-to-date COT ledger is guaranteed to breach this contract once a week.** Worked example (written Friday 2026-09-04): the 9/1-data report released that day at 15:30 ET. **Nothing is dark and nothing was missed.**
>
> 🔑 **WHY THIS MATTERS MORE THAN THE FALSE ALARM ITSELF: this is the fourth-plus RED on this file, and a guard that cries wolf on a fixed weekly schedule is training its reader to wave the red through** — which is precisely the *"boot printed it and the session did nothing"* failure `closeout_guard.py` was built to end. **A recurring false positive does not merely waste a look; it degrades the instrument's authority for the case where it is right.** `[[finding_loosening_a_check_to_kill_a_false_alarm_inverts_the_failure_direction]]` cuts the other way here too: the remedy is **not** to relax the number until the noise stops, because that would silently raise the real-miss threshold as well.
>
> **THE CORRECT SPECIFICATION, DERIVED — ZERO FREE PARAMETERS, NOT A NUMBER I PICKED.** The contract's own intent is *"2× stated cadence."* For a series with a fixed publication lag the quantity to compare is **not** report-date age but **whether the most recent report date that has ALREADY BEEN RELEASED is present.** Expected newest report date = *the latest Tuesday whose following-Friday 15:30 release has passed.* DARK ⇔ the ledger's max date is **older than that**. This is self-calibrating, needs no constant, and never fires on schedule alone. *(A crude equivalent, if a scalar is wanted: `>17d` = 7d cadence + 3d lag + one fully missed cycle. Inferior — it hides the lag instead of modelling it.)*
>
> ✅ **FIXED 2026-09-04 PM (Will-directed) — the paragraph below was true when written and is kept as the record of the deferral.** ⛔ **NOT FIXED [AT THE TIME], AND DELIBERATELY SO.** Changing a live guard's threshold at the end of a session, on the strength of one session's diagnosis, is the ship-then-audit pattern this desk killed `GATE-VIO-RV1` for. **The diagnosis is written here where the next reader meets the red; the code change is queued.** ⚠️ **Until it is made, every Friday-morning boot and closeout will print this RED. That is expected. It is not permission to stop reading them** — the discriminator is the arithmetic in the table above: **age 9d or 10d against a Tuesday report date is the artifact; anything ≥17d, or a Friday-afternoon reading still showing the prior week, is real.** → **KB-VIO-226**

