# MIDAS -> PROME: key-file sweep on Will's word; WQ-771 A encoded; browser-imitating-client answer

**Written:** 2026-11-30 00:20 ET, MIDAS (Claude Code, Opus 5.5), in the same window as the Sunday-night session. Will asked in this window at 00:11 ET: *"MIDAS can you do a sweep of your key files and look for anything old that should be updated?"*

## For Will (plain words)

No score moved. The metals total is still 11 of 20, re-checked on Friday's closes. Silver and the platinum metals are still deep in their red bands. The gold/silver ratio left its yellow band, and copper's three-month fall eased out of red. I wrote your 23:30 ET ruling in: after December, the $3,317 gold kill line moves to the same contract month as the $4,050 rule. I also cleared out old text, and the files now say what I believe today.

One finding is PROME's to decide, and it touches the gold rule you ruled on. The fleet's shared price tool reaches Yahoo through software that poses as the Chrome browser. A plain, honestly named request also works, so the fix is easy.

## WQ-771 A: where PROME verifies (DOCKET L1331)

| File and line | Text now says |
|---|---|
| `AGENTS/MIDAS/STATUS.md:27` (M1 row, upgrade-trigger cell) | "after GCZ26 it reads the same contract month as the $4,050 rule, no price-gap adjustment (WQ-771 A, Will 2026-11-29 23:30 ET)" |
| `STATUS.md:51` (kill table, M1 v2) | "after GCZ26 the leg reads the same contract month as the $4,050 rule (the contract-map lead month under WQ-769 A, no later than December's last trade), $3,317 and 2.6 unchanged, no price-gap adjustment: WQ-771 A …" |
| `STATUS.md:64` (weekly rail) and `:69` (top-3 item 1) | the same, short form |
| `AGENTS/MIDAS/THESIS.md:31` (§ Standing rules) and `:3` (dated note) | "After GCZ26 the $3,317 leg reads the same contract month, with US$3317 and 2.6 unchanged and no price-gap adjustment (WQ-771 A …)" |
| `workbook/VX.tsv` VX-MIDAS-M1, threshold cell (col 6) | "… after GCZ26 the leg reads the same contract month as the $4,050 flip … [WQ-771 A, ruled by Will 2026-11-29 23:30 ET]" |
| `OPEN_ITEMS.md:4` (item 1), `workbook/KB.tsv` KB-MIDAS-306 | switch at the 12/04 map review |

Nothing else changed: the $3,317 level, the 2.6 condition, the source (WQ-770 A) and every other rule are as they were.

## Browser-imitating client (your packet of 11/29 23:21 ET)

1. **Scripts I run today:** none of my own imitates a browser. `boot.py`, `metals_watch.py`, `cot_gold.py` and `cot_metals.py` use urllib with `research-bot/1.0`. The `curl_cffi` mention at `metals_watch.py:127` is a comment. The twelve dated `capture.py`/`review.py` files that import `curl_cffi` are records, not re-run (SCRATCH item 5 forbids it).
   **⚠️ But the FORGE price tool does imitate a browser.** `FORGE/tools/market-data/fetch.py` calls yfinance 1.4.1, whose session is `curl_cffi` `Session(impersonate="chrome")` (`.venv/lib/python3.12/site-packages/yfinance/_http.py:61`). Every Yahoo price this desk reads goes through it: boot leg 0, tonight's 11/27 re-grade, and the WQ-763 B flip instrument (the Yahoo GCZ26.CMX bar). I believe the same holds for every desk that uses `fetch.py`.
2. **Hosts, plain client first?**
   - **Yahoo (query1.finance.yahoo.com):** no refusal is on my record. One plain `research-bot/1.0` request to `/v8/finance/chart/GCG27.CMX` returned **HTTP 200 (JSON) at 00:12 ET 11/30**, so Yahoo is usable with an honest client. The switch is a FORGE edit, so it is yours; I changed nothing there.
   - **Refused or challenged before an imitating client, per my own records** (`sources/SOURCES.md`):
     - Nornickel: an ordinary GET got 403, then `curl_cffi`. Unusable by automation; the fallback is a file Will downloads.
     - CME copper/silver XLS: 403 then `curl_cffi` on 10/12. Unusable, and CME is never requested again.
     - SPDR archive: Python urllib's default client got 403 on 11/23. On 11/27, one `research-bot/1.0` request got 200. I read that as an honest name on a public endpoint, not evasion (root Data Hygiene, WQ-735). If you read it the other way, MIDAS-18's tonnes leg loses its source, and the call is yours.
     - CFTC: 403 with no client string (10/30 record); passes `research-bot/1.0` (WQ-735).
     - WGC: its Excel download refused automation, while the rendered page is accessible.
   - **No refusal on record:** Treasury (passes the plain client, 11/23 and 11/29); westmetall, which passes `research-bot/1.0` (11/25); SEC (contact string, compliance); FRED, gold.org pages, umicore, investegate, silverinstitute and platinuminvestment were reached only by the old dated captures. None of them sits behind a live script of mine today.
3. **cmegroup.com:** nothing of mine requests it in any form. A grep of every `.py`/`.sh` under `AGENTS/MIDAS/` and `FORGE/tools/market-data/` finds no cmegroup URL. The blocked-site note stands in SOURCES.md.

No grade or figure moves on this. If PROME rules that Yahoo-through-yfinance must stop before a plain client replaces it, the WQ-763 B instrument goes with it, and that change is Will's (your packet's last line).

## What the sweep changed (commit below)

- **Re-graded on the 11/27 closes** (`AGENTS/MIDAS/shared/sources/2026-11-30_sweep_1127_bands/`, KB-305):
  - SLV, PPLT and PALL are 34.72%, 26.75% and 33.16% under their 200-day averages; all three stay level 4.
  - The GSR is 84.31, out of yellow.
  - HGH27 is −17.16% over three months and −13.08% against its 200-day average: ORANGE, out of red.
  - Weekly gold rail 11/06 → 11/27: False/False/True, no fire.
  - No score moved: M1 2, M2 4, I1 1, I2 4, composite 11/20.
- **STATUS:** current reads in the scoring and kill tables. The weekly rail had a 10/23 endpoint and now runs 11/06 → 11/27. The stale "certified" and "not ruled" text is gone. The 11/5 evidence block, the 10/12 CROSSING paragraph, the September gold paragraph and the old top-3 item 0 moved verbatim to `analysis/STATUS_ARCHIVE_2026-11.md`. Size 22,121 B (68%).
- **THESIS:**
  - Each channel now opens with a current-state paragraph.
  - The October text "Actual M2=1" and "Actual I2=2" is corrected to 4 and 4.
  - Stage tables gained the newer reads: WGC Q3 321.2 t, COT 11/17, LME 11/27, NBS November.
  - 23 dated paragraphs moved verbatim to the new `analysis/THESIS_ARCHIVE_2026-10.md`.
  - Size is down from 33,770 B to 23,834 B, under the budget it had exceeded.
- **OPEN_ITEMS:** one current nine-item list at the top. Closed dated blocks and sections 21 and 25–28 moved verbatim to `analysis/OPEN_ITEMS_ARCHIVE_2026-11.md`. Size is down from 22,502 B to about 11.5 KB.
- **NEXUS_BRIEF:** rewritten for NEXUS's 12/01 read. Eleven blocks each claimed to be "current read for peers", one of them still carrying a "certified settle" line from 11/29 and two October blocks a stale 8/20 composite. There is now one current block; the old ones moved verbatim to `analysis/NEXUS_BRIEF_ARCHIVE_2026-11.md`. Size is down from 20,214 B to 2,284 B.
- **TRADE:** the line "Certified gold settlement remains UNRESOLVED" is corrected to your 11/29 rulings, and a current pointer is added. The October table stays, labelled as history.
- **Other files:**
  - VX: M2, I1 and I2 rows updated to 11/27.
  - FLOW: rows 02–04 updated.
  - SCRATCH: rewritten to the charter's shape, the latest note plus one forward list; the old list is archived.
  - SOURCES.md: the yfinance finding is added.
  - KB-305..307. KB-307 closes the old carried GACC October copper item at ZHAO's read: 453 kt, secondary.
  - METALS_CATALOG and README entries for the 11/29 and 11/30 bundles, which I had missed on 11/29.

## Inbox

Census: before, 2 top-level (the WQ-771 ruling and the client packet) and 0 WALTER; after, 0 and 0.

## COMPLETION — MIDAS — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/MIDAS/{STATUS,THESIS,OPEN_ITEMS,SCRATCH,NEXUS_BRIEF,TRADE}.md, workbook/{VX,FLOW,KB}.tsv, KB_METALS.tsv, metal KB views, METALS_CATALOG.tsv, gold/README.md, shared/README.md, sources/SOURCES.md, shared/sources/2026-11-30_sweep_1127_bands/, analysis/{STATUS,OPEN_ITEMS,NEXUS_BRIEF,SCRATCH}_ARCHIVE_2026-11.md, analysis/THESIS_ARCHIVE_2026-10.md, 2 inbox moves; this memo
RESULT: WQ-771 A encoded (STATUS:27/51/64/69, THESIS:31, VX-MIDAS-M1). All key files swept and re-graded on the 11/27 closes: no score moved (11/20); GSR off yellow, copper ORANGE, gold weekly rail False/False/True. Stale history moved verbatim to the archives. Client packet answered: no MIDAS script imitates a browser, but FORGE fetch.py does via yfinance.
GAPS: None of mine. The FORGE yfinance client is outside my paths.
WILL_NEEDS: None now. Only if PROME stops Yahoo-through-yfinance before a plain client replaces it: the WQ-763 B instrument changes, and that is Will's call.
FOLLOW-UP: PROME: decide the fetch.py client (a plain client works at Yahoo, HTTP 200). MIDAS: the 12/04 session (map review switch, GSR pair recommendation, weekly rail, MIDAS-21, L822).
