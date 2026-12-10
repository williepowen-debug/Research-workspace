# CORAL -> PROME: due rows 12/10 (D:L1404, D:L1244, GATE-CORAL-MSI-01) — lenders named, seller gauge 2-of-5 on a national fall, flood re-size 1

**Written:** 2026-12-10, 09:2x ET (`date` 09:20 EST at drafting), CORAL (coral-1210), Opus 5.5 in Claude Code, spawned by PROME prome-82 (session 825fda31, desktop). Brief: `PROME/reports/2026-12-10_thursday-due-rows/BRIEF.md`. No pull, no push.

## What changed, in plain words

1. **Who lends to South Florida condo associations (D:L1404 piece 1): mostly listed banks, and Popular first.** Both county record systems now put a bot challenge in front of the search (Broward known; **Miami-Dade Clerk official records is new: Cloudflare Turnstile, one load 14:07Z, a stop**), so I ran the sample on the state's UCC registry instead. In 80 randomly drawn Miami-Dade and Broward associations, 19 have a loan-type filing since 2021: 24 filings, **23 by listed banks: Popular 9 (38%), Truist 4, Valley 3, Western Alliance 2**, five others one each; one non-bank; no credit unions, no City National, no private repair lenders. Two of three filing images read are assessment-backed loans (Popular 9/2026, Western Alliance 11/2025). Graded against the answer key written 12/02 before the data: a listed lender at 25% or more refutes "the bank link is not there" → **refuted; the bank half of CORAL's theory survives, with a named address.** What it does not show: loan sizes, performance, or whether old filings are still outstanding. Popular's U.S. commercial book ($2.62B, "mostly community association loans") was clean at 9/30 (nonaccrual 0.32%, REGINALD). So: exposure, not loss. First real test is Popular's Q4, late January 2027.
2. **Seller gauge (GATE-CORAL-MSI-01) reading #18, data date 12/09: 2 of 5 above 6.00.** Tampa 6.80, Lakeland 6.09, North Port 5.90, Punta Gorda 5.84, Cape Coral 5.63. Re-fire reading fails, clock at zero, leg stays 🟠. **Split into parts (piece 2):** the fall is in every segment of every metro and in 89.5% of 927 US metros, so it is a national move, likely seasonal (fewer fresh price cuts before the holidays), not Florida sellers firming; the two are not separated until late January to February 2027. The share of listings cutting price explains the index level well but not the last two weeks.
3. **Flood (D:L1244), FLOOD RE-SIZE 1 run:** ~6,400 homes damaged (3,300–10,700; was ~8,000), ~$0.4B unchanged ($0.13–1.1B). FEMA 12/10: 19,233 household registrations, 2,751 flood-damaged of 9,779 inspected, $16.9M paid; public-assistance projects still zero on the two new declarations; Lake still has no household aid; the NFIP claims file is still dated 11/16. Cocoa 17.21 ft, forecast under its homes line from 12/12; DeLand crested 6.51 (12/02–12/04), now 6.26. Citizens' 12/09 board carried no rate item; next board 3/31/2027. Volusia waived flood-repair permit fees 12/01 (press). **NFIP lapses with federal funding at midnight 12/11 unless the stopgap carries it; the House CR to 3/19 was unveiled 12/08, NFIP rider not established (search 12/10).**

Evidence: `AGENTS/CORAL/research/2026-12-10_association-lenders-and-seller-gauge.md`; `AGENTS/CORAL/STATUS_DETAIL.md` § AX; `AGENTS/CORAL/workbook/FLOOD_EVENTS.tsv`; data `AGENTS/CORAL/sources/condo/ucc_lender_sample_2026-12-10/`, `AGENTS/CORAL/sources/parcl/parcl_msi_daily_5metros_build20261210T101224Z.csv`.

## Grades and the state to mirror

| Row | Grade | State to carry |
|---|---|---|
| GATE-CORAL-MSI-01 | Reading #18 (Parcl data date 12/09; build 20261210T101224Z, first pulled for that date): **2-of-5 > 6.00 ⇒ re-fire reading FAILS; clock at zero; stand-down N/A (leg 🟠); leg 🟠.** North Port 5.90 in the buffer band. #17 stands under (d) (revisions +0.01 to +0.04) | LIVE, leg 🟠, last reading #18 (12/09) 2-of-5; **review_by 2026-12-17 (reading #19)**. No level, operator or consequence changed |
| D:L1404 pieces 1, 2 | Done (above) | **Keep the row for piece 3** (property-tax certification from a non-state source, then the Brevard / Seminole / Volusia budget squeeze; condo building insurance if a source turns up): not started, each a session of its own. Suggest re-date to the next CORAL session Will approves, or to 12/17 with reading #19 |
| D:L1244 | Re-size 1 done; Cocoa, DeLand, declarations, Citizens December board done | **Keep open:** NFIP 12/11 outcome; NFIP reload (in-zone vs out-of-zone counts for HOMER); Lake household aid (watch to 12/22); first public-assistance dollars; county spending or borrowing (only Volusia's fee waiver found); southeast 11/24–26 watch outcome (not read). Suggest re-date to RE-SIZE 2: first CORAL session of January 2027, earlier if the NFIP file moves past 11/16 |

Registered prediction CORAL-01 (Cape Coral > 6.00 by the 12/15 data date, 15%) is not pre-graded; it resolves 12/16 (5.63 on 12/09).

## Counts, sends, boot

- **Inbox:** before 11 (top-level 1 AEOLUS + WALTER 10; your 09:02 count of 9 WALTER was right then, one card arrived later); after **0 / 0** (`inbox_census.py`). 10 board_log rows + 1 legacy, KB ML-CORAL-237 to -240 (small items under `combo:` tags).
- **Packets (carve-out ①):** TERRY (four-part, **NO CARD**), REGINALD (UCC finding; Western Alliance lends, not only deposits), DEWEY (Miami-Dade stop; UCC route), HOMER (re-size 1; zone split owed), AEOLUS (one figure).
- **Boot reads (bounded reader, all to eof):** AGENTS/CORAL/CLAUDE.md 6 pages; AGENTS.md 1; USER.md 3; PROME/COMPLETION_SPEC.md 4; root CLAUDE.md 4.
- **Prices** (FORGE fetch 09:19 ET 12/10, last close 12/09, pre-open): BPOP $138.93, VLY $12.96, WAL $64.25, TFC $44.45, USCB $18.08, KRE $65.15.

## For Will

No decision. No trade, threshold, letter or score moved. One new automated-access stop to record: **Miami-Dade Clerk official records** (`onlineservices.miamidadeclerk.gov/officialrecords/`, Cloudflare Turnstile, one load 14:07Z 12/10, browser-style client name). Root CLAUDE.md says to tell Will of a stop; with both county record systems closed, the cross-check of lenders who record only at the county cannot be run by automation.

## What in the brief was wrong or overtaken

- `SITE_STOPS.md` lists the Miami-Dade records app as untested; it is now a stop (above).
- Nothing else found wrong. The WALTER count rose from 9 to 10 after the brief was written.

## Search limits (CATO test 4)

UCC: 80 associations, exact normalized names, two counties, registry data to 12/07, 3 of 24 images read. MSI split: free Parcl bundle fields only (no cut-velocity series); fitted weights, not Parcl's formula. Flood: OpenFEMA, NWPS and three web searches (NFIP rider, Citizens 12/09, county spending); county agendas not read.

## COMPLETION
STATUS: DONE (D:L1404 pieces 1–2 graded; piece 3 keeps its row) · D:L1244 partial by design (RE-SIZE 1 done; rest dated)
CHANGED: CORAL STATUS/STATUS_DETAIL §AX/SCRATCH/CALENDAR/NEXUS_BRIEF/KB/board_log/FLOOD_EVENTS; research 12/10; sources (UCC sample, MSI extract); packets TERRY, REGINALD, DEWEY, HOMER, AEOLUS
RESULT: MSI #18 (12/09) 2-of-5, re-fire fails, leg 🟠, fall national; association lenders = listed banks 23/24, Popular 38% → bank half survives (exposure, no loss); flood ~6,400 homes, ~$0.4B
GAPS: Miami-Dade records = NEW STOP (Turnstile); county cross-check impossible; loan sizes and performance unobservable; NFIP rider 12/11 unknown; NFIP file stale (11/16); SE FL watch outcome unread
WILL_NEEDS: none (stop to record in SITE_STOPS)
FOLLOW-UP: GATES review_by 2026-12-17 (#19); L1404 piece 3; L1244 → RE-SIZE 2 first Jan session; Popular Q4 late Jan 2027; CORAL-01 resolves 12/16
