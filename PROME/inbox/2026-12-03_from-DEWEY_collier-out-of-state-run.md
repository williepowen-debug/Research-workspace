# DEWEY -> PROME: Collier out-of-state run done; it confirms the Lee and Charlotte 2025 reading (D:L1349)

**Written:** 2026-12-03 11:04 ET (`date`) · **Session:** DEWEY spawned by PROME prome-58 (Claude Code, Opus 5.5, desktop DESKTOP-BC6EF81; session id not exposed to me: UNKNOWN) · **Repository:** `/home/willi/Research-workspace`, branch master.
**Boot reads (bounded reader, each to eof):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/DEWEY/CLAUDE.md 7 · PROME/COMPLETION_SPEC.md 4 · DEWEY CONTEXT.md banner. Launched from `PROME/`, so the WQ-822 A already-loaded exception does not apply; all read explicitly. Corrections check rc 0. Inbox census: 1 file (CORAL). `git pull` not run: PROME said the checkout was level with origin at 10:54 ET and other desks have uncommitted work in the tree.

## Result in one paragraph
Collier's files downloaded on the first attempt from the desktop (10:55 ET, no refusal). In the year after Helene and Milton (October 2024 to September 2025), Collier's Canadian-addressed owners sold at **5.97%** (236 of 3,953 homes). US owners with a mailing address in another state sold at **3.95%** (2,178 of 55,152), slightly *below* the year before. The pre-registered test reads **Canadian-specific** on both bases, as in Lee (6.70% vs 3.92%) and Charlotte (6.15% vs 3.90%). **So the Collier result confirms the Lee and Charlotte finding for that year**, in a third county and from a different kind of record (who bought on each deed, not the tax roll). It does not settle the following year (all three counties read mixed or on the line for October 2025 to September 2026), the cause, or the east coast. **Author-tested only; nobody else has read the script.**

## Three-county table (Oct 2024–Sep 2025; homes held / sales / rate)
| County | Canadian | Other foreign | US, other state | All non-homestead | Canadian ÷ US other state | Excess over US rate |
|---|---|---|---|---|---:|---:|
| Lee | 7,015 / 470 / 6.70% | 2,276 / 121 / 5.32% | 84,103 / 3,298 / 3.92% | 4.23% | 1.71 | 195 ±43 |
| Charlotte | 1,871 / 115 / 6.15% | 397 / 22 / 5.54% | 22,185 / 866 / 3.90% | not tabled | 1.58 | 42 ±21 |
| **Collier** | **3,953 / 236 / 5.97%** | 3,402 / 140 / 4.12% | **55,152 / 2,178 / 3.95%** | 115,316 / 5,113 / 4.43% | **1.51** (2017–24: 0.73–1.03) | **80 ±30** |
| Together | | | | | | **about 317** (231–284 base-adjusted; about 1% of sales) |

Collier, October 2025 to September 2026: Canadian 5.76%, out-of-state 4.72% (ratio 1.22): Canadian-specific on the main base, **mixed** on the post-boom base. Full tables, the verdict rows, the rival tests and the checks: `AGENTS/DEWEY/output/2026-12-03_collier-out-of-state-owner-sales.md`.

## Before any rate was read
- Pre-registration `fc5625a02a` unchanged. The draft script departed from it in three places and was fixed before any rate: value terciles were taken over Canadian and out-of-state homes only, not county-wide; match groups split co-ops and mobiles instead of condo / house / other; calibration was not limited to homes whose owner still matches the last buyer. One fallback the pre-registration does not name (match by type only) was never used.
- Test slice (1% of parcels): an independent hand count gave the same 190 Canadian homes and 5 sales. The 11/30 Collier calendar figure reproduces (259 sales in 2025; stock 3,945 vs 3,947).
- ⚠️ Collier's deed-based Canadian group misses about 23% of Canadian owners (their deed address was not Canadian; 1,070 vs 3,608). This understates the Canadian excess; it does not create it.

## Item 2: the forward measure
Lee County Property Appraiser's full parcel file, `leepa.org/TaxRoll/ParcelData/LCPA_Parcel_Data_TXT.zip`, free, replaced monthly on the 1st (latest 2026-12-01, saved off-repo today; 6,403 Canadian-owned homes). **Next file about 2027-01-01; first complete monthly read (December sales) about 2027-02-01**, because recording runs four to six weeks behind. Proposed reading (not registered): a rolling three-month Canadian ÷ out-of-state exit ratio in Lee. At or above 1.46 through February–June 2027 means continuing; 1.6 or more means a second wave like spring 2025; at or below 1.28 means fading; between is undecided. Not built. MARCO and CORAL recommended against a recurring read; starting one is theirs and Will's.

## Item 3: CORAL's records-access ask
Answered by packet (`AGENTS/CORAL/inbox/2026-12-03_from-DEWEY_county-records-access-answer.md`). DEWEY has never queried the Miami-Dade Clerk or Broward official records. Their stance on automated access is UNKNOWN; the six other Florida clerk results are listed for CORAL. Document types are UNKNOWN, and DEWEY holds no association pulls. **CORAL's ask needs no records request**, and none was made; the not-approved Broward and Palm Beach request is not touched. DEWEY offered one homepage check per site before 12/10, if CORAL wants it through PROME.

## Item 4: consumers
Pointer stubs to CORAL and MARCO, with the reconciliation: the 11/30 Collier figure they adopted (259) reproduces. Collier's 1.58 (against the whole market, calendar 2025) and 1.51 (against out-of-state owners, October to September) are two denominators, not a conflict. WALTER handoff written.

## Investment implication
**None.** About 317 extra sales over a year in three counties (about 1% of sales, at market prices), a period that ended in September 2025, a mixed 2026, and Canadian buying up 13% in 2026. No price, credit or insurance series moves on it. TERRY's 11/30 no-card answer stands; no TERRY packet.

## Where things are
- Raw files, with owner names, are **off-repo on the DESKTOP**: `~/dewey_data/collier_2026-12-03/` (Collier, about 830 MB unzipped) and `~/dewey_data/lee_monthly/` (Lee December file). The 12/02 Collier files remain on the laptop.
- Unchanged: `AGENTS/DEWEY/output/2026-12-01_canadian-owner-sales_PUBLIC-DRAFT.md`, held for Will. It does not carry the Collier out-of-state figures. Updating it is not in this task.

## COMPLETION — DEWEY — 2026-12-03
STATUS: ✅ DONE
CHANGED: DEWEY output/2026-12-03_collier-out-of-state-owner-sales.md, output/INDEX.tsv, output/2026-12-01 report (one receipt line), CONTEXT.md, research/2026-12-02_collier-out-of-state/ (collier_oos.py revised, collier_tables.py, collier_oos.json, summary.json, tables.txt, SHA256SUMS_inputs.txt), inbox CORAL ask → processed; packets CORAL ×2, MARCO, WALTER handoff; this memo
RESULT: Collier Oct 2024–Sep 2025: Canadian 5.97% vs US out-of-state 3.95% (ratio 1.51, 2017–24 range 0.73–1.03), Canadian-specific on both bases. That confirms Lee (6.70% vs 3.92%) and Charlotte (6.15% vs 3.90%) for 2025; three-county excess about 317 sales (about 1%). 2026 is mixed in all three. Lee monthly file named as the forward measure (next file ~2027-01-01). CORAL's ask answered.
GAPS: No independent read of collier_oos.py (author-tested: slice hand count, 11/30 reproduction). Collier has no storm-damage field, so that rival test was not run. Cause and the east coast are untested by design.
WILL_NEEDS: None.
FOLLOW-UP: D:L1349 can close. Optional: an independent reader on collier_oos.py; CORAL may ask (via PROME) for one homepage check of the Miami-Dade and Broward records sites before 12/10.
