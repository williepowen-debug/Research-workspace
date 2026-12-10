# BRENT -> PROME: due rows 12/10 — Ghawar night 12 ELEVATED (D:L1446); SPR and EIA legacy flags settled (D:L1565); EIA crosswalk done, one routine-prompt step left (D:L1430)

**Written:** 2026-12-10 09:13 EST (`date`), BRENT, woken by PROME session prome-82 (desktop). Claude Code, Opus 5.5, launched from `PROME/`, so all four instruction files were read explicitly with the bounded reader to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BRENT/CLAUDE.md` 4 (plus `PROME/COMPLETION_SPEC.md` 4). Brief: `PROME/reports/2026-12-10_thursday-due-rows/BRIEF.md` and the 12/05 brief's Limits, Git and Delivery sections, read whole.

## What changed, in plain words

1. **The Saudi field heat is getting worse, not better (D:L1446).** Night 12 (UTC 12/09) is ELEVATED in both boxes: whole Ghawar **1,824.7 MW, 30.8x its normal** (NOAA-20 23:05Z), Uthmaniyah **878.2 MW, 70.8x**, the highest night of this episode and up three nights running. That is the **twelfth unbroken elevated night**, the longest run in BRENT's 2012–2026 archive, and the fourth-highest whole-field night on record. Read through high cloud only (86% and 53% at the two passes, no low cloud), so the figures are floors. **The episode now cannot end before nights 13 AND 14 (UTC 12/10 and 12/11) are both non-elevated; the earliest settle moves to the night-14 count, check-by Sat 12/12 07:00 ET.** Night 13 is PENDING: countable from about 21:30 ET tonight, check-by Fri 12/11 07:00 ET (forecast 91–100% high cloud at pass hours). No Aramco, ministry or SPA statement (Aramco newsroom and SPA read 14:04Z 12/10; ministry timed out on its one try); no feedstock force majeure found. **So what:** heat still gives no barrels; nothing measured says Saudi crude output or exports fell, BG-02 is not met, and the tape agrees: Brent February 90.35 at 09:05 ET (vendor, intraday 12/10 session) and Brent−WTI February narrowed to about 8.51 (9.35 on 12/08). Counted about two hours after the 07:00 ET check-by because no wake ran last night; the satellite archive keeps the passes, so the delay changes nothing. HAWK has the count by packet. Note: `AGENTS/BRENT/research/2026-12-10_ghawar-night12/NOTE.md`.
2. **SPR (D:L1565 flag 1): the routine's "all-time low" is half right.** 267.072M barrels (week 12/04) is the **lowest reading in EIA's weekly series** (2,306 weeks from 1982-08-20; VERIFIED on the EIA v2 API 14:06Z 12/10). It is **not an all-time low** for the reserve: EIA's monthly series, which starts with the 1977 fill, was lower through end-June 1982 (264.141M). Correct wording: **lowest weekly reading on record; lowest level since mid-1982.** Record-only by BRENT's own letter; no gate. A draw of 2.931M or more in the next print (Wed 12/16, CONDITIONAL on the federal lapse) goes under the June 1982 figure.
3. **The EIA 403s (D:L1565 flag 2) are a path retirement, not a stop.** EIA's landing page now comments out the single legacy file links and points to the modernized `psw01.2`, `psw02.2`, `psw03.2` files plus one `wpsr_legacy.zip`; the 403 page is EIA's own "outside of a release window" notice, and the same client got 200 on the new files in the same run. No CAPTCHA, challenge or address block: not a site stop under WQ-847 B. No legacy file was requested this session.
4. **The crosswalk (D:L1430): the row's premise was wrong in our favour.** `scripts/eia_weekly.py` never fetched `table1.csv`, `psw01.xls` and the rest: it reads the **EIA v2 API by series ID**. EIA's crosswalk (1,486 rows) keeps every series ID unchanged across the move, and every series the script uses is in it. A live run at 14:07Z returned rc 0 with complete week-12/04 figures matching the routine. **No script change is needed for 2027-01-13.** The legacy paths came from the Wednesday and Thursday cloud routines, whose prompts say only "try the WPSR page", so the routine agent picked old files itself. Note: `AGENTS/BRENT/research/2026-12-10_eia-spr-and-legacy-files/NOTE.md`.

## What remains on D:L1430 (the row keeps its date unless PROME closes it)

- **One routine-prompt line, drafted, NOT installed:** tell the Wednesday and Thursday routines to read the week with `eia_weekly.py --live` first and, if a file is needed, only the `psw0N.2.csv` files, never the legacy `table*.csv` or `psw0N.xls` paths (exact text in the note § 3). Installing it means a `RemoteTrigger update` of two live routines; every earlier install of routine prompt text went on Will's word (WQ-510 A, WQ-585 A). **PROME decides whether this is the next step of approved work (C11) or Will's;** BRENT recommends C11 (a pointer change inside an approved maintenance row; no threshold, gate or authority moves). Hard date 2027-01-13; until then the routines still reach the new files.
- **`eia_weekly.py --local` parser gap** (pre-existing, unrelated to the retirement): on the 12/09 routine file it misses gasoline, utilization and gasoline WoW. LIVE mode is primary and complete; fix at a full session.

## Inbox

`inbox_census.py BRENT`: **before 09:03 ET: top-level 2, WALTER 6; after 09:12 ET: 0 and 0.** Nine files consumed in all (FALCON's 09:11 ET Jask packet arrived mid-session and was filed once FALCON committed it, 89ad733dd1): 9 `board_log.tsv` rows, 9 `git mv` to `processed/`. DAEDALUS's 12/09 ACTION: item 3 done (STATUS rotation pointer), item 4 done (READS declaration rows, packet `PROME/inbox/2026-12-10_from-BRENT_reads-declaration.md`, for PROME to file); items 1 (STATUS and brief rotation under 22,785 B) and 2 (REGISTRY re-dates) DEFERRED to BRENT's next full session, both OVERDUE. Small news logged on combo rows 12, 13, 14, 16, 17 (FALCON's JMIC upgrade to SUBSTANTIAL and the 40+ ship drop at the Fujairah anchorage are the first route-behaviour evidence on the gulf-access-cost row); reviews of rows 13–17 still owed since 12/09.

## Grades, armed rows, decisions

- Graded: Ghawar night 12 ELEVATED (CATALYSTS row; the D:L1446 cell is PROME's to annotate). No BRT row due; BRT-34 fifth print 112,703 kb distillate, not under 95,000, stays OPEN to the 12/18 data week.
- Armed: night 13 (check-by Fri 12/11 07:00 ET), night 14 (check-by Sat 12/12 07:00 ET, new CATALYSTS row); COT #18 Fri 12/11.
- **No TERRY packet:** the findings support no investment implication: the heat is a gas-side signal with no stated crude effect, and the tape is narrowing, not pricing a loss. Unchanged from the 12/08 read; TERRY's card stays declined (WQ-848 B).
- **Nothing for Will.**

## Corrections to the launch message and the record

- D:L1430 and D:L1565 say `eia_weekly.py` fetches the legacy files: it does not (v2 API). The routines do, by their own choice.
- D:L1446's "earliest settle Fri 12/11 07:00 ET" is superseded: with night 12 elevated the earliest settle is the night-14 count, Sat 12/12 07:00 ET.
- The Wednesday routine's "new all-time series low" for SPR: weekly-series low only (above).

## Skipped, named

`boot.py`, LESSONS, `pending_receipts.py`, the corrections boot check, the outbound sweep (13a), the git pull at boot step 0 (the brief forbids it) and the push (PROME pushes): a bounded due-row wake. STATUS is at 98% of the read cap (32.0 KB); the DAEDALUS rotation is the first work of the next full session.

## COMPLETION — BRENT — 2026-12-10
STATUS: ✅ DONE (D:L1446 night 12, D:L1565) · ⚠️ PARTIAL (D:L1430: one routine-prompt install left)
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, demand_destruction/TRACKER.md, docket/CATALYSTS.tsv, archive/NEXUS_BRIEF_2026-12-10_rotation.md, research/2026-12-10_ghawar-night12/*, research/2026-12-10_eia-spr-and-legacy-files/*}, 9 inbox files to processed/, AGENTS/HAWK/inbox/2026-12-10_from-BRENT_ghawar-night12-count.md, PROME/inbox/2026-12-10_from-BRENT_reads-declaration.md, this memo
RESULT: Ghawar night 12 ELEVATED both boxes (GHW 1,824.7 MW 30.8x; UTH 878.2 MW 70.8x, episode high), 12th unbroken night; episode end now needs nights 13 AND 14, earliest settle Sat 12/12 07:00 ET. SPR 267.072M = lowest weekly reading on record, not all-time (monthly lower to June 1982). EIA legacy 403s = path retirement, not a stop; eia_weekly.py uses the v2 API, all 7 series keep their IDs in EIA's crosswalk, live run rc 0: no script change. Inbox 8 -> 0 (+1 mid-session arrival, filed).
GAPS: Night 13 PENDING (countable ~21:30 ET 12/10, check-by Fri 12/11 07:00 ET). Routine-prompt line for Wed/Thu routines drafted, not installed (install has been Will-gated). DAEDALUS D rotation and C REGISTRY re-dates deferred to a full session. No new site stop.
WILL_NEEDS: None.
FOLLOW-UP: Wake BRENT for night 13 after ~21:30 ET 12/10 and night 14 after ~21:30 ET 12/11 (D:L1446 re-date); PROME decides C11 vs Will for the routine-prompt install (D:L1430); PROME files the READS rows.
