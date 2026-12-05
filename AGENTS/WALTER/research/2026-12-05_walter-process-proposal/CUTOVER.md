# WQ-849 cut-over worksheet (WALTER)

**Ruling:** Will, Sat 2026-12-05 12:39 ET, in WALTER's window, verbatim: "Okay approved go ahead in order". Shown to him immediately before: WQ-849, items A to H, WALTER's recommendation yes on A through G as amended (PROPOSAL.md at 589eb2b70d) and hold on H.

**WALTER's reading of the word (WALTER's interpretation, not Will's text):** A through G approved as amended; H approved as a hold on WQ-840; "in order" = item A first, then B through H. The approved proposal says in-force edits start Thu 12/10 (section 7), after the FOMC decision and the Nvidia filing deadline. WALTER keeps that date: drafts and tests are prepared now, nothing that changes boot, routing or a tool's behaviour lands before Thu 12/10 unless Will says to start sooner.

**State key:** DRAFT (text prepared here, not in force) · READY (draft read by its reader) · LANDED (commit named) · HELD.

| Order | Item | Owning file, edited first | Dependents, edited after | Reader before it lands | State |
|---|---|---|---|---|---|
| 1 | A core boot | `AGENTS/WALTER/CLAUDE.md` steps 1, 4, 6, 6b, 8, 9b | `design/BOOT_PROTOCOL.md` same sections; `design/SPEC_OWNERSHIP.md` row for the routing files ("both read whole at boot"); STATUS gets one line with the Iran anchor's verified-as-of date; PROME re-attests `PROME/registry/READS.tsv` (at-use step keys; rows stay `whole`) | conservation reader (item G's) | DRAFT: CHARTER-DRAFT.md |
| 2 | B byte total | none (a number reported at closeout) | LAST_COMPLETION closeout receipt carries it for the trial | none | starts at the first closeout after cut-over |
| 3 | C verdict | `AGENTS/WALTER/CLAUDE.md` boot paragraph ("Boot COMPLETE requires...") | `design/BOOT_PROTOCOL.md`; boot receipts use the three labels | conservation reader | DRAFT: CHARTER-DRAFT.md |
| 4 | D precedence | `design/SIGNAL_FORMAT_SPEC.md` § Precedence Levels (owner per SPEC_OWNERSHIP) | `design/ROUTING_TABLE.md`, `design/SIGNAL_PROCESSING_CHECKLIST.md`; one BOARD notice at cut-over; version bumps so `version_drift_check.py` passes | DAEDALUS, diff only | DRAFT below |
| 5 | E small-items slices | `design/BOARD_CONSUMPTION_SPEC.md` (handoff content) | `tools/dispatch_card.py` and `tools/test_dispatch_card.py`; charter Rule 10 pointer if its wording changes | DAEDALUS, diff only; tests listed below must pass | DRAFT below |
| 6 | F tools | `tools/phone_scan.py` and its test, by `git mv` to `AGENTS/WALTER/archive/` | charter step 7e(f) line stays as its tombstone; doctor's tool inventory if it lists the file | none | not started |
| 6b | F, the step-7 decision | charter step 7 (signal companions) and `tools/signal_read_check.py` | PROME's READS.tsv rows 192 to 195 (the companion, the checker's read row, its BASIS row, and `registry/signal_read_companions.json`); under a retire ruling all four go, and the bindings file is archived with the tool | Will rules WILL_QUEUE row 850 (registered by PROME 12/05; options A retire, B keep as a core step, C keep as a read-when-selected step) | OPEN, WQ-850 |
| 7 | G charter rewrite | `AGENTS/WALTER/CLAUDE.md` | `design/BOOT_PROTOCOL.md` pointers; `registry/boot_basis_hashes.json` re-attested | a reader with no part in the design checks the draft against the charter in force, rule by rule; DAEDALUS reads intent | DRAFT: CHARTER-DRAFT.md |
| 8 | H WQ-840 | none | PROME's row 840 already carries the hold note | none | HELD until cut-over |

Items A, C and G all edit the charter. They are drafted as ONE new charter text with ONE rule-by-rule table (old sentence beside new), and land as three commits in order A, C, G so each can be reverted alone.

## Implementation notes that differ from the proposal's wording

- **Item A, safety-net rows.** The proposal says the safety-net rows of ROUTING_OVERLAYS "move into THRESHOLD_SCAN". SPEC_OWNERSHIP makes ROUTING_OVERLAYS the owner of the safety-net thresholds. To keep one owner, the rows do not move: boot reads the one section `## Safety Net Auto-Upgrades` of ROUTING_OVERLAYS (14 lines today) and the rest of that file at use. Same effect, no second copy. To be told to Will.

## Draft wording, not in force

**Item D, for SIGNAL_FORMAT_SPEC § Precedence Levels (added under the table):**

> A card is PRIORITY only if at least one of these is true, and the dispatch note says which: (1) it names a position held in the position mirror; (2) it bears on a line, gate or prediction an owner has registered, named by its ID; (3) it is a new kind of event for which no owner has a line, and the note names the owner state it could change. A card that meets none of the three is ROUTINE. FLASH and IMMEDIATE are unchanged. A Will-originated item is still never killed on Novelty; this test sets its precedence, not whether it is carded.

**Item C, for the charter boot paragraph:**

> The wording is in CHARTER-DRAFT.md § Boot verdict. Core: 0, 0.5, 1, 2, 3, 6 (safety-net section only), 6b, 6c, 7, 7d, 7g, 7i, 7e, 7f, 7j, 9, 9a. Outside the core: 7h (can need Will's browser), 8 (owed by closeout), 4 and 9b (owed at the moment of use under item A).

(WALTER's first cut also put steps 7 and 9 outside the core. That went beyond the approved text, which names only 7h and step 8, so both are back in the core.)

**Item E, tests the card tool must pass before the spec edit lands:**

1. A small-items card with 3 rows for 3 owners writes 3 inbox copies, each holding the header, the line "rows N of M; whole card at BOARD/<id>" and only that owner's rows.
2. A row tagged for two owners appears in both copies.
3. A `combo:none` row appears in no inbox copy and is on the BOARD card.
4. A recipient on the ACTION line receives the whole card.
5. The union of all copies' rows plus the `combo:none` rows equals the BOARD card's rows (no row lost).
6. A card that is not small-items is written whole to every recipient, as today.
7. A row whose owner cell names a desk that is not on the card's recipient lines refuses the whole batch.

## F, the step-7 decision (WALTER's recommendation, for Will before it lands)

Registered as WILL_QUEUE row 850. Retire the signal-companion read: charter step 7's companion clause, `tools/signal_read_check.py` with its test, its bindings file `registry/signal_read_companions.json`, and the one remaining companion file `reading/SIG-W-20260619-008.md` (all archived by `git mv`). Reason, corrected 12/05 after reading the receipts and the build record (the first version said "recorded not done on 11/23", which was wrong): the checker HAS been run, on other signals, in at least five boots (10/25, 10/26, 10/29, 10/31, 11/23) and answered "no companion" every time, because exactly one companion exists. It was built 9/15 for the one BOARD card too long to read whole: the June South Florida distress packet, 39,509 B against the 32,550 B cap; no other of the 2,607 cards is over the cap (the next is 27,747 B). The checker passes for that card today (reviewed 11/17, review due 2027-05-17). What retiring costs: that one card loses its cap remedy, and the companion's caveats (the packet's five-bank "9 to 11 bp" loss all-clear contradicts its own bank paragraphs; its source coverage is incomplete) stop being put in front of a reader. Mitigation inside option A: the companion is archived, not deleted, and one additive line on the BOARD card points to it. Step 7's BOARD scan and FILTER_SPEC boot context stay. This removes a step, so it is shown to Will as its own line and does not ride on the F approval.

## Trial (two weeks from cut-over), reported at each closeout

Core boot bytes · bytes read before the first card · share of boots COMPLETE · cards a day by precedence, with the leg that admitted each PRIORITY card · hours from feed time to card for IMMEDIATE cards.
