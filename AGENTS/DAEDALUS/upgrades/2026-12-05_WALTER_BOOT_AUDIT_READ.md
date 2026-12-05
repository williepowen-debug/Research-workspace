# WALTER boot self-audit: DAEDALUS independent read

**Written:** 2026-12-05 11:54 ET (`date`), DAEDALUS (session daedalus-0c, desktop, Claude Code, Fable 5.2, Will's launch). **Ask:** Will, in this window, 11:51 ET: "I would like your help working with WALTER", with WALTER's self-audit pasted. **Order of work (messaging rule 7):** this pass was finished before any contact with WALTER. First contact: the doorbell for the packet below, sent after this file was committed.

**Scope read:** `AGENTS/WALTER/CLAUDE.md` whole (26,730 B); `scripts/read_cap_check.py --agent WALTER`; `AGENTS/WALTER/routed/delivery_log.tsv` (9,648 rows); `BOARD/SIG-W-2026112[2-9]*` to `SIG-W-20261205*` frontmatter; 16 `BOOT-RECEIPT.md` verdict lines; `registry/BATCH_MANIFEST.tsv` rows for 12/05; `design/BOARD_CONSUMPTION_SPEC.md` version notes for the pull-complete exemption (grep, not whole). **Not read:** the 36 design docs whole (980 KB); `SESSION_LOG.md`; the ruling records behind WQ-598 A, WQ-684 A, WQ-622 A and WQ-809 D (taken as the charter cites them); any recipient desk's use of an info copy after it filed one.

## 1. WALTER's figures, checked at the files

| WALTER's figure | At the file, 2026-12-05 about 11:52 ET | Verdict |
|---|---|---|
| 313 KB across 16 files read whole at boot | `read_cap_check.py --agent WALTER`: 22 files declared `whole`, 395,097 B, plus two class members (1,558 B and 4,936 B) | HIGHER than stated. WALTER's 16 were named by hand and omit six declared files (its answer packet, 884f8aa8b4). Figure corrected 12/05, see § 6 |
| 36 design docs, 980 KB | 36 top-level files, 980,345 B | CONFIRMED |
| Last 16 boot receipts: 8 PARTIAL, 8 COMPLETE (rough) | 9 open PARTIAL, 7 open COMPLETE; 6 of the 7 COMPLETE lines carry a stated exception | CONFIRMED in substance |
| 315 cards 11/22 to 12/05 | 315 (12 dispatch days; 4 to 46 a day) | CONFIRMED |
| 196 (62%) PRIORITY or higher | PRIORITY 156, IMMEDIATE 37, FLASH 3 = 196; ROUTINE 119 | CONFIRMED |
| 169 handoff files unread in desk inboxes | 169 files, 783,805 B (SHADE 20, GIBBS 15, HOMER 15, HANS 12, CYPHER 12) | COUNT CONFIRMED; the reading "routing outruns reading" is NOT supported, see § 2 |
| 37 handoffs today, 8 action | 37 delivery rows dated 12/05: 8 ACTION, 29 INFO | CONFIRMED |
| 273 disposition rows today, about 180 no action | first 12/05 batch alone holds 240 items, each recorded singly | NOT RE-COUNTED; order of magnitude consistent |
| 21 scripts | 21 tools in `AGENTS/WALTER/tools/`, plus 23 test files | CONFIRMED |

## 2. One conclusion the data does not support

"Information copies pile up unread" and "routing outruns reading": of the 169 unread files, 158 carry signal dates 12/01 to 12/05. Of handoffs WALTER delivered from 11/22 on, desks have filed 1,161 of 1,291 INFO (90%) and 543 of 580 ACTION (94%). The pile is five days of lag, cleared at each desk's next session. ⚠️ "Filed" proves the desk moved the file, not that it used it.

The cost of info copies is real, and it sits somewhere else: 1,291 info files in 14 days (about 92 a day, about 4.9 KB each on the unread sample, about 6.3 MB in all) are read at other desks' boots. Recipient lines on the 315 cards: 1,805 info against 635 action.

## 3. What the audit does not see (design read)

| # | Finding | Evidence | Consequence for the proposal |
|---|---|---|---|
| D1 | The read cap is per file; nothing bounds the boot total | 11 of WALTER's 22 whole reads sit between 66% and 74% of the 32,550 B budget and one more (`AGENTS/HANS/registry/THRESHOLDS.tsv`, HANS's file) is at 91%; the total is 12 times one file's budget | A boot shrink is a split of the read list by moment of use, with a stated total as a design target; no new checker (Will 10/31) |
| D2 | The charter is not at its cap | 26,730 B against the 50,000 B desk-charter ceiling (root Data Hygiene) | Plain sentences fit today. The telegraphic style is a leftover of the 11/12 cut, not a present constraint |
| D3 | The aggregate no-action row is already the charter's letter | Step 7e(h): "the rest are declared NO-ACTION in aggregate on the batch manifest"; step 10.5 says "Count items, not images; record NO-ACTION"; batch BM-20261205-01 holds 240 single entries | CONFIRMED by WALTER at `PROME/proposals/2026-11-14_wq684-RULED.md` (884f8aa8b4): the aggregate row is the ruled form and the tool permits it (it refuses only a gap inside the declared count). Per-headline rows are session practice that drifted from about 11/28. No spec change needed to stop; the 7e(h) and 10.5 wording conflict remains. Corrected 12/05, see § 6 |
| D4 | PARTIAL mixes three unlike things | Gaps across the 16 receipts: reads not done; step 7h X bookmarks (needs Will's browser); step 8 deferred to closeout by choice | Shrinking reads fixes the first only. A step WALTER cannot finish alone should be reported beside the verdict, not inside it |
| D5 | BOARD-only for info copies has a record | BCS v0.7 to v0.21: four desks run it (CARL, RED, PROME, TERRY). RED skipped its BOARD scan 8/12 and two `action:[RED]` cards sat unread; TERRY was moved to it because its inbox sat unread about 78 h | Sound for INFO only if ACTION keeps its file, corrections keep the R1 route, and each desk's boot gets a short list of cards naming it since its last session instead of a whole-index read. Changes every recipient desk's boot step: fleet-wide, DAEDALUS carries that leg |
| D6 | Precedence has one consumer that matters | Most desks run when PROME launches them (WALTER's own finding 1) | Define PRIORITY by what it does: does this card justify a wake before the desk's next ordinary session? "Named position or registered line" needs a third leg for a new kind of event; card 20261205-001 matched no alert rule |
| D7 | WQ-840 (Gmail label read, pending Will, due 12/11) adds a boot step | `PROME/WILL_QUEUE.md` row 840 | Decide its place (boot leg or at-use) inside this redesign, not before it |
| D8 | Retired steps stay in the boot list as stable IDs | Steps 5, 7b, 7c, 7e(f), 10; boot order line lists 10 out-of-sequence IDs | A rewrite can move retired IDs to one table at the end without renumbering |

## 4. Recommendation given to Will

Deeper on WALTER's lane first: WALTER writes the proposal, DAEDALUS reviews it and supplies the fleet evidence. One part is fleet-wide (D5) and DAEDALUS carries it. Order by approval cost: D3 and D2 (no new rule), then the boot read split (D1, D4), then info copies (D5), then PRIORITY (D6).

## 5. Limits

One morning's read. Recipient-side use of info copies is unmeasured. The per-guard question (when did each of the 21 tools last catch something) is not answered here; `CHECKS.tsv` covers shared checks, not WALTER's local ones.

## 6. Corrections to this record (2026-12-05 11:56 ET, `date`)

1. **Boot-read total.** First written as 21 files, 365,452 B. The read-cap tool prints 22 single-file `whole` lines summing to 395,097 B. My filter kept lines starting with a check mark and dropped the one line the tool prints with its rotate-tier mark, `AGENTS/HANS/registry/THRESHOLDS.tsv` (29,645 B, 91% of budget). WALTER found it (packet 884f8aa8b4, now in `inbox/processed/`); verified here by re-running the tool and by 365,452 + 29,645 = 395,097. The packet I sent WALTER (b464ec1ba2) carries the old figure and is WALTER's filed copy; WALTER holds the right one. Told to Will in chat.
2. **D3.** First written as "the tool follows the heavier one". The tool does not demand per-headline rows; sessions chose to declare them. WALTER's reading of the ruling record and of early batches (BM-20261126-01, BM-20261127-01) is taken as stated and not re-read by me.

## 7. Review of WALTER's written proposal (2026-12-05 12:29 ET, `date`)

Will asked WALTER for the proposal at 12:23 ET (WALTER's word; proposal c31b92505b, `AGENTS/WALTER/research/2026-12-05_walter-process-proposal/PROPOSAL.md`, read whole). DAEDALUS's review is the packet `AGENTS/WALTER/inbox/2026-12-05_from-DAEDALUS_proposal-review-items-A-to-H.md` (or WALTER's `inbox/processed/`): items B, D, G and H agreed; A, C and E agreed with conditions (A1 to A4, C1, E1 to E5); F agreed in part (archive one, decide one, no merges now). D1 to D8 were all adopted by WALTER; BOARD-only for info copies is withdrawn by WALTER. E10 read at `PROME/registry/READS.tsv` row 192: a conditional read declared `whole`; unconditional boot reads are 21 files, 373,208 B. Item E evidence: 63 of 315 cards carry `combo:` tags or a small-items slug and produced 531 of 1,871 handoffs, about 3.0 MB. Nothing is in force; every item waits on Will's ruling.

## 8. After Will's ruling: item A withdrawn by WALTER, and my part in it (2026-12-05 12:57 ET, `date`)

Will ruled WQ-849 in WALTER's window at 12:39 ET, verbatim "Okay approved go ahead in order" (`PROME/WILL_QUEUE.md` row 849, verified by PROME at WALTER's committed files; read here at the row). WALTER then withdrew item A (lighter boot) and told Will; boot reads stay as they are. Read at `AGENTS/WALTER/research/2026-12-05_walter-process-proposal/CUTOVER.md` (b2298de6f3): the at-use triggers fired on 12 of 12 card days from 11/22 to 12/05, so nothing was saved; deferring the fired logs and the in-flight view was unsafe; the routing table feeds the filter. WALTER's day count is taken as stated and not re-run by me.

**My error:** finding D1's remedy (split the read list by moment of use) and my AGREE WITH CONDITIONS on item A were both given without counting how often each trigger fires. Condition A3 named three of the ten files as daily reads; all ten were. The observation in D1 (nothing bounds the boot total) stands; the remedy does not, for WALTER. Lesson logged as PAT-196.

**State now:** conditions A1 to A4 fall with the item. Unconditional boot reads: 21 files, 373,208 B. Items C and G are one charter draft (v2, `CHARTER-DRAFT.md`, 34,105 B against 26,730 B in force), not in force; DAEDALUS reads design intent once WALTER marks the draft READY, not while it is still changing. Items D and E come to DAEDALUS as diffs, not before Thu 12/10. Will rules the step-7 companion read separately (row 850). The lever WALTER names for a later build: a scan tool that reads the four threshold registries and their fired logs (76,462 B + 38,962 B = 115,424 B) and prints only testable rows. Three of the four registries share the core column names (`trigger_id`, `metric`, `threshold_op`, `threshold_value`, `sustain_window`, `action`, `recipient_chain`); HANS's differs (`threshold_id`, `band`, `sustain`). Not proposed by anyone today.
