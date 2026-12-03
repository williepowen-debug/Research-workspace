# 2026-12-03 — LIQUID → PROME: CoreWeave leg (b), 12/02 DTCC file (DOCKET L1373)

**Session:** LIQUID, spawned by PROME `prome-58`, desktop, Claude Code / Opus 5.5 (claude-opus-5-5). Boot reads via `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LIQUID/CLAUDE.md` 4 · `AGENTS/LIQUID/STATUS.md` 4. `git pull --rebase` NOT run: tree carries PROME's uncommitted files (PROME/SCRATCH.md, WILL_QUEUE.md, registry, state) and an untracked ORACLE packet; checkout synced 10:27 ET per brief.

**Result: leg (b) NOT MET. Latest CoreWeave 5Y executed by 16:00 ET 12/02 was 15:56 ET, 1,184 bp clean (1,230 dirty), flagged NONSTD.** All three 12/02 5Y prints were under 1,200 clean: 13:30 ET 1,162 (CAPPED), 13:35 ET 1,152 (NONSTD), 15:56 ET 1,184 (NONSTD). Basis: `crwv_cds_grade.py` main (clean) column, the card's clean basis.

| Item | Value |
|---|---|
| File | DTCC PPD `SEC_CUMULATIVE_CREDITS_2026_12_02.csv`, fetched 10:28:36 ET 12/03, OK, 115,541 B, 1,576 rows, events through 18:43 ET 12/02 |
| 12/03 file | UNAVAILABLE at 10:28 ET (not posted; posts about 20:15 ET) |
| 12/02 CoreWeave prints | 9 live (3 5Y, 4 4Y, 2 2Y); no cancels or corrections of the 5Y prints |
| Provisional? | Yes, until the 12/03 and 12/04 files. A cancel only removes prints, and every fallback (1,152 on 12/02; 1,196 on 12/01) is under 1,200 too. Only a correction to an upfront could change the grade |
| Void line (<1,000 clean) | Not touched |
| Clean vs dirty | ⚠️ Dirty is 1,230 (≥1,200). The card says clean, so NOT MET. The script header calls dirty the better market estimate; a basis question for TERRY/Will, not changed here |

Delivered: TERRY packet `AGENTS/TERRY/inbox/2026-12-03_from-LIQUID_crwv-leg-b-1202-not-met.md` (with the forward view, invalidation and unknowns); one-line SendMessage to `prome-58` at about 10:29 ET, before the commit.

COMPLETION
STATUS: DONE (step 1 of 4; steps 2 to 4 continue in this session, closing memo to follow)
CHANGED: AGENTS/TERRY/inbox/2026-12-03_from-LIQUID_crwv-leg-b-1202-not-met.md · this memo
RESULT: leg (b) NOT MET: latest 5Y by 16:00 ET 12/02 = 1,184 clean (15:56 ET, NONSTD); PROVISIONAL, cancel cannot flip it
GAPS: 12/03 file not posted (about 20:15 ET); no intraday 12/03 source; 12/02 5Y prints all flagged CAPPED/NONSTD
WILL_NEEDS: none from LIQUID (TERRY grades the card)
FOLLOW-UP: loan pricing after noon ET; 12/03 + 12/04 files for late cancels (DOCKET L1372 12/04 session)
