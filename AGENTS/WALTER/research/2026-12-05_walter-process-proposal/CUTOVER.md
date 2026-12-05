# WQ-849 cut-over worksheet (WALTER)

**Ruling:** Will, Sat 2026-12-05 12:39 ET, in WALTER's window, verbatim: "Okay approved go ahead in order". Shown to him immediately before: WQ-849, items A to H, WALTER's recommendation yes on A through G as amended (PROPOSAL.md at 589eb2b70d) and hold on H.

**WALTER's reading of the word (WALTER's interpretation, not Will's text):** A through G approved as amended; H approved as a hold on WQ-840; "in order" = item A first, then B through H. The approved proposal says in-force edits start Thu 12/10 (section 7), after the FOMC decision and the Nvidia filing deadline. WALTER keeps that date: drafts and tests are prepared now, nothing that changes boot, routing or a tool's behaviour lands before Thu 12/10 unless Will says to start sooner.

**State key:** DRAFT (text prepared here, not in force) · READY (draft read by its reader) · LANDED (commit named) · HELD.

| Order | Item | Owning file, edited first | Dependents, edited after | Reader before it lands | State |
|---|---|---|---|---|---|
| 1 | A core boot | none | none | n/a | **WITHDRAWN by WALTER 12/05** (section "Item A withdrawn" below). Boot reads stay as they are; PROME's READS.tsv re-attestation for item A is not needed |
| 2 | B byte total | none (a number reported at closeout) | LAST_COMPLETION closeout receipt carries the declared boot-read total for the trial | none | starts at the first closeout after cut-over |
| 3 | C verdict | `AGENTS/WALTER/CLAUDE.md` § Runtime and boot receipt, steps 8 and 13 | `design/BOOT_PROTOCOL.md`; boot receipts use the three labels | conservation reader (v1: 20 defects; v2 diff: 3; all fixed in v3) | DRAFT v3: CHARTER-DRAFT.md |
| 4 | D precedence | `design/SIGNAL_FORMAT_SPEC.md` § Precedence Levels (owner per SPEC_OWNERSHIP) | `design/ROUTING_TABLE.md`, `design/SIGNAL_PROCESSING_CHECKLIST.md`; one BOARD notice at cut-over; version bumps so `version_drift_check.py` passes | DAEDALUS, diff only | DRAFT below |
| 5 | E small-items slices | `design/BOARD_CONSUMPTION_SPEC.md` (handoff content) | `tools/dispatch_card.py` and `tools/test_dispatch_card.py`; charter Rule 10 pointer if its wording changes | DAEDALUS, diff only; tests listed below must pass | DRAFT below |
| 6 | F tools | `tools/phone_scan.py` and its test, by `git mv` to `AGENTS/WALTER/archive/` | charter step 7e(f) line stays as its tombstone; doctor's tool inventory if it lists the file | none | not started |
| 6b | F, the step-7 decision | charter step 7 (signal companions) and `tools/signal_read_check.py` | PROME's READS.tsv rows 192 to 195 (the companion, the checker's read row, its BASIS row, and `registry/signal_read_companions.json`); under a retire ruling all four go, and the bindings file is archived with the tool | Will rules WILL_QUEUE row 850 (registered by PROME 12/05; options A retire, B keep as a core step, C keep as a read-when-selected step) | OPEN, WQ-850 |
| 7 | G charter rewrite | `AGENTS/WALTER/CLAUDE.md` | `design/BOOT_PROTOCOL.md` pointers; `registry/boot_basis_hashes.json` re-attested | conservation reader: CONSERVATION-READ.md (v1: 20 defects; v2 diff: 3; all dispositioned below and fixed in v3; no further read by this reader, per the bounded-review rule); DAEDALUS reads intent | DRAFT v3: CHARTER-DRAFT.md |
| 8 | H WQ-840 | none | PROME's row 840 already carries the hold note | none | HELD until cut-over |

Items C and G both edit the charter. They are drafted as ONE new charter text (CHARTER-DRAFT.md) and land as two commits, C then G, so each can be reverted alone.

## Item A withdrawn (WALTER, 12:56 ET Sat 12/05, after the conservation read)

Will approved item A at 12:39 ET. WALTER is not landing it. Leaving the boot as it is changes no rule, so it needs no new approval; Will has been told in WALTER's window and can overrule.

| # | Why | Basis |
|---|---|---|
| 1 | **The triggers fire every day, so nothing is saved; the reads only move later.** On all 12 days with cards from 11/22 to 12/05 there was at least one Iran-cluster card (41 in all) and at least one doorbell-log row, and every day with cards has recipient lines. Every "read at use" file would have been read on every one of those days | BOARD cards by date and cluster; `registry/DOORBELL_LOG.tsv`. Counted by day, not by session: a second boot on the same day might not have hit every trigger |
| 2 | **Later is a worse moment.** Today the first Iran card was an IMMEDIATE (the Gulf card); item A would have put the 23 KB anchor read, the routing reads and the in-flight read in front of it | this session |
| 3 | **Deferring the fired logs is unsafe.** A line that fired, whose price has since moved more than 5% back but whose registered exit is not met, would be reported un-fired; that is the 8/20 REG-T-02 error | CONSERVATION-READ.md defect 5; THRESHOLD_SCAN state rule |
| 4 | **Deferring the in-flight view drops the boot readiness report** (fleet states, the oldest unread ACTION's age), which is WALTER's own domain | defect 9 |
| 5 | **The routing table is a filter input, not only a routing input.** FILTER_SPEC's Boot Context reads it to know the watched domains before any kill decision | defect 2; FILTER_SPEC lines 13 to 24 |

What was right in item A and survives elsewhere: the one phantom boot read (the companion, 21,889 B) is settled by WILL_QUEUE row 850; the honest boot total is 21 files, 373,208 B. The real way to make the boot lighter is the option the proposal already set aside as a later build: the scan tool reads the four threshold registries and their fired logs (about 115 KB) and prints only the rows it can test. That needs owner agreement on column names and is not proposed now.

DAEDALUS's conditions A1 to A4 fall with the item. Its A3 ("state the expected saving as it is") was the warning; WALTER did not follow it to the end until the conservation read.

## Conservation read of charter draft v1: disposition of the 20 defects

| Defects | Disposition in draft v2 |
|---|---|
| 1, 2, 5, 8, 9, 10, 12, 14, 16, 17 | Gone with item A: every boot read and step is back where the charter in force has it; the "reads at the moment of use" section is deleted |
| 3 | Fixed: the core is everything the section "Runtime and boot receipt" requires plus every boot step, except 7h and 8 |
| 4 | Second fix failed the re-read (a LIGHT closeout defers registry work, and Rule 4 says "at boot"). Third version: step 8 stays an ordinary boot step and step 13 reads as in force. The approved item C text put step 8 outside the core on the premise that "the charter defers [it] to closeout"; the charter does not, so that half of C1 is not implemented. A boot that skips step 8 is PARTIAL, DEFERRED BY CHOICE |
| 6 | Fixed: "transfer to special servicing", "a sale or discounted payoff below the loan balance" |
| 7 | Fixed: PROME's ACTION handoff is fail-safe only, because PROME's own scanner rejects a card that puts PROME on the ACTION line (BOARD_CONSUMPTION_SPEC §3.5.8(a), read at line 568) |
| 11 | Fixed: "other desk-relative file references resolve under AGENTS/WALTER" restored |
| 13 | Fixed: the aggregate wording is the approved one, nothing added |
| 15 | Gone with item A (Rule 4 and 12(a) restored) |
| 18 | Fixed: "BOARD/today" kept as written |
| 19 | Fixed: step 10 row says no date and no successor are named in the charter |
| 20 | Fixed: the sentence no longer assigns one meaning to each tool |
| v2-1, v2-2 | Fixed in v3 by dropping the step 8 deferral (see row 4) |
| v2-3 | Fixed in v3: the verdict no longer uses "core"; it states the rule and the one 7h exception |

## Draft wording, not in force

**Item D, for SIGNAL_FORMAT_SPEC § Precedence Levels (added under the table):**

> A card is PRIORITY only if at least one of these is true, and the dispatch note says which: (1) it names a position held in the position mirror; (2) it bears on a line, gate or prediction an owner has registered, named by its ID; (3) it is a new kind of event for which no owner has a line, and the note names the owner state it could change. A card that meets none of the three is ROUTINE. FLASH and IMMEDIATE are unchanged. A Will-originated item is still never killed on Novelty; this test sets its precedence, not whether it is carded.

**Item C, for the charter boot paragraph:** the wording is in CHARTER-DRAFT.md § Boot verdict. Everything the section "Runtime and boot receipt" requires and every boot step must run for COMPLETE. One exception: step 7h when its token needs Will's browser (reported under WAITING ON WILL, not PARTIAL by itself).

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

Declared boot-read bytes · share of boots COMPLETE · cards a day by precedence, with the leg that admitted each PRIORITY card · hours from feed time to card for IMMEDIATE cards. (Four numbers; "bytes read before the first card" fell with item A.)
