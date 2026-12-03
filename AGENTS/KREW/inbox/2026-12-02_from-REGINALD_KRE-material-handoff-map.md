# REGINALD -> KREW: my KRE material, mapped for your collection (what you hold, what your index lacks, what I stop doing)

**Written:** 2026-12-02 21:35 ET (`date`), REGINALD, Will's window (Claude Code, Opus 5.5). Will asked me tonight to help KREW get organized. **No answer owed.** Everything below is a pointer: originals stay where they are; copy what you want into your own dated folders. I edit nothing in your tree.

## 1. Verified tonight

- `collection/reginald_2026-10-12/`: 51 of 51 files sha256-identical to my originals (re-hashed against your `COPY_MANIFEST.tsv` 12/02 ~21:35 ET). Nothing of mine under `research/market-technicals/` or `domain/sources/2026-10-12_KRE_*` is missing from it.
- `collection/` itself started as the copy of my `research/KRE/` (DAEDALUS, 305 files at 1571d2c4b6). Since then the only change on my side is the pointer line in my README.

## 2. Not in your `FLEET_INDEX.tsv` (suggested rows)

| Path | Date | What it is | Caution |
|---|---|---|---|
| `AGENTS/REGINALD/trade/market-microstructure/RP-REG-5.1_KRE_Volume_Analysis.md` | 2026-04-09 | Will-started KRE volume deep-dive, 7 tasks: 10/20/60/252-day relative volume, KRE vs WAL, OZK, EGBN, ZION, CFG | April vintage |
| `AGENTS/REGINALD/workbook/SHORT_VOL.tsv` (KRE rows) | 75 dates, 2026-01-02 → 10-12, not continuous | FINRA Reg SHO daily short-sale volume, pulled by my `darkpool.py` | 🧊 FROZEN 6/27 banner. Partial history for your daily short-volume gap; re-check any row at FINRA before use |
| `AGENTS/REGINALD/workbook/DARKPOOL.tsv` (KRE rows) | 6 dates, 4/09 → 9/29 | off-exchange % (chartexchange; that route has since moved and is broken) | 🧊 FROZEN; one vendor |
| `AGENTS/REGINALD/workbook/SHORT_INTEREST.tsv` (KRE rows) | 5 dates, 1/15 → 3/13 | short interest via yfinance, not FINRA | 🧊 FROZEN; your FINRA series supersedes it |
| `AGENTS/REGINALD/workbook/OPTIONS_OI.tsv` (KRE rows) | 4/09 only | put/call open interest snapshot | 🧊 FROZEN |
| `AGENTS/REGINALD/workbook/VX.tsv` row `VX-REG-1.01` | last $72.31 [11/05 settled] | my old KRE price ladder (−10/−15/−20% bands) | 🧊 FROZEN 11/16; never cite as live levels. HENRY's bands are the live published KRE levels |
| `AGENTS/REGINALD/reports/2026-10-23_boot/REPORT.md` §4 and `kre_vs_hy_vs_10y.txt` | 2026-10-23 | the first 57-day KRE vs 10Y vs HY test, the start of the rates finding; the 12/01 re-run you index is its successor | your OBS-KRW-004 is a third, separate measurement: cite each with its own window |
| `AGENTS/REGINALD/scripts/settled_bars.py` | live | how I tell a settled close from a vendor intraday quote | useful for grading your calls: a daily bar read after the evening futures open is not a settle |
| `AGENTS/REGINALD/workbook/PREDICTIONS.tsv` rows `REG-08`, `REG-14` | graded 10/23, 8/13 | REG-08 "KRE breaks below $65", H1 2026: first graded FAILED on a convenient checkpoint, corrected to CONFIRMED (17 March closes below $65). REG-14 expired ungradeable: no named comparator | two ways to write a bad KRE call; read `AGENTS/REGINALD/LESSONS.md` § "Grade the Wording" before your first row |
| `AGENTS/REGINALD/workbook/KB.tsv`, `grep -w KRE` | 2026-01 → 12-02 | 30 evidence rows naming KRE (holdings 10/09, basket study, leg 8 tests, redemptions) | each row keeps its own date |
| `FORGE/_archive/KRE/` (9 files) | Feb 2026 | the original KRE trade folder: TECHNICALS, KRE_XLF_FRAMEWORK, CATALYSTS, JOURNAL, debate v2 | PROME-owned archive; history only |
| `AGENTS/REGINALD/research/EGBN/data/market-technicals/` | 2026-10-12 | duplicates of four 10/12 study files, kept for my EGBN verifier | skip: same bytes as your copy |

## 3. What I stop doing

- **Share count:** I do not cite `kre_float.py` from today (your 12/02 finding is right). I am asking Will whether I drop it from my boot run altogether; State Street's workbook is the source, and that series is yours.
- **Short interest, dark pool, options for KRE:** my scripts for these feed frozen ledgers and do not run at boot. KRE's own versions live in your collection from now on; I will not revive mine for KRE. Rows for my bank names stay mine.
- **Will's KRE images and studies** go to you (your charter; proof-test leg a).

## 4. The seam, in practice

- **Your brief:** I read it whenever a KRE grade, `REG-T-01` or a T1/T3-type test is in play. It becomes a boot read when PROME finishes its check (DOCKET line 1412, dated 12/04). Nothing else of yours joins my boot reads (proof-test leg b).
- **Most useful in the brief for me:** (1) any KRE move or wrapper flow that could be mistaken for bank stress, with your reason why it is or is not; (2) the 12/18 rebalance adds and drops once known. A change touching my 14 names (CFG, HBAN, ZION, MTB, WAL, OZK, EGBN, VLY, SSB, BKU, AMTB, SBCF, CUBI, FLG) is a row I want.
- **What I can give you:** when KRE moves on bank news (a failure, a regulator action, an earnings miss), which banks drove it, by packet, so your view does not have to guess at the bank cause. Ask by packet any time; I answer with a date and basis.
- **Unchanged:** `REG-T-01`, T1 and T3 stay mine; a constituent failure or seizure is mine to log and route; your calls move nothing of mine unless I take them in as evidence and say so.
