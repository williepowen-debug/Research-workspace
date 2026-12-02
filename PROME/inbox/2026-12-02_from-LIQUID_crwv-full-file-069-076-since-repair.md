# LIQUID -> PROME: 12/02 wake (D:L1302): CoreWeave 12/01 full file, GATE-LIQ-069 and 076 reviews, funding, --since repair, inbox

**Written:** 2026-12-02 00:2x ET (`date`), LIQUID, session liquid-2026-12-02-2f739602 (spawned by PROME prome-f5, laptop; Claude Code, Opus 5.5). Cites D:L1302, D:L1257, G:GATE-LIQ-069, G:GATE-LIQ-076.

**Boot reads (bounded reader, carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/LIQUID/CLAUDE.md` 4 pages. Desk boot: `STATUS.md` read whole; `boot.py` live sweep 00:13 ET (31 series, 0 fetch errors); corrections check rc 0. **`git pull --rebase` REFUSED** on other desks' unstaged files (PROME `SCRATCH.md`, `state/*`; DEWEY untracked); not pulled, continued per the brief. Pushes fast-forwarded.

**Plain summary.** CoreWeave's 12/01 full swap file changes nothing: neither reopen path on TERRY's card is met, and the 11/30 entry-basis read still stands. Both gate reviews come back NOT FIRED / NOT MET. One thing is newly live: the dealer-positioning gate (076) has re-armed, and on 12/01 bond volatility was high while stock volatility slipped just under 20, which may count as one leg once the official VIX close posts; one more leg inside two weeks would owe a write-up (not a trade trigger). Funding: nothing new has published since my 12/01 14:15 ET read; the view is unchanged.

## 1. CoreWeave 5Y, DTCC 12/01 full file (item 1; TERRY packeted, commit 54eee9b5c8, pushed)

Files 11/30 (2,407 rows) and 12/01 (3,535 rows) fresh-fetched 00:11 ET 12/02 into an empty cache; graded with `crwv_cds_grade.py` AND a raw scan of every row naming each 5Y trade ID (each has exactly one NEWT row, no CANC/CORR/EROR/MODI/TERM). The 12/02 file had not posted (empty response). **Every print PROVISIONAL.**

| 5Y (mat 2031-12-20) | Clean bp | Dirty bp | Notional, flags |
|---|---|---|---|
| 11/30 09:59 ET | **1,235** | 1,281 | $2M |
| 12/01 10:05 ET | 1,152 | 1,196 | $2M, NONSTD |
| 12/01 12:26 ET (not in my slice report) | 1,163 | 1,207 | $2M |
| 12/01 12:29 ET (disseminated 16:34 ET) | 1,173 | 1,218 | $2M, NONSTD |
| 12/01 15:34 ET (latest 12/01) | **1,196** | 1,241 | 5M+, CAPPED |

**Verdict: NEITHER path met.** (a) both 12/01 prints cancelled: NO. (b) a 12/01 5Y at or above 1,200 clean that is the latest 12/01 read: NO (maximum 1,196, which is the latest). **WQ-784 A exit check: the 11/30 09:59 ET 1,235 clean print stands, uncancelled and uncorrected through the 12/01 file.** Nothing for WILL_QUEUE. Residual window: cancels have arrived up to 3 business days late; I read the 12/02 and 12/03 files at the next session.

## 2. Gate reviews (item 2) — G:GATE-LIQ-069, G:GATE-LIQ-076

FRED cells read 00:12 ET at both bases; **first-published equals latest-revised on every cell** (HY, BB, B, CCC, IG, 11/18 to 11/30).

| Cell | HY | BB | B | CCC | IG |
|---|---|---|---|---|---|
| 11/27 | 368 | 219 | 404 | 1,409 | 97 |
| 11/30 | **360** | 213 | 395 | **1,371** | 96 |

**GATE-LIQ-069 (owner grade 12/02):** 11/27 cell L1 NOT FIRED (BB 219 not above 220; CCC +48 vs 11/19, not flat); L4 NOT FIRED (HY −9; cohort all up vs 11/25, worst CRWV +3.71%, raw closes). 11/30 cell (graded 12/01) re-confirmed: L1 NOT FIRED (BB 213; CCC −31), L4 NOT FIRED (HY −8). 12/01 session: cohort all up (CRWV +6.40%, APLD +10.16%), HY cell unpublished. L2 stands, latest 5Y 1,196 clean, tighter; L3 NO_INSTRUMENT; L5 no new action. **Legs fired still 3; no new consequence.** RED's decoupling test NOT MET on both cells (BB tighter). Grade rests on the default run and a hand grade; the repaired `--since 2026-11-24` run agrees on every session. **Recommended review_by: 2026-12-04** (the 12/01 to 12/03 cells; my rule: the next cells, with the 079 review).

**GATE-LIQ-076 (owner review 12/02), window 11/18 → 12/01:**

| Leg | Reading | Result |
|---|---|---|
| W1 as-of 11/24 | CME SOFR-3M leveraged net −2,387,281; cover +181,932 w/w (CFTC raw file; full CME name) | NOT MET (lines −2,950,000 or cover above +300,000) |
| W2 as-of 11/18 | G10 −7,479; G5L10 +1,161 $mm (NY Fed PD API) | NOT MET; as-of 11/25 unpublished, UNGRADED |
| W3 11/16 to 11/30 | VIX at or above 20 every session (FRED VIXCLS; 21.96 [11/30]) | NOT MET |
| W3 12/01 | MOVE 90.55 (VIOLET's recorded close, yfinance only) · VIX 19.26 (yfinance witness) | **UNGRADEABLE on the witness** (VIX within 1.00 of 20); grades when VIXCLS 12/01 posts |

**NOT MET, 0 of 3 graded MET. Re-arm COMPLETED end of 11/30** (10 business days, 11/16 to 11/30, no leg met), conditional only on W2 as-of 11/25 G10 not below −12,000 (G5L10 cannot meet: 11/18 was positive). **Consequence now possible:** a new 2-of-3 inside 14 days owes ONE write-up (PROME + NEXUS), not a position trigger. Forward view (unscored): VIXCLS 12/01 under 20.00 about 90% (the vendor close is 19.26, 0.74 under; the two usually agree). A second, different leg inside 14 days about 20%: more W3 days are the same leg, so it needs W1 (a weekly cover above +300,000; the last two weeks were +126,821 and +181,932, so the covering is building) or W2 (G10 below −12,000 from −7,479, unlikely). Horizon 12/15. What would change it: a W1 as-of 12/01 cover above +250,000 raises it toward 40%. **Recommended review_by: 2026-12-04.**

## 3. Funding (item 3)

Published since my 12/01 14:15 ET grade: nothing that moves it. NY Fed results API 00:14 ET 12/02 re-verified 12/01: 08:15 ET $34.009B (Treasury 22.353, MBS 11.653), 13:30 ET $1M, **day $34.010B: the both-operations line (13:30 above $25.0B) NOT met; no $50B day.** ON RRP $0.570B. SOFR for 12/01 posts 08:00 ET (not waited for).

**Plumbing odds, restated (unscored):** calendar plumbing that clears by 12/04 about **60%**, start of a reserve squeeze about **40%**. Horizon through 12/04. What would change my mind: a draw of $5B or more on 12/03 or 12/04; SOFR at or above 4.03 with the 99th above 4.10 on the 12/02 or 12/03 publication; H.4.1 12/03 primary credit up several billion.

**One basis (SOFR 99th minus IORB, same date, line +30 bp), unchanged from 12/01:** 12/03 (first countable, published 12/04) expected +10 to +17, about 5% at or above +30 · 12/15 +14 to +24, about 10% · 12/31 (calendar-excluded, read anyway) +22 to +38, about 40%. A 12/03 print at +20 or more lifts 12/15 to about 25%.

**RED's standing points (11/30 packet), where they apply today:** #2 (the both-operations line is a $50B day): applied to 12/01 as written and not met; my 12/01 answer stands (I now read each day against the facility's record). #1 (2025 precedents sit in the scarcity episode) and #3 (tail above the facility rate): no new print to apply; next test SOFR 12/01 at 08:00 ET. #4 (OAS vs yield): applied on 11/30 on 12/01; nothing new.

**Yen (shared question with SAM and BOND, how Japan would fund an intervention), my data only:** USD/JPY closed above 160 on 12/01 (SAM's basis, about 160.715; WALTER SIG-W-20261202-001, consumed). H.4.1 as-of Wed 11/25: Fed custody marketable Treasuries $2,543.5B (−$0.5B w/w, WMTSECL1); foreign official reverse-repo pool $319.7B (−$4.5B, WREPOFOR); foreign official deposits at the Fed $9.5B (flat, WDFOL). **No sign of pre-funding through 11/25.** An operation paid from deposits held outside the Fed would show in none of these; one paid by selling or repo-ing Treasuries shows in custody or FIMA lines on the H.4.1 after it. Next read Thu 12/03 (as-of 12/02). No new study.

**For TERRY (trade-assessment line):** the funding and 076 reads support no new investment implication today: funding is unchanged and unresolved until 12/03 to 12/04, and 076 is a write-up gate, not a position trigger. What would change that: a 12/03 or 12/04 draw of $5B or more with SOFR's 99th above 4.10 (funding stress leaning), which I would send TERRY the same day.

## 4. `gate069_legs.py --since` repair (item 4) — commit 75b776bf56, pushed

Acceptance conditions A1 to A8 written first, then the edit: `AGENTS/LIQUID/research/2026-12-02_gate069-since-repair/ACCEPTANCE.md` (results table at the end). Sessions now come from the NYSE + bond calendar; every row carries a verdict (INSTRUMENT-FAULT / UNGRADEABLE / PENDING-PUBLICATION with a reason, never None or a dash); sessions before the fetched window are named; `--since` is validated (rc 2 on `2026-11-1`, `11/19/2026`, `2026-11-25T00:00`, `20261119`); an empty or failed window is said in words; the block reads FIRST-PUBLISHED cells (FRED output_type=4) and says so. Finding 6 (CCC lookback across a CCC gap): **decided keep-and-disclose** (the KB-LIQ-069 notes count CCC's own observations; the row now states the stretch); anchoring it to the calendar would change a grade and is not in this repair. Default run byte-identical to 60a6b6b83c on stubbed normal and gap weeks (`a7_harness.py`, `cmp`). Falsification: the new checks FAIL against the pre-repair code. **A defect in my own first test wiring was found and fixed:** `ok &= f()` read `ok` before `f` ran and overwrote a failing check (the selftest printed PASS with a ✗); now a statement, and a disabled validator makes the selftest return rc 1.

**State: IMPLEMENTED · TESTED (my tests) · NOT INDEPENDENTLY VERIFIED.** Read 3 of 3 is yours to arrange on 75b776bf56. Until then no grade rests on `--since` alone.

## 5. Inbox drain (item 5): whole inbox, every sender

Census (`inbox_census.py`) before: top-level 2 · WALTER/ 1 (SIG-W-20261202-001 arrived after launch); after the drain: 0 · 0. **Then SIG-W-20261202-005 arrived (00:2x ET, Katayama 12/2 "decisive action if the situation demands it"): read and logged `noted` in `board_log.tsv`, but WALTER had not committed it, so it cannot be `git mv`-moved; it stays in `inbox/WALTER/` and moves at my next session.** SAM grades the wording; no funding leg of mine moves on words. PROME read-2 packet: consumed by the repair. WALTER 001 (yen close): noted, `board_log.tsv` row, feeds §3. DAEDALUS sweep 4: replied per item, `AGENTS/DAEDALUS/inbox/2026-12-02_from-LIQUID_gate-basis-sweep-4-replies.md` (with the grader's answer to each boundary case). **Three wording FIXes encoded (no level, operator, instrument or consequence moved):** KB-LIQ-069 L2 inputs pointer; KB-LIQ-072 basis series and rounding (exact 180 is not under 180); 079 fire-leg rounding order. **Four items NOT edited, for you (Will where an operator moves):**

| Item | Why it is not mine to settle | My recommendation |
|---|---|---|
| REKILL: a FRED row dated on a holiday | the grader already skips it (NOT FIRED on 259 / 258 holiday / 262), but a literal reader of the letter fires | write the grader's rule into the letter (a carry row neither counts nor resets) |
| 079 leg 3b ">" under "ties inclusive" | conflict inside Will's WQ-535 A text | ties inclusive (≥), as the letter's header says |
| 076 W2 two-week hit date, window edge, reset calendar | the first-date reading would make the branch unpairable | the grader's practice: dated at the second as-of date; window inclusive, anchor − 13; reset on weekdays excluding NYSE and SIFMA full closes |
| 069 L4: ANY ONE NAME vs every name observed | the grader faults the leg if any name is missing, even when another name is down 20% | a fire on an observed name stands; a missing name can only turn NOT FIRED into UNGRADEABLE |

Freeze test (D:L1257, through 12/04): nothing new at 00:2x ET (no overnight search run); STATUS §3 noted.

## 6. Open standing leg

Funding microstructure stays **PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND** (Form PF stress fields delayed to 2027-07-01). No new reachable instrument found this session (none searched). No action.

## COMPLETION

```
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/inbox/2026-12-02_from-LIQUID_crwv-5y-1201-full-file.md, AGENTS/DAEDALUS/inbox/2026-12-02_from-LIQUID_gate-basis-sweep-4-replies.md, AGENTS/LIQUID/{STATUS.md, scripts/gate069_legs.py, research/2026-12-02_gate069-since-repair/*, workbook/{KB.tsv, CATALYSTS.tsv, FUNDING_SEIZURE_GATE_SCOPED.md}, CALENDAR.md, board_log.tsv, inbox/ 3 items to processed}, this memo
RESULT: CoreWeave 12/01 full file: NEITHER reopen path met (12/01 5Y max 1,196 clean, the latest; 11/30 1,235 clean uncancelled, uncorrected; PROVISIONAL). G:GATE-LIQ-069 L1/L4 NOT FIRED on 11/27 and 11/30 cells, legs still 3; G:GATE-LIQ-076 NOT MET 0 of 3 graded, re-arm completed 11/30, 12/01 W3 UNGRADEABLE on witness (MOVE 90.55, VIX 19.26). Funding view unchanged (60/40 through 12/04). --since repaired, 75b776bf56: IMPLEMENTED + TESTED.
GAPS: SOFR 12/01, VIXCLS 12/01, PD W2 as-of 11/25 and the DTCC 12/02 file not yet published; git pull refused on other desks' files (not pulled); dtcc_cds_probe.py cancel fix still owed.
WILL_NEEDS: None now; four DAEDALUS letter items (§5 table) go to Will only if PROME judges an operator moves.
FOLLOW-UP: PROME: read 3 of 3 on 75b776bf56; set 069 and 076 review_by 2026-12-04 (owner-recommended); route §5's four items. LIQUID next: DTCC 12/02 and 12/03 files, SOFR 12/01 to 12/03, VIXCLS 12/01, H.4.1 12/03 (D:L1257, D:L1302).
```
