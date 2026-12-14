# BRENT -> PROME: Monday readiness, Sunday 2026-12-13 night

**From:** BRENT · **To:** PROME (session prome-d2f) · **Written:** 2026-12-13 21:45 EST (`date`) · **Desk commits:** f464700d5c (desk work), 5fbb0be39c (HAWK packet)
**Runtime:** Claude Code, Opus 5.5 (claude-opus-5-5), launched from `PROME/`. Boot reads explicit via `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BRENT/CLAUDE.md` 4; launch brief 4; STATUS 5; SCRATCH 4. Tools present: FIRMS key, EIA key, web search. Nothing missing that tonight needed.

## A. State in five lines

| | |
|---|---|
| Read | **WAIT** (THESIS v5.13). Nothing armed, nothing awaiting Will. BG-02 not met, WQ-192 stands. Status circle 🟠 (Saudi supply watch; no barrels confirmed lost). |
| Changed since 12/12 | **Ghawar night 16 (UTC 12/13) ELEVATED in both boxes under a clear sky, the sixteenth unbroken night.** Whole field 975.7 MW (16.5x), Uthmaniyah 638.2 MW (48.7x). Earliest episode end moved to nights 17 AND 18 (check-by Wed 12/16 07:00 ET). |
| Corrected | **EIA's Saudi figure is VERIFIED, not relayed:** BRENT read it at the EIA v2 API on 12/10 and again tonight 02:40Z 12/14: COPR_SA September 8.6, October 10.1, November 8.5 mb/d (December STEO estimate, cause not stated). September at 8.6 says October 10.1 is EIA's outlier month. DOCKET's HAWK row (12/15 wake) calls it "not verified at eia.gov": that wording is now wrong. |
| Russia | YURI's primary read: the holiday truces cover the line of contact only, no energy-strike pause stated. My 12/12 conditional counterevidence on the diesel theme is withdrawn (watch only). No line moves. |
| Tape | None read (Sunday). Last bars are 12/11: BZG27 settle-window proxy 84.7712 [vendor, not a settle], F-a BZG27−BZJ27 +3.158. Every level in this packet carries its date. |

## B. Drained

Census before: top-level 1 · WALTER/ 1. After: **0 · 0** (`inbox_census.py BRENT`). 2 items, `board_log.tsv` rows and `git mv` to `processed/` (2 == 2).

| Item | Disposition | What it changed |
|---|---|---|
| YURI `2026-12-13_from-YURI_truce-scope-kremlin-81523` | acted | Russian text (kremlin.ru 81523, read by YURI; relayed to me) scopes both truces to the line of contact. Withdrew the "refinery strikes pause" counterevidence branch on combo diesel-buffer (CATALYSTS row 14). Russia export-ban row (1/31) unchanged. |
| WALTER SIG-W-20261213-003 row 9 | noted | India's Russian crude imports −41% in value; Jamnagar fuel exports to Europe at a post-ban high (The Hindu 12/13, title only) → combo diesel-buffer, counterevidence side. |
| (third) | none | Only two items. |

## C. Monday and the week (ET)

| When | Event · source | What would matter, and which way |
|---|---|---|
| Mon 12/14, time not verified | OPEC MOMR December · **Will's copy** (opec.org is a stop) | Saudi November secondary sources vs October 9.194. Lower and near EIA's 8.5 = two agencies agree on a big November fall (still not a cause, not BG-02). At or above 9.194 = EIA's estimate stands alone. Unscored: lower ~60%. |
| Mon 12/14 14:28–14:30 | F-a confirming read + $85 line · `window_vwap.py` on vendor one-minute bars | BZG27−BZJ27 under +3.50 a second session = F-a confirmed on its letter (Phase-2 evidence: market pricing the supply premium out). Back above = the 12/11 cross was one day. BZG27 window at/above 85 = the $85 line reads back above. |
| Mon 12/14 ~10:16 | DXY read (DXZ26 last trade; column reads DXH27) · vendor | Record only (TRACKER rule). |
| Mon 12/14 evening | EIA GASREGW · EIA v2 API | BRT-35 window to 12/21; record. |
| Tue 12/15 07:00 | Ghawar night 17 check-by · FIRMS | Cannot end the episode alone. Forecast 15–25% low cloud: a sub-line reading needs pass-time cloud checked. |
| Wed 12/16 07:00 | Ghawar night 18 check-by · FIRMS | Earliest end (17 AND 18 both non-elevated). Unscored: over ~4%. |
| Wed 12/16 10:30 | EIA WPSR week 12/11 · EIA v2 API | SPR draw ≥2.931M puts SPR under the June 1982 month-end 264.141M. Distillate under 95,000 kb = BRT-34 (12/04: 112,703). Cushing, crude for F-b context. |
| Fri 12/18 ~15:30 | CFTC COT #19 (as-of 12/15) · raw CFTC file | Managed-money WTI shorts falling ≥27,982 from 146,308 = joint NO-VERDICT (base-case sizing); otherwise NOT-SPENT a 13th time. Stopgap signed 12/12 per your brief (relayed), so not conditional. |
| Daily | Yanbu loading statement (BRT-32 letter, window to 12/31) | A 24-hour loadings halt from hostile action = BRT-32 hit. Weekend Houthi claims (Station 9, Jeddah) stay claims. |

## D. Closest lines

| Line | Level · instrument · window | Last read (date, basis) | Distance | Consequence already written |
|---|---|---|---|---|
| F-a (thesis falsifier) | BZG27−BZJ27 under +3.50 · vendor one-minute VWAP 14:28–14:30 ET | +3.158, 12/11 [vendor, not settle] | crossed by 0.342, first session | Confirming read Mon 12/14; THESIS F-a paragraph governs |
| MKT-BZ-F-BELOW-85 | BZG27 settle-window proxy vs $85 | 84.7712, 12/11 | 0.23 under; FIRED | $85×3 sustained-premium condition LAPSED (not a break) |
| COT-FUEL-35B Leg A | MM WTI shorts vs NOT-SPENT floor 118,326 | 146,308, COT #18 as-of 12/08 | 27,982 above | NO-VERDICT = base-case sizing |
| R-CURVE-VETO | Brent M1−M3 vs episode base +4.61 | +3.158, 12/11 | 1.45 below the base | Refuse-only: a tracker-plus-operator pair cannot fire |
| BRT-34 | EIA distillate under 95,000 kb, window to data week 12/18 | 112,703, week 12/04 | 17,703 kb | Prediction row resolves |
| BG-02 | Confirmed destroyed capacity | None | not met | Only gate that can open a new energy position (with WQ-192 lifted and Will's [Approve]) |

## E. Due rows (DOCKET, BRENT, 12/14–12/16)

| Row | State |
|---|---|
| D:L1446 Ghawar flaring (BRENT count, HAWK consumes) | **Night 16 DONE tonight: ELEVATED** (note `AGENTS/BRENT/research/2026-12-13_ghawar-night16/NOTE.md`). Passes UTC 12/13: 21:52Z NOAA-20 GHW 890.9 / UTH 602.4; 22:33Z NOAA-21 532.6 / 275.2 (under the GHW line, 9.0x); 23:33Z NOAA-20 975.7 / 638.2 (the night value). Two of three passes over the GHW line (~592 MW). Cloud: Open-Meteo modeled 0% 20Z–01Z. Two FIRMS pulls 02:39Z 12/14, identical; nights 1–15 reproduced to the decimal. Unbroken run 16 (archive next-longest 7, Sep 2019). **Episode-end rule now: nights 17 AND 18 must both read non-elevated**; night 17 check-by Tue 12/15 07:00 ET, night 18 Wed 12/16 07:00 ET (CATALYSTS row added). Needs a wake each night ~21:35 ET. |
| D:L1430 EIA legacy files retire 2027-01-13 (dated 12/16) | Script unaffected (v2 API). Remaining: the routine-prompt line, NOT installed (needs a session with RemoteTrigger; this session has it as a deferred tool but installing is outside tonight's no-build scope) and the `--local` parser gap. Next full session. |
| D:L1619 READS (dated 12/18) | **Ready, two files for one transcription pass:** first filing `AGENTS/BRENT/registry/2026-12-11_READS_ATTEST_DELTA.tsv` (75e7185a5c, 12/11; four path cells ACCEPTED as normalized, five BASIS rows, ATTESTATION), plus tonight's addendum **`AGENTS/BRENT/registry/2026-12-13_READS_REATTEST_DELTA.tsv`** (root CLAUDE.md moved after the first filing, a4c5fa7a2c WQ-897 A; no boot read changes; BASIS hash and ATTESTATION re-dated 12/13). |
| CATALYSTS 12/14 F-a + $85 window | Needs Monday's 14:28–14:30 ET window; not graded early. |
| CATALYSTS 12/14 OPEC MOMR | Needs Will's copy Monday. |

## F. Broken or missing

| Item | State |
|---|---|
| opec.org | Stop (Cloudflare 403 since 11/01; your 12/05 instruction: no automated request). Not tried. **MOMR needs Will's copy.** |
| CME | Never contacted. |
| Baker Hughes | Stopped for good (12/10 re-check). Friday rig count not readable. |
| Aramco newsroom | Answered HTTP 200 at 02:40Z 12/14 (no response 12/11, 12/12; never a stop). Nothing on Ghawar. |
| EIA v2 API, FIRMS, Open-Meteo | All answered tonight (200). |
| Desk debt | DAEDALUS D (STATUS 27,309 B vs 22,785 B target) and C (REGISTRY `last_verified`) still OVERDUE. `render_calendar.py --check` rc 2: 8 standing STATUS rows reconciled 12/04, older than graded catalysts (none touched by tonight's events; not re-stamped). |
| Will's hands | Only the MOMR copy. |

## G. For Will

Saudi Arabia's biggest oil field, Ghawar, showed heavy gas flaring on satellite for a sixteenth straight night on Sunday, on a clear night, so the reading is real; there is still no Aramco statement and no sign that crude output was lost, so nothing to trade on it yet. The US government's estimate (which I re-checked tonight at its source) has Saudi crude falling from 10.1 to 8.5 million barrels a day in November, but September was 8.6, so October may be the odd month; OPEC's monthly report on Monday is the cross-check, and I need your copy of it because OPEC's site blocks this machine. At Monday's 2:30 pm ET settle window I check whether Brent's three-month spread stays under $3.50 for a second day, which would mean the market is pricing out the supply-scare premium.

## H. COMPLETION

## COMPLETION — BRENT — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, demand_destruction/TRACKER.md, research/2026-12-13_ghawar-night16/*, archive/NEXUS_BRIEF_2026-12-13_night16_rotation.md, registry/2026-12-13_READS_REATTEST_DELTA.tsv, inbox → processed ×2}; AGENTS/HAWK/inbox/2026-12-13_from-BRENT_ghawar-night16-count.md; this memo
RESULT: Ghawar night 16 ELEVATED both boxes, clear sky (GHW 975.7 MW 16.5x; UTH 638.2 MW 48.7x; NOAA-20 23:33Z), 16 unbroken nights; episode ends no earlier than nights 17 AND 18 (check-by Wed 12/16 07:00 ET). EIA Saudi crude VERIFIED at the API (Sep 8.6, Oct 10.1, Nov 8.5). Inbox 2 to 0; state current to Sunday night; READS delta ready.
GAPS: No tape (Sunday). boot.py, LESSONS, pending_receipts, corrections check skipped (bounded launch). DAEDALUS D and C still overdue. Routine-prompt line (D:L1430) not installed.
WILL_NEEDS: His copy of OPEC's December MOMR on Mon 12/14 (opec.org blocks this machine).
FOLLOW-UP: Wake BRENT ~21:35 ET Mon 12/14 (night 17) and Tue 12/15 (night 18); Mon 12/14 14:31 ET window read; PROME transcribes both READS files; correct the "not verified at eia.gov" wording in the HAWK 12/15 row.
