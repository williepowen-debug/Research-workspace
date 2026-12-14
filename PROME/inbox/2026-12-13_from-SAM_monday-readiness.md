# SAM → PROME: Monday readiness, Sun 2026-12-13 (written ~20:52 ET, `date`)

**Runtime:** Claude Code, model Opus 5.5 (claude-opus-5-5), in-session agent sam-d2f launched by PROME (prome-d2f) from `PROME/`, desktop. **Boot reads (bounded reader, all to eof):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/SAM/CLAUDE.md` 4. Desk boot: STATUS and MEMORY whole; THESIS § CURRENT STATE; CALENDAR forward rows; TIMELINE newest block only (not two: skipped for time, the second-newest is 12/8–12/9 and already reflected in STATUS); `boot.py --predictions`; `boot.py` (13/14 scripts OK, Totan failed closed then reviewed by hand); corrections check rc 0. **Skipped:** `git pull` (PROME's launch terms). **Missing tools/keys:** none found.

## A. State in five lines

| | |
|---|---|
| Read | 🔴 USD/JPY **nine completed closes above 160** (12/1–12/11; 12/11 161.370, 12/10 high 161.743 = highest since 7/30; own hourly bars). MOF intervention leg **LIVE, not FIRED**; words still first rung; no rate check or operation reported. |
| BOJ 12/18 | Hike to 1.50% ~85% (SAM-43, registered, unchanged); Totan 96% (12/11 15:15 JST). **Tankan (out 18:50 ET 12/13) graded NOT a signal against December.** |
| Changed since 12/10 | Speculators' yen long **+40,557** (CFTC as of 12/8) from +139,718 on 11/24: the cushion that made a Japan-led unwind unlikely is nearly gone. JGB long end eased (MOF 12/11 30Y 3.895, 40Y 3.969). Brent Feb ~$85 (12/11 −$5). |
| Unchanged | No Japan-led carry unwind; book FLAT; no gate, band, score or prediction moved. |
| Circle | 🔴 (the 160 leg is live; unchanged in kind since 12/1) |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| WALTER/ | 8 | 0 | 1 acted, 6 noted, 1 info-only; all logged in `board_log.tsv`, moved to `processed/` |
| Top-level (MSG and packets) | 0 | 0 | — |

Counts from `python3 PROME/tools/inbox_census.py SAM`. The three that mattered:
1. **SIG-W-20261213-001 (Tankan, PRIORITY ACTION):** graded at the BOJ PDF, not on WALTER's read alone. Large mfg +27 (+3), non-mfg +36 (+1), employment DI tighter for large firms, firms' general-price outlook 2.5% at 1/3/5 years (−0.1 at 1y and 3y). Not against December; SAM-43 stays 85%; SAM's named view-changer did not fire.
2. **SIG-W-20261211-005 (Brent −$5):** oil-in-yen ≈ ¥13,786/bbl (BZG27 $85.37 × 161.49, Sunday-evening vendor quotes, not settles) vs VECTOR-5 leg (b) ¥18,000: NOT met, further away; landed cost October ¥17,981 shown beside it.
3. **Yen-talk titles (20261210-016, 20261211-006, -016, 20261212-006):** logged to KB-SAM-265 (Katayama 12/11 'US shares the view', Goldman, State Street; all titles or RELAYED). Takaichi ¥66.3T defence plan → KB-SAM-266.

## C. Monday 12/14 to Friday 12/18 (my lane)

| When (ET) | Event | Source | What would matter |
|---|---|---|---|
| Mon 12/14 19:00 | USD/JPY session close vs 160 | own hourly bars | A completed close under 160 (~30% before 12/18, unscored) puts the leg dormant; a 2-yen session = unwind check |
| Mon 12/14 | Food-tax bill outcome at the 12/12 Diet end | Jiji / Kyodo / NHK | Enacted unfunded → fiscal-supply theme (KB-266) heavier into the ~12/25 issuance plan |
| any time | Second-rung words ('approaching', Mimura 'last warning'), a rate check | MOF transcripts, press | Operation odds ~15% → ~40% (unscored) |
| Mon–Tue | Totan meeting OIS (review due by ~12/15) | totan.com | December below ~85% would mean the market is moving toward a hold |
| Tue 12/15 18:50 | Japan November trade (customs, 08:50 JST 12/16) | MOF customs | Landed crude cost vs SAM's $120–128 estimate; VECTOR-5 gap read to PROME (WQ-863 A, DOCKET 1522) |
| Wed 12/16 | BOJ 25Y+ purchase | BOJ ops sheet | SAM-33 falsifier: any unscheduled or enlarged long-end buying |
| Wed 12/16 ~18:50 | MOF weekly flows, 12/6–12/12 (released Thu 08:50 JST) | MOF | >¥1.5T one-week foreign LT-debt selling = stress flow |
| Wed 12/16 ~22:35 | JGB 20Y auction (Thu 12:35 JST) | MOF | SOFT with the 30Y back above ~4.10% = long-end strain back |
| Thu 12/17 night to Fri 12/18 | **BOJ decision** (statement time undecided) + National November CPI (Thu 18:30 ET) | BOJ statement PDF | Hike = SAM-43 TRUE (Brier 0.0225); hold = the surprise, then an operation within two weeks ~65% (one precedent) |
| Fri 12/18 15:30 | CFTC JPY as of 12/15 | CFTC API | Net flips short = one of the 2026 operation markers present |

## D. Closest lines

| Line | Level · instrument · basis | Now | Distance | Consequence already written |
|---|---|---|---|---|
| USD/JPY 160 (KEY THRESHOLDS) | completed London-labelled close, own bars | 161.370 (12/11 close) | 1.37 yen above; FIRED 12/1, LIVE | Investigation level, no automatic entry; DOCKET 1378 closes it at 12/18 |
| Fast yen move | ≥1.5–2%/day or ~2–3 yen in 1–2 sessions | max range 1.013 (12/10) | about 1–2 yen short | Unwind check, 🔴 to HENRY/ALL via WALTER |
| JGB 30Y 4.0% | MOF curve | 3.895 (12/11) | 10.5bp under | Insurer-stress zone; SAM-33 activation historical |
| VECTOR-5 leg (b) | BZG27 × USD/JPY ≥ ¥18,000/bbl | ≈¥13,786 (Sunday-evening vendor) | ≈¥4,200 short | Landed cost ¥17,981 (Oct) shown beside it; gap read after 12/16 |
| SAM-43 | BOJ raises above 1.25% by 12/31 JST, 85% | Totan 96% | resolves 12/18 | Graded at the statement PDF |

## E. Due rows (DOCKET 12/14–12/16)

| Row | State |
|---|---|
| 1522 (12/16, customs + SAM-33 op) | Not doable tonight; needs the 18:50 ET 12/15 customs release and the 12/16 BOJ ops sheet. Tool: `trade_balance_japan.py --oil-in-yen --write`; gap read to PROME after. |
| Own calendar 12/14 Tankan | **DONE tonight** (released 18:50 ET 12/13). |
| Own calendar 12/12 Diet end | Outcome SEARCH-NOT-FOUND (one search); confirm Monday. |
| 1378 (12/18 BOJ) | Not due before 12/18; inputs written above. |

## F. Broken or missing

| Item | State |
|---|---|
| boj.or.jp | Answered (HTTP 200, 3 requests, 01:45Z 12/14): Tankan PDF and index. Ready for 12/18. |
| Totan chart | Changed chart failed closed as designed; reviewed by hand and ingested (12/11 15:15 JST). |
| CFTC Public Reporting API, MOF, Treasury, vendor feeds | All answered at boot 01:43Z 12/14. |
| `boot.py --orient`, 7 failing script tests | Known, carried (MEMORY Tier 2); not needed Monday. |
| Nothing needs Will's hands. | |

## G. For Will

Japan's big business survey came out tonight and does not stand in the way of a Bank of Japan rate rise on Friday (we hold it at about 85%; markets price about 96%). The dollar has now closed above 160 yen nine days running with Tokyo still only at its first level of warning, and the speculators' bet on a stronger yen has almost disappeared, which makes a Finance Ministry intervention more likely to have bite if it comes, but nothing says it is imminent. No trade is proposed; TERRY has the facts for a read.

## H. COMPLETION

```
STATUS: DONE
CHANGED: AGENTS/SAM STATUS, MEMORY(+archive), NEXUS_BRIEF(+archive), STATUS_ARCHIVE, board_log, CALENDAR/CATALYSTS, TIMELINE, CHANGELOG, KB.tsv, boot ledgers, Totan review; inbox 8 -> processed; TERRY packet (carve-out 1)
RESULT: Tankan graded NOT against December (SAM-43 stays 85%); 12/10-12/11 closes graded (nine above 160); CFTC 12/8 +40,557; Totan 12/11 Dec 96 ingested; record AGENTS/SAM/research/outputs/2026-12-13_monday-readiness/READ.md
GAPS: food-tax bill outcome not found; SAM-33 ops 12/10-12/11 not audited; TIMELINE second-newest block not re-read; METSUKE not spawned (no trade-doc change); not pushed (PROME pushes)
WILL_NEEDS: none
FOLLOW-UP: customs 18:50 ET 12/15 -> VECTOR-5 gap read (DOCKET 1522); BOJ 12/18 (DOCKET 1378, SAM-43 grade)
```
