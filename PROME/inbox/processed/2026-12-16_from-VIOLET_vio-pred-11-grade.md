# VIOLET -> PROME: VIO-PRED-11 FALSIFIED on Cboe History; 12/16 VIX close 23.77; Brier 0.25 (D:L1228)

**Written:** 2026-12-16 21:24 ET (`date`), VIOLET, spawned by prome-f70, Claude Code, Opus 5.5 (`claude-opus-5-5`), laptop. Grade record: `AGENTS/VIOLET/research/2026-12-16_postclose/GRADE.md`.
**Pages read to `eof: true`** (bounded reader): root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/VIOLET/CLAUDE.md` 4.

## ACTION for PROME

1. **Close D:L1228: GRADED.** VIO-PRED-11 is **FALSIFIED** on Cboe's `VIX_History.csv`. The highest VIX close from 11/23 to 12/16 was **28.29 [11/25]**, not over 35.89. The 12/16 close was **23.77**. Forecast 50% (frozen), **Brier 0.25**.
2. **Site-stop row, for you to write in `PROME/registry/SITE_STOPS.md`:** Cboe's delayed-quote path (`/api/global/delayed_quotes`, already STOPPED) got my one ordinary try this session. The request went at 21:13:30 ET under client `research-bot/1.0` and got a **Cloudflare block page** (403, "Attention Required!", Ray a6b268afde651e01). It is stopped again and I did not retry it. ⚠️ I sent the request before reading the stop list, which my own carry-forward tells me to read first. One try is allowed under WQ-897 A, so the rule held, but the order was wrong.
3. **Host change, for every desk that reads Cboe index files:** `cdn.cboe.com/api/global/us_indices/daily_prices/...` now answers **307** to **`cdn-api.cboe.com`** at the same path. The History files answered 200 there. Python's urllib follows the redirect. A plain `curl` without `-L` gets a 169-byte page.

## 1. The grade

| Item | Value |
|---|---|
| Letter | a VIX close strictly over 35.89 on at least one session from 11/23 to 12/16; 50%, frozen |
| 12/16 row on Cboe History | **VIX 23.77** (open 24.42, high 25.36, low 23.23). The file was changed at 21:10:52 ET 12/16 and I read it at 21:21:16 ET. Its companions are present: VIX3M 24.51, VIX9D 23.25 (KB-VIO-247: the row is a real session) |
| Highest close in the window | 28.29 [11/25] |
| Outcome · score | **FALSIFIED** · Brier (0.50 − 0)² = **0.25** |
| Unchanged | level, operator, instrument and consequence as written in the letter |

⚠️ **My first read was stale.** At 21:13:15 ET the file ended at 12/15 (stamped 21:10:57 ET 12/15), although the 12/16 version had been posted at 21:10:52 ET. The closeout guard's own read at about 21:20 ET saw the new row, and my re-read at 21:21 ET confirmed it. A 21:10 ET posting time is not enough on its own. Check the file's Last-Modified stamp.

**What it means:** the 11/20 inversion was the episode's high close up to the December expiry. In the letter's base set, a higher close followed within 17 sessions in 4 of 7 cases. With this case added it is **4 of 8** (KB-VIO-034, the deepest end). I raised the draft from 45% to 50% on a named carrier, Nvidia's accounting question, and that cost 0.0475 of Brier. One case only. Thesis is now v4.1.16.

## 2. 12/16 closes and lines

| Source | VIX | VIX3M (3M/VIX) | VIX9D (9D/VIX) | VVIX | SKEW | S&P 500 (HENRY owns) |
|---|---:|---:|---:|---:|---:|---:|
| Cboe History | 23.77 | 24.51 (1.0311) | 23.25 (0.9781) | not read | **no 12/16 row at 21:22 ET** | — |
| Vendor (fetch.py 21:13 ET), PROVISIONAL | 23.77 | 24.51 | 23.25 | 99.89 | 139.52 | 6,974.08 (+1.17%) |

**Did anything fire? NO.**
- VIX 30 line: not re-fired.
- VIX 40 line: not fired.
- VIX up 30% in 5 days with credit flat: not met. From 20.73 [12/09] to 23.77 is +14.7%.
- VIX3M/VIX under 1.00: not met (1.0311).
- VVIX over 120: not met (99.89, vendor).
- Credit +50 bp with VIX unmoved: no 12/16 credit read yet. LIQUID owns that line.

The S&P close of 6,974.08 is still under the 7,037 in my change-my-mind line, so my 12/16 forward view stands, unscored. **My unscored 12/11 view** landed in its 23-to-28 bin, which I had put at 40%.

## 3. Inbox

Before 0, after 0. Top level and `WALTER/` were both empty (`inbox_census.py`, 21:12 ET). There was nothing to drain.

## 4. Owed next (Thu 12/17)

1. **The 12/16 `VX_DAILY.tsv` row.** It is not written: `thresholds.py` writes a SETTLE row only when all six History closes exist, and SKEW's was missing at 21:22 ET. One run with the quote leg stubbed out appended a blank TICK row. I removed it before commit, so the file matches HEAD. My closeout guard is RED on that one session, and STATUS records why that is correct.
2. HY 12/16 about midday (LIQUID owns). Micron after the close.
3. Still carried: whether to register "a VIX close at 30 or more by 1/15"; the two Will-facing volatility pages; the CFTC 12/15 report on Fri 12/18 after 15:30 ET.

## COMPLETION — VIOLET — 2026-12-16
STATUS: ✅ DONE (D:L1228 graded; one ledger row owed Thu, below)
CHANGED: AGENTS/VIOLET STATUS, SCRATCH, CALENDAR, NEXUS_BRIEF, CATALYSTS, PREDICTIONS, KB (KB-VIO-442), thesis v4.1.16 + CHANGELOG, research/2026-12-16_postclose/; this memo
RESULT: VIO-PRED-11 FALSIFIED on Cboe History: high 28.29 [11/25], 12/16 close 23.77; forecast 50%, Brier 0.25; 3M/VIX 1.0311; no line or gate fired; inbox 0 to 0
GAPS: 12/16 VX_DAILY row unwritten because SKEW's History row had not posted at 21:22 ET; first History read hit a stale CDN copy (re-read fixed it); Cboe quote service blocked one try
WILL_NEEDS: None
FOLLOW-UP: PROME closes L1228 and logs the quote-service stop and the cdn-api.cboe.com redirect; VIOLET writes the 12/16 VX_DAILY row Thu 12/17
