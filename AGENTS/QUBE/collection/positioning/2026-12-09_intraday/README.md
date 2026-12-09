# QUBE positioning read: 2026-12-09 intraday, before the FOMC (seventh run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET (charter § Options positioning). Asked for in this window 12:41 ET ("how do the options look like for QQQ today?").
**Run:** 2026-12-09 12:41:07 EST (`run_time.txt`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a, sha256 277503f0…c39c7 (unchanged), unmodified, run WITHOUT `--publish`; `git status` on `AGENTS/HENRY/` clean after. Command: `--both --underlying QQQ --spot 650.74`. Output `qqq_run.txt`. NDX not run.
**Spot:** 650.74, yfinance 1-minute bar 12:41 ET (intraday). **Chain:** Yahoo, not Cboe (blocked since 11/20; no request sent); open interest most likely OCC's 12/08 figure.

⛔ Free-tier proxy on a naive dealer convention: flip and sign only. Descriptive: never a gate, trigger or rule.

| Read | ≤14 days (1,724) | ≤35 days (2,641) |
|---|---|---|
| Net gamma | −2.2 $B per 1%, NEGATIVE | −2.4, NEGATIVE |
| Flip | ~663 | ~662 |
| Call wall | 680 (clean) | 680 (clean) |
| Put wall | 650 (clean) | 650 (clean) |

**Against the 12/08 close run:** sign unchanged; flip ~660 → 662–663; walls unchanged. Spot and open-interest vintage both changed; not separated.
**Chain snapshot read at 12:41:24 ET (same vendor, mids; the market's price, cheap or rich is VIOLET's):** at-the-money 651 straddles: 12/09 $6.62 (±1.02%), 12/10 $12.88 (±1.98%), 12/11 $16.09 (±2.47%), 12/14 $18.92, 12/15 $20.66. Volume 12/09 expiry calls 995,762 / puts 1,005,765; 12/10 puts/calls 1.40; 12/11 1.57. Most-traded 12/09 strikes: calls 655, 654, 653, 660; puts 650, 653, 652, 651.
