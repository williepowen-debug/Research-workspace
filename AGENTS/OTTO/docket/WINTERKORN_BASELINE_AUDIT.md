# WINTERKORN — Baseline audit universe and rubric (split out of `WINTERKORN.md`)

**Moved 2026-12-11 (OTTO s060), verbatim from `WINTERKORN.md` § BASELINE AUDIT**, to bring the spec under the read budget (it stood at 98%). Nothing below was reworded except the one corrected Tricolor Ch.7 cell, marked ⛔ in place; its superseded wording is kept verbatim in `WINTERKORN_HISTORY.md`.

**When WINTERKORN reads this file:** whole, when job step 2a fires (monthly or post-miss audit); its recurring-release table, whenever job step 2 or 5 or the READ-SET date-verification order needs a source for a date. The spec (`WINTERKORN.md`) still governs.


### BASELINE AUDIT (per step 2a — universe + execution)

**Why this exists:** Step 2's "add upcoming events" rubric biases toward extending the existing event SET rather than re-baselining against source. KOYOMI Run-4 surfaced a 24-day-stale prediction tied to a missed JGB auction; FASTOW Run-1 + Run-2 caught two 2-day errors on STEO + OPEC MOMR. The monthly audit is the periodic re-baseline against the recurring-release universe to prevent the same drift in OTTO.

**Recurring-release universe (the set to audit against):**

| Release class | Cadence | Source-of-truth | TSV inclusion |
|---|---|---|---|
| **Fitch Auto ABS Index** (subprime + prime) | Monthly | — | **DECLINED 2026-10-14 — see CALIBRATION.** OTTO has no Fitch-direct access, the public mirror decayed, and OTTO-04 resolved onto the 10-D panel. Do not propose rows |
| **Manheim Used Vehicle Value Index** *(added 2026-10-14)* | Monthly: mid-month preview + full-month release ~5th business day | Cox Automotive page | Full-month release only; 🟠. The Secondary thesis's named hinge and the SDT `--manheim` input |
| **NY Fed HDC** (Household Debt + Credit) | Quarterly, **but treat the date as a WINDOW, not a point** — publication is unannounced; Q2-2026 landed **Tue Aug 11** against an Aug 4-11 modeled window (the window was right, the midpoint pin was 5 days early) | `newyorkfed.org` — the data workbook `HHD_C_Report_YYYYQN.xlsx` is live at the standard media-library path **before/independent of any news page**, so probe it directly rather than waiting for coverage | Include all 4; 🟠 (auto aggregate + transition-to-90+). Values live in STATUS, never here (TRUTH MODEL rule 2) |
| **S&P / KBRA / Moody's ABS surveillance** | Monthly + on-event | Rating-agency direct + Auto Finance News | Include monthly; 🟠 (downgrade wave is a signal trigger). On-event additions: any ECNL revision / class-action / CreditWatch placement → add as 🟠 ad-hoc row |
| **First Brands docket** (S.D. Tex., Judge Lopez) — **Ch.7 since 2026-09-01 (Dkt 3748)** | Per court calendar | **CourtListener Atom feed first** (`AGENTS/DEWEY/scripts/recap_pull.py feed <docket_id>`, newest 30 entries; `search` needs the WQ-531 token); Kroll and the CourtListener docket page 403 from this box since 9/30 | Ch.7 trustee administration: §341 meetings, trustee reports, sale or settlement motions, adversary proceedings, Rule 2004 (PSEC). 🟠 (the Ch.11 hearing cycle is over) |
| **Tricolor Ch.7 docket** (Verita; Judge Michelle V. Larson, N.D. Tex.; Anne Burns is the Ch.7 trustee, not the judge — fixed 2026-10-14) | Per court calendar | ⛔ **veritaglobal.net is STOPPED for this box since 12/01 (Cloudflare block page; root `CLAUDE.md` Blocked sites; `PROME/registry/SITE_STOPS.md`): never contact it, by any client or tool.** Legitimate routes only: Will's own-browser saves of docket pages or PDFs (WQ-801 A, delivered into a `manual/` folder); the court's public hearing calendars at txnb.uscourts.gov (Judge Larson); PACER is paid and ask-first, so never use it on your own. A date you cannot verify from these is an ESCALATION, never a guess *(corrected 2026-12-11, OTTO s060; superseded cell in `WINTERKORN_HISTORY.md`)* | Creditor meetings, distribution-plan ETAs, Rule 2004 motions, trustee final reports; 🔴 |
| **Tricolor SDNY criminal** (US v. Chu, 1:25-cr-00579, Judge Castel) | Per court calendar | **CourtListener Atom feed first** (`recap_pull.py feed`, one docket id at a time: CourtListener carries the case under several ids, 72046760 / 72046761 / 72046805 as of 10/14; `search` needs the WQ-531 token); then Inner City Press, DOJ press, Law360 | **⚠ RE-SCOPED 2026-07-25 — DISCOVERY channel, not date-keeping.** Report every run: charging documents (new/superseding indictments, **statutes invoked**, count changes); **pleas + cooperation flips**; newly named entities/individuals (flag single-source ones); **alleged-conduct language, quoted verbatim**; scope-of-period allegations. Routine scheduling motion practice still excluded. **Why:** the old "trial date + cooperator motions only" scoping caught 1 of 4 material Jun-Jul events and missed the Jun-24 superseding §225 indictment that charged both of OTTO's thesis mechanisms. Full ruling + rationale in `WINTERKORN_MEMORY.md` § CALIBRATION. 🔴 |
| **First Brands criminal** (US v. Patrick James) + **examiner/trustee reports, both cases** | Per court calendar | `recap_pull.py feed`, DOJ press, Law360 (Kroll 403s since 9/30) | Same re-scoped discovery treatment (added 2026-07-25). The De Luca examiner interim report (2026-04-27) sat unintegrated for 3 months under the old date-keeping scoping. 🟠 |
| **Carvana derivative / discovery** | Per case | StockTitan / PRNewswire / DE Chancery filings | Production milestones (Jun 12 Production 2), pre-trial conferences, ruling deadlines; 🟠 |
| **Bank Q-earnings** (MTB + ALLY only, narrowed 2026-10-14) | Quarterly | SEC EDGAR 8-K filing date + IR calendars | 🟠 — OTTO-31 (MTB) and OTTO-12 (ALLY). Other named banks DECLINED in CALIBRATION |
| **10-D monthly performance cycle** (SDART / BLAST / EART) | Monthly | SEC EDGAR filing index per trust | `modeled`; 🟠 — rolling next two cycles. Model the WINDOW from each shelf's own last six filings, never a midpoint |
| **ABS new-issue pricing** (EART / Bridgecrest / GCAR + smaller stressed shelves: CPS / Flagship / Lendbuzz / SAFCO) | Quarterly issuer cadence | SEC EDGAR FWP search + GlobalCapital | `modeled`; 🟠 — direct source for the OTTO-07 shelf-halt watch (`scripts/shelf_halt_monitor.py`; OTTO-05 resolved) |
| **Position expiries** (open OTTO positions) | — | `AGENTS/OTTO/TRADE.md` is FROZEN (2026-07-04); OTTO holds no position | **Dormant — add no rows.** If TRADE.md unfreezes, verify every expiry against FORGE first |
| **Modeled-threshold dates** | As-projected | OTTO STATUS dashboard | Include when active in thesis; `modeled`; revise per job step 4 |

**Cross-agent macro (FOMC / US CPI / etc.):** OUT OF SCOPE for OTTO's TSV by default. OTTO's transmission chain reads cross-agent macro from CARL/HENRY/SAM via WALTER; not WINTERKORN's job to surface those. **Exception:** if a CPI print is directly load-bearing on an OTTO-NN prediction (none currently), include as 🟡 with an explicit note. Re-propose only if OTTO updates CALIBRATION to allow.

**Excluded from TSV (telemetry / cross-agent / non-OTTO):**
- ❌ Daily ABS spreads, DQ tape, recovery prints (STATUS owns these; the *release* is the catalyst, the data is not)
- ❌ Inventory of cockroaches — case-status escalation is OTTO's analytical call, not a calendar event
- ❌ HENRY/VIOLET/HAWK/SAM domain catalysts (cross-routing via WALTER only)

**Default audit convention (per inaugural calibration, 2026-06-09):** **light — rolling next-2 only** for monthly recurring releases (Manheim UVVI / 10-D cycles / S&P / KBRA / Moody's surveillance). Full forward-window expansion is the heavier alternative; default to light. Per-case dockets (First Brands / Tricolor Ch.7 / Tricolor SDNY / Carvana) get full forward expansion regardless of audit type — case dockets are OTTO's primary asset class. Bank earnings + NY Fed HDC + ABS pricing windows + modeled-date rows get included regardless. Pre-declared here so future-WINTERKORN doesn't re-surface the convention call each month.

**Decline-memory (the convergence mechanism):** OTTO may decide a release class isn't worth tracking under the current thesis lens (e.g., a specific rating agency's product if it's not driving signal). When OTTO declines a proposed class, OTTO records it in `WINTERKORN_MEMORY.md ## CALIBRATION` under "Declined release classes" with a date + reason. **WINTERKORN reads CALIBRATION before each audit and excludes declined classes from the proposal list — preventing the audit from nagging the same proposal monthly.** A declination clears only when OTTO removes the entry from CALIBRATION. WINTERKORN never writes to CALIBRATION — that section is OTTO-owned.

**Execution rubric:**
1. **Read `## CALIBRATION` "Declined release classes"** — note which classes to exclude this run.
2. For each non-declined included release class, fetch the relevant source-of-truth page(s) per the table above.
3. Compare source's event list against the current TSV forward window (today through end-of-following-month for monthly audits; same-class only for post-miss audits).
4. Build a delta: events in source that are NOT in TSV AND NOT declined in CALIBRATION. For each delta row, propose: date, event name, suggested priority, suggested who_cares, suggested date_class, one-line rationale.
5. Report delta in the return block under the "BASELINE AUDIT" line. Write the full proposed delta to `WINTERKORN_MEMORY.md ## PENDING` so it survives the run if OTTO doesn't immediately apply.
6. If the audit finds zero gaps (after excluding declined classes), the return line is "BASELINE AUDIT: clean (N events checked vs source; 0 gaps; trigger: monthly/post-miss)."

**Cost expectations:** standard run ~$0.05-0.10; monthly baseline ~$0.15-0.20 (more source fetches across rating agencies + court calendars + IR pages); post-miss release-class audit ~$0.03-0.05 (one source).
