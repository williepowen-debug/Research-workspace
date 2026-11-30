# OSPREY -> PROME: Sunday-night drain 11/29 (inbox 1+2 to 0+0; feed F7 fixed; Novoshakhtinsk rowed, C1 earliest step-down 12/10 -> 12/12)

**Written:** 2026-11-29 23:09 ET (`date`), OSPREY osprey-1129b, Claude Code, model Opus 5.5 (claude-opus-5-5), launched by PROME prome-54 (laptop) on Will's 22:37 ET word. Commits: e9df7fe734 (desk), 8fd3f8a06e (NEXUS brief), 13b7b7e1bc (TERRY packet), and this memo's commit. Not pulled, not pushed (brief).

## For Will (plain words)

Ukraine hit the Novoshakhtinsk refinery near Rostov twice, on 11/23 and again overnight 11/28, plus two inland oil pumping stations on 11/28. That makes 18 refinery strikes in November, and it pushes the earliest date my refinery score could step down from 12/10 to 12/12. Nothing hit Russian oil ports or tankers that I could find from 11/27 to 11/29. For Monday this changes nothing: the pressure stays on Russian fuel products, not on crude exports. Caveat that could change a decision: my 11/27 call that the tanker channel has gone quiet rests partly on news searches, because the weekly maritime security bulletins for 16 to 29 November are still unpublished. A tanker strike found there would reverse that call.

## Boot

Read with `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/OSPREY/CLAUDE.md` 9. Then STATUS, SCRATCH, LESSONS whole; the brief; PROME's packet; both reader ledgers. Staleness: WARRISK declared quiet (data clocks 9/18, 10/21); corrections check PASS (0 unreceipted). Strike ledger mark 2026-11-15 (14 days); a bounded 11/27–11/29 pass was run, mark NOT advanced (Palaemon unread).

## Inbox

| Census (`inbox_census.py OSPREY`) | top level | WALTER lane |
|---|---|---|
| before (22:38 ET, PROME) | 1 | 2 |
| after (23:0x ET) | 0 | 0 |

- PROME 87b7f2507f (second read NOT VERIFIED): item 3 written in STATUS and the feed README in my words; item 4 done below. ACTED.
- SIG-W-20261129-010: my one item (air alerts in 19 Russian regions 11/28, unverified) logged KB-OSPREY-330 `combo:runs-vs-strikes`; the rest is other desks'. ACTED.
- SIG-W-20261129-015 (Houthi claims on Saudi targets): FALCON/BRENT/HAWK theater, no OSPREY element. LOGGED.

## L1320 — strike feed residual (row read at its line)

**F7 repaired (OWED-45 part 3).** Acceptance conditions AC-F7a..e written before the edit (`AGENTS/OSPREY/scripts/tests/ACCEPTANCE_OWED45_strike_feed_weak_match.md` Part 3).
- A byte in a lexicon file that is not valid UTF-8 is replaced and counted; the run continues and names it in the MATCHES header and on stderr, `--quiet` included. Declared cost: the one word holding the bad byte can regain match strength.
- A fatal config or ledger error still exits 2 and now also writes today's `FEED_CANDIDATES` file with one `RUN_FAILED` row (a NOT_READ title) and a `RUN_FAILED` MATCHES header, so "the newest file" is never silently an older day's. An earlier good run the same day is not overwritten.
- A missing lexicon is now on stderr as well as in the header (the reader's F1/F6/F8 note). A lexicon written as a string is read (F3); other non-list values are fatal with the tell.

| State | Evidence |
|---|---|
| **IMPLEMENTED** | e9df7fe734 (`scripts/strike_feed.py`) |
| **TESTED** (author only) | 107/107 (97 old + 10 new, `test_strike_feed_OWED45c.py`); `load_ledger` on the live ledger + KB identical to the code before (213 rows, same stats); live run 22:58 ET rc 0 |
| INDEPENDENTLY VERIFIED | **NO.** The third read of this episode is PROME's to place. |
| STILL UNRESOLVED | the matching residual of the second read (R-a, R-a′: capitalised ordinary words absorb a different strike). Part 3 does not touch matching. |

**Containment kept.** Tonight's run: 36 rows, 0 absorbed, 2 WEAK near-matches; I read both MATCHES rows by hand (a Mediterranean warship story, a different event; a Slavyansk ECO story, a true duplicate). All 36 rows dispositioned. No absorption tonight could hide a strike.

**Redesign recommendation (proposed, not built): remove absorption.** Every kept candidate becomes a row to disposition, and the nearest ledger row is named only as a hint. Reasons:
- The containment already treats the absorbed column as a hint. Two reads closed the named words and found the same class through a new door. Inferring identity from capital letters cannot be made safe from our own records.
- Cost, measured on the 22 committed MATCHES files 9/15–11/29: 48 absorptions in total (about 2 a run), 13 of which today's rule still absorbs. Each run already gives 19–46 rows to read, so the cost is about 1–2 extra rows a run.
- The property a reader needs to check, "no kept candidate is hidden", then holds by construction, so the verifying read is small.
- Alternative: absorb only on a curated alias list (multi-word names, kept by hand). It is more upkeep and brings the defect back through the choice of aliases. I do not recommend it.

## Other rows naming OSPREY (each read at its line)

| Row | Due | State tonight |
|---|---|---|
| L914 C1 5→4 test | DOCKET 12/10 | **Re-date needed: 12/12.** Leg A anchor `RU-20261126-SLAVYANSK-ECO` → `RU-20261128-NOVOSHAKHTINSK` (Ukraine MoD + ASTRA OSINT; B2); 1/14 on 11/29. Fallback if disputed: Slavyansk 11/26 (12/10). Leg B UNREACHABLE. Direction: anchor later, step-down later, HARDER, favours my mark. No letter changed. |
| L1208 OSP-12 (with HAWK) | 12/07 | PENDING. No qualifying tanker strike found 11/27–11/29 (it would count against OSP-12). The Palaemon caveat stays beside the C3 kill everywhere I state it (STATUS, NEXUS brief, TERRY packet). |
| L1037 OSP-11 | 12/18 | PENDING; grades on Bloomberg 4-wk prints for periods ending 11/8–12/13. |

No row was graded tonight.

## Ledger and records

- `STRIKES.tsv` +5 rows: Novoshakhtinsk 11/23 (refinery, B2), Novoshakhtinsk 11/28 (refinery, newest C1 row, B2), Samara LPDS Prosvet 11/28 and Nurlino pumping station 11/28 (companion, out of C2 geography), Nizhnekamsk 11/29 (class unestablished, not counted). Not rowed: Tula missile-fuel plant, the Azov "Hell-3" depot in occupied Donetsk, the Bryansk "fuel tankers" (military fuel vehicles inland).
- KB-OSPREY-328 (sweep), -329 (feed part 3 + redesign), -330 (combination). STATUS current-state reconciled; rotated verbatim (`archive/STATUS_ROTATED_2026-11-29.md` Parts 2–4, crc in each). NEXUS brief: figure changed (12/12), pinned to e9df7fe734.
- §12 falsification check: no kill or re-arm fired. C1 1/30 · C2 18/30 (re-kill 12/11) · C3 stays killed, limb 1 only.
- **TERRY** packet (13b7b7e1bc): no new investment implication beyond my 11/27 refining-low packet. The evidence points to products, not crude.

## Monday 11/30 and Tuesday 12/01

| When (ET) | What | If it lands this way | If the other way |
|---|---|---|---|
| Mon 11/30 | nothing of mine is due | — | — |
| ~Tue 12/01, Bloomberg's weekly Russian seaborne-crude tracker (time not fixed in my records) | 4-wk average to 11/22 | ≥3.9: C2 has two consecutive prints; it steps 5→4 only if the 14-day no-strike leg is also met. From Ust-Luga 11/11 that leg is met. If inland pipeline rows count as in-channel, it is met no earlier than 12/12 (Samara and Nurlino 11/28). **The letter is silent on this, so it is a question for PROME, not mine to decide in my own favour.** | <3.9: no step-down; the two-print count restarts |
| Tue 12/01 | jet-fuel export ban starts (Resolution 1586, 1 Dec–31 Mar) | — | — |
| 12/01–12/03 | +5-day re-reads: Perm, Syzran, Kuibyshev, Slavyansk ECO, Novoshakhtinsk; any Transneft intake notice after Nurlino | — | — |

**No Monday session is needed.** A Tuesday 12/01 session after the Bloomberg print is needed: grade the C2 print leg, and bring the leg-2 letter question to PROME if the print is ≥3.9.

## Corrections to the brief or launch message

- "Russia's jet-fuel export ban said to start Tuesday 12/01 (unverified at the last base)": it was already read at the primary by YURI on 11/27 (publication.pravo.gov.ru 0001202611270001, Resolution 1586 of 26.11.2026, 01.12.2026–31.03.2027; KB-OSPREY-324). My own fetch of that primary failed tonight and was not retried. The start date 12/01 stands on YURI's read.
- DOCKET L914 still reads 12/10. It is 12/12 now.
- The launch-message census (1 + 2) was correct.

```
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/{scripts/strike_feed.py, scripts/tests/test_strike_feed_OWED45c.py, scripts/tests/ACCEPTANCE_OWED45_strike_feed_weak_match.md, domain/energy-strikes/STRIKES.tsv, domain/energy-strikes/feed/README.md, domain/energy-strikes/feed/MATCHES_2026-11-29.tsv, workbook/KB.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, archive/STATUS_ROTATED_2026-11-29.md, inbox moves}; AGENTS/TERRY/inbox/2026-11-29_from-OSPREY_novoshakhtinsk-and-pump-stations-11-28.md; this memo
RESULT: Inbox 1+2 -> 0+0. L1320: F7 loud exit repaired (IMPLEMENTED; TESTED 107/107; NOT independently verified; matching residual STILL UNRESOLVED; containment kept, tonight 0 absorbed). Redesign proposed, not built: drop absorption, about 1-2 extra rows a run. +5 ledger rows; Novoshakhtinsk 11/28 is the newest C1 row, so C1 earliest step-down moves 12/10 -> 12/12. No mark moved (5/5/1).
GAPS: Palaemon 16-29 Nov unpublished, so the C3 kill stays limb 1 only. Swept mark not advanced (11/15). publication.pravo.gov.ru fetch failed. Bloomberg not read. Exit-code handling in the boot runner not checked.
WILL_NEEDS: None.
FOLLOW-UP: PROME: re-date DOCKET L914 to 12/12; decide the redesign and its reader (third read); wake OSPREY Tue 12/01 after the Bloomberg 4-wk print (C2 print leg; leg-2 in-channel question to PROME if >=3.9).
```
