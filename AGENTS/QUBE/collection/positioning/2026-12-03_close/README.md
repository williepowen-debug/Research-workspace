# QUBE positioning read — 2026-12-03 after the close (third run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning). Requested for tonight by PROME (DOCKET line 1427, Will's word 16:09 ET).
**Run:** 2026-12-03 16:56:47 EST (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a (2026-11-30), sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7, unmodified (same as the 12/02 and 12/03 09:12 runs). Run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written.
**Command:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 672.16`. Full output: `qqq_run.txt`. NDX not re-run (the vendor's ^NDX chain failed on 12/02).
**Spot:** QQQ 672.16, the 12/03 regular-session close (Yahoo daily bar, settled, appended by routine.py at 16:31 ET; H 675.47, L 663.42).
**Chain:** Yahoo (yfinance), NOT Cboe (blocked since 2026-11-20; no request sent). Open interest: the SAME vintage as the 09:12 run, most likely OCC's 12/02 end of day: the 16:16 ET options snapshot matched 8,331 lines against the 09:13 snapshot with 0 changes. Today's (12/03) expiry is excluded by the script (T <= 0); the 12/04 expiry, one day out, weighs heavily on the 14-day read.

⛔ **The script flags every line "NOT THE CANONICAL CHAIN: sign, flip and walls here are unreliable."** Free-tier proxy, naive dealer convention (dealers long calls, short puts). The flip and the sign are the more robust reads; the dollar figures are not. Descriptive only: never a gate, trigger or rule.

| Read | ≤14 days (1,267 contracts) | ≤35 days (2,341 contracts) | Both horizons |
|---|---|---|---|
| Net gamma at spot | +1.3 $B per 1%, POSITIVE | +1.7 $B per 1%, POSITIVE | POSITIVE: dealers damp moves |
| Zero-gamma flip | ~663 | ~666 | band 663–666; spot 672.16 is 7–9 points above |
| Call wall | 670 (clean, +47%) | 680 (clean, +13%) | WITHHELD: horizons disagree (670 vs 680) |
| Put wall | 665 (clean, +25%) | 660 (near-tie, band 660–680) | WITHHELD: horizons disagree (665 vs 660) |

**Against the 09:12 ET run (same script, same OI vintage, spot 666.26 → 672.16):** flip band 662–663 → 663–666 (moved up with spot, as a spot change alone moves it on one chain); gamma POSITIVE both times; call wall 670 at both → withheld (670 vs 680); put wall 650 at both → withheld (665 vs 660). The walls moved because the spot moved the ±band and the gamma weights, not because new contracts were opened: no new OI was posted between the runs. Two runs of one script on one vendor: not independent validation.

**In words:** QQQ closed 7–9 points above the line where, on this proxy, dealer hedging switches from damping moves to amplifying them. The nearest large strikes sit just under the price (660–665) and at or just over it (670–680). The read is the same regime as this morning, a little further from the flip. A close back under about 663–666 would put it in the amplifying zone. OCC's 12/03 open interest (posted before the 12/04 open) is the next real update.

**Beside HENRY's last published map (2026-11-19 12:17 ET, Cboe chain, spot 648.76; HENRY's figures):** flip 668 (14d) / 669 (35d), NEGATIVE; put wall band 640–650; call wall WITHHELD (665 vs 700). Different chain, 14 days apart: shown beside, never merged.
