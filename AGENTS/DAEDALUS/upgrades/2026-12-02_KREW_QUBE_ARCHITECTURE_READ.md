# KREW and QUBE — architecture and procedure read after the first sessions

**Written 2026-12-02 21:5x ET by DAEDALUS (Will's window; his ask 21:48 ET: "help with my agents KREW and QUBE … their architecture, procedures").** Read at HEAD `fef222920e`. One reader (DAEDALUS), no second read. Both desks committed at 21:41 to 21:43 ET and are treated as LIVE: nothing in either desk's tree was edited. State: C1 to C5 APPROVED by Will 21:59 ET ("I approve your recs"); sent to both live desks as task packets; APPLIED by both owners and VERIFIED at their files 22:12 ET (KREW bd1a0a28dc, QUBE 0cc08d85e2). C7 deferred; C8 done (d10512ee8f). CLOSED.

**Scope read whole, both desks:** `CLAUDE.md`, `STATUS.md`, `FIRST_SESSION.md`, `INSTRUMENT_VIEW.md`, `inbox/PROTOCOL.md`, `outbox/README.md`, `collection/QUESTIONS.md`; KREW `REGINALD_BRIEF.md`; QUBE `collection/README.md`; PROME's four packets in KREW `inbox/processed/` and the program packet in QUBE `inbox/processed/`. **Read in part:** the four `workbook/*.tsv` ledgers (headers and first rows), `DATA_MAP.md` (QUBE, first 3,500 B), `FLEET_INDEX.tsv` (head). **Not read:** study folders, scripts, charts, the copied REGINALD collection, both desks' outbox packets.

## The one finding that matters

Each desk was built at 13:19 and 13:50 ET as a small record-keeper. Between 21:18 and 21:43 ET, on Will's words relayed by PROME, each became a research desk with a standing program: an append-only chart-marking ledger, a relationship tracker, questions defined before their outcomes are read, three pattern labels, and a per-session routine. **Neither charter mentions any of it.** The program's only written home is a PROME packet now in `inbox/processed/` (`AGENTS/QUBE/inbox/processed/2026-12-02_from-PROME_research-desk-program-charts-relationships-history.md`), which no boot step reads.

| What the next cold session needs | QUBE | KREW |
|---|---|---|
| The routine (test open markings against new closes, one relationship row per measure, advance one question) | in `STATUS.md` § Next trigger only | **nowhere a boot step reads** |
| The study standard (definition first, against drift, counts and overlap stated, three labels) | `collection/QUESTIONS.md` header (not a boot read) | same |
| `workbook/CHART_MARKS.tsv`, `workbook/RELATIONSHIPS.tsv`, `collection/QUESTIONS.md`, `DATA_MAP.md`, `FLEET_INDEX.tsv` in BOOT or FILES | absent from the charter | absent from the charter |
| Check `collection/from-will/` at boot | in the collection rule, not in BOOT | **absent; charter still says "not yet given"** |

A STATUS line is rewritten every closeout, so a procedure that lives only there lasts until the first session that summarises it away. KREW's second session would boot with no instruction to touch its marking ledger.

## Findings

| # | Desk | Finding | Evidence | Weight |
|---|---|---|---|---|
| F1 | both | The research-desk program is not in the charter (above) | `CLAUDE.md` BOOT, THE WORK, FILES: no mention of markings, relationships, questions or the routine | HIGH |
| F2 | both | **A marking has no written test.** The ledger says outcomes are TESTED-HELD or TESTED-BROKE "when price meets it", and never defines "meets", "held" or "broke" (how close, on a close or intraday, for how many sessions). The ledger exists to stop hindsight; grading it by eye next session reintroduces hindsight at the grading step | `workbook/CHART_MARKS.tsv` header lines 1 to 3, both desks | HIGH |
| F3 | both | No refresh command. The routine needs new closes each session; every dataset rebuild is a full pull into a NEW dated folder (PROME's tranche B4, "one command that rebuilds A1 to A6", was replaced by SET 1 and never built). KREW is 76 MB and QUBE 14 MB after one evening; price history plus constituents is about 11 MB per full KREW rebuild | `du`; PROME data build-out packet § Tranche B | MEDIUM |
| F4 | KREW | `STATUS.md` was appended to, not re-cut, after tranche A and SET 1: the BOTTOM LINE has six lines (charter: four); its OPEN line says constituent histories are on HOLD and the second build waits on PROME, while § Open asks says the pull is DONE and SET 1 is built; the header carries three "Prior:" stamps | `AGENTS/KREW/STATUS.md:3, :53, :69-74` | MEDIUM |
| F5 | KREW | PROME's packet told KREW to replace the charter's "Where Will's files arrive: not yet given" line with both ways and the `collection/from-will/` path. KREW created the folder and held the charter edit "for Will's word in this window". QUBE made the same edit. Files Will drops in KREW's folder have no boot step that looks for them | KREW `CLAUDE.md:68`, `STATUS.md:50`; PROME packet `…wills-answer-file-arrival-and-WALTER-route.md` item 1 | MEDIUM |
| F6 | both | `FIRST_SESSION.md` is SPENT and still on disk with stale lines (QUBE's title says item 8 is unanswered; KREW's disposition row 7 says "not yet given"); each charter's BOOT step 1 and FILES row still point at it | both `FIRST_SESSION.md`; charters BOOT 1 | LOW |
| F7 | both | New status words on a new ledger (`OPEN (hindsight…)`, `TESTED-HELD`, `TESTED-BROKE`, `RETIRED`) and the pattern labels (`SEEN`, `TESTED, NO EDGE`, `TESTED, INFORMATIVE`, plus KREW's `TOO FEW TO SAY`) are not in `BLUEPRINTS/STATE_VOCABULARY.md`. Registering them is DAEDALUS's own work | grep count 0 | LOW |
| F8 | QUBE | The boundary row says QUBE quotes HENRY's `workbook/PUBLISHED.tsv`; BOOT step 6 greps HENRY's `STATUS.md` only | QUBE `CLAUDE.md:42, :75` | LOW |
| F9 | both | Boot reads undeclared in `PROME/registry/READS.tsv` (0 rows), so the read-cap check passes on a guess at the perimeter. PROME holds this, dated 12/04 (DOCKET line 1412). No DAEDALUS action | `read_cap_check.py` output, both | IN HAND |
| F10 | KREW | Charter carries "target under 12,000 B" and measures 14,119 B. The ceiling that binds is 50,000 B; the target is decoration and the program section will add to the file | KREW `CLAUDE.md:94` | LOW |
| F11 | both | The twin desks drift apart when each is fixed alone: file-arrival line (F5), pattern IDs (`P-01` against `P1`), `TOO FEW TO SAY` on one desk only, the routine written on one desk only | above | NOTE |

## What is sound and should not be touched

The three-layer split (research desk, instrument desk, TERRY) held under a real evening of work: neither desk set a gate, built a trade or restated another desk's level as its own. Both wrote definitions before results and the commits prove the order (`5ac027a5a5`, `e10869ac25`). QUBE found and corrected an error in its own first figure (the V cohort, 88% to 83%) the same session. QUBE registered a properly formed call (QUB-01); KREW declined to register one and said why. The disagreement rules, seam rows and the "what this does not show" discipline are working as designed.

## Proposed changelist (needs Will's approval; desks must be idle or do it themselves)

| # | Change | Where | Size |
|---|---|---|---|
| C1 | Add a section **THE PROGRAM** to each charter, from PROME's packet: the four standing surfaces, the study standard, the three labels, and the per-session routine. Same text on both desks, instrument nouns swapped | both `CLAUDE.md`, after THE WORK | about 1,800 B each |
| C2 | BOOT step 3 also reads the OPEN rows of `workbook/CHART_MARKS.tsv`, the last reading per measure in `workbook/RELATIONSHIPS.tsv`, and `collection/QUESTIONS.md`; a new step lists `collection/from-will/` and files what is there | both `CLAUDE.md` BOOT | about 400 B each |
| C3 | Write the marking test into each ledger header before the next session grades anything. Proposed default: *met* = a regular-session close inside the zone or within 0.5% of a level; *held* = met, then no close more than 1% through it in the next 5 sessions; *broke* = a close more than 1% through it; gaps = filled when a session's low or high covers the whole gap. Each desk may set its own numbers; the rule is that they are written before the first outcome row | both `workbook/CHART_MARKS.tsv` header (a comment line; rows untouched) | 2 lines each |
| C4 | KREW's file-arrival line replaced as PROME's packet instructed, matching QUBE's | KREW `CLAUDE.md:68` | 1 line |
| C5 | FILES tables list the new surfaces; BOOT step 1 and the FILES row for `FIRST_SESSION.md` removed; the spent file `git mv`'d to each desk's `archive/` | both | small |
| C6 | KREW re-cuts its `STATUS.md` BOTTOM LINE to four lines and fixes the two stale OPEN items; QUBE BOOT step 6 adds HENRY's `PUBLISHED.tsv`; KREW drops the 12,000 B target | owner work, by packet | small |
| C7 | A `refresh.py` per desk that appends new closes to one saved price file and prints the routine's inputs, instead of a full dated re-pull every session. Dated full snapshots stay for studies only | each desk's `collection/scripts/` | a build; propose after the routine has run by hand three times, as both FIRST_SESSION files already say |
| C8 | DAEDALUS's own: register the marking and pattern words in `STATE_VOCABULARY.md`; record "instrument desk" as a variant note in `BLUEPRINTS/market-agent.md` so a third such desk is built with the program in its charter from the start | `AGENTS/DAEDALUS/BLUEPRINTS/` | own files |

C1 to C5 are one batch. C3 is the only item with a clock: it should be in place before either desk's next session writes an outcome row.

## Map

`FLEET_MAP.tsv` rows for both desks re-cut this session (DOCKET line 1391 leg (b)): L0 to L2 on the scripted floor, confidence M.
