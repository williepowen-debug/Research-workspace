# QUBE positioning read — 2026-12-04 after the close (fourth run, QUBE's own; not HENRY's)

**Authority:** Will, 2026-12-02 22:38 ET in QUBE's window (charter § Options positioning).
**Run:** 2026-12-04 16:58:49 EST (`run_time.txt`, from `date`). Script `AGENTS/HENRY/scripts/gamma_flip.py`, last commit 45d005aa8a (2026-11-30), sha256 277503f0f99aa30f70feedee4a144acd0f6047fbb87673c10a05dae14ced39c7, unmodified. Run WITHOUT `--publish`; HENRY's `PUBLISHED.tsv` not written. The script's own "PUBLISH" wording is its format, not a publication.
**Command:** `.venv/bin/python3 AGENTS/HENRY/scripts/gamma_flip.py --both --underlying QQQ --spot 654.41`. Full output: `qqq_run.txt`. NDX not run.
**Spot:** QQQ 654.41, the 12/04 regular-session close (Yahoo daily bar, settled, appended by routine.py 16:57 ET; H 663.90, L 652.06).
**Chain:** Yahoo (yfinance), NOT Cboe (blocked since 2026-11-20; no request sent). Open interest: a NEW vintage, most likely OCC's 12/03 end of day (the 16:58 ET options snapshot `collection/options/2026-12-04_1658/` shows 3,604 lines changed against 12/03 16:16, net +138,818). Today's expiry (12/04) is excluded by the script.

⛔ The script flags every line "NOT THE CANONICAL CHAIN: sign, flip and walls here are unreliable." Free-tier proxy, naive dealer convention. Flip and sign are the robust reads; dollar figures are not. Descriptive only.

| Read | ≤14 days (1,376 contracts) | ≤35 days (2,144 contracts) | Both |
|---|---|---|---|
| Net gamma at spot | −2.3 $B per 1%, NEGATIVE | −2.4 $B per 1%, NEGATIVE | NEGATIVE: dealers amplify |
| Zero-gamma flip | ~668 | ~667 | band 667–668; spot 12–14 points under |
| Call wall | 680 (clean, +42%) | 680 (clean, +36%) | 680 at both |
| Put wall | 650 (near-tie, band 650–660) | 650 (near-tie, band 650–660) | band 650–660 at both |

**Against run 3 (12/03 close, OI 12/02, spot 672.16):** POSITIVE → NEGATIVE; flip band 663–666 → 667–668. Three things changed at once: spot fell 17.75, the 12/04 expiry left the window, and a new OI vintage arrived. This run does not separate them.

**In words:** QQQ closed 12 to 14 points under the line where, on this proxy, dealer hedging switches from amplifying moves to damping them. The largest put concentration is 650 to 660, just under the close; the call wall is 680.

**Beside HENRY's last published map (2026-11-19 12:17 ET, Cboe chain, spot 648.76; HENRY's figures):** flip 668 (14d) / 669 (35d), NEGATIVE; put wall band 640–650; call wall WITHHELD (665 vs 700). Different chain, 15 days apart: shown beside, never merged. They now agree on the regime and nearly on the flip; two different chains agreeing is not a validation of either.
