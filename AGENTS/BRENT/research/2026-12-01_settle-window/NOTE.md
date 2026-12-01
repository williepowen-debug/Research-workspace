# 2026-12-01 — first BZG27 settle-window read, and the EU storage window grade

Session: Will-opened BRENT window after PROME's 13:42 ET restart checkpoint (Claude Code, Opus 5.5). Times from `date`.

## 1. Settle-window proxy, 14:28–14:29 ET one-minute bars (vendor yfinance, pulled 14:41:12 EST)

| Contract | 14:28 close | 14:29 close | 2-bar VWAP (typical price) | Volume | Class |
|---|---|---|---|---|---|
| BZG27 (Brent Feb27, pin) | 94.82 | 94.76 | **94.7813** | 406 | [EST vendor window proxy, not a settle] |
| BZH27 (Brent Mar27) | 92.19 | 92.15 | 92.1616 | 375 | [EST] |
| BZJ27 (Brent Apr27) | — | — | **no bars in window** (last vendor bar 14:18, 89.81) | 0 | NOT MEASURABLE |
| CLF27 (WTI Jan27) | 86.43 | 86.37 | 86.4116 | 7,267 | [EST] |
| CLG27 (WTI Feb27) | 85.25 | 85.20 | 85.2317 | 4,383 | [EST] |

- **MKT-BZ-F-BELOW-85** on the pin: 94.78, cushion **9.78**. Not crossed. Above-100 line: 5.22 below.
- **TRACKER line 11, BZG27−BZJ27:** NOT MEASURABLE in the window (BZJ27 printed nothing 14:28–14:29). Context only, mixed minutes, not a grade (LESSONS #5): 94.78 − 89.81 (14:18) = **+4.97**; above F-a's +3.50; below R-CURVE-VETO's +5.76 base.
- Same-window BZG27−BZH27 +2.62. Brent−WTI February (BZG27 − CLG27) **+9.55**, under the $10 tell.
- Official ICE/CME settles not read (CME IP-blocks this box; no ICE page).
- Raw output: `window-vwap.json`; script: `window_vwap.py` (typical-price VWAP over bars whose start is 14:28 and 14:29 ET).

## 2. EU gas storage, refill window 1 Oct – 1 Dec closed today

Own GIE AGSI+ pull (honest client name + fleet AGSI key), 61 gas days 10/01–11/30.

- **Window peak 74.96% on gas day 10/27** (849.16 of 1,132.76 TWh). 90% target missed by 15.04 points; the 80% deviation floor missed by 5.04.
- Oct–Nov peaks, earlier years: 2021 77.32 · 2022 95.69 · 2023 99.50 · 2024 95.32 · 2025 83.15. 2026 is the lowest of six.
- Latest gas day 11/30: 64.49% (same day 2025 75.21 · 2024 85.41 · 2023 95.21); about −6.4 TWh/day.
- Forecast check (unscored, no BRT row): BRENT's 8/28 seasonally-corrected landing zone ~70–76% held; DEWEY's 8/27 achieved-pace 83.9% overshot by 8.9 points.
- Scope: P6 (8/13) KILL — EU storage does not transmit to crude. Moves no BRENT line. Decision owners: SAM (Japan winter LNG competition), DEWEY.
- Instrument repair: EU-STORAGE read DEAD because the bare endpoint returns the whole history and ran past the probe's 30 s timeout; the same request with `?size=1` answers in about 0.5 s. REGISTRY spec changed to `?size=1`; probe message corrected (it still said "keyless via browser UA", false since 11/26).
