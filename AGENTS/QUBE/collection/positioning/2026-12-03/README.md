# QUBE positioning read — 2026-12-03 (second run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning).
**Run:** 2026-12-03 09:12:57 EST, before the open (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a (2026-11-30), sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7, unmodified at HEAD (same as the 12/02 run). Run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written.
**Command:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 666.26`. Full output: `qqq_run.txt`. NDX not re-run: the vendor's ^NDX chain failed on 12/02 (walls on impossible sides) and nothing says it has changed.
**Spot:** QQQ 666.26, the 12/02 regular-session close (vendor quote, `FORGE/tools/market-data/fetch.py`, flagged stale because no 12/03 session has traded yet).
**Chain:** Yahoo (yfinance), NOT Cboe (Cboe has blocked this machine since 2026-11-20; no request sent). Open interest: most likely OCC's 12/02 end-of-day figure, posted before the 12/03 open. Evidence: QUBE's options snapshot run one minute later (`collection/options/2026-12-03_0913/`) found 4,328 of 8,331 lines changed against the 12/02 22:43 ET snapshot, which carried the 12/01 vintage.

⛔ **The script flags every line "NOT THE CANONICAL CHAIN: sign, flip and walls here are unreliable."** Free-tier proxy, naive dealer convention (dealers long calls, short puts). The flip and the sign are the more robust reads; the dollar figures are not. Descriptive only: never a gate, trigger or rule.

## QQQ

| Read | ≤14 days (1,072 contracts) | ≤35 days (2,134 contracts) | Both horizons |
|---|---|---|---|
| Net gamma at spot | +0.7 $B per 1%, POSITIVE | +0.9 $B per 1%, POSITIVE | POSITIVE: dealers damp moves |
| Zero-gamma flip | ~662 | ~663 | band 662–663; spot 666.26 is 3–5 points above |
| Call wall | 670 (clean, +22%) | 670 (near-tie, band 670–680) | 670 at both; quote 670–680 at 35 days |
| Put wall | 650 (clean, +16%) | 650 (clean, +11%) | 650 at both, clean |

**Against QUBE's 12/02 22:39 ET run (same script, same spot, chain one OI vintage older):** flip band 662–665 → 662–663 (narrowed, not moved); gamma POSITIVE both times (+0.5/+0.4 → +0.7/+0.9); put wall 650 unchanged; call wall was WITHHELD (670 vs 680), now 670 at both horizons. Two runs of one script on one vendor: not independent validation.

**In words:** QQQ sits just above the line where dealer hedging switches from damping moves to amplifying them, about 662–663 on this proxy. The two largest strikes either side are close: 670 overhead and 650 below. On the naive convention that frames a pinned range of about 650–670 while QQQ stays above 662–663; a close under about 662 would put it in the zone where hedging amplifies a fall.

**Beside HENRY's last published map (2026-11-19 12:17 ET, Cboe chain, spot 648.76; HENRY's figures):** flip 668 (14d) / 669 (35d), NEGATIVE; put wall band 640–650; call wall WITHHELD (665 vs 700). Different chain and 14 days apart: shown beside, never merged.
