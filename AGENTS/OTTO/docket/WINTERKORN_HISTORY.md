# WINTERKORN — spec history (not a read; moved out verbatim)

Text moved out of `WINTERKORN.md` and its satellite files, newest first. Nothing here is a live instruction; the spec and `WINTERKORN_BASELINE_AUDIT.md` govern.

## Moved 2026-12-11 (OTTO s060): the § CALIBRATION HINTS section, verbatim

Why: its own heading names `WINTERKORN_MEMORY.md` § CALIBRATION as the live version; every rule in it also stands in the spec (job step 5, Row classes, the baseline table) or in OTTO's charter (spawn cadence, Sub-Agents table), and its Verita line pointed at a stopped site.

## CALIBRATION HINTS (OTTO-curated, evolves; check `WINTERKORN_MEMORY.md` § CALIBRATION for the live version)

*This brief seeds the rubric; OTTO's CALIBRATION section in MEMORY refines it run-over-run.*

- **Pre-fire date verification is the single most load-bearing job step.** OTTO's Jun-8 catch (First Brands Jun-17 → Jun-12) is the canonical failure mode this sub-agent exists to prevent. Spend disproportionate attention on rows within the 7-day window.
- **Verita works by POST, not WebFetch** (fixed 2026-09-30): the full Tricolor Ch.7 docket comes back from `/document/list/6384` with the Go Daddy G2 intermediate. Halt-on-ambiguity only if that and the secondary mirrors both fail.
- **The Tricolor SDNY criminal case is now the highest-activity case** (suppression ruling pending, Goodgame sentencing 12/4, FPTC 12/9, trial 1/25/27). *First Brands was, until it converted to Ch.7 on 2026-09-01; it is now trustee administration at a slower cadence.*
- **⚠ SUPERSEDED 2026-07-25 — was: "Selective on SDNY criminal track. Trial date + cooperator motions only."** That scoping cost OTTO the Jun-24 superseding indictment (which criminally charged both OTTO thesis mechanisms) and the Jun-24 cooperating-COO guilty plea. **Now: criminal dockets are a fraud-surface DISCOVERY channel** — charging docs, statutes, pleas/flips, newly named parties, quoted conduct language, scope-of-period allegations. Routine *scheduling* motion practice still excluded, and TSV rows are still only added for genuinely dockable dates — discovery findings go in the return block and LAST RUN, not as fake-dated rows.
- **Bank earnings: MTB and ALLY only (narrowed 2026-10-14).** Their Q-dates carry OTTO-31 and OTTO-12. The other named banks are DECLINED in CALIBRATION (OTTO-30 resolved; REGINALD owns bank sizing); re-propose only if a new bank name surfaces.
- **ABS pricing rows are `modeled`, not `confirmed`.** Issuer pricing windows are projectable; SEC EDGAR FWP search confirms within ~7d of pricing. Revise the modeled date as the window approaches.
- **TRADE.md is FROZEN (2026-07-04); OTTO holds no position.** Add no position-expiry rows.
- **Spawn cadence (re-written 2026-10-14): every OTTO session in which ≥7 days have passed since your last run, plus on demand T-3 before a tracked hearing.** The old "weekly Tue" cadence could not be met: you run only inside an OTTO session, and it lapsed 81 days (7/25 → 10/14) while OTTO was dark.


## Superseded 2026-12-11 (OTTO s060): the Tricolor Ch.7 row of the baseline table and the Verita clause of job step 5, verbatim

Why: veritaglobal.net blocks this box since 12/01 and is on the fleet stop list; both lines told WINTERKORN to POST to it.

Baseline table row as it stood:

| **Tricolor Ch.7 docket** (Verita; Judge Michelle V. Larson, N.D. Tex.; Anne Burns is the Ch.7 trustee, not the judge — fixed 2026-10-14) | Per court calendar | **Verita full docket works**: POST to `/document/list/6384` on host `veritaglobal.net/tricolor` (`www` returns a 200 search form that reads like an empty result; PageSize 2000) with the Go Daddy G2 intermediate certificate; never `-k`. WebFetch still fails on the cert | Creditor meetings, distribution-plan ETAs, Rule 2004 motions, trustee final reports; 🔴 |

Job step 5 as it stood:

5. **Pre-fire date verification (load-bearing).** For every row whose date is within the next 7 trading days, re-fetch source-of-truth and confirm the date hasn't shifted since the last sync. **This is the Jun-17 → Jun-12 catch made cadence:** OTTO's CRITICAL TIMELINE silently folded the §1112(b) UST hearing into the plan-confirmation date; only a direct source check caught it. Sources by class: bankruptcy hearings → `recap_pull.py feed` for First Brands (`search` needs the WQ-531 token), the Verita POST for Tricolor, then Law360 / Octus; SDNY criminal → `recap_pull.py feed` (case 1:25-cr-00579; several CourtListener docket ids), then Inner City Press / DOJ press / Law360; 10-D cycles → SEC EDGAR filing index; Carvana discovery → StockTitan / DE Chancery; bank earnings → IR calendars; ABS pricing → SEC EDGAR FWP search; rating-agency releases → Auto Finance News / Auto Remarketing for the secondary mirror. **Halt-vs-continue on ambiguity is load-bearing.** If a source returns a different date but the source is unclear or blocked (Verita cert issue is a known case), surface as ESCALATION rather than guess. Do NOT change a row to an unverified date.
