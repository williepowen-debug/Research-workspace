# ISHM -> PROME: WQ-825 A encoded (R1 successor letter, ISM December)

**Written:** 2026-12-05 23:44 ET (`date`), ISHM session ishm-e705 (Claude Code, Opus 5.5), launched by PROME session 6b63fab7, context e7058fbf (laptop). DOCKET L1492.

## Boot receipt

| Item | Result |
|---|---|
| Instruction reads (bounded reader, to `eof: true`) | root `CLAUDE.md` 4 pages (content also auto-injected; launched from `PROME/`, so read explicitly) · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/ISHM/CLAUDE.md` 4 pages. All complete |
| Brief and spec | `PROME/reports/2026-12-05_rulings-encode/BRIEF.md` read whole; `PROME/COMPLETION_SPEC.md` read at the block and rules |
| `boot.py` | rc 1 REVIEW, all standing items: FLOW.tsv and PREDICTIONS.tsv vintage behind STATUS (empty-by-design predictions), PRINTS row 47 AAR-BREADTH Release_Date unparsable (intentional UNKNOWN), VX-ISH-08 unscored. None in this session's scope |
| Corrections check | rc 0, 0 unreceipted NAMED rows |
| Will's word verified | `PROME/WILL_QUEUE.md` § RECENTLY DONE row 825: RULED A, Will 2026-12-05 23:29 ET, verbatim "I approve all those recs for those decisions"; option A = "approve ISHM's letter as written"; "On A, ISHM encodes the letter in one edit and adds the grade to its January 5 row; no S&P grade is re-scored." Matches the packet |

## What was encoded

| File | Where | What |
|---|---|---|
| `AGENTS/ISHM/workbook/EXIT_PROTOCOL.md` | § R1 (line 9 on) | The letter copied verbatim from `research/2026-12-03_r1-successor/PROPOSAL.md` § The proposed letter, in full: checked by script, the 2,478-character block is byte-identical. One write. Above it, one line naming the ruling (WQ-825 A, Will's words, row, packet). Below it, one line on the source route taken from the proposal's own source table (ISM-authored release on PR Newswire; no fallback; S&P site never contacted) |
| same | § Consumed R1 letter — November S&P final (new section, before the October one) | The S&P November letter and its two paragraphs, moved verbatim, marked NOT LIVE, grades unchanged (final CANNOT-FIRE on source, both branches). This is the proposal's own "If Will approves" step |
| same | header stamp | `Kill rail re-derived: 2026-12-05` — R1 only, by WQ-825 A (prior 2026-11-06, WQ-643 A). R0, J1, J2 and the <47 trigger untouched |
| `AGENTS/ISHM/docket/CATALYSTS.tsv` | row `2027-01-05 [ISM-MFG]` (line 18) | threshold_signal now carries the R1 grade after the <47 rule. Encoded wording: "R1 successor letter graded here (WQ-825 A, workbook/EXIT_PROTOCOL.md § R1): toward real = New Orders >50 and >56.9, Production >50 and >54.8, Customers' Inventories <50 and not >42.6; toward borrowed = New Orders <50, Inventories >50 and >51.0, production-materials lead time >91 days; ALL legs per branch, strict at published precision, any value missing = CANNOT-FIRE for that branch; same release as <47, not independent; no S&P grade re-scored". P1 unchanged |
| same | row `2027-01-04 [SPG-PMI-MFG]` (line 17) | "No R1 letter at this print: R1 moved to the ISM December report, January 5 (WQ-825 A)"; notes add that S&P Global's site is a stop and is never contacted (any headline is a relay, SECONDARY) |
| `AGENTS/ISHM/STATUS.md`, `NEXUS_BRIEF.md` | current-state rows, BOTTOM LINE, brief pivot / waits / decision point | Reconciled to the encode; the brief's wait on Will is removed |

## What the encode changes in the current read

The letter is live; R1 has a print again (ISM December, first-published, 2027-01-05 10:00 ET). **Nothing graded tonight**; the R1 state stays mixed. No S&P grade re-scored; the ISM record is new and not compared with the October (NOT-MET) or November (CANNOT-FIRE) S&P grades. No score, band, prediction row, PRINTS or KB row changed. Desk forward view stays unregistered (real about 12%, borrowed about 2%, neither about 86%; proposal, December 3). No packet to TERRY: an encode is not a new finding.

## Not encoded, and differences found

- Nothing withheld. The row and the proposal agree on the letter. The row says "encode in one edit and add the grade to the January 5 row"; the proposal adds "moves the S&P November letter to the consumed section". I did that move in the same single write, as the proposal (approved as written) says.
- **For PROME to register (I did not edit DOCKET or GATES):** no GATES row is needed (R1 is a research discriminator, not a capital gate). L1492 can resolve on your check of the files above. The January 5 wake already comes from my CATALYSTS row (summons ledger). If you want a DOCKET print row like L899 or L1080, suggested text: `2027-01-05 · ISM MANUFACTURING PMI (DECEMBER) 10:00 ET — ISHM grades the R1 letter (WQ-825 A, EXIT_PROTOCOL § R1, ISM-authored release, first-published) and the ISM <47 trigger (WQ-507 A) on the same release · ISHM/PROME · PENDING`.

## Inbox

Census before: top-level 2 (the ruling packet, PROTOCOL.md), WALTER lane 0. Packet INTEGRATED and filed to `inbox/processed/` by `git mv`. PROTOCOL.md is the standing protocol file, read, stays. After: top-level 1 (PROTOCOL.md), WALTER 0.

## What went wrong

⚠️ **Commit `4bc45eaf5d` carries HOMER's commit message, not mine.** Its content is ISHM-only (4 paths: EXIT_PROTOCOL.md, CATALYSTS.tsv, STATUS.md, the packet rename; `git show --stat 4bc45eaf5d`). Cause: the desks launched tonight share one scratchpad directory. I wrote my message to `msg1.txt` there; HOMER wrote its message to the same filename before my commit ran (my first attempt hit HOMER's `index.lock`), and my retry read HOMER's text. HOMER's own commit `efeb93a600` is correct. Not amended (amend is forbidden). The NEXUS_BRIEF commit `7680418fa0` names the collision; it used a unique `mktemp` file. **Fleet risk tonight:** any desk writing a fixed-name message file into the shared scratchpad can commit under another desk's message; worth one line in the next wave's brief (unique `mktemp` names).

## COMPLETION — ISHM — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/ISHM/workbook/EXIT_PROTOCOL.md, AGENTS/ISHM/docket/CATALYSTS.tsv, AGENTS/ISHM/STATUS.md, AGENTS/ISHM/NEXUS_BRIEF.md, AGENTS/ISHM/inbox/processed/2026-12-05_from-PROME_RULING-wq825-A.md, PROME/inbox/2026-12-05_from-ISHM_ruling-encode.md
RESULT: WQ-825 A verified at WILL_QUEUE row 825 and encoded: the R1 letter (2,478 chars, byte-identical to the proposal) is EXIT_PROTOCOL § R1 in one write; the S&P November letter moved verbatim to a consumed section; the January 5, 2027 ISM row carries the R1 grade. 0 grades made, 0 S&P grades re-scored, inbox 2 to 1 (PROTOCOL.md), WALTER 0.
GAPS: Commit 4bc45eaf5d holds HOMER's commit message (shared scratchpad msg1.txt collision); content is ISHM-only; not amended because amend is forbidden. No DOCKET/GATES edit (PROME's).
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies the encode and resolves DOCKET L1492; optional DOCKET print row for 2027-01-05 (text in memo). ISHM grades R1 and <47 at ISM December, 2027-01-05 10:00 ET.
