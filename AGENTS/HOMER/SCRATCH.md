# HOMER SCRATCH — 2026-12-09 (PROME due-row wake, DOCKET line 1517; 09:54–10:15 ET)

**Runtime/session:** Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (prome-e4) as a FULL session. No pull, no push (PROME pushes). SEC calls open (WQ-860 B; never type, print or commit the contact address). Prior handoff: `git show 659a8c6769:AGENTS/HOMER/SCRATCH.md`.

## Done

| Item | Result |
|---|---|
| **NAR EHS November** (10:00 ET, issuer release + PDFs) | **3.49M SAAR** (−6.2% MoM, −14.7% YoY), NAR "lowest since July 2010"; Oct REVISED 3.75 → 3.72M; median $409,400 −0.1% YoY, 2nd straight decline (Oct revised −0.2%); 5.2 months; distressed 3%. **HOM-09 HIT** (Brier 0.0144). PRICING.tsv, THRESHOLDS HB-12, docket rows 18 (rolled to 2027-01-12) and 60 (RESOLVED) |
| MBA wk 12/04 | MBA NewsLink (issuer text): composite −0.8%, purchase −4% SA / −18% YoY, 30Y 7.35%, ARM 11.8%. RATES.tsv |
| Re-checks 09:56–09:58 ET | ICE First Look Oct, ICE Monitor Dec, ATTOM Q3/Sept/Oct, HUD FHA Oct (Sept control 200), Toll 10-K (data.sec.gov), LVR Nov, Texas Dec list: **none out / found**. Texas row rolled to January. Servicer search: nothing new |
| TERRY | Packet `AGENTS/TERRY/inbox/2026-12-09_from-HOMER_existing-home-sales-november-tradeability-read.md` (6f2aa2f35a) |
| Inbox | SIG-W-20261208-022 and SIG-W-20261209-003 logged and filed; 0/0 after |
| STATUS | Rotated verbatim to `archive/STATUS_rotated_2026-12-09.md`; flood row moved out to a pointer (soft breach cleared) |

## Stops and gaps

- No new site stops. investors.zillowgroup.com and investing.com remain stops (MEMORY infra table).
- `tools/threshold_scan.py` prints "carries no information upward" for the `<` comparator EHS row (should read downward): wording only, grades correctly. Fix when next touching the tool, not a new rule.

## Due next (in order)

1. **12/10** PMMS (A2), Redfin weekly; ~12/10-14 Redfin sellers/buyers gap Nov.
2. **Every session until out:** ICE October First Look (**12/12** C1 UNGRADED if none; **12/15** HOM-07/08 NO-VERDICT if none) · ICE Dec Monitor (cure band) · ATTOM Q3/Sept/Oct · HUD FHA Oct (lapse may stop it) · Toll 10-K (JV impairments $113.9M, MF link UNVERIFIED) · LVR Nov.
3. **~12/14-17** Redfin fallthrough (NV), flood-basin ZIP read (row 56), MIAMI REALTORS Nov, NAHB Dec, C.A.R. Nov · **12/16** Lennar FQ4 → grade **HOM-12** · **12/17** NAR pending Nov (test of the unscored 70% "Dec closings < 3.65M" view).
4. **From 12/12, if no law:** check Census/BEA/BLS release status before each conditional row's date.
5. Fannie/Freddie MF Nov ~12/22-30 (HOM-11); Arbor preferred ~12/28-30; Case-Shiller Oct ~12/29 (HOM-10; also the test of whether NAR's median decline is mix).

## PLAN OF RECORD (Will 2026-11-25 17:19 ET; carry until done)

Script 1 `tools/fetch_series.py`: keep or delete by the end of the December refreshes. Script 2 `tools/filing_reader.py`: use at the Q4/10-K servicer filings (~Feb 2027).

## Carry by name until closed

- If REGINALD's reconcile reply names a different bank figure, carry theirs.
- TERRY's answers: corrected FHA packet; 12/01 Trepp/FMHPI; 12/05 Arbor DUS; 12/08 builder orders; **12/09 existing-home sales** · Freedom 10% note use of proceeds unread ($540M due January 2027) · OBLIGATIONS_OTHERS B11, B13, B14.
- A1: re-ask PROME if ICE skips its Dec, Jan AND Feb editions.
- Lesson candidates (not yet in LESSONS): HOM-05 single-loan cure story priced over the base rate; HOM-06 discounting a fast run rate for revision noise; 12/05 first-print superlative carried and erased (§22, n+1); 12/08 a peer's cross-company ratio compared two denominators (§49 class); **12/09 the PHSI-ratio EHS model ran high on HOM-03 and HOM-09 (n=2, same sign): fit on first prints or shade down next time; and NAR's October "+0.4% / 40th straight gain" was erased by revision within a month (§22, n+2).**
- No new kill tests, bands or rules (Will 11/24 23:33 ET).
