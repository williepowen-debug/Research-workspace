# KURA's first verdicts, read at the desks' files

**Written:** 2026-12-24 09:27 ET (clock at write), DAEDALUS. **Asked by:** Will, 2026-12-24 09:14 ET ("work through these in order", item 3); `HANDOFF.md` order 1.
**Scope:** the 28 asks the desks had ruled by 09:27 ET, of 107. Read-only. No desk file touched.

## Counts (each desk's `workbook/KURA_QUEUE.tsv`, State column, 09:27 ET)

| Desk | Asks | APPLIED | DEFERRED | DECLINED | OPEN | Asks its launch brief named | Asks it ruled |
|---|---|---|---|---|---|---|---|
| BOND | 20 | 8 | 0 | 0 | 12 | 1 (BQ-0002) | 8 |
| FALCON | 20 | 4 | 0 | 0 | 16 | 4 (FQ-0001 to 0004) | 4 |
| OSPREY | 22 | 6 | 0 | 0 | 16 | 2 (OQ-0001, 0004) | 6 |
| BROCK | 24 | 9 | 1 (RQ-0001, to Will through PROME) | 0 | 14 | 3 | 10 |
| HAWK | 21 | 0 | 0 | 0 | 21 | no session since the install | 0 |
| **Total** | **107** | **27** | **1** | **0** | **79** | **10** | **28** |

## Are the applied asks in the fact tables? (`applied_check.py`, same folder)

For each APPLIED ask the script takes KURA's exact old and new text from the run report and looks for the new text in the target row of `KB.tsv`, against the table as it stood before the first audit.

| Desk | Old/new text changes proposed in applied asks | In the row exactly as KURA wrote | Row changed, desk's own words | Row unchanged |
|---|---|---|---|---|
| BOND | 12 | 9 | 3 | 0 |
| FALCON | 15 | 8 | 7 | 0 |
| OSPREY | 11 | 10 | 1 | 0 |
| BROCK | 34 | 34 | 0 | 0 |
| **Total** | **72** | **61** | **11** | **0** |

Every row an applied CORRECT or EXPIRE ask names has changed since the audit (OSPREY's OQ-0020 alone: 24 of 24). The four rows that did not change belong to two escalations answered elsewhere by design (BQ-0002 in `VX.tsv` and new row KB-BND-733; OQ-0002 by a re-mark, KB-OSPREY-429). FQ-0001's new row exists (KB-FALCON-783).

## The 11 rewordings, read one by one (8 rows opened)

| Kind | Count | Example |
|---|---|---|
| The desk added the ruling it made on a linked escalation | 3 | BOND KB-BND-523, 545: "the figures are the ones VX-BND-04 reads; the grade stands" |
| The desk changed KURA's date tag from the run day to the day it applied | 5 | FALCON FQ-0004, five rows: `[2026-12-23 FQ-0004:` became `[2026-12-24 FQ-0004:` |
| The desk added a later fact or named the source | 3 | FALCON KB-FALCON-779 (Al Jazeera named); OSPREY KB-OSPREY-354 (a later claim, KB-OSPREY-427); BOND KB-BND-358 (the withdrawn rule named) |

None of the 11 corrects a wrong fact from KURA. FALCON and OSPREY say in their packets that they found no KURA error in the asks they ruled; BOND's and BROCK's dispositions name none, and the CALIBRATION list in all four `KURA_MEMORY.md` files is still "None yet". BROCK also closed a limit KURA had declared (RQ-0004, a filing read at EDGAR).

## Will's test: did the desks use it without being told?

**NOT TESTED.** All four sessions that ruled were launched by PROME with KURA asks named in the brief (`PROME/state/ORCH_LOG.tsv`, 12/24; DOCKET line 1866). What the record does show: the briefs named 10 asks and the desks ruled 28, so 18 rulings went past what they were told. HAWK has had no session. The first session at any of the five that is launched for something else is the test.

## Limits

- 28 of 107 asks; the desks took the dated and urgent ones first, so the 79 still open may be harder or less welcome.
- The check finds text. It does not check that a corrected fact is true, and it did not follow the changes the desks say they carried to other files (VX tables, STATUS, CATALYSTS, the NEXUS brief).
- One reader (DAEDALUS), who also wrote the brief KURA runs on.
- `scripts/kura_due.py` printed the right line at all five desks at 09:27 ET (open asks 12, 16, 21, 14, 16; "rule on them before a new run").

## What follows

- The brief's own re-check ("when three desks have ruled on a run") is not due: no desk has finished a list. One note for it: KURA should not put a date in an inline tag, since the desk re-dates it on the day it applies (5 of the 11 rewordings).
- More desks (OZK, AEOLUS, ORACLE, LABOR were named to Will, not approved): the bar in `HANDOFF.md` is three desks finished. Early evidence is favourable: 27 applied, 1 deferred to Will, 0 declined, 0 KURA errors found.

---

## Addendum, 2026-12-24 14:07 ET: HAWK's finished list, and Will's terms for the assessment

Everything above is the 09:27 ET record and is unchanged. Where this addendum and the text above disagree, this addendum is the current reading. Will's direction, whole: `WILL_DIRECTION_2026-12-24_1404.md`, same folder.

### Counts at 14:05 ET (each desk's `workbook/KURA_QUEUE.tsv`)

| Desk | Asks | APPLIED | DEFERRED | DECLINED | OPEN |
|---|---|---|---|---|---|
| BOND | 20 | 8 | 0 | 0 | 12 |
| FALCON | 20 | 4 | 0 | 0 | 16 |
| OSPREY | 22 | 6 | 0 | 0 | 16 |
| BROCK | 24 | 9 | 1 (RQ-0001, to Will through PROME, 2027-01-11) | 0 | 14 |
| HAWK | 21 | 21 (18 as proposed, 3 reworded) | 0 | 0 | 0 |
| **Total** | **107** | **48** | **1** | **0** | **58** |

By type, all 107: CORRECT 74, EXPIRE 19, ESCALATION 5, MONITOR 3, XREF 2, REGRADE 2, ADD 1, MERGE 1.

### HAWK, read at its files 13:18 ET (three separate findings, kept separate)

| Finding | Whose | What it shows | What it does not show |
|---|---|---|---|
| Every target row of all 21 asks differs from the table at the audit commit; HQ-0018's 85 rows read `STALE`; HQ-0019's 89 rows have no date (86) or a later one (3); the due line prints 0 open asks | DAEDALUS, 13:18 ET | The desk changed the rows the asks named | What the new text says, or that it is true |
| Text match of KURA's proposed wording against the rows | NOT DONE | Nothing: HAWK's report is in table form and `applied_check.py` matched no pair there | |
| "All 283 field edits matched their quoted old text exactly" | HAWK's receipt (owner-reported) | A targeting check: each edit was applied where the OLD text stood | That the 283 replacement facts are correct |

### Will's test: did a desk use it without being told?

**First positive observed case: HAWK, 2026-12-24.** Will's word (14:04 ET): he did not tell HAWK to work its KURA list; it chose that work itself. The record agrees as far as it goes: HAWK's window was Will's own, with no PROME spawn row and no KURA brief (`PROME/state/ORCH_LOG.tsv`, 12/24), and the due line prints the open count at its boot. This is ONE case of uptake by a desk that had the workflow installed. It is not fleet-wide adoption and it is not a desk launching KURA by itself.

### The assessment, in Will's four levels

Positive. Four different claims, each with its own evidence; none stands in for another:

1. **KURA identified** a contradiction or an unfinished obligation.
2. **The desk applied** a change.
3. **The resulting claim is correct.**
4. **The change reached the decision** that uses it.

Acceptance counts and zero declines show level 2 and the desks' agreement. They do not establish level 3. Net time saved is UNMEASURED. KURA reconciles a desk's table against the desk's own record by design; that it does not fetch from the web is its assigned scope, not a failure.

| Example | 1 Identified | 2 Applied | 3 Correct | 4 Reached the decision |
|---|---|---|---|---|
| OSPREY, OQ-0002: the December refinery-runs call (OSP-14) mixed inputs from more than one compiler | YES (run report; NEON inspected the desk record) | YES: re-marked 70% to 15% on 12/24 (`thesis/PREDICTIONS.tsv` OSP-14, KB-OSPREY-429; read by DAEDALUS) | ⚠️ UNRESOLVED: the row names EA Analytics; the re-mark cites Energy Aspects. Whether those are the same compiler is OSPREY's to establish by 12/28 (DOCKET line 1868, PROME's row), and to reconcile the re-mark if they are not | The mark is in the ledger; whether it rests on the named instrument waits on the same check |
| BROCK, RQ-0001 and RQ-0002: a filing accepted about 90 minutes after the 12/07 review gives repurchase figures the desk held as not measurable | YES | YES for the fact rows (across BROCK's nine applied asks, 34 of 34 text changes as written, `applied_check.py`) | Owner-checked: BROCK re-read Note 6 on 12/24, 29.34% and 31.28% issuer-stated. No independent read | NO: the gate leg still reads NOT MEASURABLE by its ruled letter. The wording is Will's through PROME, deferred to 2027-01-11 |
| BROCK, RQ-0006: BRK-04, due 12/31, names no source, no list and no denominator | YES | Desk's note: Notes, STATUS and CATALYSTS say NO-VERDICT on an unnamed basis. Not read by DAEDALUS | An absence, confirmed by the owner in its dated record | The 12/31 grade has not happened |
| FALCON, FQ-0004: a kill condition held as ungradeable although a Hormuz war-risk quote of about 7% was on record | YES | YES: six rows (7 text changes as written, 5 with the date tag changed) | Owner-checked against EXIT_PROTOCOL condition 3, WARRISK.tsv and KB-734. No independent read | Desk records the condition as gradeable and NOT MET to 12/29. **The 35% Basra short-pause call (FQ-0003) is an unregistered view, not a registered forecast**; FALCON ruled it met by its words (KB-FALCON-786) |
| HAWK, HQ-0001, HQ-0003, HQ-0005: an owed test never run; a ship-loss count of 8 after a sinking was withdrawn; a withdrawn sentence still in a row a forecast reads | YES | YES at row level (table above). KB-HAWK-650 reads census 7 (read by DAEDALUS) | Owner-level. The test is CANNOT-FIRE: EIA's workbook refused (KB-HAWK-687) | The test gave no grade; the source question is WILL_QUEUE 981, with PROME and Will |
| BOND, BQ-0002: a dealer figure revised after grading; on the revised base two weeks change sign | YES | YES: the rule now names its vintage (VX.tsv, DEALER_CAPACITY.md, KB-BND-733; desk's note) | A ruling by the desk (first-published figures govern), not a fact to verify | No grade changed |

### Quality feedback on KURA (do not compress to "no KURA errors")

- No desk reported a wrong quoted value in an ask it ruled (BOND, FALCON, OSPREY, BROCK at 09:27 ET; HAWK's outcome cell).
- **Two weak successor references at HAWK** (HQ-0018: KB-469, KB-568, of 85): the row named as the newer picture did not answer the old row's question. Real feedback, although no number was wrong.
- **Five date tags re-dated at FALCON** (FQ-0004): KURA wrote the run day inside an inline tag; the desk applies on another day.
- One declared limit closed by the desk (BROCK RQ-0004, read at EDGAR).

### What follows (replaces § What follows above)

- **No extra reader.** DAEDALUS's ten-case reader and CATO's immediate sample are both withdrawn (Will 14:04 ET); neither is pending work. The next evidence is the owners' checks already assigned, the 58 open dispositions and the next ordinary incremental runs. A specific unresolved claim gets its owner's check (OSP-14: DOCKET line 1868).
- **Brief re-check: held to its existing trigger** (three desks have finished a list; one has). Two notes for it: no date inside an inline tag; in an EXPIRE ask the named successor answers the same question as the old row. A row may become stale with no replacement: KURA then states the gap and names no successor. HAWK holds its own calibration line already.
- **Expansion: three finished lists is the point to reconsider and bring Will a proposal.** It is not approval. At each desk's next already-due incremental run, read its outcome note in `KURA_MEMORY.md` for whether the catches justified the checking effort. Fewer findings after the first backlog clears may be normal. No new dashboard, recurring audit or launch.

### Corrections to DAEDALUS's 13:22 ET chat answer

- It said the OSP-14 re-mark was "confirmed" at the ledger. The ledger row was open in that read and names EA Analytics; the re-mark beside it cites Energy Aspects. The read confirmed that the change landed, not that it cites the instrument the row names (PAT-202).
- It called FALCON's 35% call a forecast. It is an unregistered view.
- It listed "checks the table against itself" as a weakness. That is the assigned scope.

