# HOMER SCRATCH — 2026-12-01 (homer-f9, Will's boot session; closeout 18:34 ET by Will's word)

**Runtime/session:** Claude Code, Opus 5.5 (`claude-opus-5-5`), session homer-f9, launched by Will from `AGENTS/HOMER/`. Pull refused at boot (other desks' dirty files: BOND, VIOLET, WALTER); fetched, HEAD matched origin. Prior handoff (11/29 late): `git show 435ea13ad9:AGENTS/HOMER/SCRATCH.md`.

## Done

| Item | Result |
|---|---|
| Trepp Nov CMBS MF DQ | **8.25%** (+16bp, third straight 2026 high), issuer PDF Table 2. **HOM-05 MISSED** (Brier 0.3025). No MF loan in the five largest new delinquencies; Cove at Tiburon reversion UNKNOWN. C2 CMBS kill 0/3 |
| FMHPI Oct | +1.52% YoY SA; full-history revision (Sep 1.94 → 1.73). FL metros revised up (Punta Gorda −16.20% from SA peak, 3.8pp from HOMER's −20% packet edge to HENRY). HENRY packet af158f8643; HENRY corrected the label (it is HOMER's packet edge, not a HENRY band), relabelled on STATUS, PRICING, NEXUS |
| Apartment List Nov | **30/100 YELLOW** (Oct revised 39 → 38, Sep 46); lowest since Feb-2023. **HOM-06 HIT** (Brier 0.16; the 75% run-rate comparator scored better). Running Brier ~0.316 over six (DERIVED from rounded) |
| WALTER 041 (Will's bookmarks) | ICE 2022+ loans: 113K in FC, 37% of inventory vs 36% of loans, 43% of starts, 49% of completed sales (issuer PDF; ICE: mostly mix) → PIPELINE row. Residential construction Oct +3.10% MoM, −6.16% YoY (FRED) → PRICING row. Yardi $139B not found at source → KB-HOMER-044 member; small-landlord balloons → KB-HOMER-043 member. Reply sent to walter-77 |
| Treasury feed | Old link 404 since 12/01; `fetch_series.py` re-pointed to the archive + current-month CSVs; selftest 15/15; reproduced 11/24 and 11/25 |
| Other | Combination review (043–047, next 12/29) · EO check (nothing implemented) · inbox 8 → 0 · TERRY tradeability packet 6b11e34dbd (Trepp + FMHPI) · servicer rating search: nothing new |

No band level, kill test or rule changed.

## Due next

1. **ICE October First Look (late; ~12/02–05):** grade **HOM-07** (FC sales YoY <+10.0%) and **HOM-08** (FC starts YoY >0.0%) on the first print; 90+/FC vs 882K (Orange >850K). Then roll docket rows 9 and 59.
2. **12/02:** read-cap re-measure (docket row 36) · MBA apps. **12/03** PMMS · **12/04** construction jobs · Realtor.com Nov and Texas trustee-sale list (rows 10, 34, window open 12/01–04, not read) · **12/07** Toll · **~12/07–14** ICE Mortgage Monitor Dec · **~12/08–14** Trepp Nov MF special servicing (vs 9.22% Oct) · **12/09** NAR (**HOM-09**).
3. ATTOM Q3/Sept/Oct: still 404 at 12/01 18:18 ET; check every session (FC STARTS band reading is STALE on the Q2 basis).
4. FHA perimeter basis check (carried from 11/29): does HUD ML 2025-12's PDMDA moratorium attach to a PA-category-B-only county? Read the HUD text before citing the six DR-4957 counties as settled.
5. Flood credit read: ICE November First Look (~late December) is the first national/state DQ print that can show flood-related delinquency; flood basin ZIP read (row 56) ~12/10–17.

## PLAN OF RECORD (Will 2026-11-25 17:19 ET; carry until done)

Script 1 `tools/fetch_series.py`: keep or delete by the end of the December refreshes (it ran four feeds on 12/01, including the Treasury repair). Script 2 `tools/filing_reader.py`: use at the Q4/10-K servicer filings (~Feb 2027). PROME's independent read (11/30): ACCEPT WITH RESIDUE — check by eye that a label is a cash movement before `confirm`; optionally add a test with a confirmed balance-sheet row. Step 6 CLOSED, NOT DONE (reopen only if CLAUDE.md passes 45,000 B).

## Carry by name until closed

- If REGINALD's reconcile reply names a different bank figure, carry theirs (bank read is REGINALD's).
- TERRY's answers: corrected FHA packet; 12/01 Trepp/FMHPI tradeability packet · Freedom 10% note: use of proceeds unread ($540M due January 2027) · Fannie Sept as first published · brokers' commissions line at BEA · MBA FHA serious-DQ history (Will's browser only, optional). Tracked: OBLIGATIONS_OTHERS B11, B13, B14.
- A1: re-ask PROME if ICE skips its Dec, Jan AND Feb editions.
- Lesson candidates (not yet in LESSONS): HOM-05, a single-loan cure story priced far above the base rate; HOM-06, discounting a fast run rate for revision noise.
- No new kill tests, bands or rules (Will 11/24 23:33 ET).
