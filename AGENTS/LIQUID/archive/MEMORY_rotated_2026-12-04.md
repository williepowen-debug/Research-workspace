# MEMORY rotation 2026-12-04 (LIQUID, PROME prome-8d wake)

Moved verbatim from `AGENTS/LIQUID/MEMORY.md`; crc32 of each block as UTF-8 (`PROME/tools/measure.py`).

## Session block 2026-11-29 (crc32 1dc962ac)

### EARLIER SESSION — 2026-11-29T22:39 ET, closed 2026-11-29T22:51 ET on the brief's closeout ask (PROME prome-54 Sunday-night drain, Will's 22:37 ET word; laptop, Claude Code / Opus 5.5)

- **Context:** brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md`: no pull, no push. Inbox 1 + 9 → 0.
- **Delivered:** SRF 11/27 read at the NY Fed ($23.15B, Treasury 22.75 / MBS 0.40, rate 4.00, 3-day term to 11/30; afternoon $0; ON RRP $0.35B); verdict waits for the 11/27 SOFR Monday 08:00 ET. DTCC files 11/20 to 11/29 re-read: no CoreWeave trade 11/26 to 11/29, latest valid 5Y still 1,371 [1,326] 16:07 ET 11/24 (not eligible for WQ-745). `crwv_cds_grade.py` repaired (KB-LIQ-168): IMPLEMENTED · TESTED, independent read owed. TERRY packet. SIG-W-20261129-001/-002 moved (logged 13:39 ET).
- **Open:** Monday 11/30 run in STATUS §3 order; `gate069_legs.py --since` repair (12/02); `dtcc_cds_probe.py` repair.

## NEXT SESSION block as of 12/03 (crc32 5ab441cf)

**STATUS §3 is the list.** In order, at the 12/04 wake (DOCKET L1372):
- The DTCC 12/03 and 12/04 files, read once: CoreWeave 5Y at or above 1,200 clean; cancels or corrections of the 12/02 prints and of the 11/30 09:59 ET print. The 12/03 close is UNGRADED until then.
- SOFR for 12/03 and 12/04; any facility draw of $5B or more; BOND's non-month-end Treasury leg (>$10B).
- GATE-LIQ-069, 076 and 079 reviews on the 12/01 to 12/03 cells; W2 as-of 11/25; W1 CFTC as-of 12/01 (Fri 15:30 ET).
- The freeze test closes 12/04 (D:L1257; Octus weekly).
- The payrolls forward view of 12/03 is graded on the 12/04 ICE cell (publishes about 12/07).
- CoreWeave loan: NO watch (Will 12/03). Grade a closing 8-K only if it arrives through normal intake.
*Prior NEXT SESSION block rotated verbatim (crc32 6086040c).*
