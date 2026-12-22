# MEMORY rotation 2026-12-22 (verbatim lines replaced at the 12/22 after-close write-back; crc32 is of the line without its newline)

## BLOCK M119: resume line (crc32 `21fb70ca`)

⛔ **Resume here first:** read `STATUS.md` § NOW, then `CALENDAR.md` § THIS WEEK. Last session: Mon 12/21 after the close, D:L1623 (PROME prome-4f8, desktop), entry below; next grade Tue 12/22 after 16:15 ET, morning re-read first (item 0c). Prior resume line → `archive/MEMORY_rotation_2026-12-21.md` BLOCK M117, crc32 `700d63b9`.

## BLOCK M120: 12/21 after-close session entry (crc32 `c3fd8fea`)

### LAST SESSION — 2026-12-21 16:15 to about 16:25 ET, PROME prome-4f8 spawn for D:L1623 after-close, desktop (Claude Code, Opus 5.5 `claude-opus-5-5`, launched from `PROME/`, session reginald-1623b-4f8)
- **Boot:** root CLAUDE.md, AGENTS.md, USER.md, this charter to eof (4, 1, 3, 5 pages). Desk reads SCOPED (close already running): STATUS § NOW and threshold rows, MEMORY § NEXT SESSION, CALENDAR 12/21 rows, BANK_EVENTS sections, KREW brief whole. **LESSONS, ROADMAP and STATUS below the threshold table NOT read: owed whole next session (item 0d).** No pull (other desks' dirty files). The 12/21 morning session (a115c99b33, 94defe1088, 9576b71f42) stopped at a 13:30 ET checkpoint without an entry here; its work is in KB ML-REG-436 to 440.
- **Work:** 12/21 grades: KRE $60.70 NOT FIRED, ex-dividend $0.471904 (State Street distributions file), sum $61.17; REG-39 window 6 +0.84%; WAL $62.88 exit row; HY 365, CCC/HY 3.70× count 2 HY-led [12/18]. Open-events line in STATUS § NOW 16:21 ET: no serious event, nothing bank-wide, no restart to Will. D:L825 answered (no attribution owed); L1309/L1340 closable on the 12/18 read (fdic.gov 403 16:19 ET). KB ML-REG-441, 442; inbox drained 3; DAEDALUS cell DONE. Report `reports/2026-12-21_after-close/`. Commits b1c1a8dcd4, d202a2a3ac, b4dba1d7a6, b397ccebeb; NEXUS_BRIEF rewritten at closeout.
- **Learned:** State Street's `spdr-etf-historical-distributions.xlsx` (link on the fund page) carries the declared amount on the ex-date by 16:17 ET while Yahoo shows none; use it on the 12/31 possible extra distribution. Nasdaq's net change on an ex-date uses the dividend-adjusted base (−0.0181 on 12/21).

## BLOCK M121: item 0 (crc32 `6e42e6a1`)

0. **FIRST, each settled close Mon 12/21 to Thu 12/31 (12/25 closed), at or after 16:15 ET:** copy `reports/2026-12-18_after-close/grade_settled.py` to the day's folder, add the window to W39 as base -> end (base = the close 3 sessions before: 12/21 → 2026-12-16), run it twice, a few minutes apart (preferred prints were still moving at 16:15:00 on 12/18; grade on the later pull). Nine names at most; under 8 = UNCOUNTABLE. Check each name's record date and put issuer amounts in ISSUER_DIV (HBANL, HBANM about 12/31). **REG-39:** a window at −2.00% or lower is TRUE: TERRY and PROME the same minute. Windows so far −0.79%, −1.04%, −0.85%, −0.17%, +0.99%, +0.84% [12/21]; next base for 12/22 is 2026-12-17. KRE's 12/21 dividend was $0.471904 (State Street); the 12/31 possible extra: check the same file. **`REG-T-01`:** a settled close under $60.00 fires: TERRY and PROME the same minute, then WALTER and a SIGNALS row. **From 12/21 give the close, the dividend and the sum** (`registry/NOTES.md` § REG-T-01 grading route); sum at $60.00 or more = the dividend alone did it. REG-T-02: one WAL row in the exit log. **Bank events (`registry/BANK_EVENTS.md`, adopted 12/20):** United Fidelity ENDED 12/20 17:11 ET; Huntington is a CANDIDATE with KREW's caution: close it only by a dated line (closed: the bank or regulator says no data taken and no accounts reached; named: data taken or accounts reached, or a serious kind); price never names. CF Bankshares OTHER at one bank: end it when its Q4 results say what was affected and that it is over. Before any end line read LIQUID's latest dated line. Next morning re-read every evening grade with `scripts/settled_bars.py`. Prior item → `archive/MEMORY_rotation_2026-12-20.md` BLOCK M116, crc32 `238c566a`.

## BLOCK M122: item 0a (crc32 `d244d94c`)

0a. **Cause candidates (KB ML-REG-409, 410, 417):** each session rerun `reports/2026-12-18_after-close/day_residual.py` with the window extended. The week to 12/18 did not separate them. CFR: the file served 12/21 16:16 ET was still dated 18-Dec (CFR 1.118%); read the 12/21-dated file Tue 12/22 (ssga.com route; the URL now redirects to /library-content/..., follow it). 12/21 residual −0.77 = the dividend (unadjusted closes: remove it before reading a cause). Prior → `archive/MEMORY_rotation_2026-12-18.md` BLOCK M111, crc32 `37823f78`.

## BLOCK M123: item 0b (crc32 `2586628e`)

0b. **Funding:** H.8 of 12/18 (w/e 12/09): line NOT MET. Next H.8 (w/e 12/16) is the first to cover the 12/10 to 12/15 falls; date not found, look from Thu 12/24. Compare within one release only. H.4.1: primary credit $8.921B [12/16], under $9.1B; next the week of 12/21. `REG-T-08` +2bp [12/17]. REG-T-04: from the cell dated 1/04/2027 state LIQUID's −8 to −19bp for CSC. Prior → `archive/MEMORY_rotation_2026-12-18.md` BLOCK M112, crc32 `dd6f3db8`.

## BLOCK M124: item 0c (crc32 `e2b49481`)

0c. **DAEDALUS thresholds.py read (packet 12/18, filed 12/21):** item 1 DECIDED 12/21 morning: until the script compares SPY's bar date with the last NYSE session (DAEDALUS's `cx_fix.py` sketch, `FORGE/tools/market-data/base_rate.py` `is_session()`), every morning re-read names the bar date and I check it by hand against the last session; a bar older than that is NO DATA, never a grade. First exposed read Tue 12/22. Items 2 to 5 taken as cautions (read the REG-T-01 line, never the return code; one rounding function; print registered rows first); the code fix is a repair to a gate tool and needs an independent reader before it is called fixed.

## BLOCK M125: item 0d (crc32 `001bcc15`)

0d. **Owed whole at the next session (scoped 12/21 after-close):** LESSONS.md, ROADMAP.md (refresh Last Touched), STATUS.md below the threshold table. Also the 12/21 CCC/HY cell (posts 12/22) is the third count over 3.6×: still HY-led = no escalation; CCC-led = escalate.

## BLOCK M126: 12/22 after-close session entry (crc32 `2858f72d`)

### LAST SESSION — 2026-12-22 15:56 to about 16:30 ET, PROME prome-fc5 spawn for D:L1623 after-close, laptop (Claude Code, Opus 5.6 `claude-opus-5-6`, launched from `PROME/`, label reginald-1623-fc5)
- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, this charter 5, all to eof. The reads owed from 12/21 are done: STATUS, LESSONS, ROADMAP, CALENDAR, MEMORY whole. No pull (other desks' dirty files).
- **Work:** 12/22 grades: KRE $60.61 NOT FIRED; REG-39 window 7 +0.52%; WAL $62.27; HY 357 and CCC/HY 3.76× [12/21], third count, HY-led, benign. 12/21 closes re-read, no revision. CFR lead closed. WQ-952 encoded and an added REG-06 search run (none). GIBBS's rebound packet tested: the gap was made in the fall, since then KRE moves with its beta. KB ML-REG-443 to 445; inbox drained 10; packets to TERRY, GIBBS, CYPHER. Report `reports/2026-12-22_after-close/`. Commit 936accdd55 and the packet commits after it.
- **Learned:** Huntington's two preferreds pay on different dates: HBANL (Series J) about 12/31, HBANM record 2/15/2027; read each series' own 8-K, never one line for both. Fed releases due on a closed 12/24 came out the Monday after in 2020 and 2025.
