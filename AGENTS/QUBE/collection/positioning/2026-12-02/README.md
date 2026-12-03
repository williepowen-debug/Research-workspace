# QUBE positioning read — 2026-12-02 (first run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning).
**Run:** 2026-12-02 22:39:46 EST (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a (2026-11-30), sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7, unmodified at HEAD. Run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written.
**Commands:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 666.26` · `... --underlying NDX --spot 27367.55`. Full output: `qqq_run.txt`, `ndx_run.txt`.
**Spot:** QQQ 666.26, ^NDX 27,367.55, both 12/02 regular-session closes (vendor quote, `FORGE/tools/market-data/fetch.py`).
**Chain:** Yahoo (yfinance), NOT Cboe. The script's Cboe request is disabled because Cboe has blocked this machine since 2026-11-20 (`AGENTS/HENRY/STATUS.md` line 57; root Data Hygiene, Blocked sites: no workaround attempted). Open interest = the vendor's latest, most likely the 12/01 end-of-day OCC figure.

⛔ **The script itself flags every line below "NOT THE CANONICAL CHAIN: sign, flip and walls here are unreliable."** Free-tier proxy, naive dealer convention (dealers long calls, short puts). The flip and the sign are the more robust reads; the dollar figures are not. Descriptive only: never a gate, trigger or rule.

## QQQ (usable with the caveat)

| Read | ≤14 days (1,463 contracts) | ≤35 days (2,529 contracts) | Both horizons |
|---|---|---|---|
| Net gamma at spot | +0.5 $B per 1%, POSITIVE | +0.4 $B per 1%, POSITIVE | POSITIVE: dealers damp moves |
| Zero-gamma flip | ~662 | ~665 | band 662–665; spot 666.26 just above |
| Call wall | 670 | 680 | WITHHELD: horizons disagree |
| Put wall | 650 | 650 | 650 at both, clean |

**In words:** on this proxy, QQQ sits 1–4 points above the line where dealer hedging flips from damping moves to amplifying them. A close under about 662 would put it back in the amplifying zone. 650 is the largest put concentration at both horizons; 670–680 overhead.

**Against HENRY's last published map (2026-11-19 12:17 ET, Cboe chain, spot 648.76):** flip 668 (14d) / 669 (35d), NEGATIVE; put wall band 640–650; call wall WITHHELD (665 vs 700). Different chain and 13 days apart: the comparison shows direction only. The flip has moved down about 4–6 points and the sign from negative to positive, with spot up 17.50.

## NDX (NOT usable)

The vendor's ^NDX chain gives walls on impossible sides: 35d call wall 25,850 BELOW the 35d put wall 27,000, and a 14d put wall 28,200 ABOVE spot with a call wall 27,100 below it. Both walls WITHHELD by the cross-horizon check. Treated as a chain-quality failure; no NDX level is quoted from this run. Flip band 26,743–27,171, POSITIVE, recorded only as printed.
