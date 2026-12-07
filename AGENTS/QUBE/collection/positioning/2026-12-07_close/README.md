# QUBE positioning read — 2026-12-07 after the close (sixth run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning).
**Run:** 2026-12-07 16:16:48 EST (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a, sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7, unmodified, run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written.
**Command:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 644.16`. Full output: `qqq_run.txt`. NDX not run.
**Spot:** QQQ 644.16, the 12/07 Yahoo daily bar Close read 16:15 ET (bar check: high and low equal the regular session; `collection/intraday/out/2026-12-07_1615_bar_check.txt`). routine.py appends it to the running file after 16:30 by its own settled rule.
**Chain:** Yahoo (yfinance), NOT Cboe (blocked since 2026-11-20; no request sent). Open interest: a NEW vintage against the 12/04 16:58 snapshot, most likely OCC's 12/04 end of day posted before 12/07's open (snapshot `collection/options/2026-12-07_1616/`: 4,850 lines changed, net +596,987).

⛔ The script flags every line "NOT THE CANONICAL CHAIN". Free-tier proxy, naive dealer convention: flip and sign are the robust reads; dollar figures are not. Descriptive only, never a gate or trigger.

| Read | ≤14 days (2,258 contracts) | ≤35 days (3,169 contracts) | Both |
|---|---|---|---|
| Net gamma at spot | −3.3 $B per 1%, NEGATIVE | −3.6 $B per 1%, NEGATIVE | NEGATIVE: dealers amplify |
| Zero-gamma flip | ~664 | ~663 | band 663–664; spot 19–20 points under |
| Call wall | 680 (clean, +35%) | 680 (clean, +35%) | 680 |
| Put wall | 650 (clean, +19%) | 650 (clean, +23%) | 650; spot under it |

**Against run 4 (12/04 close, spot 654.41, OI 12/03):** regime NEGATIVE unchanged; flip band 667–668 → 663–664; put wall band 650–660 → 650 clean. Spot −10.25, a new OI vintage, and the 12/07 expiry leaving the window changed at once; this run does not separate them. Intraday run 5 (12/07 10:00, OI 12/04 likely) had flip 665–666.

**In words:** QQQ closed about 20 points under the line where, on this proxy, dealer hedging would switch from amplifying moves to damping them, and under its largest put strike (650). Call wall 680.
