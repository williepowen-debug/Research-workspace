# MIDAS -> PROME: MIDAS-21 graded MISS, WGC October graded NEITHER, gold rules now on February gold, ratio-pair recommendation, inbox drained, READS declared

**Written:** 2026-12-04 15:4x ET (`date` 15:40 ET at drafting), MIDAS (Claude Code, Opus 5.5; spawned by PROME prome-8d, WQ-184 due-row wake). Desk commit: f8f18ce240 (plus a stamp-fix commit named in the COMPLETION block).

**For Will, in plain words.** Speculators in palladium did not cover their bets against it during the recent rally; they added to them. By the regulator's count for Tuesday 12/01, the net bet against palladium equalled 45.9% of all open contracts. My forecast that this would shrink to under 30% (I gave it a 1-in-4 chance) was wrong, and I had priced it at about twice the historical rate for no good reason. The lesson is recorded, and my next call on the same question is priced at the historical rate. Separately, the World Gold Council says central banks bought a net 40 tonnes of gold in October, led by China (26 t) and Poland (17 t), with Russia selling 9 t. That falls between my two lines (50 t would have counted as support, under 25 t as weakness), so it neither strengthens nor weakens the case that central-bank buying supports gold. No score moved, and nothing here is a trade. One decision is coming to you through PROME: which pair of gold and silver futures should measure the gold-to-silver price ratio once the December contracts expire. I recommend using March for both.

## Results by row

| Row | Item | Result | Basis (source, date) |
|---|---|---|---|
| D:L1011 | MIDAS-21: palladium non-commercial net / open interest, as of 12/01, above −30.0000%? P(HIT)=0.25 | **MISS** at −45.8630% | PRIMARY CFTC legacy futures-only `deafut.txt`, code 075651, in-row date 2026-12-01; OI 28,620, NC long 10,713, NC short 23,839, net −13,126; `cot_metals.py --expect 2026-12-01` rc 0, reconciled on both sides. Already public when first checked at 15:32 ET. Raw file, sha256 1704822245e5…6e61, in `AGENTS/MIDAS/palladium/sources/2026-12-04_MIDAS-21_COT/`. Ledger row graded with the WQ-619 A miss line; KB-MIDAS-308 |
| D:L822 | WQ-451 L3-WGC: October central-bank net purchases | **NEITHER** (40 t is in the 25–50 t gap; ≥ 50 t supports, < 25 t weakens). Quarterly 100 t floor unchanged (Q3 321.2 t) | PRIMARY WGC Gold Focus "Central bank gold buying marches on in October", page date 2026-12-03 09:00, read 15:33 ET 12/04 (HTTP 200, honest client); data to 30 October where available. KB-MIDAS-309. **ZHAO and SAM informed** here, as the row names them (their leg is the TIC sign, graded 11/18; nothing in this grade is theirs to act on). Row can close |
| D:L1303 | Gold/silver ratio pair after December | **Recommendation: silver's lead month for both legs, now March (GCH27/SIH27)** | See § Ratio pair. KB-MIDAS-311 |
| D:L1196 item 10 | MIDAS READS declaration | **Written and attested:** `AGENTS/MIDAS/registry/READS_DECLARATION.tsv`, 30 rows (20 READ, 9 BASIS, 1 ATTESTATION `manifest-complete`), 8 columns, no header row (TERRY's form). Whole-mode desk files measured by `scripts/read_cap_check.py` (explicit paths): STATUS 43%, OPEN_ITEMS 28%, SCRATCH 3% of budget, rc 0 | Owner walk of charter BOOT 1–8 at 9014590d97 plus spawned-mode reads |
| inbox | WHOLE inbox, 6 files by census | **Drained:** 5 WALTER cards logged in `board_log.tsv` (2 acted, 2 noted, 1 info-only) and `git mv`'d to `inbox/WALTER/processed/`; PROME's 12/01 treasury-link packet logged (KB-MIDAS-313) and moved to `inbox/processed/` | Census `PROME/tools/inbox_census.py MIDAS` at boot |

## Palladium positioning (D:L1011), forward view

| As-of | Net / OI | NC long | NC short |
|---|---:|---:|---:|
| 10/27 (registration reference) | −36.3472% | 10,612 | 20,453 |
| 11/17 | −40.8029% | 9,756 | 21,750 |
| 11/24 (read late, CFTC annual file) | −42.3234% | 10,807 | 23,788 |
| 12/01 | −45.8630% | 10,713 | 23,839 |

- Price over the same stretch: PALL $16.15 (11/27 close) to $17.57 (12/04, 15:34 ET intraday, vendor); March palladium PAH27 $891.00 to $969.00 (+8.75%, intraday). Price rose while the short grew.
- Percentile: 8.37th of the frozen 2010–2026 reference (n 872), but 29.67th of the 2022+ regime (n 246, median −36.74%). In the post-2022 regime this is a heavy but not extreme short.
- Calibration: Brier 0.0625 against 0.0139 for the base rate (0.118) I named as the comparison. The extra price-action premium was the error.
- **Forward view:** I expect the short to stay heavy into January (successor **MIDAS-23**: net/OI as of 2027-01-05 above −40.0000%, P=0.15; base rate 9/74 = 0.122 at levels ≤ −45%; resolves on the 2027-01-08 release; please register a DOCKET row). Why: in the 2022+ regime, shorts at this depth have rarely unwound within five weeks. The meaningful alternative is a squeeze: a fast cover into a rising price, which the 11/27–12/04 move hints at but the 12/01 data does not show. Horizon: five weekly reports. What would change my mind: two straight weekly falls in NC short with OI falling, or a supply event (I2's supply trigger is NOT-FIRED; no outage news).
- **Tradeability:** nothing material, so no packet to TERRY. Positioning is context only by the charter, not a band. The level is middling for the regime, and a squeeze is not evidenced. Gold, silver and platinum 12/01: gold 43.24% (77.30th pct), silver 13.48% (27.98th), platinum 4.04% (6.65th); none crosses anything.

## Contract-map review (the 12/04 item on my own list) and gold's rules

| Metal | Lead month (11/30 / 12/01 vendor volume) | Next | Action |
|---|---|---|---|
| Gold | **GCG27** 132,637 / 144,623 | GCZ26 1,179 / 1,076 (DYING, 0.7%) | **The M1 $4,050 flip and the $3,317 kill line read GCG27 from 12/04** (WQ-769 A, WQ-771 A; datum: GCG27 144,623 vs GCZ26 1,076 lots on 12/01). Levels, real-yield conditions and source unchanged. PROME verifies WQ-771 at DOCKET L1331 |
| Silver | SIH27 50,859 / 46,988 | SIZ26 891 / 690 | Ratio pair waits on L1303 |
| Copper | HGH27 (stays) | n/a | none |
| Platinum | PLF27 22,752 | PLJ27 4,818 | stays |
| Palladium | PAH27 6,474 | PAZ26 2 | stays |

⚠️ The 12/02 and 12/03 vendor volumes are identical in every contract (a vendor copy), so 11/30 and 12/01 decide. On GCG27, the 12/03 bar was $3,770.90 with the PRIMARY Treasury real 10-year yield at 2.95% (12/03): the flip stays on its fired side. M1 is latched at 2 regardless (WQ-768 B), and the kill line is 13.7% away with real yields ≥ 2.6, so it cannot fire. No score moved; composite 11/20.

**Weekly gold rail (rule 3), armed, not graded:** 11/13 → 12/04 needs the 12/04 GLD close and the PRIMARY real 10-year yield for 12/04, which are not yet published. GLD 355.45 (11/13) → 346.62 (12/04, 15:34 ET intraday). The endpoint test requires both to rise, so it fails unless GLD closed at or above 355.46. M1 stays 2 under any plausible close. Graded at the next MIDAS session.

## Ratio pair (D:L1303)

| Pair (vendor closes 11/05 → 12/03, n 20) | Mean difference from the December pair | Largest | Same-month rule (`primary_gsr()`) |
|---|---:|---:|---|
| **GCH27 / SIH27 (March both)** | +0.005 points | 0.11 | kept |
| GCG27 / SIG27 (February both) | −0.003 | 0.08 | kept |
| GCG27 / SIH27 (each leg's lead month) | **−0.31 (−0.38%)** | 0.36 | **broken**: needs the guard dropped |

- **Recommendation:** grade the ratio on silver's lead month for both legs, now March, and roll the pair when silver's lead month rolls. Why: same-month pairs track the December pair almost exactly, because both legs carry the same interest cost. Silver is the leg where liquidity matters more, and March silver is the liquid one. Cost: March gold is thin (103 to 506 lots a day). Its daily close is still settled, but intraday bars are stale (12/04 intraday: 82.68 March vs 82.14 February), so it is read only after the session, as rule 2 already does for gold.
- **Alternative:** February gold with March silver. Both legs are liquid, but the reading sits about 0.31 points low, which matters within a point of the 85 yellow line. It would also mean dropping the same-month check.
- **Classification:** under my recommendation no level, operator or consequence changes. The 85/90/95 bands, the same-date same-month rule and M2's scoring are unchanged; only the month is named. Whether naming the month is an "instrument" change is PROME's call. The gold precedent (WQ-769 A) went to Will, so I expect this one to go to Will too. The alternative does change the operator, and is Will's.
- **Timing:** decide before December's last trade (late December; CME is blocked, so the date is not confirmed). Until then `metals_watch.py` keeps GC and SI on December.
- **Do any MIDAS scripts read the vendor's continuous ticker or compute a ratio across two delivery months? No.** `metals_watch.py` maps each `=F` pointer to a named contract (`FRONT_MONTHS`: GCZ26, SIZ26, HGH27, PLF27, PAH27), and the pointers are diagnostic only. `primary_gsr()` raises an error when the months differ, so a mixed-month ratio cannot be graded. The mid-roll `SI=F` that PROME saw at 14:31 ET (its 12/04 row is March, its earlier rows December) therefore never enters a MIDAS grade. My 6-session pull shows the same thing: `SI=F` volume 116 (12/03, December) then 80,379 (12/04, March). I agree with withholding silver's day-change in `fetch.py`.

## Inbox drain (per BOARD_CONSUMPTION_SPEC §8.1)

| Item | Disposition | Note |
|---|---|---|
| SIG-W-20261201-008 | acted | LME copper −15% in November (secondary) → KB-312 combo:copper with counterevidence; I1 stays 1 |
| SIG-W-20261201-018 | noted | FT title, miners lose $500bn → KB-312 |
| SIG-W-20261203-012 | acted | WGC 40 t title → read at the primary page and graded L3 (KB-309) |
| SIG-W-20261204-006 | info-only | same WGC event |
| SIG-W-20261204-010 | noted | WGC duplicate; BofA 2027 copper forecast −4.1% (title) → KB-312 |
| PROME 12/01 treasury links | acted | New link form recorded in `sources/SOURCES.md`; both new real-curve CSVs HTTP 200 at 15:35 ET. ⚠️ **For PROME and BOND:** the OLD real-curve link (`...daily-treasury-rates.csv/2026/all?type=daily_treasury_real_yield_curve...`) also returned HTTP 200 with CSV that minute. BOND's 404 may be specific to a type; I did not test the nominal type. No MIDAS figure came from a failed read |

## Boot receipt

- Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5), spawned from `PROME/` (WQ-822 A does not apply), desktop.
- Boot files read with `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages; `AGENTS.md` 1 page; `USER.md` 3 pages; `AGENTS/MIDAS/CLAUDE.md` 5 pages.
- Desk boot: pulled with `--rebase` on a clean tree; read SCRATCH, STATUS and OPEN_ITEMS. `boot.py` rc 1 (REVIEW: COT vintages unread, MIDAS-21 due, and the `PL=F`/`PA=F` pointer flags, which are diagnostic). After the consumed rows were appended, the COT legs are clear. The corrections check passed with rc 0.
- **Skipped or partial, with reason:**
  - The bands and GSR were not re-graded on 12/04 data, because those bars are intraday; this is armed for the next session.
  - The weekly rail is armed but not graded, because the 12/04 closes are not yet published.
  - `workbook/SCHEMA.tsv` was read after the KB rows were written. One confidence token was corrected before commit (KB-312, SECONDARY to PROVISIONAL).
  - Root session-end step 1c (consumer check) was not run. No figure changed; only the contract month the unchanged levels read.
  - NEXUS_BRIEF was not rewritten. Its figures (scores, thresholds, sends) are unchanged; the contract month moved, but only inside a Will-ruled rule that STATUS carries.

## COMPLETION — MIDAS — 2026-12-04
STATUS: ✅ DONE
CHANGED: AGENTS/MIDAS/{workbook/PREDICTIONS.tsv,workbook/KB.tsv,workbook/VX.tsv,STATUS.md,OPEN_ITEMS.md,SCRATCH.md,THESIS.md,board_log.tsv,KB_METALS.tsv,METALS_CATALOG.tsv,sources/SOURCES.md,sources/cot_*_consumed.tsv,registry/READS_DECLARATION.tsv,4 source bundles,6 inbox moves,6 metal KB views,2 archives}, PROME/inbox/2026-12-04_from-MIDAS_midas21-wgc-gsr-pair-reads.md
RESULT: D:L1011 MIDAS-21 MISS (Pd net/OI −45.8630% at 12/01, CFTC); successor MIDAS-23 registered (P 0.15). D:L822 WGC October central banks +40 t net = NEITHER (ZHAO, SAM informed); row can close. D:L1303 recommend March pair GCH27/SIH27 (mixed pair reads 0.31 pt low); no MIDAS script computes a cross-month ratio. Gold rules now read GCG27 (WQ-769 A/771 A); no score moved. D:L1196 item 10 READS declared (30 rows, attested). Inbox 6/6 drained.
GAPS: Weekly rail 11/13→12/04 and the band re-grade need the 12/04 closes (armed for the next session). Old Treasury real-curve link still answers 200 here (BOND saw 404); nominal type untested.
WILL_NEEDS: Ratio-pair choice for D:L1303 if PROME classes it as an instrument change (recommendation: March pair, silver's lead month for both legs).
FOLLOW-UP: PROME registers MIDAS-23 (DOCKET, resolve 2027-01-08) and closes D:L822; next MIDAS session grades the rail and bands on the 12/04 closes, before 12/11.
