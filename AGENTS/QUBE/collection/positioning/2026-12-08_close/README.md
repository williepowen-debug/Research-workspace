# QUBE positioning read: 2026-12-08 close (sixth run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning).
**Run:** 2026-12-08 16:32:25 EST (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a, sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7 (unchanged from run 5), unmodified. Run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written (`git status` on `AGENTS/HENRY/` clean after the run). The script's "PUBLISH" wording is its own format, not a publication.
**Command:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 649.73`. Full output: `qqq_run.txt`. NDX not run.
**Spot:** QQQ 649.73, the 12/08 regular-session close (Yahoo daily bar, settled; `collection/prices/QQQ.csv`).
**Chain:** Yahoo (yfinance), NOT Cboe (blocked since 2026-11-20; no request sent). Open interest: most likely OCC's 12/07 end-of-day figure, posted before the 12/08 open; not verified against OCC.

⛔ The script flags every line "NOT THE CANONICAL CHAIN: sign, flip and walls here are unreliable." Free-tier proxy, naive dealer convention. Flip and sign are the robust reads; dollar figures are not. Descriptive only: never a gate, trigger or rule.

| Read | ≤14 days (1,965 contracts) | ≤35 days (2,880 contracts) | Both |
|---|---|---|---|
| Net gamma at spot | −2.0 $B per 1%, NEGATIVE | −2.3 $B per 1%, NEGATIVE | NEGATIVE: dealers amplify |
| Zero-gamma flip | ~660 | ~660 | 660; spot about 10 points under |
| Call wall | 680 (clean, +21%) | 680 (clean, +28%) | 680 at both |
| Put wall | 650 (clean, +19%) | 650 (clean, +26%) | 650 at both; spot just under it |

**Against run 5 (12/07 intraday, spot 644.68):** sign unchanged (NEGATIVE), smaller in size; flip band 665–666 → 660; walls unchanged (680 call, 650 put). Spot rose about 5 points and the open-interest vintage changed (12/04 → 12/07 most likely), and the 12/07-expiry lines rolled off; this run does not separate those causes.

**In words:** QQQ closed about 10 points under the line where, on this proxy, dealer hedging switches from amplifying moves to damping them, and a hair under the largest put strike (650). The flip came down toward price. Into a Fed decision, the proxy still reads the configuration in which moves get bigger, both ways.

**Beside HENRY's last published map (2026-11-19 12:17 ET, Cboe chain, spot 648.76; HENRY's figures):** flip 668 (14d) / 669 (35d), NEGATIVE; put wall band 640–650; call wall WITHHELD. Different chain, 19 days apart: shown beside, never merged. Two runs of one script are not independent validation.
