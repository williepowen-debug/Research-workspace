# QUBE positioning read — 2026-12-07 intraday (fifth run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning).
**Run:** 2026-12-07 10:00:06 EST (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a, sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7 (unchanged from run 4), unmodified. Run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written (`git status` on `AGENTS/HENRY/` clean after the run). The script's "PUBLISH" wording is its format, not a publication.
**Command:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 644.68`. Full output: `qqq_run.txt`. NDX not run.
**Spot:** QQQ 644.68, yfinance 1-minute bar at about 10:00 ET, INTRADAY (not a close). Regular-session range to 09:55: 642.15-647.73.
**Chain:** Yahoo (yfinance), NOT Cboe (blocked since 2026-11-20; no request sent). Open interest: most likely OCC's 12/04 end-of-day figure posted before today's open; NOT verified (the options snapshot is not taken between the open and the close, charter § THE PROGRAM step 4).

⛔ The script flags every line "NOT THE CANONICAL CHAIN: sign, flip and walls here are unreliable." Free-tier proxy, naive dealer convention. Flip and sign are the robust reads; dollar figures are not. Descriptive only.

| Read | ≤14 days (2,252 contracts) | ≤35 days (3,163 contracts) | Both |
|---|---|---|---|
| Net gamma at spot | −3.2 $B per 1%, NEGATIVE | −3.6 $B per 1%, NEGATIVE | NEGATIVE: dealers amplify |
| Zero-gamma flip | ~666 | ~665 | band 665–666; spot about 21 points under |
| Call wall | 680 (clean, +37%) | 680 (clean, +35%) | 680 at both |
| Put wall | 650 (clean, +25%) | 650 (clean, +28%) | 650 at both; spot under it |

**Against run 4 (12/04 close, spot 654.41):** sign unchanged (NEGATIVE), larger in size; flip band 667–668 → 665–666; put wall band 650–660 → a clean 650; call wall 680 unchanged. Spot fell about 10 points and the OI vintage probably changed; this run does not separate them.

**In words:** QQQ is trading about 21 points under the line where, on this proxy, dealer hedging switches from amplifying moves to damping them, and under the largest put strike (650). On the proxy, that is the configuration in which moves get bigger, both ways.

**Beside HENRY's last published map (2026-11-19 12:17 ET, Cboe chain, spot 648.76; HENRY's figures):** flip 668 (14d) / 669 (35d), NEGATIVE; put wall band 640–650; call wall WITHHELD. Different chain, 18 days apart: shown beside, never merged.
