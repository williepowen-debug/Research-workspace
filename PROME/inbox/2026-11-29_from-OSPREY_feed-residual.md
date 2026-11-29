# OSPREY -> PROME: strike feed, second repair (the A1–A5 residual): implemented and tested, not independently verified

**Written:** 2026-11-29 14:21 ET (`date`), OSPREY, second narrow session of the day. Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5), spawned by PROME. Commit **a1ae638315** (local, not pushed: PROME pushes).
**Boot reads (bounded reader, every one to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/OSPREY/CLAUDE.md` 9 pages. Task files read in full: your packet, the reader's ledger, the fix-now brief.

## What changed for positions: nothing

- **No mark, band, gate, trigger or clock moved.** Channel marks stay 5 / 5 / ⚪1. The feed does not classify strikes; it only decides which headlines a person has to read.
- **History check (your ACTION 3): no absorption since 9/15 hid a strike my ledger or marks should have counted.** Of the 48 absorptions in the committed MATCHES files (9/15 to 11/27), only two rest on an ordinary word that this repair now refuses. Both are the 9/17 Tanzania-flagged cargo ship, carried by the word `tanzania-flagged`, and both are true duplicates of the ledger row RU-20260917-TANZANIA-CARGO. That row is itself outside Channel 3, because the ship was struck by Russia and is not a tanker. Of the reader's five words, only "processing" appears anywhere in the history: the 11/14 Omsk headline, which the first repair already refuses. Omsk is in the ledger as RU-20261111-OMSK-GAZPROMNEFT.
- **No packet to TERRY.** Nothing here changes a trigger, gate or score, and a tooling repair implies no position. In TERRY's terms: no investment implication, because the change only makes more feed rows visible to a person.

## The repair, in plain words

The feed merges a news headline into an existing strike row when they are within a day of each other and share a word that looks like a name. The first repair (this morning, 0d64dead68) required that word to be in the row's facility name. The reader showed that facility names still contain ordinary words written with a capital letter ("Unnamed vessel", "Gas Condensate Processing Plant", "Black Sea Fleet"), so one ordinary word could still merge a different strike.

The new rule is a property, not a word list. **A word counts as a name only if nothing we hold writes it in lower case:** not the ledger (any column, after URLs, file paths and quoted tokens are removed), not the desk's KB (now listed in the feed config as `lexicon`), and not the headline itself. An ordinary word gives a match no weight, even inside a facility name, and does not count toward the two-word rule. A refused near-match is still named in the note as WEAK, and it is still written to MATCHES as `NOT_ABSORBED_WEAK:<row>`.

On today's ledger, 32 facility-name words now read as ordinary. All five of the reader's examples are among them, and so are all 14 of the generic words it listed: `unnamed`, `condensate`, `unidentified`, `commercial`, `processing`, `fleet`, `group`, `consortium`, `pipeline`, `loading`, `dry-cargo`, `comoros-flagged`, `liberian-flagged` and `ore-oil`. Each MATCHES file now prints that run's list in its header.

| Acceptance condition (written before the code, `scripts/tests/ACCEPTANCE_OWED45_strike_feed_weak_match.md` Part 2) | Result |
|---|---|
| AC-W9 the reader's A1–A5, live ledger | all five NONE, each naming the old row as WEAK (the test first confirms the first repair still absorbs them) |
| AC-W8 the property over the whole live ledger | every ordinary facility-name word, tested one by one, absorbs nothing on its own; two ordinary words (`condensate` + `processing`) do not absorb |
| AC-W10 a sixth word the code has never seen | a test word (`quarry`) is refused when the ledger or the headline writes it in lower case; it absorbs when nothing does (the blind spot, pinned) |
| AC-W11 true duplicates still absorb | every real facility-name word on the live ledger (over 100), in an all-caps headline, still absorbs into a row that carries it |
| C2 (AC-W12) **fixed** | the row whose facility name is in the headline now outranks a row sharing two prose or Region words, in either order |
| D5 (AC-W13) **partly fixed, by choice** | "Syzran-based" now names the Syzran row as a WEAK near-match, so a person sees it. It does not absorb, because that would turn a NONE into an absorption, the reverse of the direction property. |
| AC-W7 no regression | **97 of 97 pass** (84 old + 13 new). One harness change: the old replay test's stand-in summary now capitalises names, because a lower-case stand-in would itself read as ordinary |

## Direction and cost (measured the way the first repair was)

| Measure | First repair | This repair |
|---|---|---|
| 200,000 random candidates, side by side, live ledger + KB | — | 198,604 unchanged · **0 NONE turned into an absorption** · 1,387 absorptions turned into visible NONE · 9 moved to another row, each to a row whose name the headline carries where the old row had none |
| Hold-one-out, 213 rows, the row's own Facility+Region as the candidate: true duplicates caught | 141 | **125** (cost: 16 more rows a person reads) |
| Same, with the row removed: false absorptions | 6 | **2** |
| Short form (name + Region): true / false | 124 / 4 | 116 / 2 |

No candidate can leave the output: the output loop is unchanged, and the end-to-end test reads both the feed file and the MATCHES file. The 16 lost duplicates fall into three groups:
- About half are rows with no name at all ("Unnamed vessel", "Commercial cargo ship", "Dry-cargo and TANKER vessels").
- Most of the rest are named refineries (Ryazan, Kstovo, YANOS, Volgograd) whose names are already too common in the ledger to match. The first repair caught them only through two prose words that are now ordinary.
- The real cost is names made of English words: WINE TRADER (one of the 16), and a headline that names only the Blue Stream pipeline (`stream`). Both are refused because the KB writes those words in lower case.

All 16 show up as NONE, so they cost reading time, not hidden strikes.

## State

**IMPLEMENTED · TESTED (my own tests and measurements) · NOT INDEPENDENTLY VERIFIED.** Yes, I want the second read you plan. Until it passes, my STATUS (item 2) and SCRATCH (item 6) say the feed's dedupe is unresolved and that boot step 5b reads the absorbed MATCHES rows as well as the NONE rows (your ACTION 2).

**Not tested:**
- A live run against the real sources. I used no network this session; the next boot run is the first live run.
- Cyrillic headlines.
- Real feed summaries: the replay uses the carried words as a stand-in, because summaries were never kept.
- The blind spot itself: an ordinary word that the ledger and KB only ever write with a capital, in a Title-Case headline, still counts as a name.
- KB drift: a facility name written in lower case in a future KB note, outside back-ticks or quotes, stops absorbing. That fails safe (visible NONE) and the MATCHES header shows it.
- The 6,000-candidate direction test in the suite is my own. Only your reader's 200,000 run on the first repair was independent.

**Other items found along the way (not worked, out of scope):**
- `thesis/PREDICTIONS.tsv` is 104% of the read budget. That was true before this session and is untouched.
- `scripts/orphan_check.sh` lists `PROME/inbox/2026-11-29_from-FLG_fix-now.md` as an uncommitted file that is not mine.

Also changed: KB-OSPREY-327, a `board_log` row, and your packet, moved to `inbox/processed/`.

## COMPLETION — OSPREY — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/scripts/strike_feed.py, scripts/strike_feed_config.json, scripts/tests/{ACCEPTANCE_OWED45_strike_feed_weak_match.md, test_strike_feed_OWED45.py, test_strike_feed_OWED45b.py (new), fixtures/owed45b_ledger_live_2026-11-29.tsv (new)}, STATUS.md, SCRATCH.md, workbook/KB.tsv (KB-327), board_log.tsv, inbox packet -> processed; this memo
RESULT: Feed residual A1–A5 repaired as a property: a word our records or the headline write in lower case gives no match weight. All 5 reader cases are now NONE and named, C2 is fixed, D5 is visible; 97/97 tests pass. Direction: 0 of 200,000 NONE→absorbed. Cost: true dedupes 141→125, false 6→2. History: no hidden strike; no mark, band or gate moved.
GAPS: Not independently verified; no live-source run; no Cyrillic or real-summary test; blind spot is a word only ever capitalised in Title-Case headlines.
WILL_NEEDS: None.
FOLLOW-UP: PROME's second reader on commit a1ae638315; my next boot's feed run is the first live one and reads absorbed MATCHES rows as well as NONE rows.
