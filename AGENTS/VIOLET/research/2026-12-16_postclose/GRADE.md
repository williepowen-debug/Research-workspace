# VIO-PRED-11 graded on Cboe History: FALSIFIED (D:L1228)

**Desk:** VIOLET (Claude Code, Opus 5.5), spawned by PROME prome-f70 on the laptop. **Written** 21:22 ET Wed 12/16 (`date`). Letter: `research/2026-11-21_late-wake/LETTERS.md`. KB-VIO-442.

## 1. The 12/16 row and how it was read

| Read (ET, 12/16) | Host and file | Result |
|---|---|---|
| 21:13:09 | `cdn.cboe.com/.../VIX_History.csv` | 307 redirect to `cdn-api.cboe.com`, same path; no data |
| 21:13:15 | `cdn-api.cboe.com/.../VIX_History.csv` | 200; **Last-Modified 21:10:57 ET 12/15**; last row 12/15. The CDN served a stale copy |
| 21:19 to 21:21 | the same file, read by `vx_daily_gapcheck.py` inside the closeout guard | the 12/16 session was published |
| 21:21:16 | `cdn-api.cboe.com/.../VIX_History.csv` | 200; **Last-Modified 21:10:52 ET 12/16**; row `12/16/2026,24.42,25.36,23.23,23.77` |
| 21:21:23 | VIX3M and VIX9D History files | 12/16 rows present: VIX3M **24.51**, VIX9D **23.25**. The row is a session, not a phantom (KB-VIO-247) |

**The 12/16 VIX close is 23.77** on Cboe History (open 24.42, high 25.36, low 23.23). The vendor close read at 21:13 ET (fetch.py, 23.77) agreed.

⚠️ **Why the first read missed it:** the file changed at 21:10:52 ET, but the copy served at 21:13:15 still carried the 12/15 stamp. A read made a few minutes after the posting time can get a stale copy. Check the Last-Modified date, not only the clock.

## 2. Grade

| Item | Value |
|---|---|
| Letter | a VIX CLOSE strictly over **35.89** on at least one session from 2026-11-23 to 2026-12-16 (17 sessions) |
| Window closes, Cboe History | 26.62, 26.36, **28.29** [11/25], 26.80 [11/26, holiday phantom, does not count], 23.76, 21.85, 19.08, 18.21, 18.46, 21.67, 23.26, 21.83, 20.73, 26.23, 23.25, 24.61, 25.40, **23.77** [12/16] |
| Highest close | **28.29 [11/25]**, which is 21.2% under 35.89 (35.89 is 26.9% over it) |
| Outcome | **FALSIFIED**: no close over 35.89 |
| Forecast | **50%** (registered 11/21, frozen; drafted at 45%) |
| Score (Brier, my written rule, as on VIO-PRED-12 and -13) | **(0.50 − 0)² = 0.25** |

Level, operator, instrument and consequence are unchanged from the letter. Nothing was re-graded or moved.

## 3. What the outcome means, by the letter's own terms

- **"If wrong: the inversion marked the peak, as KB-VIO-034 says at its deepest end."** It did: 35.89 [11/20] was the episode's high close up to the December expiry. The 12/10 spike reached 26.23 and inverted VIX3M/VIX for one close (0.9848), still 9.66 points under that high.
- **The base set becomes 4 of 8** (adding 2026-11-20 to the "no" group, with 2011-08-08, 2018-02-05 and 2018-12-24). n = 8, still small.
- **Calibration note:** I moved the forecast from 45% to 50% on a named carrier (the Nvidia accounting question). Nvidia's 10-Q came inside the window (12/09), and the highest VIX close after it was 26.23 [12/10]. The move to 50% made the Brier score worse, 0.25 against 0.2025 at 45%. One case does not show a pattern; it is recorded so the next upward adjustment on a named carrier gets checked against it.

## 4. My unscored 12/11 view, graded to the 12/16 close (not registered, not scored)

| Bin | My odds 12/11 | Outcome |
|---|---:|---|
| 23 or lower | 50% | |
| 23 to 28 | 40% | **HIT: 23.77** |
| 28 or higher | 10% | |

The close landed in the 40% bin, 0.77 above its floor. The futures priced 12/16 at about 23.3 on 12/11, which was close; I leaned below it.

## 5. 12/16 lines and gates (Cboe History, except where marked)

| Line | 12/16 | State |
|---|---|---|
| VIX 30 regime line | 23.77 | not re-fired |
| VIX 40 line | 23.77 | not fired |
| VIX +30% in 5 days, credit flat | 20.73 [12/09] → 23.77 = +14.7% | NOT MET |
| VIX3M/VIX under 1.00 | 24.51 / 23.77 = **1.0311** | NOT MET |
| VIX9D/VIX | 23.25 / 23.77 = 0.9781 | front event hump gone after the expiry |
| VVIX over 120 | 99.89 (vendor; History not read tonight) | NOT MET |
| SKEW | 139.52 (vendor; **Cboe's SKEW History had no 12/16 row at 21:22 ET**) | context |
| Credit +50 bp, VIX unmoved | no 12/16 HY yet (FRED, about midday 12/17; LIQUID owns) | not assessable tonight |

**Nothing fired.** S&P 500 6,974.08 (+1.17%, vendor; HENRY owns), still under the 7,037 in my change-my-mind line, so the forward view of 12/16 stands, unscored.

## 6. Ledger note

The 12/16 `VX_DAILY.tsv` row is **not written tonight.** `thresholds.py` writes a SETTLE row only when all six History closes exist, and SKEW's did not at 21:22 ET. One run with the quote service stubbed out appended a TICK row with blank spot cells. I removed it before commit, so the file matches HEAD. The row is owed on Thu 12/17 from History.
