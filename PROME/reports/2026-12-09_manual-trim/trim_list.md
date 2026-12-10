# TRIM LIST — PROME/BOOT_MODULES.md · PROME/CLOSEOUT.md · PROME/CLOSEOUT_PROCEDURES.md

Drafted 2026-12-09. Read-only pass; no repository file was edited. Every OLD below was checked with `grep -cF` against its file and occurs exactly once. Byte figures come from `wc -c` (whole files) and from Python `len(...encode())` over the exact OLD string (spans). The "after" sizes come from applying every edit below in memory to the current bytes.

Grant classes: RETIRED · HISTORY · DUPLICATE · DOUBLE-RUN. Nothing below touches trades, spend, external sends, git safety, desk-spawn preflight, the spawn-closeout ask, skipped-control reporting, the inbox drain, decision-app cards or the levels page. Item 11 is next to the preflight sentence, and its flag says so.

Section reader note: `PROME/tools/boot_read.py --section "<heading>"` matches one heading's exact text, and the section runs to the next heading of the same or a higher level. No script or skill in `PROME/` (outside archive/inbox/proposals/reports) or `scripts/` passes `--section` with any heading proposed for removal (searched for `--section` and for each heading). The only machine-read pins on these files are in `PROME/tools/tests/test_closeout_simplification_WQ240.py` and `test_orch_log_wiring_L733.py`; where an item touches one of them, the item says so.

---

## A. PROME/BOOT_MODULES.md

**1.** FILE `PROME/BOOT_MODULES.md` · CLASS HISTORY
- OLD (whole line 1, 605 B), starting `# PROME/BOOT_MODULES.md — on-demand companions of `PROME/BOOT.md` (created 2026-10-16 16:1x ET, rotation M2–M5;` and ending `M8 rotation #4 (verdict rules · desk alerts · BOARD diff-scan · stale-agents source) 2026-11-11 — plan `PROME/proposals/2026-11-11_boot-rotation-4-PLAN.md`)`
- NEW `# PROME/BOOT_MODULES.md — on-demand companions of `PROME/BOOT.md``
- WHY: a stamp chain of creation and rotation dates and plan paths. Git log and the plans already hold it.
- STILL STANDS AT: states no rule.
- CITED BY: none. `PROME/registry/READS.tsv:111` (dated notes) uses "M6", which does not depend on this line.

**2.** FILE `PROME/BOOT_MODULES.md` · CLASS HISTORY
- OLD `Every section below is the BOOT.md text byte-identical at the move (crc32 per section in the commit body); it is maintained HERE from now on, never re-copied into BOOT.md.`
- NEW `Every section below is maintained HERE from now on, never re-copied into BOOT.md.`
- WHY: the "byte-identical at the move / crc32" clause records the move, and it is no longer true for Repeat boot and Runtime disclosure, which were edited after it. The maintenance rule is kept word for word.
- STILL STANDS AT: the NEW line keeps it.
- CITED BY: none.

**3.** FILE `PROME/BOOT_MODULES.md` (§ Repeat boot) · CLASS RETIRED
- OLD `; private Deck rulings and Deck-specific access probes are RETIRED (WQ-693), with unseen taps UNKNOWN.`
- NEW `.` The sentence then reads "Live state, active checks and capability/preflight stay fresh."
- WHY: this text only describes the retired Decision Deck.
- STILL STANDS AT: `PROME/BOOT.md` step 3b: "Unseen taps remain UNKNOWN; never infer an empty store."
- CITED BY: none.

**4.** FILE `PROME/BOOT_MODULES.md` (§ Repeat boot) · CLASS RETIRED
- OLD ` Retired Deck access alone does not make a repeat boot PARTIAL.`
- NEW empty.
- WHY: it describes the retired Deck. No active step depends on Deck access.
- STILL STANDS AT: `PROME/BOOT.md` Execution order: "Run every active step; Decision Deck duties are RETIRED (WQ-693), other omitted mandatory steps are SKIPPED under step8."
- CITED BY: none.

**5.** FILE `PROME/BOOT_MODULES.md` (§ Deck unit taps (Change A)) · CLASS RETIRED
- OLD: the body under the heading, lines 12–14 (1,944 B). The heading line `## Deck unit taps (Change A)` is KEPT. The span starts `**RETIRED (WQ-693, 2026-11-16; paused 2026-10-19 under WQ-460):** this module is not in use; no hosted-store pickup or consumption.` and ends `the owner desk's record (root rule #10) receives the label, not a paraphrase; `options_shown` + `build` say which set he saw. ` (with a trailing space). It contains the whole "A unit tap (Change A, DOCKET L660, 2026-10-09 …" paragraph.
- NEW (one paragraph made of the existing sentences plus one git pointer): `**RETIRED (WQ-693, 2026-11-16; paused 2026-10-19 under WQ-460):** this module is not in use; no hosted-store pickup or consumption. A return of the page is a rebuild on Will's word (`PROME/proposals/2026-11-16_wq693-694-697-RULED.md`). Full pre-pause pickup procedure remains in BOOT.md git history; restore the reviewed procedure before using this module. The former tap-writing text (Change A) is in `git log -p -- PROME/BOOT_MODULES.md`.`
- WHY: the module is retired, and its own text says it is "kept as the record". The live prohibitions (rebuild only on Will's word; restore the reviewed procedure first) are kept in the stub.
- STILL STANDS AT: the stub, plus `PROME/BOOT.md` step 3b: "A return of the hosted page is a rebuild on Will's word".
- CITED BY: `PROME/BOOT.md:53` "unit-tap handling in `PROME/BOOT_MODULES.md` is retired with it". This stays valid because the heading and stub stay; no change needed. `PROME/registry/READS.tsv:111` notes list "Deck unit taps (dormant, WQ-460)". That is a dated record; refreshing it is optional.

**6.** FILE `PROME/BOOT_MODULES.md` (§ Conditional modules, catalyst row) · CLASS RETIRED
- OLD ` (boot scan retired 2026-10-31, WQ-578)`
- NEW empty.
- WHY: it describes the retired fire-time boot scan, and the row already names the tool as on-demand.
- STILL STANDS AT: `PROME/BOOT_MODULES.md` § Gate verdict rules: "Fire-time: no boot scan since 2026-10-31 (WQ-578 G3); `scripts/firetime_check.py` runs on demand".
- CITED BY: none.

**7.** FILE `PROME/BOOT_MODULES.md` (§ Conditional modules, READS.tsv row) · CLASS HISTORY
- OLD ` ⚠ **Added 2026-09-12 because the answer to the GATES whole-vs-grep question was ALREADY RECORDED there and nothing on this boot path pointed at it** — PROME re-derived it by judgment and commissioned a sitting to settle what the registry already said (DAEDALUS, L209).` (273 B)
- NEW empty. The row keeps "PROME's own attested read manifest …" and "`read_cap_check.py` now consumes this file."
- WHY: this is the reason the row was added, not an instruction.
- STILL STANDS AT: states no rule.
- CITED BY: none.

**8.** FILE `PROME/BOOT_MODULES.md` (§ Runtime disclosure) · CLASS RETIRED
- OLD `; private Artifact ruling access is RETIRED (WQ-693), with no Deck-specific probe required`
- NEW empty. The sentence then reads "…disclose actual discovery, execution, messaging and closeout capabilities using AVAILABLE / UNAVAILABLE / UNKNOWN." That is the reading the inserted clause had split.
- WHY: this text only describes the retired Deck. No Deck probe is required anywhere else.
- STILL STANDS AT: states no rule beyond the absence of a duty. The live disclosure rule is in the same sentence.
- CITED BY: none. The heading is kept, and `PROME/BOOT.md` step 0 cites it.

**9.** FILE `PROME/BOOT_MODULES.md` (§ Resume after a restart) · CLASS HISTORY
- OLD ` (Will 2026-10-29 13:23 ET; the former trigger “Resume PROME” is RETIRED, not an alias — it collided with Claude’s `--resume` and the launcher’s Resume button)`
- NEW ` (the former trigger “Resume PROME” is RETIRED, not an alias)`
- WHY: the stamp and the reason the trigger was dropped are history. The prohibition is kept word for word.
- STILL STANDS AT: the NEW parenthetical, plus `PROME/BOOT.md:30` "(… “Resume PROME” is RETIRED)".
- CITED BY: none.

**10.** FILE `PROME/BOOT_MODULES.md` (line 73 and the blank line after it, 199 B) · CLASS HISTORY
- OLD `*Moved verbatim from `PROME/BOOT.md` 2026-10-30 under WQ-552 A (rotation #3); crc32 3869686084 over the moved text as stated in the plan; plan `PROME/proposals/2026-10-30_boot-rotation-3-PLAN.md`.*`
- NEW empty.
- WHY: a "moved verbatim on <date>" note.
- STILL STANDS AT: states no rule. The crc is in the plan and the commit.
- CITED BY: none.

**11.** FILE `PROME/BOOT_MODULES.md` (§ Gate log-read contract) · CLASS RETIRED. ⚠️ Flag: this item sits next to the desk-spawn preflight sentence; skip it if the reviewer prefers.
- OLD `The session-presence line and its `--sessions-json` input were retired 2026-10-31 (WQ-578 batch 2, #33): presence before a launch`
- NEW `Presence before a launch`. The sentence then reads "Presence before a launch is the same-minute Desk-spawn preflight in `PROME/CLAUDE.md`, never a gate line."
- WHY: the retired session-presence line is removed. The live prohibition (presence is the preflight, never a gate line) is kept word for word.
- STILL STANDS AT: the NEW sentence, plus `PROME/CLAUDE.md` § Desk-spawn preflight.
- CITED BY: none. `prome_gate.py` has a code comment with the same history; it needs no change.

**12.** FILE `PROME/BOOT_MODULES.md` (line 79 and the blank line after it, 199 B) · CLASS HISTORY
- OLD `*Moved verbatim from `PROME/BOOT.md` 2026-10-30 under WQ-552 A (rotation #3); crc32 2981797587 over the moved text as stated in the plan; plan `PROME/proposals/2026-10-30_boot-rotation-3-PLAN.md`.*`
- NEW empty.
- WHY: a move note. It currently sits before the `## Boot-class fleet memories` heading, so it is read as the tail of § Gate log-read contract.
- STILL STANDS AT: states no rule.
- CITED BY: none.

**13.** FILE `PROME/BOOT_MODULES.md` (§ Boot-class fleet memories) · CLASS RETIRED
- OLD ` (its boot line retired 2026-10-31, WQ-578)`
- NEW empty.
- WHY: it describes the retired fleet-wide freshness line.
- STILL STANDS AT: `PROME/BOOT_MODULES.md` § Stale-agents source: "there is no fleet-wide freshness line since WQ-578".
- CITED BY: none.

**14.** FILE `PROME/BOOT_MODULES.md` · CLASS HISTORY (the section labels itself "this is history, not instruction")
- OLD: the whole section, lines 98–113 (1,213 B, including the trailing blank lines and the `---` divider). Heading line: `## Rotated Non-Negotiables (2026-10-30)`. First 12 words: `## Rotated Non-Negotiables (2026-10-30) *Verbatim prior text of `PROME/BOOT.md` § Non-Negotiables before`. Last 12 words: `Each brief carries `PROME/COMPLETION_SPEC.md`; launch preflight and authority remain in `PROME/CLAUDE.md`.` It contains a nested `## Non-Negotiables` heading.
- NEW empty. As an alternative under the "move verbatim" grant: move the span to `PROME/archive/BOOT_MODULES_ROTATED_2026-12-09.md`.
- WHY: self-labelled history. The live Non-Negotiables are in BOOT.md.
- STILL STANDS AT: `PROME/BOOT.md` § Non-Negotiables (live block).
- CITED BY: no pointer. `PROME/registry/READS.tsv:111` notes list it (dated record; refresh optional). Side benefit: today `boot_read.py PROME/BOOT_MODULES.md --section "Non-Negotiables"` returns this stale copy as if it were live (verified). After removal it matches 0 headings.

**15.** FILE `PROME/BOOT_MODULES.md` · CLASS HISTORY (the section labels itself "history, not instruction")
- OLD: the whole section, lines 114–122 (1,178 B, including the `---` divider). Heading line: `## Rotated banners (2026-10-30)`. First 12 words: `## Rotated banners (2026-10-30) *Verbatim prior text of `PROME/BOOT.md` lines 6 and 8`. Last 12 words: `Scope: `PROME/proposals/2026-10-19_wq460-decision-deck-paused-RULED.md`. The hosted page has not been disabled; unseen taps remain UNKNOWN.`
- NEW empty. Alternatively, move it verbatim to the same archive file as item 14. That keeps a file target for the BOOT.md pointer.
- WHY: self-labelled history about Helm and the Deck pause, both retired.
- STILL STANDS AT: `PROME/BOOT.md` step 3b: "Helm RETIRED (WQ-461): no routine dashboard generation, presentation upkeep, hosted reads or publication; … book line, WALTER intake and decision checks stay active. Deck RETIRED (WQ-693): as this bullet says."
- CITED BY: `PROME/BOOT.md:53` "(folded here 2026-10-30, WQ-552 A; verbatim: `PROME/BOOT_MODULES.md` § Rotated banners)". This pointer must change in the same batch. It should become "verbatim: `PROME/archive/BOOT_MODULES_ROTATED_2026-12-09.md`" if the text is moved, or "verbatim: `git log -p -- PROME/BOOT_MODULES.md`" if it is deleted. That is a BOOT.md edit outside this list's three files. `READS.tsv:111` notes are a dated record. `PROME/state/ORCH_LOG.tsv:2668` is a past log row; no change.

**16.** FILE `PROME/BOOT_MODULES.md` (line 124, under `## Rotation #4 …`, 300 B) · CLASS HISTORY + DUPLICATE
- OLD `*Plan `PROME/proposals/2026-11-11_boot-rotation-4-PLAN.md`. Each block below is byte-identical to its BOOT.md span at the move, list indentation and bullet marker included; the crc32 over each moved span is in the plan and the commit body. Maintained HERE from now on, never re-copied into BOOT.md.*`
- NEW empty. The `## Rotation #4 …` heading is KEPT, because the `###` sections below are nested under it.
- WHY: the plan, byte-identity and crc text is move history. The last sentence repeats line 2.
- STILL STANDS AT: line 2 (item 2's NEW): "Every section below is maintained HERE from now on, never re-copied into BOOT.md."
- CITED BY: none.

**17.** FILE `PROME/BOOT_MODULES.md` (§ Desk decision-surface alerts) · CLASS HISTORY (stamp chain)
- OLD ` Accepted 2026-09-17 (VIOLET KB-VIO-302, packet `AGENTS/VIOLET/inbox/processed/2026-09-17_from-PROME_cheap-tail-routed-WQ-258-plus-KB-VIO-302-accepted.md`; first instance WQ-258); encoded 2026-10-23 09:10 ET (DOCKET L413).` (222 B)
- NEW empty.
- WHY: the acceptance and encoding stamps are provenance. The duty sentences before and after it are untouched.
- STILL STANDS AT: states no rule. Provenance is at DOCKET L413 and in git.
- CITED BY: none in live docs. DOCKET rows 413 and 415 are records.

---

## B. PROME/CLOSEOUT.md

**18.** FILE `PROME/CLOSEOUT.md` · CLASS HISTORY
- OLD (line 3, 160 B) `**Editorial amendment:** 2026-10-25, WQ-525 — session summary follows BOOT step 8; [ruling and reads](proposals/2026-10-25_research-first-briefing-RULED.md).`
- NEW empty (delete the line).
- WHY: an amendment stamp older than the line-4 "Updated" stamp.
- STILL STANDS AT: § Delivery: "**Session summary to Will:** apply `PROME/BOOT.md` step 8 **Research-first briefing**."
- CITED BY: none.

**19.** FILE `PROME/CLOSEOUT.md` · CLASS HISTORY
- OLD (line 5, 233 B) `**Gate-instruction reconciliation:** 2026-10-25 — end-of-day ARGUS found the pre-WQ-517 step-10 instruction still live in step 8 and both closeout runners. Aligned to the already-approved October 24 rule; no code or policy change.`
- NEW empty (delete the line).
- WHY: an incident note. It says itself "no code or policy change".
- STILL STANDS AT: states no rule.
- CITED BY: none.

**20.** FILE `PROME/CLOSEOUT.md` · CLASS RETIRED
- OLD (line 7, 534 B) `**Current amendment — 2026-11-16, WQ-693:** the Decision Deck is RETIRED (paused 2026-10-19 under WQ-460; retired by Will 2026-11-16, record `PROME/proposals/2026-11-16_wq693-694-697-RULED.md`). This supersedes WQ-446 and WQ-382(a) Deck duties, including at a spine audit. Helm routine generation, publication and presentation upkeep are now RETIRED by WQ-461; authority: `PROME/proposals/2026-10-19_wq461-helm-retired-RULED.md`. Authority and implementation record: `PROME/proposals/2026-10-19_wq460-decision-deck-paused-RULED.md`.`
- NEW `**Current amendment — 2026-11-16, WQ-693:** the Decision Deck is RETIRED (record `PROME/proposals/2026-11-16_wq693-694-697-RULED.md`). This supersedes WQ-446 and WQ-382(a) Deck duties, including at a spine audit.`
- WHY: the pause history and the Helm restatement describe retired things. The supersession sentence is the only home of "supersedes WQ-446 and WQ-382(a)", so it is kept word for word.
- STILL STANDS AT: Helm retirement: `PROME/CLOSEOUT_PROCEDURES.md` § Publication rule, "Helm: RETIRED (WQ-461); Deck Owed and Reference: RETIRED (WQ-693)".
- CITED BY: none.

**21.** FILE `PROME/CLOSEOUT.md` (§ Restart checkpoint, first bullet) · CLASS RETIRED / DUPLICATE
- OLD ` HANDOFF is a retired stub and is not written.`
- NEW empty.
- WHY: one of four copies of the HANDOFF retirement.
- STILL STANDS AT: `PROME/CLOSEOUT.md` § Boot↔Closeout symmetry table row "`PROME/HANDOFF.md` | **nothing** — retired stub (WQ-658 A, 2026-11-09) … | any entry", plus `PROME/CLAUDE.md` § Handoff Requirement: "`PROME/HANDOFF.md` is a retired stub … not written at closeout."
- CITED BY: none.

**22.** FILE `PROME/CLOSEOUT.md` (Pre-closeout item 4, paragraph after the tier table) · CLASS RETIRED / DUPLICATE
- OLD `**Decision Deck Owed and Reference are RETIRED (WQ-693), at every tier.** THE HELM is RETIRED (WQ-461), including its spine-audit publication trigger. No routine dashboard publication is owed. ` (193 B, with the trailing space)
- NEW empty. The paragraph then reads "End-of-day runs at least Standard. Chunk 3 triggers apply at ANY tier. **Bounce:** …"
- WHY: this restates the Helm and Deck retirement that § Publication rule holds in full.
- STILL STANDS AT: `PROME/CLOSEOUT_PROCEDURES.md` § Publication rule: "No routine dashboard publication, hosted reads/listing/verification or hosted-receipt writes are owed, including at spine audits. … resuming dashboard work requires an explicit new instruction and reconciliation, not a timer, correction pass or spine audit."
- CITED BY: `PROME/tools/tests/test_closeout_simplification_WQ240.py:267` asserts `"THE HELM is RETIRED (WQ-461)"` in CLOSEOUT.md. That assertion must move to CLOSEOUT_PROCEDURES.md ("Helm: RETIRED (WQ-461)"). The same test already FAILS today at line 266 (it asserts "Decision Deck Owed and Reference are PAUSED BY WILL (WQ-460)", which WQ-693 replaced; verified by running it). It needs repair either way.

**23.** FILE `PROME/CLOSEOUT.md` (§ Boot↔Closeout symmetry, intro) · CLASS HISTORY
- OLD ` This table replaces the former "Prome Write-Back Contract", which said the same things again in different words.`
- NEW empty.
- WHY: history of a retired table.
- STILL STANDS AT: states no rule.
- CITED BY: `PROME/SYSTEM.md:57` mentions the Write-Back Contract in a dated 2026-08-09 census record. No change needed.

**24.** FILE `PROME/CLOSEOUT.md` (symmetry table, CALENDAR row) · CLASS HISTORY
- OLD `; moved out of SCRATCH 2026-10-20 (Will)`
- NEW empty.
- WHY: a move note.
- STILL STANDS AT: states no rule.
- CITED BY: none. `READS.tsv:110` holds its own record.

**25.** FILE `PROME/CLOSEOUT.md` (Generated-blocks paragraph) · CLASS HISTORY
- OLD `; moved out of SCRATCH 2026-10-20, Will)`
- NEW `)`
- WHY: a move note.
- STILL STANDS AT: states no rule.
- CITED BY: none.

**26.** FILE `PROME/CLOSEOUT.md` (§ The routine, step 3) · CLASS DUPLICATE
- OLD ` (HANDOFF is a retired stub, never written)`
- NEW empty.
- WHY: a copy of the HANDOFF rule. The step already says "per the table above", and the table holds it.
- STILL STANDS AT: the symmetry-table HANDOFF row (see item 21).
- CITED BY: none. The closeout runner (`PROME/.claude/skills/closeout/SKILL.md:16` and its root copy) has its own "(HANDOFF is a retired stub)". That is outside this list; both runner copies must stay byte-identical (test A7, `test_orch_log_wiring_L733.py`).

**27.** FILE `PROME/CLOSEOUT.md` (§ The routine, step 8) · CLASS DUPLICATE
- OLD (two lines, 190 B):
  `   Legacy manifest rules → `PROME/CLOSEOUT_PROCEDURES.md` § Audit contract details.`
  `   Live-fleet and pinned-perimeter rules → `PROME/CLOSEOUT_PROCEDURES.md` § Audit contract details.`
- NEW empty.
- WHY: two more pointers to the same section the two lines above already point to ("Full procedure → … § Audit contract details").
- STILL STANDS AT: step 8: "Full procedure → `PROME/CLOSEOUT_PROCEDURES.md` § Audit contract details."
- CITED BY: none.

**28.** FILE `PROME/CLOSEOUT.md` (§ The routine, step 8) · CLASS DUPLICATE
- OLD ` under step 7 (never retired Helm or retired Deck),`
- NEW ` under step 7,`
- WHY: step 7's rules already hold this prohibition, and "affected active outputs" already excludes retired ones.
- STILL STANDS AT: `PROME/CLOSEOUT_PROCEDURES.md` § Generation and deterministic checks: "Corrections never reactivate retired Helm or retired Deck outputs."
- CITED BY: none (the runner has its own copy).

**29.** FILE `PROME/CLOSEOUT.md` (§ The routine, step 11) · CLASS RETIRED / DUPLICATE
- OLD ` Helm RETIRED; Deck RETIRED. Full rule`
- NEW ` Full rule`
- WHY: the next words point to the full rule, which states it.
- STILL STANDS AT: § Publication rule (see item 22).
- CITED BY: none. Test `Repro5` anchors on "Publish the verified artifacts", which stays.

**30.** FILE `PROME/CLOSEOUT.md` ("Intentionally one-way" list) · CLASS RETIRED
- OLD ` · `FLEET_SCAN.md` (superseded snapshot)`
- NEW empty.
- WHY: the entry only describes a superseded surface, which is not a boot read.
- STILL STANDS AT: `PROME/BOOT_MODULES.md` § Conditional modules: "`PROME/FLEET_SCAN.md` is historical, never boot-read."
- CITED BY: none.

---

## C. PROME/CLOSEOUT_PROCEDURES.md

**31.** FILE `PROME/CLOSEOUT_PROCEDURES.md` · CLASS HISTORY
- OLD (line 4 and the blank line after it, 390 B) `**Why this file exists:** `CLOSEOUT.md` sat at ~95% of its read cap, so the routine sequence a session actually executes was buried in procedures most closeouts never run. The sizing decision owed at DOCKET L338 is **hot/cold split, not rotation** — rotation would have archived live procedure. Implementation record: `PROME/proposals/2026-09-12_wq240-closeout-simplification-RULED.md`.`
- NEW empty.
- WHY: a self-labelled rationale section.
- STILL STANDS AT: states no rule. `CLOSEOUT.md`'s last line already points to the WQ-240 record.
- CITED BY: none. The only other "Why this file exists" hit is a different file (`PROME/plans/2026-10-15_last-mile-wiring-PLAN.md`).

**32.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Byte-flow, Blind-reader verification bullet) · CLASS DUPLICATE (the text is WITHHELD; the charter governs)
- OLD (821 B), from `⛔ **WITHHELD (Will 2026-09-26 20:16 ET, L511): the "Stop and budget" wording below was edited after the final independent read and is UNVERIFIED — do not rely on it; `PROME/CLAUDE.md` § Review budget governs.** **Stop and budget:**` through `— except that any ⚠️ or unreviewed fix that could materially change a decision or instruction is withheld, whatever its grade.`
- NEW `**Stop and budget:** `PROME/CLAUDE.md` § Session Process Controls → Review budget governs.`
- WHY: the paragraph is marked withheld ("do not rely on it") and only restates the charter's Review budget. The charter's own withholding rule says such text is replaced by a pointer. The class definitions that follow ("Basis/pointer-class: … Action-class: … Runner: `/coldread` step 4.") are KEPT.
- STILL STANDS AT: `PROME/CLAUDE.md` § Session Process Controls, Review budget (early stop, disposition, withholding, residue).
- CITED BY: `PROME/.claude/skills/coldread/SKILL.md:16` "class definitions → `PROME/CLOSEOUT_PROCEDURES.md` § Byte-flow". This still resolves because the definitions stay. No change.

**33.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Byte-flow, HANDOFF bullet) · CLASS RETIRED
- OLD (full bullet, 285 B) `- **`HANDOFF.md`: RETIRED as a closeout write 2026-11-09 (WQ-658 A).** It is a stub. The decisions (WQ numbers), what remains owed (DOCKET rows) and the next action go, as pointers, into the day's account and the NOW page's § Next. Old rotations stay under `PROME/archive/HANDOFF_*`.`
- NEW `- The decisions (WQ numbers), what remains owed (DOCKET rows) and the next action go, as pointers, into the day's account and the NOW page's § Next.`
- WHY: the retirement framing and the archive location are dropped. The one live instruction in the bullet is kept word for word, because it is more specific than the charter's version.
- STILL STANDS AT: the NEW line. The HANDOFF retirement stays at the symmetry-table row and in `PROME/CLAUDE.md` § Handoff Requirement.
- CITED BY: none. `PROME/MACHINE_LOCAL.md:14` names `PROME/archive/HANDOFF_*.md` on its own.

**34.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Skip rules) · CLASS RETIRED
- OLD `- **Operator card: RETIRED 2026-11-09 (WQ-658 A).** Positions are FORGE's; the book line is read from `python3 PROME/tools/will_brief.py --book-line`, never stored in SCRATCH. `TODAY.md` is retired.`
- NEW empty.
- WHY: the bullet describes the retired operator card and TODAY.md. Its one live prohibition (no stored book line) already stands in the SCRATCH row.
- STILL STANDS AT: `PROME/CLOSEOUT.md` symmetry table, SCRATCH row: "No operator card, no history paragraphs, no stored book line." Also `PROME/BOOT.md` step 2: "Positions come from FORGE and the step-8 book line", and step 8's book line from `will_brief.py --book-line`.
- CITED BY: `test_closeout_simplification_WQ240.py:260,274` require the heading text "Skip rules" and "carve-out" in this file. Both stay, because the section keeps its other two bullets.

**35.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Cross-session behavioral rules) · CLASS DUPLICATE
- OLD `- **`trash` over `rm`.**`
- NEW empty.
- WHY: a copy of a root critical rule.
- STILL STANDS AT: root `CLAUDE.md` Critical Rules: "11. **trash > rm.** Always use trash for deletions."
- CITED BY: `test_closeout_simplification_WQ240.py:275` requires the heading "Cross-session behavioral rules". It stays, with three bullets.

**36.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Audit contract details, live-fleet paragraph) · CLASS HISTORY
- OLD ` Why: with eleven live desks the verify measured their typing cadence, not PROME's delivery, and never converged (13:3x–13:4x ET).`
- NEW empty.
- WHY: a self-labelled "Why", that is, the incident behind the rule.
- STILL STANDS AT: states no rule.
- CITED BY: none. `PROME/tools/tests/ACCEPTANCE_closeout_gate_foreign_overlap_2026-10-29.md` holds its own record.

**37.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Final gate rules) · CLASS HISTORY
- OLD ` (before this clause existed, a rc=2 closeout fell straight through to commit → verify → push)`
- NEW empty.
- WHY: an incident parenthetical. The rule before it ("do NOT proceed to step 10 on rc=2") is untouched.
- STILL STANDS AT: states no rule.
- CITED BY: none.

**38.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Final gate rules) · CLASS DUPLICATE
- OLD ` (never retired Helm or retired Deck)`
- NEW empty.
- WHY: the same prohibition as item 28, already homed in § Generation.
- STILL STANDS AT: § Generation and deterministic checks: "Corrections never reactivate retired Helm or retired Deck outputs."
- CITED BY: none (the runner has its own copy).

**39.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Final gate rules) · CLASS DUPLICATE (also repairs a stale pointer)
- OLD `**Log reads (change 2026-10-16): the gate's printed verdict is the read; a named log is opened only as drill-down on a ⚠️/❌ line whose preview does not name the item (BOOT.md step 5's log-read contract, one home).**`
- NEW `**Log reads → `PROME/BOOT_MODULES.md` § Gate log-read contract (one home).**`
- WHY: this restates the log-read contract. It also points to "BOOT.md step 5" as the one home, but the contract moved to BOOT_MODULES on 2026-10-30. That section says its WQ-249 rules apply at closeout.
- STILL STANDS AT: `PROME/BOOT_MODULES.md` § Gate log-read contract: "A named log is read (bounded reader, to EOF) ONLY when its gate line is ⚠️/❌ AND the line's preview does not name the item PROME must act on".
- CITED BY: none.

**40.** FILE `PROME/CLOSEOUT_PROCEDURES.md` (§ Publication rule) · CLASS RETIRED
- OLD ` Fleet-Ops remains retired as page and build (WQ-372 / WQ-452.FLEETOPS).`
- NEW empty.
- WHY: it only describes a retired page and build.
- STILL STANDS AT: the same paragraph: "resuming dashboard work requires an explicit new instruction and reconciliation, not a timer, correction pass or spine audit." Fleet-Ops was a dashboard.
- CITED BY: none in the manuals. Tool docstrings and acceptance records mention Fleet-Ops on their own.

---

## Double-runs examined (none proposed)

| # | Command | First run | Second run | What happens between | Verdict |
|---|---|---|---|---|---|
| D1 | `python3 PROME/tools/wq_ledger.py check` | CLOSEOUT step 2 (`sync` then `check`) | CLOSEOUT step 7 (deterministic set before the freeze) | Steps 3–6 (SCRATCH/STATUS/ACTIVE_DECISIONS/HEARTBEAT, memory, residual triggers, root 1b–1e). The ledger changes only through `sync`. | Closest to a true double: with no queue write after step 2, both runs read the same bytes. The step-7 run is the deliberate one, because it is re-run after every correction pass. Retiring step 2's `then check` is NOT proposed: the same "sync then check" pair appears in the symmetry-table WQ LEDGER row and in BOOT step 3b, and step 2's line also carries the decision-app card sentence. Retiring it would mean editing three homes. Left to PROME/Will. |
| D2 | `python3 PROME/tools/table_check.py --quiet` | CLOSEOUT step 7 | `prome_gate.py closeout` (BLOCK) at step 9 | Freeze, ARGUS audit, ❌ fixes, re-freeze | Deliberate: the gate is the blocking run and catches fixes made after the audit. |
| D3 | `python3 scripts/orch_log.py check` | CLOSEOUT step 7 | Gate step 9 (BLOCK) | ARGUS RUN-LOG row appended with `orch_log.py append`, which writes ORCH_LOG | Deliberate: state changes in between. |
| D4 | root 1b–1e (`orphan_check.sh`, `consumer_check --strict`, `memory_index_check --strict --slug`, `claim_check`) | CLOSEOUT step 6 (§ Root session-end checks) | Gate step 9 runs each itself | Generation, freeze, audit, fixes | Deliberate: step 6 is where their writes land before the freeze; the gate is the declaration-gated verifier. |
| D5 | `bash scripts/check_memory_length.sh` | CLOSEOUT step 6 (1d-bis) | Gate step 9, inside `check_memory_declared`, only when `--slug` is passed (advisory) | Freeze/audit; `MEMORY.md` may change in ❌ fixes | This is in code, not in a manual, and conflicts with the manual (see conflict 3). Nothing to trim in the manuals. |
| D6 | `docket_view.py --write PROME/state/CALENDAR.md` | BOOT step 2 | BOOT_MODULES § Resume step 2 | Alternative branches, never both in one boot | Not a double. |
| D7 | `inbox_census.py PROME` | Pre-closeout 3b (no command named) | Step 8, immediately before the freeze | Arrivals | Deliberate (late arrivals). |

---

## Conflicts found (nothing proposed for these)

1. **Does STATUS hold PROME's queue?** `CLOSEOUT.md` symmetry table, STATUS row, says it "owns … PROME's selected queue". `CLOSEOUT_PROCEDURES.md` § Byte-flow says "Since 2026-11-09 (WQ-658 A) STATUS holds standing material only; its work-queue table is retired and PROME's priorities live on the NOW page (`SCRATCH.md` § Next)". `BOOT.md` step 4 still says "agent/system health and work queue". These differ in substance, so no consolidation is proposed.
2. **Stale "one home" pointer.** `CLOSEOUT_PROCEDURES.md` § Final gate rules names "BOOT.md step 5's log-read contract, one home", but the home is `BOOT_MODULES.md` § Gate log-read contract. Item 39 fixes the pointer; drop item 39 if the reviewer counts a pointer repair as a change.
3. **Manual vs gate code on the memory measurement.** § Root session-end checks says the step-6 measurement is "the closeout's one measurement … the gate no longer re-measures after the freeze". But `PROME/tools/prome_gate.py` `check_memory_declared` still runs `bash scripts/check_memory_length.sh` (ADVISE) whenever `--slug` is given (lines ~1484–1486). Fixing this means changing code or the manual sentence; neither is a trim.
4. **Two different strengths of Helm/Deck rule.** Pre-closeout item 5 says "Do not maintain dashboard explainers, view/list hosted dashboard files, or prepare dashboard publication" (a prohibition). § Publication rule says these are "not owed" (no duty). Because the force differs, no consolidation is proposed.
5. **Three Deck/Helm report clauses in § Delivery, with different wording.** The intro says "never PUBLISHED or a current NO-OP". The table's PUBLISHED row says "report NOT REQUIRED; report Deck separately". The session summary says "neither is a skipped control". They are not identical, so all are left.
6. **❌-fix re-review rule.** `CLOSEOUT.md` step 8's WQ-583 class list vs § Audit contract details: the procedures copy adds "HEARTBEAT and GATES figures included" and the reuse-on-re-freeze clause. They are not identical, so both are left.
7. **Internal tension in § Delivery verification details.** It first says "a foreign path that is committed AND pending … stay strict (`UNCLASSIFIED`)", then the WQ-448 sentence makes such paths advisory when their committed side can be attributed by their own commits. The later sentence resolves the tension, but a reader stopping early gets the wrong rule. Not touched.
8. **Spine-audit reader count (outside this list's files).** The `BOOT_MODULES.md` Conditional modules row says "9 paired spine readers … + 1 anchor reader"; the `/spineaudit` skill description says "8-reader Workflow".
9. **Test already failing.** `test_closeout_simplification_WQ240.py::PreservedInvariants::test_publication_respects_deck_pause_and_helm_retirement` fails today at line 266 because it pins the pre-WQ-693 "PAUSED BY WILL (WQ-460)" sentence. Item 22 also removes the string asserted at line 267.
10. **Reconcile skill (outside this list).** Its description says "verify at the artifact → Will's word → ANVIL commits". Its own step 7 and the `BOOT_MODULES.md` ANVIL row say the operator OK was retired on 9/30.

---

## Left alone, unsure

| Where | Text | Why left |
|---|---|---|
| CLOSEOUT.md symmetry table | `**THE HELM** · **DECISION DECK**` row | The "Never" cell ("regenerating retired surfaces; presenting old HTML or feed history as current") and "Preserve history and shared libraries" are live prohibitions. § Publication rule only nearly repeats them ("without claiming them current"). |
| CLOSEOUT.md Pre-closeout item 5 | "Helm is RETIRED (WQ-461); Deck is RETIRED (WQ-693). Do not maintain …" | Its force differs from the Publication rule (conflict 4). Test Case4 also pins "Publication prerequisites" and "checked HERE, never at the render" in this item. |
| CLOSEOUT.md § Delivery | "Report **Deck: RETIRED (WQ-693)** separately …" and the two sister clauses | These are live report-format rules (and near skipped-control reporting), not just descriptions. |
| CLOSEOUT_PROCEDURES.md § Spawn-closeout release | "The OBSERVED view-count check was retired 2026-10-31 (WQ-578 batch 2): … (L736)." | Describes a retired check, but it sits inside the protected spawn-closeout section. |
| CLOSEOUT.md § Restart checkpoint, last bullet | "Only one bounded real fresh-context trial is authorized by WQ-526 …" | May be spent history; whether the trial happened cannot be checked from the manuals. Possibly a live limit. |
| CLOSEOUT_PROCEDURES.md § Audit contract details | "**L835 installed November 4, 2026; its DOCKET row is CLOSED (RESOLVED 2026-11-11, WQ-674 A; remaining residue declared, not owed):**" | History wrapped around a live audit-certification rule; separating the two needs judgment. |
| CLOSEOUT_PROCEDURES.md § Byte-flow, STATUS bullet | "**Next Best Action is FROZEN:** pointer banner only; forward directives belong in SCRATCH." · "Prior headline rotations → … (frozen; do not append)." | These are retired surfaces, but each carries a live prohibition, and no other file states those prohibitions. |
| BOOT_MODULES.md Conditional modules, ANVIL row | "(operator OK retired 9/30; AUTONOMY change log)" | Without it, the flow could be read as restoring the operator gate (see conflict 10). |
| CLOSEOUT.md steps 1 and 2 | "(WQ-578 batch 2: no gate checks the calendar any more)" · "no gate checks this" | Retired-check notes that tell the reader the manual step is the only control, so they carry meaning. The step-2 note also touches the decision-app cards. |
| BOOT_MODULES.md § Gate verdict rules | "Fire-time: no boot scan since 2026-10-31 (WQ-578 G3)" | Kept as the single statement that no boot fire-time scan runs; item 6 removes the other copy. |
| CLOSEOUT_PROCEDURES.md § Generation | "do not run `will_handbook.py` … do not run `decision_deck.py`" | Live, specific prohibitions; this is the home that items 28 and 38 point to. |
| CLOSEOUT_PROCEDURES.md § Cross-session | "Behavior-language over hash-pinning in state files (hashes decay within 48h)." | Overlaps CLOSEOUT.md's "commit hashes belong HERE, never in state files", but the wording and scope differ. |
| CLOSEOUT_PROCEDURES.md § Byte-flow, STATUS | "Current state only (WQ-233 …) … this rule adds no third recap." | Overlaps the symmetry-table STATUS and memory rows but adds conditions (actor, trigger, done-condition). |
| CLOSEOUT_PROCEDURES.md § Skip rules | "Root `CLAUDE.md` / shared files — flag to Will …" and the `AGENTS/<other>/` bullet | They repeat the charter and root rules, but they are git and shared-file safety, which is excluded. |
| BOOT_MODULES.md § Repeat boot | "**Fresh-context continuation:** …" paragraph | Overlaps § Resume step 1 but is not identical. |
| BOOT_MODULES.md § Boot-class fleet memories, every-boot group | the five hooks | They repeat BOOT.md step 4b's slugs, but this copy carries the hooks, and the `INDEX_COLD.md` pointers resolve here. |

Follow-up outside these three files: the closeout runner copies (`PROME/.claude/skills/closeout/SKILL.md` lines 14, 16, 19, 20, 22, 24 and the root `.claude/` copy) repeat the HANDOFF, Helm and Deck retirement text. Any runner trim has to be made to both copies identically (test A7).

---

## Bytes per file (`wc -c` before; after = all items applied in memory)

| File | Before (B) | Estimated after (B) | Saved (B) |
|---|---|---|---|
| `PROME/BOOT_MODULES.md` | 26,003 | ≈19,740 (19,668 with a minimal stub; item 5's stub as written is about 75 B longer) | ≈6,260 |
| `PROME/CLOSEOUT.md` | 23,154 | 21,671 | 1,483 |
| `PROME/CLOSEOUT_PROCEDURES.md` | 25,293 | 23,335 | 1,958 |
| **Total** | **74,450** | **≈64,750** | **≈9,700** |

The biggest items are 14 + 15 (2,391 B, rotated history), 5 (≈1,500 B net, Deck unit taps), 32 (728 B net, withheld Stop-and-budget) and 1 (537 B, title stamp chain).
