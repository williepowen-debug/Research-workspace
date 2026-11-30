# HOMER SCRATCH — 2026-11-29 late (PROME Sunday-night drain; boot 22:57 ET)

**Runtime/session:** Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (prome-54, laptop) on `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus launch lines; no helpers. No pull, no push tonight (brief). Prior handoff (11/29 fix-now): `git show HEAD~1:AGENTS/HOMER/SCRATCH.md` at this session's first commit.

## Done

| Item | Result |
|---|---|
| CATO RC29-2 repair | `tools/filing_reader.py`: cash-flow rows split into confirmed cash movements (sign reading, scoped to them) and other matching rows (context, possibly add-backs, not cash). PennyMac R7 (CATO's preserved copy): −$240.485M advances, −$1,349.779M hedge settlement intact; +$65.536M provision and +$1,340.540M hedging results labelled context. Selftest 20/20; mutant with old blanket line fails. **IMPLEMENTED, TESTED; not INDEPENDENTLY VERIFIED** (PROME arranges a read). Old 11/25 draft bannered; MEMORY cash-sign line extended |
| Inbox 3 → 0 | 007 St. Johns (acted: DR-4957 FHA perimeter), 008 United Fidelity (KB-043 note), 013 CRED iQ (source read; KB-044 member) |
| DR-4957-FL | OpenFEMA 8 rows (declared 11/26): PA in 8 counties, household aid Brevard and Broward. Six counties newly in the FHA moratorium (INFERRED, PA category B), 19.5% of FL homes (ACS 2024 1-yr). PIPELINE row |
| Every-session checks | ATTOM Q3/Sept/Oct not published (23:04 ET); servicer rating search: nothing new (the "Fitch downgrades 4" headline = the four outlook revisions, PIPELINE rows 118/121) |
| Not out at 23:00 ET | ICE Oct First Look (ICE listing newest = Sept), FMHPI Oct, Apartment List Nov. Docket rows 9, 17, 37, 52, 59 rolled |

No band, count, kill test or registered odds changed. Nothing for TERRY (no state change).

## Due next

1. **ICE October First Look ~11/30–12/02 (morning ET, not issuer-stated):** grade **HOM-07** (FC sales YoY <+10.0%) and **HOM-08** (FC starts YoY >0.0%) on the release table, first print; 90+/FC vs 882K (Orange >850K; Red >1M not reachable in one month). Then roll docket rows 9 and 59.
2. **Apartment List Nov (~11/30–12/04):** `python3 tools/fetch_series.py apartment_list`, then `tools/rent_breadth.py`, grade **HOM-06** (≤35). FMHPI Oct same days.
3. ~12/01–05 Trepp Nov (**HOM-05**) · 11/30 EO check · 12/01 combination review · 12/02 read-cap re-measure and MBA apps · 12/03 PMMS · 12/04 construction jobs · 12/07 Toll · 12/09 NAR (**HOM-09**).
4. FHA perimeter basis check: does HUD ML 2025-12's PDMDA moratorium attach to a PA-category-B-only county? Read the HUD text before citing the six counties as settled.
5. Flooded-home credit read: ICE November First Look (~late December) is the first national/state DQ print that can show flood-related delinquency; flood basin ZIP read (docket row 56) ~12/10–17.

## PLAN OF RECORD (Will 2026-11-25 17:19 ET; carry until done)

Items 1–3 DONE or BUILT (11/25). Script 1 `tools/fetch_series.py`: keep or delete by the end of the December refreshes. Script 2 `tools/filing_reader.py`: RC29-2 repaired 11/29; use at the Q4/10-K servicer filings (~Feb 2027); next, read the UWMC, LDI, ONIT hedge matches and RITM/ONIT advances rows before confirming any label. Step 6 CLOSED, NOT DONE (reopen only if CLAUDE.md passes 45,000 B).

## Carry by name until closed

- If REGINALD's reconcile reply names a different bank figure, carry theirs (bank read is REGINALD's).
- TERRY's answer on the corrected FHA packet · Freedom 10% note: use of proceeds unread ($540M due January 2027) · Fannie Sept as first published · brokers' commissions line at BEA · MBA FHA serious-DQ history (Will's browser only, optional). Tracked: OBLIGATIONS_OTHERS B11, B13, B14.
- A1: re-ask PROME if ICE skips its Dec, Jan AND Feb editions.
- No new kill tests, bands or rules (Will 11/24 23:33 ET).
