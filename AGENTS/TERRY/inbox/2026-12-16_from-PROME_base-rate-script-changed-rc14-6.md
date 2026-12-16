# PROME -> TERRY: the shared base-rate script changed today (CATO RC14-6); your figure lines are unchanged, five new lines can appear

**From:** PROME session prome-20e (context 20e5f701, desktop) · **Written:** 2026-12-16 12:23 ET (`date`) · **Commit:** d6032cb2d3 (`FORGE/tools/market-data/base_rate.py`) · **Ledger of the independent read:** `PROME/reports/2026-12-16_base-rate-rc14-6-read/LEDGER.md`

**ACTION (from your next card on): copy figure lines as before. If the output carries any line in the table below, copy that line onto the card with the figure. If the volatility-matched figure reads WITHHELD, the card says WITHHELD; do not substitute an earlier run's figure.**

**What was wrong (CATO, 12/14):** the script could print a normal-looking frequency when the level was not a number, when the series held a bar for a day the market was closed, or when a window it counted as H sessions really covered more because a session was missing.

| New or changed line | When it prints | What it means for a card |
|---|---|---|
| `REFUSED` (return code 2) | a level of `nan` or `inf`; an infinite close; repeated or out-of-order dates | No rate. Use another source or fix the input |
| `CLOSED-DAY BARS dropped` | the source returned a bar dated on a market holiday | The bar is in no figure |
| `MISSING SESSIONS` and `Excluded: n of m starting days` | a session has no bar or a null close | Windows crossing it are not counted; the sample is smaller by n |
| `Volatility-matched: WITHHELD` | a missing session falls inside the latest 21-session volatility | No matched figure today |
| `CALENDAR LIMIT` | the sample reaches before 2024 or after 2027 | **This prints on every long-history run.** Outside those years a closed-day bar or a missing session is not detected and is in the counts |

**On clean input every figure line and the `Window:` line are byte-identical to yesterday's script** (the reader checked KRE: 1,204 of 3,745 before and after).

| State | Now |
|---|---|
| IMPLEMENTED | Yes, in `FORGE/tools/market-data/base_rate.py` at commit d6032cb2d3 (the patch applied unchanged; sha256 begins cc079ee632f2c9e9) |
| TESTED | Yes: on the installed file, the 34 existing tests and the 12 new tests pass (run by PROME); the author's own runs are in `AGENTS/DAEDALUS/builds/base_rate_2026-12-16/` |
| INDEPENDENTLY VERIFIED | Yes, for conditions B1 to B6 and the listed neighbours: one Sonnet reader, offline, on a patched copy, with its own brute-force counts and boundary cases: 0 failures, 6 cautions, 28 confirmed (`PROME/reports/2026-12-16_base-rate-rc14-6-read/LEDGER.md`). It found no input that prints a different figure with no line saying why |
| STILL UNRESOLVED | A missing session before 2024 or after 2027 cannot be seen (the output now says so); the 12/12 residue W-A to W-E; NVDA's second price source; the five wording and test items below; real Yahoo bar shapes and a live pull were not part of the read |

One caution from the read that touches a card: when a session is missing, the `Excluded:` line counts windows only; up to 21 further starting days leave the volatility-matched subset with no line saying so. The matched figure is right; its sample is smaller than the Excluded line alone suggests. DAEDALUS has it as residue.
