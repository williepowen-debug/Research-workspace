# OTTO s061 readout, Sun 2026-12-13: Monday-readiness checks (OTTO-10 editions, Chu and First Brands dockets, SEC access)

**Written:** 2026-12-13 21:02 EST (`date`) · OTTO s061, Claude Code, Opus 5.5, spawned by PROME (prome-d2f, label otto-d2f) under `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md`. Network actions: `RUN_LOG.md` beside this file. Hosts contacted: assets.equifax.com, www.courtlistener.com (REST API with the existing token), data.sec.gov / www.sec.gov (panel_10d.py, configured contact). Not contacted: veritaglobal.net, PACER, CME, NYSCEF, Law360, Kroll, Quartr, omniagentsolutions.com.

## 1. OTTO-10: Equifax Originations editions through August 2026

| URL (base `https://assets.equifax.com/marketing/US/assets/`) | HTTP, 2026-12-14 01:59Z | Coverage (report footer) | sha256 |
|---|---|---|---|
| `originations-credit-trends-oct-2026.pdf` | 200 | "Originations through July 2026 reported as of September 2026" | `e447f159932c9600178909229bf8a988b0e4c9c7f8eb61e15281cf8948f2b14d` |
| `originations-credit-trends-nov-2026.pdf` | 200 | "Originations through August 2026 reported as of October 2026" | `f4a2be4ddc05f321fa7435d02470d9f7f644596982d73ceec1078a2fb8c04301` |
| `-august-2026` (control) | 200 | through May (read 9/30) | — |
| `-september-`, `-october-`, `-november-`, `-december-2026`; `-sep-`, `-dec-2026`; `-202609`, `efx-…-202609`, `-202610`, `-202611` | 404 | — | — |

The two PDFs were read in place and not committed (public, about 3 MB each; URL and sha256 above re-verify them). The naming switched to 3-letter months for October and November (full names worked for July and August). The September-2026 edition (through June) is still SEARCH-NOT-FOUND. **The edition covering September is the December-2026 edition** (edition month = data month + 3 on five points now). It is SEARCH-NOT-FOUND at `-dec-2026` and `-december-2026` tonight: not published yet, or under another name.

**Readings, "Auto: Total", VantageScore 3.0 below 620** (first prints, may be revised):

| Edition | Through | YTD account share | YTD balance share | Month account share | Month balance share |
|---|---|---|---|---|---|
| Aug-2026 (read 9/30) | May | 18.1% | 15.2% | 15.5% | 13.1% |
| Oct-2026 | Jul | 18.2% (2,796.2K) | 15.3% ($73.6B) | 17.8% (405.4K) | 15.2% ($10.9B) |
| Nov-2026 | Aug | 18.1% (3,178.4K of 17.6M) | 15.3% ($84.2B of $552.1B) | 17.5% (398.7K of 2.28M) | 15.0% ($10.9B of $72.7B) |

**Arithmetic on the registered reading (YTD-through-Sep account share):** under 13% needs Sep subprime accounts < 0.13 × (17.6M + Sep total) − 3.178M = 0.13 × Sep total − 0.890M. That is negative unless the Sep total exceeds 6.85M. August 2026 was 2.28M, and the largest August in the table (2015–2026) was 2.65M. **So the registered reading cannot land under 13%. The grade will be FALSIFIED** (Brier 0.4225 at as-made 65%). All four readings stand above 13% through August. The May monthly balance dip to 13.1% did not persist. The row is **not graded tonight**: its rule grades at the edition covering September. Current estimate 20% → 1% (the 1% is revision risk, not a view).

## 2. Dockets re-checked (CourtListener REST API, filed on or after 12/09)

| Docket | Entries | What it shows |
|---|---|---|
| US v. Chu, 1:25-cr-00579 (72046760, 72046761, 72046805) | 2 / 1 / 0 | Nothing after the 12/10 minute entry ("Pretrial Conference AND Set/Reset Hearings AND Terminate Motions", no text) and ECF 215. **Trial 1/25/27 still stands only as last set.** |
| First Brands Ch.7, 25-90399 (71483359) | 20, through Dkt 4237 (12/11) | **No McHenry sale order** (the 12/09 proposed order Dkt 4222 is not entered). The 12/15 hybrid hearing on **Dkt 3699** (an administrative-expense application) was **cancelled and reset to 1/22/2027 13:00 CT** (docket text 12/09). That is not the Excess ABC Insurers' D&O motion (Dkt 3669), and nothing in this window moves the 3669 setting. Patrick James filed a reply on his emergency motion (Dkt 4152) 12/11 (Dkt 4236). Two new Chapter 11 administrative-expense applications (Johnson Controls Dkt 4235, HTT Dkt 4233). ABL escrow-release stay relief granted (Dkt 4234). The 12/07 hearing transcript is restricted to 3/11/2027 (Dkt 4232). The 12/28 10:00 CT virtual hearing on the admin-claim extension (Dkt 4162) is confirmed. |

## 3. Monday access test

`scripts/panel_10d.py --dry-run --only "SDART 2024-1"` at 21:01 ET: rc 0. SEC reachable with the configured contact. Latest SDART 2024-1 10-D is still the October collection period (filed 11/16; 60+ DQ 9.57%, CNL 10.22%, corrected 12/15 from 10.00%, ML-OTTO-454). The positive and seasoning controls PASS. The November-collection 10-Ds are due about Tue 12/15.

## 4. Past-due rows swept tonight

| Row | Outcome | Source |
|---|---|---|
| Manheim November (12/07) | **207.0, +0.8% YoY, +0.1% MoM**; non-adjusted about flat YoY, −0.6% MoM. Hinge (second negative YoY or ≤ −3%) **not fired** | Cox page, HTTP 200 21:03 ET, `raw/manheim_nov2026.html` |
| EART 2026-5 pricing (12/08) | **PRICED**: FWP dated 12/08, 424B5 and 8-K 12/10; $992.080M ($942.473M offered); class D (BBB/Baa3) **+145** at 6.306%, E (BB) +385 at 8.712%; settles 12/16. Against OTTO's carried EART D +140 (7/21 to 10/08) that is +5bp: no blowout | EDGAR CIK 0002162931, `raw/EART2026-5_FWP_20261208_…txt` sha256 `cb0c5eeb82c11e8fec53a38a56fb7621d8b302250812ebe3dbc6c1a23cbf2f45` |
| CRMT 10-Q (12/10) | Not read: BROCK owns it | — |
| Tricolor mediation hearing (12/10) | Not readable: Verita blocked; needs Will's Dkt 1516+ export (WILL_QUEUE 858) | — |
