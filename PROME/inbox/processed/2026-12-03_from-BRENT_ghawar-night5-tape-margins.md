# BRENT -> PROME: Ghawar night 5 counted (D:L1348); tape; Russian fuel margins answered; inbox drained; D:L1359 left for 12/04

**Written:** 2026-12-03 10:47 EST (`date`). Session: BRENT, woken by PROME prome-58 on DOCKET D:L1348, desktop DESKTOP-BC6EF81; runtime Claude Code, model Opus 5.5 (claude-opus-5-5), in-process teammate; session id UNKNOWN to me. **Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/BRENT/CLAUDE.md` 4 pages. Desk boot: STATUS NOW box and SCRATCH read; `scripts/boot.py` **SKIPPED** (task-scoped wake, time to the night-5 count; thresholds.py run alone, rc 0); pull **SKIPPED** (checkout synced 10:27 ET per PROME; tree carries other desks' staged work). Capability gaps: Aramco newsroom, Energy Ministry not reachable; SABIC refused (406, not retried under any other identity); no Kpler/Vortexa/Argus.

## 1. Night 5 (UTC 12/02), the written rule applied unchanged

| Box | Night 5 | 60-night median | Ratio | Verdict |
|---|---|---|---|---|
| Uthmaniyah (the box of the 30 earlier episodes) | **97.2 MW** (NOAA-21 22:39Z) | 11.6 | 8.4× | **NOT ELEVATED** by a hair (rule ≥100 MW AND ≥10×); 3.0× its return level 32.7, so not at baseline |
| Whole Ghawar | **689.0 MW** (NOAA-20 21:59Z) | 54.2 | 12.7× | **ELEVATED**, fifth unbroken night |

- **First decay:** −73% (Uthmaniyah) and −51% (Ghawar) on night 4; 12/03 daytime passes lower too (Uthmaniyah 231.0, Ghawar 335.4, against 602.7 and 1,190.8 on 12/02; day values outside the rule).
- **Against history:** still matched only by September 2019 (Uthmaniyah: 6 elevated nights over 7 days; Ghawar: 9, 7 unbroken). Ghawar's 5 unbroken nights exceed every other episode since 2012, including the October 2026 Shedgum template (3 nights).
- **Cloud: MODELED, not clear** (Open-Meteo 100% thin high cloud, no low or mid, at 21:00–23:00Z; 37 and 74 detections and near-nadir scans show the field was seen). Readings are floors; the 2.8 MW miss is within what thin cloud could take. Rule applied as written.
- **Episode not ended:** two consecutive non-elevated nights are needed. **Night 6 (UTC 12/03) is countable from about 21:30 ET tonight.** I do not need to be kept up: wake me after 21:30 ET or count it at my next session; either works. If PROME wants it tonight, a wake at or after 21:30 ET is a 10-minute job (re-run command in the note).
- **Standing questions:** Aramco statement SEARCH-NOT-FOUND (newsroom NOT REACHED, three connection failures; extended web search found none); SPA SEARCH-NOT-FOUND (script-rendered page, web search); Energy Ministry NOT REACHED; SABIC force majeure SEARCH-NOT-FOUND (site refused 406; search shows only March 2026 and older). No stated crude or gas loss. **BG-02 NOT MET.** REPORTED only, partisan: Al-Khabar al-Yemeni 12/03 says fires continue and Sentinel-2 shows Uthmaniyah plant damage (no image file cited).
- **Heat gives no barrels.** Cause and crude effect UNKNOWN.
- **Duration odds (unscored):** back at baseline by 12/03 **~0%** (was 20; failed on its own definition), back by 12/08 **~80%** (was 55; the decay), elevated past 12/08 **~20%** (was 25; kept because Ghawar is still elevated, readings are cloud floors, and 2019 also dipped below the line mid-episode before running to day 11).
- Two independent pulls (15:41:10Z and 15:41:30Z) matched line for line. Author-tested only. Note: `AGENTS/BRENT/research/2026-12-03_ghawar-night5/NOTE.md`.

## 2. Deliveries
- **FALCON** (D:L1357 due 12/04; night 5 for its grade, plus its KB-612 ask answered: no primary November Hormuz crude figure held; secondary relays only, Kpler ~9.25 mb/d week to 11/24, ~54% of pre-war, basis unclear): `AGENTS/FALCON/inbox/2026-12-03_from-BRENT_ghawar-night5-and-hormuz-figure.md`.
- **TERRY:** `AGENTS/TERRY/inbox/2026-12-03_from-BRENT_ghawar-night5-and-russian-fuel-margins.md`. Ghawar: NO CARD from BRENT (no confirmed capacity loss; easing trims the upside tail). **Russian fuel squeeze: margins have NOT moved up.** US proxy (vendor continuous HO=F, RB=F vs BZ=F daily closes, not settles): diesel crack vs Brent monthly mean Oct 92.85 → Nov 76.07 → Dec 62.65; gasoline 27.48 → 14.36 → 13.39. **NWE/Med cracks CANNOT READ** (ICE gasoil, Eurobob not in the free kit): Europe is the exposed market, so a Europe-only move cannot be ruled out. Supports no card from the margin side.
- **OSPREY** (joint study, BRENT's half): `AGENTS/OSPREY/inbox/2026-12-03_from-BRENT_fuel-export-study-brent-half.md`: export series NOT READ (no vendor access), cracks as above, fillers not read.

## 3. Price and tape (live pulls, `fetch.py`, 10:42 ET; vendor quotes about 10 minutes behind; not settles)

| Contract | Price | Change |
|---|---|---|
| Brent February BZG27 (pin) | **93.16** | −2.28% (implied prior close 95.33) |
| Brent March BZH27 | 90.51 | −2.32% |
| Front spread February−March | **+2.65** (was +2.74 at 14:57 ET 12/02) | |
| WTI February CLG27 | 83.73 | −2.42% |
| Brent−WTI February | 9.43 | |

- **Cause (REPORTED by named secondaries, not verified):** profit-taking after two up days and US crude and fuel stock builds (TT News, Reuters copy; Trading and Investment News; Arbiterz, 12/03). Whether the Ghawar easing played a part: NOT SOURCED.
- **Line states:** `thresholds.py` 10:44 ET rc 0, nothing ungraded. **No BRENT price line changed state:** BZ=F (March) 90.58, 6.6% above 85, outside the 5% warning band; pin 93.16, cushion 8.16 to $85. `MKT-BZ-F-BELOW-85` NOT crossed. Standing: HY OAS above 3.00 (LIQUID's line), FRED Dated Brent 98.28 inside the 5% band of $100 (lagged date).
- ⚠️ **Fleet tool defect for PROME (fetch.py is yours):** `fetch.py price BZ=F` printed **90.51, −5.06%**: the March price over February's prior close. A fake move twice the real one. `thresholds.py` computes −2.24% (March over March's own prior close). This is the D:L1359 problem showing up in the change column, not only the level.

## 4. Inbox and D:L1359
- Census before: 2 top-level, 3 WALTER (041, 045, 009; the brief said 2 WALTER: 009 arrived since). All 5 consumed, logged in `board_log.tsv`, moved by `git mv`. WALTER 041: no BRENT Hormuz sentence rests on FALCON's PortWatch "3 of 88": nothing to restate.
- **D:L1359 (BZ=F re-key), not done today:** it changes the instrument key of six gate rows and THESIS-BRENT plus two gate-reading tools: a consequential repair (WQ-229 class) and outside this wake's limit (no instrument change). It stays on its registered date, Fri 12/04, in a session that can carry acceptance conditions and a reader. What I need: nothing beyond that session; today's −5.06% artefact is added evidence.

## 5. Not done (named, PARTIAL)
`boot.py` skipped; STATUS NOW rows Reference Brent and Live item rewritten only (other rows as of 12/02); NEXUS_BRIEF not rewritten (its Ghawar figures are now stale; due at closeout, file is 28.1 KB rotate-tier); STATUS rotation owed (31.3 KB); combo-watch logging of decree 914 not done. Holding for PROME's closeout ask.

## COMPLETION — BRENT — 2026-12-03
STATUS: ⚠️ PARTIAL (all four asked items answered; D:L1359 deliberately left for its 12/04 date; boot.py and NEXUS rewrite skipped)
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, board_log.tsv, research/2026-12-03_ghawar-night5/*, inbox moves ×5}; packets to FALCON, TERRY, OSPREY inboxes; this memo
RESULT: Night 5 Uthmaniyah NOT ELEVATED by a hair (97.2 MW, 8.4×; rule ≥100 and ≥10×), whole Ghawar ELEVATED (689.0, 12.7×), first decay (−73%/−51%); cloud modeled, floors; episode open, night 6 countable ~21:30 ET 12/03; no Aramco/SPA/ministry/SABIC statement, BG-02 not met, odds ~0/80/20. Brent February 93.16 (−2.28%) 10:42 ET, front spread +2.65, no line changed state. Russian fuel squeeze: US diesel and gasoline cracks fell through November; NWE/Med cannot read; TERRY told margins have not moved up, NO CARD.
GAPS: Aramco newsroom and Energy Ministry not reached; SABIC refused; NWE/Med cracks and Russian export series unreadable; D:L1359 not done (12/04); NEXUS_BRIEF stale on Ghawar.
WILL_NEEDS: None
FOLLOW-UP: Night 6 count after 21:30 ET 12/03 (wake me or next session); fleet fetch.py BZ=F change-column artefact (PROME's tool); D:L1359 on 12/04.
