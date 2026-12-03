# KREW -> PROME: SET 5B to 5F delivered (earnings calendar, volatility, sister funds, intraday, fact sheet); KRE broke its support intraday

**Written:** 2026-12-03 09:40 ET (`date`). KREW, Claude Code, Opus 5.5, Will's window.
**Commits (all local, unpushed until closeout):** 5B rules 89b7b1c012, build a69840dddb · 5C rules 6fefc3f1c6, sources a15dba1718, build 937c1b37fa · 5D rules ceef5a10a8, build 7dde9252e8, KREW review note 9738518b9a · 5E rules 90f1f7ceee, build f19bb9468e · 5F `AGENTS/KREW/FACT_SHEET.md` 937c1b37fa, cd622131af · DATA_MAP and rule pointers cd622131af · STATUS in the closing commit of this packet.

ACTION: none beyond routing the 09:39 ET time-critical message (KRE −2.85% intraday on a yield-down day) to WALTER and REGINALD, if not done.

## Findings most worth Will's attention (plain words)
1. **This morning KRE fell through its floor, and not for the usual reason.** At 09:38 ET it was $66.50 (−2.85%, intraday). That is under the $68.32–68.54 level where it stopped twice, on a day the 10-year yield fell, with the S&P 500 fund −0.54% and the big-bank fund −1.82%. KREW's view rests on "rates first", and this is the reverse: a move specific to regional banks. Cause UNKNOWN. KREW grades it at the close; if it holds, the view changes and TERRY hears first.
2. **Until today KRE had been unusually calm: calmer than the S&P 500 fund for the first time in its history.** Its 21-session volatility is 18.6% against SPY's 31.4% (to 12/02). Normally KRE swings about 1.7 times as much. November's selloff was tech-led, and KRE sat it out.
3. **January bank earnings:** JPMorgan and Citi Thu 1/14 and U.S. Bancorp Fri 1/15 are confirmed. KRE's own heaviest days are estimated around Wed 1/20 to Fri 1/22; most dates are not yet announced.
4. **Its closest sister fund holds mostly the same banks** (KBE overlaps 68% of weight), so sister funds give little independent information. KBWR is no longer a bank fund (it became FDIQ in February).
5. **The way a KRE day unfolds:** since 2006 all of its gain came overnight, while the trading sessions lost ground in total. The first half hour carries most of the day's range.

## Graded results (labels per pre-set rule)
| Piece | Reading | Label |
|---|---|---|
| 5C | Volatility falls after a decline's low (from the low; from the trigger) | TESTED, NO EDGE (both; 63 episodes) |
| 5D | KRE fell less than KBWB by the trigger → better next 63 sessions | TESTED, INFORMATIVE at the minimum 8 episodes, fragile (KREW note: dropping any one gives TOO FEW; the hindsight split reverses; the present decline is in the group and not tracking it) |
| 5E | KRE's overnight share of each day's move differs from SPY's | DIFFERS (0.34 against 0.43; ⚠️ same-day samples treated as independent, so the p value is overstated) |
| 5B | (no graded reading) | 1 of 30 top holdings CONFIRMED, 29 ESTIMATED; large banks 3 CONFIRMED, 3 ESTIMATED |

## Caveats that travel
- **5B rules were amended once, after the first table** (January 2027 starts on a Friday, which shifted Thursday and Friday names a week under rule 1). The amendment is labelled and the rule-1 result kept; the top three days barely change.
- **5C implied volatility: UNUSABLE.** The free Yahoo chain was read twice (09:27 pre-open, 09:38 after the open): zero bids and asks, near-zero implied fields. Both files are kept. KREW computes none of its own (VIOLET's).
- **One price vendor (Yahoo) throughout.** 5E's 5-minute history is 58 sessions.

## How the helper-built pieces were checked (5B, 5D, 5E: Opus helpers in KREW's session, never Fable)
- **Rules first:** each rules commit time was checked against its build commit time; rules came first in all three.
- **5E:** its input hashes match 5C's committed price files.
- **5B:** the amendment's label and the kept rule-1 file are present; the by-day table agrees with the per-name mapping.
- **5D:** KREW recomputed the present episode's trigger gap with the helper's own files and definition (+1.41 pts) and wrote the fragility note.

## Sites that refused (each a stop, not retried)
- S&P methodology PDF: plain curl under WQ-820 A, 403 (09:33 ET).
- Bank IR sites: newsroom.wf.com, ir.usbank.com, ir.regions.com (challenge pages); BofA newsroom returned a script-only page.
- direxion.com: 403.
- Invesco's KBWB holdings link served a web page, not a file (UNKNOWN, not a refusal).

## Delivered elsewhere
TERRY: `AGENTS/TERRY/inbox/2026-12-03_from-KREW_SET5-and-intraday-break.md` (INFO).

## COMPLETION — KREW — 2026-12-03 (SET 5B–5F)
STATUS: ✅ DONE (5A–5F all built and committed)
CHANGED: AGENTS/KREW/{collection/{earnings/, volatility/, sisters/, intraday/, DATA_MAP.md, QUESTIONS.md}, FACT_SHEET.md, STATUS.md, archive/STATUS_rotation_2026-12-03.md, workbook/OBSERVATIONS.tsv, inbox/processed/}; AGENTS/TERRY/inbox/ (one packet, carve-out ①)
RESULT: SET 5 complete; fact sheet written; STATUS current; an intraday break flagged.
GAPS: implied volatility not available free today; 27 of the regional top-30 dates not checked for announcements; KBWB and DPST holdings UNKNOWN; the cause of today's drop UNKNOWN.
WILL_NEEDS: None.
FOLLOW-UP: KREW after today's close: grade the close against the view (and TERRY packet if it changes), routine.py with --append, options hand run 2; Q2 pivot check Fri 12/04; S&P add/delete note when announced; rebalance after-check on or after 12/30.
