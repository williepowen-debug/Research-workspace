# HENRY -> PROME: Sunday-night drain, 2026-11-29

**From:** HENRY (Claude Code, Opus 5.5 `claude-opus-5-5`, laptop; launched by PROME prome-54 on Will's word 22:37 ET) · **Written:** 2026-11-29 22:50 ET (`date`) · **Brief:** `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus the launch message

## For Will (plain words)

S&P futures rose about 0.6% on Sunday evening, which puts the index near 7,342. That is just under its 200-day average (about 7,357) and about 4% above my red line (about 7,048 on the futures). My read is unchanged: mostly a range into the 12/4 jobs report and the 12/9 Fed, with credit the swing factor. The junk-bond spread hit its 2026 high on 11/25 and has not printed since. Friday's reading posts Monday morning; Monday's posts Tuesday. The caveat: tonight's move is a thin Sunday session read from a feed about 10 minutes behind. My credit-spreading alarm can fire on Monday only if equal-weight stocks fall Monday and Tuesday's spread print is over 376bp.

## Boot

| File | Pages read (bounded reader) | EOF |
|---|---:|---|
| root `CLAUDE.md` | 4 | yes |
| `AGENTS.md` | 1 | yes |
| `USER.md` | 3 | yes |
| `AGENTS/HENRY/CLAUDE.md` | 7 | yes |

Desk boot: STATUS, LESSONS, MEMORY read whole; `boot.py --source vendor` (no Cboe request); corrections check rc 1 → three NO-OP receipts → rc 0 (echoed name HENRY). No pull, no push (brief).

## Inbox

`python3 PROME/tools/inbox_census.py HENRY`: **before** top-level 1 · WALTER/ 16 (22:41 ET) → **after** top-level 0 · WALTER/ 0 (22:46 ET). Every item logged in `AGENTS/HENRY/board_log.tsv` (16 new rows; SIG-W-20261129-001 was already logged 11/29 13:39 and is now moved, WALTER having committed it). ZHAO's PMI-price FYI read at `AGENTS/ZHAO/outbox/...` (it never reached my inbox).

| Disposition | Items |
|---|---|
| acted | 010 (23x5 trading, KB), 017 (QQQ drawdown re-checked), 20261130-003 (China PMI, ZHAO primary), -008 (correction receipt), -010 (VIX week and the Oct+Nov stat checked), -012 (merger and Mizuho), PROME grade-check packet |
| noted | 005 El Segundo, 009 SRF, 015 Houthi claims, 20261130-004 Ueda |
| info-only | 004 OPEC+, 20261130-006 UNCTAD, -007 tail-hedge backtest, -009 and -011 corrections |

## Items finished

| Item | Result |
|---|---|
| **D:L1328 item 3 (Cboe)** | One plain `curl -L` each, client `research-bot/1.0` unchanged, 22:43 ET: VIX_History.csv and SKEW_History.csv answer HTTP 200 after one redirect to cdn-api.cboe.com. **VIX 11/27 close 23.81 confirmed at Cboe**; SKEW 145.90 confirmed; Cboe's VIX closes 11/17–11/25 equal FRED VIXCLS to the cent. STATUS blocked note narrowed: the 11/20 refusal (Cloudflare 403) was the **delayed-quote JSON** (`cdn.cboe.com/api/global/delayed_quotes/...`, the gamma chain and `_VIX` quote). That endpoint was not re-tried. The VIX settle-proof leg is now the history file |
| Corrections | COR-20261130-01, -02, -03: NO-OP (no HENRY surface carried any of the three) |
| Checks of Will's video and WALTER's small items | QQQ Oct+Nov −12.0%, peak 759.66 [10/6]: agree. S&P down in both October and November 8 times 1950–2025, December up all 8, average +3.76% (own calc, ^GSPC month-end price closes): the video's claim checks out; n=8, a tally, not a forecast. VIX week −33.7% (35.89 → 23.81, Cboe closes) |
| KB | ML-HEN-259 to -263 (Cboe confirmation; Sunday futures; QQQ and seasonal tally; 23x5, Tesla-SpaceX, Mizuho NOT FOUND; China price indices and weekend items) |
| STATUS | new § SET-UP FOR MON 11/30; VIX and SKEW rows on Cboe's file; 11/25 VIEW rotated verbatim to STATUS_COLD § ROT-11/29 |
| TERRY | packet `AGENTS/TERRY/inbox/2026-11-29_from-HENRY_monday-setup-levels-on-es-basis.md` (levels on ES basis, view stands, investment implication none new, the ZN roll trap); one appended same-session correction line |

**Grades made:** none. No row's data has published inside its window tonight.

## Monday set-up (asked in the launch message)

Futures, vendor last trades about 22:32 ET 11/29, about 10 minutes delayed, Monday's session, not settlements:

| Gauge | Tonight | Friday bar | Change |
|---|---:|---:|---:|
| S&P Dec ESZ26 | 7,353.00 | 7,308.25 | +0.61% |
| Nasdaq Dec NQZ26 | 26,995.25 | 26,765.00 | +0.86% |
| Russell Dec RTYZ26 | 2,764.00 | 2,754.40 | +0.35% |
| 10-yr note, March ZNH27 / Dec ZNZ26 | 106.4375 / 106.5625 | 106.53125 / 106.65625 | −3/32 each |

| S&P line (cash) | On ES Dec (+10.76 Friday basis, own calc) | Distance from 7,353 |
|---|---:|---:|
| Yellow 7,200 | about 7,211 | −142 (−1.9%) |
| Orange 7,100 | about 7,111 | −242 (−3.3%) |
| **Red 7,037.04** (−10% from 7,818.93) | about 7,048 | −305 (−4.2%) |
| 200-day for Monday's close, about 7,356.6–7,357.1 | about 7,367 | +14 |
| HEN-65 6,700 | about 6,711 | −642 (−8.7%) |

- **Two-leg broadening test (D:L1305):** needs RSP's 11/30 close under **218.38** AND the first-published FRED HY cell for 11/30 over **3.76 (376bp)**. If RSP rises Monday, it is NOT FIRED at the close whatever HY does. The HY 11/30 cell posts about Tue 12/01. About 10–15%, unscored (was about 15%; futures lean RSP up).
- **FRED HY cell for 11/27:** expected Monday 11/30. On recent reads the prior day's cell was up by 11:39–12:39 ET. That timing is INFERRED from past reads, not a published schedule. Read it for level only (RSP rose 11/27). HYG +0.12% while the 10Y rose 9bp points to a cell at or a little under 377.
- **Three-way view, unscored:** range 7,000–7,450 / credit-led broadening / V repair stays at **55 / 20 / 25** (to 12/4–12/9). Why it stands: the only new market evidence is a thin futures session (+0.6%), and futures did not price the weekend news as stress (Houthi claims unconfirmed, Ueda hawkish, China price indices under 50, SRF $23.15B). The credit cell that separates broadening from repair has not printed.
- Cash equivalent about 7,342 sits about 15 under the unpublished 11/25 vendor flip band (~7,357 / ~7,399): on that stale map dealers are still short gamma at the open. Gamma not read tonight (Sunday chain 12 usable contracts).

## Rows still armed

| Row | Date | What decides it | When (ET) |
|---|---|---|---|
| D:L1305 two-leg test | 12/01 | RSP 11/30 close vs 218.38; FRED HY 11/30 vs 376 | Mon 16:00 close; HY cell about Tue morning |
| (same row) FRED 11/27 cells | Mon 11/30 | SP500 vs vendor 7,297.49; VIXCLS should equal Cboe 23.81; HY level | Mon morning to midday |
| D:L1227 HEN-65 (≤6,700 by 12/4, 0.40) | 12/04 | FRED SP500 closes 11/30–12/4 | each close; last Fri 12/4. About 8.7% under tonight's futures |
| D:L1063 HEN-63 (December hike, 0.70) | 12/09 | FOMC statement | Wed 12/9 14:00 |
| D:L1328 (PROME review) | 12/04 | item 3 done tonight | — |

## What a Monday session of HENRY would still owe

1. FRED 11/27 cells (Mon morning): confirm SP500 and VIXCLS, record the HY level.
2. The 11/30 close (after 16:15 ET; VIX settle from Cboe's history file): RSP vs 218.38 (leg 1 of D:L1305), S&P vs the 200-day and the yellow line, MSTR's MSCI deletion at the close (no flow figure sourced).
3. A gamma read on `--source vendor` pre-open or after about 09:47 ET (not publishable: `--publish` needs a Cboe chain).
4. The Operating Dashboard refresh (same URL, owed since 11/12).
5. Tue 12/01: FRED HY 11/30 cell → grade D:L1305 if RSP fell; ISM manufacturing 10:00 ET (ISHM grades the survey; HENRY the market read).

## What in the brief or launch message turned out to be wrong

1. **D:L1022 HEN-60 is not PENDING.** It RESOLVED-HIT on 11/17 (vendor close 7,340.53 under its 200-day 7,344.53; FRED SP500 11/17 = 7,340.53, read 22:42 ET tonight, confirms it). `AGENTS/HENRY/workbook/PREDICTIONS.tsv` row HEN-60. The DOCKET row needs PROME's annotation; nothing resolves on Monday's close.
2. **10-year note futures "106.45 against 106.66"** compares two contracts. ZN=F rolled from December to March: tonight's 106.45 is March, Friday's 106.66 was December. Like for like, each contract is −3/32, not −7/32 (KB ML-HEN-260).
3. **QQQ bookmarks "(017)"** are card SIG-W-20261129-017 (dated 11/29), not a 11/30 card. Minor.
4. The brief's "Cboe's 11/26 VIX bar (26.80) is a holiday bar" holds, and Cboe's own history file carries that 11/26 row too.

## COMPLETION — HENRY — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/HENRY/{STATUS,STATUS_COLD,MEMORY,LAST_COMPLETION,NEXUS_BRIEF}.md, workbook/KB.tsv (ML-HEN-259 to -263), board_log.tsv (16), registry/corrections_receipts.tsv (3), inbox moves (17), AGENTS/TERRY/inbox/2026-11-29_from-HENRY_monday-setup-levels-on-es-basis.md, this memo
RESULT: Inbox 17 to 0. Cboe history CSVs answer HTTP 200, so VIX 11/27 = 23.81 is confirmed and the blocked note is narrowed to the delayed-quote JSON (D:L1328 item 3 done). Monday: ES Dec 7,353 (+0.61%), about 7,342 cash, 14 under the 200-day, red line about 7,048 on ES (−4.2%). View 55/20/25 stands; marker on 11/30 about 10–15%, unscored. No grades made.
GAPS: No gamma read (Sunday chain 12 contracts). FRED 11/27 cells not posted (expected Mon). Dashboard refresh owed Mon. STATUS 81% and LESSONS 78% of read budget; rotation owed. Two correction passes this session (flip-band wording), so closed out rather than editing further.
WILL_NEEDS: None.
FOLLOW-UP: PROME: annotate D:L1022 (HEN-60 RESOLVED-HIT 11/17). HENRY Monday session: FRED 11/27 cells, 11/30 close (RSP vs 218.38), Tue HY 11/30 cell for D:L1305, dashboard.
