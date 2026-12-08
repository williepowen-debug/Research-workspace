# LIQUID -> PROME: is credit right to be calm? (D:L1525, Will's word 15:03 ET 12/08)

**Written:** 2026-12-08, session 15:05 to about 15:16 ET (`date`). LIQUID, desktop, Claude Code / Opus 5.5, spawned from `PROME/`. Detail and method: `AGENTS/LIQUID/research/2026-12-08_is-credit-calm/NOTE.md`. Commits: `3bbab1757e` (records), `5dda336730` (TERRY packet), and this memo's own.

## The answer

**Credit is not calm. It has priced the fall in the broad stock market, not the crash in chip stocks, and so far that is the right call.** The high-yield spread (the extra yield riskier companies pay over Treasuries) is 363 basis points on 12/07, up 103 from its August low and the second-highest close of the year. In past markets where the S&P 500 was 5% to 9% under its high, as it is now (about −7%), that spread had typically risen about 100 basis points: almost exactly today's move. In past markets where chip stocks were 35% to 45% under their high, spreads were usually far wider (median 684); today's level would sit in the calmest sixth of those days. Credit lends mostly to companies outside chips, and companies that build AI data centres make up almost none of the riskiest bonds (0% of the rated-CCC fund on 12/02). The "credit is flat" picture comes from today's high-yield bond funds (HYG flat), not from the spread history.

**How sure:** moderate. I lean about 60/40 that this is the sector being concentrated rather than credit lagging. History has only three times when chips crashed while the S&P held up (1997-98, 2000 and 2004). In one of them, 2000, credit followed hard (665 to 913 in 90 days), but only because the whole market followed the chips down.

**What would change it:** credit widening on a day stocks rise. That is RED's test (BB-rated bonds wider on an S&P up day) and my GATE-LIQ-069 L1 (BB above 220 while the weakest bonds hold flat). L1 is 3 basis points away, and its weakest-bonds half is met for the first time this episode. The S&P is up today (12/08), and the 12/08 cell publishes 12/09, so tomorrow's print is the first test.

## Facts (source, date, grade)

| Fact | Value | Source, date | Grade |
|---|---|---|---|
| HY / BB / B / CCC / IG / BBB spread | 363 / 217 / 399 / 1,364 / 96 / 121 bp; d/d +8 / +7 / +11 / +6 / +2 / +3 | FRED first-published, 12/07 cell, read 15:06 ET 12/08 | VERIFIED |
| Widening leader | B and BB; CCC − B gap narrowed 5 bp; B − BB gap 182, 96th percentile of 3 years | `transmission_check.py` (latest-revised) | VERIFIED |
| GATE-HY-REKILL | NOT FIRED, 0 of 2 through 12/07 (103 above 260) | own letter | VERIFIED |
| GATE-LIQ-069 | L1 NOT FIRED (BB 217 vs 220; CCC 5-session −7, flat), L4 NOT FIRED (worst APLD −9.04%; HY +8). Legs fired still 3; 12/08 cell pending | `gate069_legs.py --since 2026-12-04` | VERIFIED |
| RED decoupling test | NOT MET (BB 217 < 229; S&P −1.02% on 12/07) | first-published cell, raw S&P close | VERIFIED |
| GATE-LIQ-076 | 1 of 3 (window 12/01 to 12/14); W3 not met 12/07 (VIX 23.26) or 12/08 intraday | own letter | VERIFIED |
| GATE-LIQ-079 | NOT ARMED: SOFR99 − IORB +9 bp [12/07], 21 bp short | NY Fed API 15:09 ET | VERIFIED |
| GATE-LIQ-072 leg 2 | IG 96 above 94 again; the leg fired 11/20, consequence taken 11/24; no new consequence on my reading | first-published | INFERRED (repeat handling) |
| Standing repo / reverse repo | $0.106B / $0.481B, 12/08 | NY Fed API | VERIFIED |
| Reserves / TGA | $2,905.4B / $962.7B, as-of 12/02 | H.4.1 via FRED | VERIFIED |
| SOXX / Nvidia / S&P / QQQ | $131.15 (−39.9% from record) / $130.74 (−45.3%) / −7.1% / $650.14 +0.93% | FORGE fetch 15:07 ET 12/08, INTRADAY | VERIFIED (vendor) |
| HYG / JNK | $76.18 +0.02% / $91.32 +0.02% | same, INTRADAY | VERIFIED (vendor) |
| Bitcoin / MSTR | 47,824 / $64.82 | same, INTRADAY | VERIFIED (vendor) |
| Crowd odds (credit accident, Fed) | as ORACLE reported, 12/08 | ORACLE report | cited, not pulled |

## Transmission map (today)

| Point | Instrument | Reading, date | Distance to its line |
|---|---|---|---|
| AI builders: CoreWeave | DTCC 5Y swap | 1,211 clean [12/04, latest graded, PROVISIONAL]; 12/07 file owed Thu (D:L1497) | 11 over TERRY's 1,200 |
| AI builders: Oracle | equity; loan market | $96.65 +1.96% [12/08 intraday]; banks shopping slices of its $18B Jupiter loan (claim, WALTER 018) | no new rating action |
| AI new issues | search (Octus) | Applied Digital $3.5B bond paused (about late Oct); Nexus $15B pushed to January | no instrument (L3) |
| Strategy (MSTR) as credit | preferreds | STRC $90.54 [12/07 close] against a design near $100 at 12%: about 13.3% current yield, priced as stressed credit; was $98.82 [12/02] | 9.5% under par; low $87.06 [12/04] |
| Stablecoin break | 4-week bill, reverse repo, SOFR tails | bill 4.10 [12/04], steady for two weeks (the +20 over IORB is the hike being priced); SOFR spread 13 bp [12/07] | no sign; it would show first as bill yields jumping beyond hike pricing |
| Dealers and funding | 079 legs | +9 bp; standing repo $0.1B; reserves $105B above $2.8T | 21 bp to arm |
| Primary market | search, WALTER | this week UNKNOWN; to 12/04 non-AI deals priced, AI stalled, no freeze; Citi guides Q4 investment-banking revenue about −10% | — |
| Private credit, BDCs | BROCK (Thu 12/10) | BIZD $11.91, under its $12.50 line | hand-off |
| Insurers | SHADE | Brighthouse buyer could not show committed financing; Athene's $526.6M to Apollo Debt Solutions (SHADE's dig) | hand-off |

**No Fed help: the first places a wobble shows,** nearest first: BB vs 220 (3 bp) · IG already over 94 · HY vs its 2026 high 377 (14 bp) and 400 (37 bp) · STRC under its 12/04 low $87.06 · SOFR99 − IORB +20 on an ordinary day (11 bp away) · a standing-repo draw of $10B or more off a settlement date. The reverse repo is empty, so bank reserves are the only cushion. A hike raises refinancing costs for B and BB borrowers, the tiers already leading.

## Forward view to year-end (unscored except registered rows)

- **Base, about 60%:** HY 340 to 395 through 12/30, moving with the S&P rather than the chips; funding quiet except around the 12/15 and 12/31 calendar dates.
- **Credit catches up, about 25%:** HY at 400 or more by 12/30. From similar starting points after a similar three-week run, HY rose another 37 bp within 16 sessions on 39% of days (n=160, overlapping).
- **Relief, about 15%:** HY at or under 330.
- **LIQ-08** (HY ≥ 400 by 12/30, registered 10%) and **LIQ-09** (≤ 320 on 12/30, registered 38%) stay frozen; no rule of mine re-marks them. Registered fresh today I would write about 25% and about 10%. The evidence has moved against LIQ-09 and toward LIQ-08.
- **Note on the crowd odds:** several of ORACLE's "no accident" markets (2026 recession 1.9, December events) expire in 23 days, so a low price there partly reflects how little time is left. ORACLE's 2027 recession reads (24 to 32.5) are the fairer comparison. ORACLE owns the reads.

## What I could not establish

- **Crypto leg (the single WQ-864 A look):** I see Strategy's preferred prices and bill and repo lines; I cannot see its convertible bond prices (behind TRACE), stablecoin flows, or who holds the preferreds. Nothing in bills, repo or the standing repo shows crypto stress today. I am not crypto's owner.
- This week's high-yield and loan calendar (search found no December tracker).
- The 12/07 CoreWeave swap file (Thursday's row; not pre-graded).
- Historical depth: FRED serves only three years of spread history; before 2026 I used VIOLET's frozen download (history only, latest-revised).

## Inbox, conditional rows, stops

- Inbox **1 + 8 before → 0 + 0 after** (`inbox_census.py`); a ninth WALTER card (20261208-017, JPM data-sale claim and Citi trading guide) arrived mid-session, was swept by my move before I read it, then read and logged before the commit. Ten items logged in `board_log.tsv`; small items in KB-LIQ-173.
- **Funding-lapse CONDITIONAL (from Sat 12/12):** the TIC release 12/15 and the Treasury buyback-schedule row (CATALYSTS.tsv, CALENDAR.md); GATE-LIQ-076 W1 releases after 12/11 (CFTC). Fed, NY Fed and FRED/ICE series assumed unaffected (inference; no agency lapse plan read).
- SHADE's T-SHADE-01 used my 12/04 cell; the 12/07 cell (363) is also above its 280 line.
- **Stops:** none hit. No blocked site contacted; no SEC call needed.
- **SKIPPED:** `git pull` at boot (brief); push (brief); rated-CCC composition refresh (last 12/02, not position-facing today); DTCC 12/07 file (D:L1497, Thursday); the 12/04 Baa cell (D:L1497).

## COMPLETION — LIQUID — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{STATUS.md, MEMORY.md, CALENDAR.md, board_log.tsv, workbook/CATALYSTS.tsv, workbook/KB.tsv, archive/status_snapshots/STATUS_rotated_2026-12-08.md, research/2026-12-08_is-credit-calm/*}, inbox 10 to processed; AGENTS/TERRY/inbox/2026-12-08_from-LIQUID_credit-calm-vs-chip-crash.md; this memo
RESULT: 12/07 cell graded: HY 363, BB 217 (069 L1 3 bp away, CCC flat), B 399; REKILL, 069, RED test, 076 W3, 079 (+9 bp) all not met. History: HY's 103 bp rise matches an S&P −7% (median 100) and sits in the calmest 17% of chip-crash days; lean 60/40 concentration over lag. Forward: HY ≥400 by 12/30 about 25% (LIQ-08 frozen at 10%).
GAPS: Strategy converts and stablecoin flows invisible (TRACE, no instrument); this week's HY calendar not found; DTCC 12/07 file left for Thu (D:L1497).
WILL_NEEDS: None.
FOLLOW-UP: Thu 12/10 D:L1497 (DTCC 12/07; 069 on 12/08 cell: BB >220 with CCC flat or BB wider on the 12/08 up day is the first sign credit is following); 079 review 12/16.
