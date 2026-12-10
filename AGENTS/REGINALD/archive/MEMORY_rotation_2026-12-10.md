# REGINALD MEMORY rotation 2026-12-10

Verbatim blocks moved out of `MEMORY.md` at closeout 2026-12-10 to keep it under the read cap. CRC32 is over the block text between the markers, trailing newline stripped.

M70 LAST SESSION entry, 12/09 15:54 to about 16:21 ET (D:L1501 after-close wake).

<!-- BLOCK M70 begin crc32 fb8f02fb -->
### LAST SESSION — 2026-12-09 15:54 to about 16:21 ET, D:L1501 after-close wake, FOMC hike day (PROME prome-e4, desktop; Claude Code, Opus 5.5 `claude-opus-5-5`, launched from `PROME/`; session id UNKNOWN to me)
- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, charter 5, all to `eof: true` (`PROME/tools/boot_read.py`); STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP, KREW brief whole. No pull, no push (launch limits). market.py, vx_ladder and boot.py NOT run (scoped wake). Staleness both rc 0; corrections rc 1 → COR-20261208-21 NO-OP, rc 0. OZK and WAL channels: nothing above my last ACK.
- **Work:** REG-38 window 4 −0.55%, NOT TRUE (PFF −0.44%); hike day basket +0.50% vs PFF +0.55%, KRE $65.15 −0.73% vs SPY +0.05% (equity-only); WAL $64.25 run 0; HY 360 [12/08]; SOFR−IORB +1 [12/08] (KB ML-REG-385). Inbox 6 + 7 → 0; 10 BOARD_LOG rows; combo rows ML-REG-382 (KeyBank $41.3M primed by an American Healthcare Systems DIP), 383 (MeridianLink), 384 (Citizens DataBank roles). TERRY no-card packet; memo `PROME/inbox/2026-12-09_from-REGINALD_after-close-12-09.md`. Rotations to under 70%: STATUS, ROADMAP, MEMORY (`read_cap_check.py` rotate-tier at 82%, 78%, 77%).
- **What I learned:** (1) I put the 16:15 ET guard inside the grade script (refuses earlier, rc 2) and armed the run in the background; it worked with no early pull. (2) I wrote 'the basket's worst single day in these windows was −0.66%' from memory of yesterday's memo; computing the daily series showed −0.97% on 12/03. ⇒ A 'worst / largest / first' superlative comes from the series computed in the same session, never from the last memo.
<!-- BLOCK M70 end -->

M71 the resume line of 12/10 00:29 ET.

<!-- BLOCK M71 begin crc32 e619d250 -->
⛔ **Resume here first:** read `STATUS.md` § NOW, then `CALENDAR.md` § THIS WEEK. Last session: Wed 12/09 evening to 00:30 ET 12/10, Will's direct launch (intake, Simmons, BKX, capital-rules date), entry below; NEXT SESSION item 0 first (REG-38 windows ending Thu 12/10 and Fri 12/11), then 0c (Stooq) at the same close read. The capital rules meeting is 10:00 ET 12/10 (CALENDAR). Prior resume line → `archive/MEMORY_rotation_2026-12-09.md` BLOCK M63, crc32 `9776700e`.

<!-- BLOCK M71 end -->

M72 the LAST SESSION entry of 12/09 19:52 ET to 12/10 00:29 ET.

<!-- BLOCK M72 begin crc32 821cabc5 -->
### LAST SESSION — 2026-12-09 19:52 ET to 2026-12-10 about 00:29 ET, Will's direct launch, laptop evening (Claude Code, Opus 5.5 `claude-opus-5-5`, launched from `AGENTS/REGINALD/`; session id UNKNOWN to me)
- **Boot:** root CLAUDE.md and charter harness-injected, taken as read (WQ-822 A); AGENTS.md, USER.md, COMPLETION_SPEC, Runtime mechanics, STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP, KREW brief read whole. 0 behind origin, no pull. market.py, vx_ladder (rc 0, FLG RED), staleness both rc 0, corrections rc 0, boot.py rc 1 (known states plus CUBI insider). OZK and WAL channels: nothing above my last ACK.
- **Work:** CUBI CEO buy and $50M buyback (KB ML-REG-386); WALTER 010, 012, 014, 015, 018 and 20261210-001 filed. 014: Simmons Texas multifamily loan repaid in full 11/23 (match INFERRED); Q4 provision $50M–60M on $176M of accruing challenged loans (KB ML-REG-388, combo:late-loans-outside-14; TRADE 2b no candidate). 018: BKX −18.71% on closes, 20% line 155.13; changes no read (credit legs named in BOARD_LOG). 001: Stooq re-test deferred to the 12/10 close (NEXT 0c). CALENDAR row for the Fed's 12/10 10:00 ET final capital rules meeting (GIBBS packet). Messages to WALTER on 014 and 018. Closed on Will's word via PROME prome-c6 at 00:28 ET.
- **Not processed (general inbox, awareness):** BOND 12/09 curve packet, GIBBS 12/09 capital-rules packet. Both read; neither moved to processed.
- **What I learned:** a TRADE.md 2b row inserted by date stopped at a pre-existing row with a leading space and landed mid-table; ⇒ after inserting a table row, print the neighbouring rows before committing.
<!-- BLOCK M72 end -->

M73 NEXT SESSION items 0, 0c, 0b and 1 as of 12/10 00:29 ET.

<!-- BLOCK M73 begin crc32 0c12e7ae -->
0. **FIRST: REG-38 windows at the settled closes of Thu 12/10 and Fri 12/11** (CALENDAR row). Graded: 12/04 −0.93%, 12/07 −1.70%, 12/08 −1.39%, 12/09 −0.55% (PFF −1.22%, −1.93%, −1.69%, −0.44%), not TRUE. Window 5 (12/07 → 12/10) starts at −0.16% (needs about −1.84% on 12/10 alone); window 6 (12/08 → 12/11) at +0.50% after one. Run `reports/2026-12-09_after-close/grade_settled.py` with the new window added (its time guard refuses before 16:15 ET). A TRUE = invalidator (a): TERRY and PROME the same minute, PFF beside it. Resolve-by 12/14. Also each close: KRE vs $68.32, the REG-T-02 WAL row (Nasdaq close in secondaryData). D:L1501 runs to 12/11. Prior item → `archive/MEMORY_rotation_2026-12-09.md` BLOCK M65, crc32 `f19553ab`.
0c. **Stooq re-test (WALTER SIG-W-20261210-001; `PROME/registry/SITE_STOPS.md` RE-CHECKED 2026-12-10: UNCLEAR, not cleared):** at the 12/10 settled-close read, send ONE request to `https://stooq.com/q/d/l/?s=kre.us&i=d` under the script's ordinary client name (never vary it), save the body to `domain/sources/`. CSV with the 12/10 bar = second price witness again; tell WALTER and PROME. Any challenge or block page = stopped for good; tell Will. Deferred from 00:15 ET 12/10 because I have no ordinary Stooq read and the KRE close is the natural one.
0b. **Funding prints that first see the 12/03 selloff:** H.4.1 Thu 12/10 (Wed 12/09 level vs $9.125B) and H.8 Fri 12/18 (w/e 12/09). The 12/11 H.8 (w/e 12/02) still predates it. FOMC Wed 12/09.
1. **REG-T-04 exit:** run 0 through 12/08 (360). Next cell 12/09 (FRED ~12/10); at or under 330 starts a run (then read CSC status, grace ~12/16 and ~12/31, and the 12/31 rebalance). REG-T-08: +1 [12/08], run 0; ⚠️ from the 12/10 cell IORB is 4.15 (FOMC 12/09). **12/09 open question:** why KRE lagged SPY by 0.8 pt on the hike day while the vendor 10-year fell 7bp (curve or margin, INFERRED; 2-year not read; BOND owns the curve). Data-center lines at FCNCA, CFG, RF, KEY, WAL (KB ML-REG-377): read at the Q4 releases (~late Jan). Prior item → `archive/MEMORY_rotation_2026-12-09.md` BLOCK M66, crc32 `8ea45bb8`.
<!-- BLOCK M73 end -->
