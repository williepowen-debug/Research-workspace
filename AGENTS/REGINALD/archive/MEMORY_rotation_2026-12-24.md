# MEMORY rotation 2026-12-24 (verbatim)

## BLOCK M133 · crc32 `2de40474`

⛔ **Resume here first:** read `STATUS.md` § NOW, then `CALENDAR.md` § THIS WEEK. Last session: Wed 12/23 after the close (PROME prome-ffc, laptop), entry below; next grade Thu 12/24 (market closes 13:00 ET; script runs from 16:15 ET). Prior resume line → `archive/MEMORY_rotation_2026-12-23.md` BLOCK M129, crc32 `ec48370c`.

## BLOCK M134 · crc32 `adeb831d`

### LAST SESSION — 2026-12-23 after the close, PROME prome-ffc spawn for D:L1623, laptop (Claude Code, Opus 5.6 `claude-opus-5-6`, launched from `PROME/`)
- **Work:** 12/23 close graded, no fire; inbox 4 to 0; `reports/2026-12-23_after-close/README.md`; KB ML-REG-450, 451; packet to TERRY, memo to PROME.
- **Learned:** Yahoo can drop a whole day's bars after serving them the evening before (12/22). `settled_bars.py` printed only Yahoo's dates and returned 0, and the grade script's 'day' change spanned two sessions (WAL read −0.19%, true +0.79%). Both now say so: IMPLEMENTED and TESTED (selftest 8/8, live rc 2), NOT independently verified. The evening's saved bars are the only Yahoo record of a dropped day: keep every output file.
- **Repaired:** REG-39 windows 6 and 7 had been written to STATUS but not to its PREDICTIONS Notes; appended with window 8.

## BLOCK M135 · crc32 `ec325531`

0. **FIRST, each settled close to Thu 12/31 (12/24 closes 13:00 ET; 12/25 closed), at or after 16:15 ET:** copy `reports/2026-12-23_after-close/grade_settled.py` to the day's folder and run it twice, a few minutes apart; every REG-39 window to 12/31 and HBANL's dividend are already in it. First pull with `NO_NASDAQ=1`. Nine names at most; under 8 = UNCOUNTABLE. **REG-39:** a window at −2.00% or lower is TRUE: TERRY and PROME the same minute. Next: 12/24, base 12/21, −0.29% after two sessions. Check first whether Yahoo has restored its 12/22 bars (base of the 12/28 window; CALENDAR). **`REG-T-01`:** a settled close under $60.00 fires: TERRY and PROME the same minute, then WALTER and a SIGNALS row; on a KRE ex-date give close, dividend and sum (`registry/NOTES.md`). A possible extra KRE distribution about 12/31: check State Street's distributions file. REG-T-02: one WAL row in the exit log. **REG-06:** one more EDGAR search on 12/31 if a session runs; the final one is 2027-01-05. **Bank events (`registry/BANK_EVENTS.md`):** United Fidelity ENDED 12/20 17:11 ET; Huntington a CANDIDATE with KREW's caution: close it only by a dated line (closed: the bank or regulator says no data taken and no accounts reached; named: data taken or accounts reached, or a serious kind); price never names. CF Bankshares OTHER at one bank: end it when its Q4 results say what was affected and that it is over. Before any end line read LIQUID's latest dated line. Next morning re-read every evening grade with `scripts/settled_bars.py`. Prior item → `archive/MEMORY_rotation_2026-12-23.md` BLOCK M131, crc32 `ec05545b`.

## BLOCK M136 · crc32 `4c354fc3`

0a. **Cause candidates (KB ML-REG-409, 410, 417, 444, 450):** each session rerun `reports/2026-12-23_after-close/day_residual.py` with the window extended (it fills Yahoo's missing 12/22 bar by hand). Not separated through 12/23. Prior item → `archive/MEMORY_rotation_2026-12-23.md` BLOCK M132, crc32 `ea97ff01`.

## BLOCK M137 · crc32 `206ca006`

0b. **Funding:** H.4.1 (for Wed 12/23) and H.8 (w/e 12/16, the first to cover the 12/10 to 12/15 falls) expected **Mon 12/28** about 16:15 to 16:30 ET; Thu 12/24 possible (CALENDAR rows carry the lines). `REG-T-08` +2bp [12/21]. REG-T-04: from the cell dated 1/04/2027 state LIQUID's −8 to −19bp for CSC; from 357 that alone does not reach 330. Prior item → `archive/MEMORY_rotation_2026-12-22.md` BLOCK M123, crc32 `2586628e`.

## BLOCK M138 · crc32 `d0c140ea`

0c. **DAEDALUS thresholds.py read (packet 12/18):** until the script compares SPY's bar date with the last NYSE session, every morning re-read names the bar date and I check it by hand; an older bar is NO DATA, never a grade. First exposed read done 12/22 (bar 12/21, correct). Items 2 to 5 stay cautions; the code fix needs an independent reader. Prior item → `archive/MEMORY_rotation_2026-12-22.md` BLOCK M124, crc32 `e2b49481`.
