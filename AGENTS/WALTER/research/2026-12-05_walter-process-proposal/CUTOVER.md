# WQ-849 cut-over worksheet (WALTER)

**Ruling:** Will, Sat 2026-12-05 12:39 ET, in WALTER's window, verbatim: "Okay approved go ahead in order". Shown to him immediately before: WQ-849, items A to H, WALTER's recommendation yes on A through G as amended (PROPOSAL.md at 589eb2b70d) and hold on H.

**WALTER's reading of the word (WALTER's interpretation, not Will's text):** A through G approved as amended; H approved as a hold on WQ-840; "in order" = item A first, then B through H. The approved proposal says in-force edits start Thu 12/10 (section 7), after the FOMC decision and the Nvidia filing deadline. WALTER keeps that date: drafts and tests are prepared now, nothing that changes boot, routing or a tool's behaviour lands before Thu 12/10 unless Will says to start sooner.

**State key:** DRAFT (text prepared here, not in force) · READY (draft read by its reader) · LANDED (commit named) · HELD.

| Order | Item | Owning file, edited first | Dependents, edited after | Reader before it lands | State |
|---|---|---|---|---|---|
| 1 | A core boot | none | none | n/a | **WITHDRAWN by WALTER 12/05** (section "Item A withdrawn" below). Boot reads stay as they are; PROME's READS.tsv re-attestation for item A is not needed |
| 2 | B byte total | none (a number reported at closeout) | LAST_COMPLETION closeout receipt carries the declared boot-read total for the trial | none | **IN FORCE from the 12/10 closeout** (cut-over Thu 12/10, C commit 27500232ab 10:47:30 ET; Will "ok approved go in order" 10:44 ET): the closeout receipt carries the declared boot-read total |
| 3 | C verdict | `AGENTS/WALTER/CLAUDE.md` § Runtime and boot receipt, steps 8 and 13 | `design/BOOT_PROTOCOL.md`; boot receipts use the three labels | conservation reader (v1: 20 defects; v2 diff: 3; all fixed in v3) | **LANDED 12/10** (charter § Runtime and boot receipt, boot verdict sentence only; commit named in the C commit message; G still DRAFT v3) |
| 4 | D precedence | `design/SIGNAL_FORMAT_SPEC.md` § Precedence Levels (owner per SPEC_OWNERSHIP) | `design/ROUTING_TABLE.md`, `design/SIGNAL_PROCESSING_CHECKLIST.md`; one BOARD notice at cut-over; version bumps so `version_drift_check.py` passes | DAEDALUS, diff only | **LANDED 12/10** f107c8a8aa (DAEDALUS read: D1 companion bumps and D2 CYBER clause fixed; no second read). BOARD notice: a row on the next small-items card. Trial: each PRIORITY card names its leg in the dispatch note |
| 5 | E small-items slices | `design/BOARD_CONSUMPTION_SPEC.md` (handoff content) | `tools/dispatch_card.py` and `tools/test_dispatch_card.py`; charter Rule 10 pointer if its wording changes | DAEDALUS, diff only; tests listed below must pass | **LANDED 12/10** 909bf3ef62 (DAEDALUS: PASS; E1 CRLF, E2 broken table, E3 wording fixed; tests E1 to E11) |
| 6 | F tools | `tools/phone_scan.py` and its test, by `git mv` to `AGENTS/WALTER/archive/` | charter step 7e(f) line stays as its tombstone; doctor's tool inventory if it lists the file | none | **LANDED 12/10**: `git mv` to `archive/2026-12-10_retired-tools/phone_scan.py` (no test file existed; READS basis row already removed by PROME 10/31; doctor does not list it) |
| 6b | F, the step-7 decision | charter step 7 (signal companions) and `tools/signal_read_check.py` | PROME's READS.tsv rows 192 to 195, and REGINALD's rows 498 and 499; `scripts/read_cap_check.py` (DAEDALUS) | RULED A by Will 12/05 13:01 ET (row 850) | correction DONE; boot clause out of the charter 12/05 14:33 ET; archive DONE 12/05 14:33 ET (section below, row 3b; this cell read HELD until 2026-12-11, stale) |
| 7 | G charter rewrite | `AGENTS/WALTER/CLAUDE.md` | `design/BOOT_PROTOCOL.md` pointers; `registry/boot_basis_hashes.json` re-attested | conservation reader: CONSERVATION-READ.md (v1: 20 defects; v2 diff: 3; all dispositioned below and fixed in v3; no further read by this reader, per the bounded-review rule); DAEDALUS reads intent | **LANDED 12/21** on Will's go (13:36 ET, research/2026-12-21_charter-rewrite/RULING.md): rebuilt as v4 from the charter at 332ab15cc7 (v3 was stale: no step 7k); fresh independent read 13 defects, all fixed, follow-up read of the fix diff found 1 leftover, fixed (research/2026-12-21_charter-rewrite/CONSERVATION-READ-v4.md); the one-row-per-batch sentence was NOT installed (it went beyond WQ-684 A; the form is Will's choice); install commit named in its message; receipt research/2026-12-21_charter-rewrite/RECEIPT.md |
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

## F, the step-7 decision: RULED A by Will, Sat 2026-12-05 13:01 ET (WILL_QUEUE row 850)

Will's word, pasted in WALTER's window, verbatim:

> A, done this way.
> 1. WALTER writes the warning onto the Florida card itself, in plain words: the five-bank all-clear contradicts the card's own paragraphs (two banks at 9 and 11 basis points, but BankUnited about 37 and Amerant 0.45%); source coverage is incomplete despite the "verified" label.
> 2. It does that through its correction form, not a free-text pointer line, so the correction reaches the desks that received the card in June. The mechanics are WALTER's.
> 3. The summary is archived, not deleted. The boot step and checker retire.

| Step | State | Record |
|---|---|---|
| 1 and 2 | DONE 12/05, before the ruling arrived, as WALTER's own correction duty | `SIG-W-20261205-005` (correction-class, WEAKEN two claims; ACTION REGINALD, CORAL; INFO CARL, SHADE, MARCO, RED, PROME), banner on 008, INDEX back-marker, R1 row COR-20261205-05; commit da022adb69, local |
| 3a, the boot step retires | **LANDED 12/05 14:33 ET**: the companion clause is out of step 7 of the charter in force (a one-clause edit covered by the row 850 ruling; done today, not on 12/10, so the four-desk chain closed the same day and the charter never names a missing tool) | this commit |
| 3b, the checker and summary are archived | **DONE 12/05 14:33 ET**, after Will's "851 Yes" (14:26 ET, DAEDALUS's window), DAEDALUS's install (eaaf9cc156) and removal of the old code (a3b7f8e844), and PROME's row edit (db72f6dfe1). Checker, test, bindings and companion are at `archive/2026-12-05_signal-companion/`; a pointer stub is at the companion's old path; BOOT_PROTOCOL §7 rewritten; `boot_basis_check.py` now skips BASIS rows retired by mode; basis hashes re-bound. Open: PROME retires READS rows 192 to 195 and rewrites row 185's note (until then `read_cap_check --agent WALTER` shows 1 manifest defect and `boot_basis_check` a set mismatch on the two archived paths) | this commit; the hold described below is history |

**Why 3b is held.** `scripts/read_cap_check.py` (DAEDALUS's) imports `AGENTS/WALTER/tools/signal_read_check.py` to validate a MEMBER EXCEPTION on REGINALD's read-list row (`PROME/registry/READS.tsv` row 498, with the companion declared at row 499; PROME registrar 10/22, DOCKET L889). REGINALD's boot rule covers every BOARD card as a class, the June card is the one member over the 32,550 B budget, and the exception lets REGINALD's read-cap check pass by counting the 21,889 B companion in its place. REGINALD wrote on 11/17 that the card was dispositioned 6/19 and never re-enters its selection, so the exception serves the check, not a real read. Archive the checker or the companion and REGINALD's read-cap check fails for good (the import fails, the script keeps the original, 124% of budget, rc 1).

**Side effect of the banner, found the same way.** The banner changed the card's bytes (39,509 B to 40,323 B), so the exception is invalid as of da022adb69 and REGINALD's read-cap check returns rc 1 today. Remedy in hand: a bounded independent re-review of the companion against the bannered card (Sonnet reader, `research/2026-12-05_walter-boot/companion-review-SIG-W-20260619-008.md`), then WALTER re-binds the hashes. This is the same renewal WALTER did on 11/17 at REGINALD's request; it keeps REGINALD green whatever happens to 3b.

**What ends the hold (DAEDALUS's answer, packet 94cc3b872d, 13:20 ET 12/05).** DAEDALUS has built and tested a declared exclusion on the reader's row (`MEMBER EXCLUDED`), package `AGENTS/DAEDALUS/builds/readcap_member_excluded_2026-12-05/RESULT.md`. It is NOT installed: it changes a shared check and waits on Will's word in DAEDALUS's window (asked 13:09 ET). Order once he says yes:

| Step | Owner | Gate |
|---|---|---|
| 1 | DAEDALUS installs the patch in `scripts/read_cap_check.py` | Will's yes |
| 2 | PROME rewrites READS row 498 and deletes row 499, on REGINALD's attestation | step 1 |
| 3 | WALTER archives the checker, its test, the bindings and the summary by `git mv`, and sends DAEDALUS a doorbell with the commit hash | `grep -c "MEMBER EXCEPTION" PROME/registry/READS.tsv` prints 0 |
| 4 | DAEDALUS removes the old exception code and its test the same hour (that test fails between steps 3 and 4; expected) | step 3 |

Until step 2 exists, WALTER keeps all three files in place and the binding valid. If Will says no, the hold continues. PROME then drops WALTER's rows 192 to 195.

**Archive checklist for step 3 (WALTER's own files and the two dependents PROME found by search, 13:24 ET 12/05; DAEDALUS's fix is WILL_QUEUE row 851):**

| # | What | How |
|---|---|---|
| 1 | `tools/signal_read_check.py`, `tools/test_signal_read_check.py`, `registry/signal_read_companions.json`, `reading/SIG-W-20260619-008.md` | `git mv` to `AGENTS/WALTER/archive/2026-12-xx_signal-companion/`; run `tools/archive_pair_check.py` on the staged moves |
| 2 | The correction card `SIG-W-20261205-005` cites the companion at `AGENTS/WALTER/reading/SIG-W-20260619-008.md` in its `source` line, and the card is routed and not edited | leave a short stub file at that old path: one sentence saying the reading aid was archived on that date under WILL_QUEUE row 850, and the archive path. The stub is not a companion and binds nothing |
| 3 | `registry/boot_basis_hashes.json` lists the checker and the bindings file | remove both entries in the same commit as PROME's removal of BASIS rows 194 and 195, or `boot_basis_check.py` reports a set mismatch; coordinate the two commits by packet |
| 4 | PROME's READS row 185 (WALTER's BOARD fallback row) names `signal_read_check` in its note | send PROME the step-7 wording at archive time: "For each selected signal read the original's front matter and headings and its complete load-bearing claims, evidence, caveats, corrections and actions; a short body is read whole if the budget allows." |
| 5 | Charter step 7 in force still says to run the checker | the charter commit (items C, F, G) must land before or with the archive; if the archive comes first, step 7 names a missing tool. Order: charter commit, then archive |
| 6 | `design/BOOT_PROTOCOL.md` § 7 (selected signal reading companions) | replace with a dated retirement note pointing at the archive and at this worksheet |
| 7 | Doorbell to DAEDALUS with the archive commit hash | so its step 4 lands the same hour |

**WALTER's earlier statements that were wrong:** "it serves one card and only WALTER's boot step reaches it" (CUTOVER, the row-850 packet, and to Will). It also keeps REGINALD's read-cap check passing. PROME's second look missed it too.

## Trial (two weeks from cut-over), reported at each closeout

Declared boot-read bytes · share of boots COMPLETE · cards a day by precedence, with the leg that admitted each PRIORITY card · hours from feed time to card for IMMEDIATE cards. (Four numbers; "bytes read before the first card" fell with item A.)
