# M2-B — KURA.md § PROPOSED ADDS: sort of every ask into open and closed

**Reader:** DAEDALUS read-only reader, 2026-12-10 (started 15:09 ET by `date`). **Scope:** `AGENTS/SAM/workbook/KURA.md` from `## PROPOSED ADDS` (line 207) to the end of the file (line 620; `wc -l` = 620). **Outputs:** `M2_B_OPEN.tsv` (18 rows: OPEN or DEFERRED), `M2_B_CLOSED.tsv` (88 rows: APPLIED, DECLINED or MOOT). This is evidence for SAM's rulings. It does not rule anything.

## (a) Coverage

Every line from 207 to 620 was printed whole with `awk 'NR>=A && NR<=B{print NR": "$0}'`, which does not cut long lines. The longest line in range is 3,572 characters (line 383), and it came back whole. Ranges read: 207-266, 267-310, 310-342, 343-345, 346-381, 382-393, 394-452, 453-480, 481-517, 518-545, 546-620. **There are no gaps in 207-620.**

Not read whole (outside scope; read only at targeted lines for evidence):
- `KURA.md` lines 1-206: only line 119 (HANDS-OFF list), lines 129-132 (TRUTH MODEL rule 2) and line 209 (queue header) were checked.
- `KURA_PROPOSALS_ARCHIVE.md`: **not read.** The asks of the rolled Runs 2-6 and 8-14 live there. This sort covers only the one-line roll stubs left in KURA.md.
- `KURA_MEMORY.md`: targeted lines only (48, 54, 62, 70, 86, 99, 288-296, 424-443, 591, 602, 775, 909-922, 995).
- `KB.tsv` / `KB_ARCHIVE.tsv`: grep by ID and by distinctive strings. `KB.tsv` line numbers in the evidence column are file lines, where line 1 is the header. `KB.tsv` has 207 lines, all 9 fields.
- Commits read with `git show -s`: 056bb0f786 (Run 16 apply), 95d11fed84 (KB-258 promoted), ef33056bf3 (Run 19 apply), e0994b8e2e (Run 20 apply). Also read: `AGENTS/SAM/CLAUDE.md` lines 61 and 175, `AGENTS/SAM/scripts/closeout_check.py` lines 78-81, `LEDGER_CADENCE.md` head, `PROME/DOCKET.tsv` line 328, and two `memory/auto/` files.

What counts as an item, and what does not:
- **Counted:** proposed rows, described add-candidates (including the "uncertain" ones listed so SAM can overrule), exact corrections, Notes appends, flags that ask SAM to rule, escalations about non-workbook files, and each proposed watermark. Watermarks are typed ESCALATION, because they are edits to KURA_MEMORY, not KB.
- **Not counted:** KURA's own decline paragraphs (no ask, gate named); status and coverage paragraphs; "Not proposed" lines; the Run 15 "Current monitors" list (line 330), which is KURA's self-watch (the STANDING MONITORS reader owns monitors); Run 16 item 2 (an audit result, not an ask); and the Run 19 note "MOF monthly ... KB-258 needs no change" (line 498).
- **Restated asks are one item,** with their state taken from the newest mention. Run 16 item 3 and Run 17 item 6 restate the Run 15 P1 $87.30 fix. Run 17 item 4 restates P1-P6 and adds new text to P2 and P5, which is folded into those items. Run 18 line 445 restates the carried items. Run 20 H3 = Run 19 F4, H4 = F2, and lines 556-557 restate Run 19's KB-225 pointer and KB-259 re-run.

## (b) Conservation table (items found = OPEN + DEFERRED + APPLIED + DECLINED + MOOT)

| Block heading (first 60 chars) | Line | Items found | OPEN | DEFERRED | APPLIED | DECLINED | MOOT |
|---|---|---|---|---|---|---|---|
| ### Run 2 — 2026-06-02 (proposed) | 211 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 3 — 2026-06-03 (proposed) | 215 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 4 — 2026-06-04 (proposed; low-yield window as flagge | 219 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 5 — 2026-06-09 (proposed; mid-yield in-session windo | 223 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 6 — 2026-06-19 (Fri AM, propose-only, post-BOJ + pos | 227 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 7 — 2026-06-22 (Mon, full mode, quiet-weekend window | 231 | 3 | 1 | 0 | 0 | 0 | 2 |
| ### Run 8 — 2026-06-30 (Mon, propose-only, v1.6.1 JGB DEMAND | 239 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 9 — 2026-07-02 (Thu ~11:15 AM ET, propose-only, post | 243 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 10 — 2026-08-04 (Tue, FULL MODE, ~5-week window Jul  | 247 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 11 — 2026-08-17 (Mon, FULL MODE, 13-day 8/4 → 8/17 w | 251 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 12 — 2026-08-20 (Thu, FULL MODE, 3-day 8/17 → 8/20 w | 255 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 13 — 2026-08-27 (Thu, FULL MODE, 7-day 8/20 → 8/27 w | 259 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 14 — 2026-09-02 (Tue, FULL MODE, 6-day 8/27 → 9/2 wi | 263 | 0 | 0 | 0 | 0 | 0 | 0 |
| ### Run 15 — 2026-09-08 (FULL MODE; post-watermark catch-up  | 267 | 24 | 4 | 1 | 16 | 1 | 2 |
| ### Run 16 — 2026-09-11 (Fri, FULL MODE, 9-day 9/02 → 9/11 w | 334 | 13 | 4 | 0 | 8 | 0 | 1 |
| ### Run 17 — 2026-09-29 (Tue, FULL MODE, 18-day 9/11 → 9/29  | 374 | 14 | 1 | 1 | 11 | 1 | 0 |
| ### Run 18 — 2026-10-20 (FULL MODE; September 29 accepted wa | 423 | 6 | 1 | 0 | 5 | 0 | 0 |
| ### Run 19 — 2026-11-30 (FULL MODE; October 20 accepted wate | 453 | 25 | 4 | 0 | 20 | 0 | 1 |
| ### Run 20 — 2026-12-10 (FULL MODE; 2026-11-29 accepted wate | 506 | 21 | 1 | 0 | 17 | 3 | 0 |
| Roll-rule tail (lost its heading), not a proposal block | 597-620 | not classified | - | - | - | - | - |
| **TOTAL** | 207-620 | 106 | 16 | 2 | 77 | 5 | 6 |

Runs 2-6 and 8-14 are one-line roll stubs ("ROLLED TO `KURA_PROPOSALS_ARCHIVE.md` ... all N proposed rows verified landed"). Their asks are not in this file, so they count 0 here. Every ID the stubs name exists in `KB.tsv` or `KB_ARCHIVE.tsv` (checked by ID). See (d) for why ID presence alone is weak for Runs 2-12.

## (c) Exact text for every OPEN or DEFERRED item

None of the open items is a full 9-column ADD row. The open ADD items are described candidates with no row text in KURA.md, so each section quotes the whole source line verbatim and says what the source does and does not give.

### B-001

- Run 7, opened 2026-06-22, type ADD, target `unassigned (Brent declaratory-Hormuz SHRUG)`, state: OPEN.
- Reader note: No proposed row text exists in KURA.md; only the one-line candidate description on line 235 (the full candidate was in the Run 7 return block, not in this file). KURA_MEMORY.md:295 (KURA self-note) records it as declined "single event, needs 2nd instance". No row in KB.tsv or KB_ARCHIVE.tsv contains "declaratory" (grep count 0 in each).

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 235:

````text
**Harvest (Jun 19→22):** 0 genuine 5-gate passers — as the spawn anticipated for this quiet post-cluster weekend. The v1.6 commit that Run-6 NEXT-RUN-HINTS expected to seed 3-5 structural rows (re-centered carry-unwind tail / MOF-decay anchor / FXY-vehicle / Warsh tripwire) HAS NOT LANDED — CHANGELOG still dated 2026-06-18, v1.6 gated on the Mon Jun-22 3:30 PM ET CFTC Jun-16 EV-print + RED pass (both still pending at boot). The structural-KB harvest is therefore DEFERRED to the run that follows the v1.6 commit. Post-watermark material was telemetry or extensions of just-landed rows (see FLAGGED add-candidates-uncertain in the return block): National May CPI (→ CPI.tsv telemetry; durable interpretive content already in KB-169, whose embedded forward call resolved TRUE), MOF 6-day-no-strike (extends KB-199, not a new row), Brent declaratory-Hormuz SHRUG (single event — needs 2nd instance / v1.6).
````

### B-002

- Run 15, opened 2026-09-08, type COLLAPSE, target `KB-SAM-169`, state: DEFERRED until the 8.6K Notes get a before-image and a careful read (SAM note in KB-169).
- Reader note: SAM's deferral, KB.tsv:83 (KB-SAM-169 Notes): "Topic applied 2026-09-29; the collapse is DEFERRED (8.6K of Notes needs a before-image and a careful read) — the older cross-base HOT/exception inference in the Notes above is RETIRED." Restated as carried at KURA.md:445 and KURA_MEMORY.md:424/434/438. The source gives no exact new string: the ask is to collapse to the existing result (six same-month 2025-base pairs, mean −0.13pp).

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 316:

````text
- KB-169 `Topic` → `April CPI record; Tokyo–National core-core comparison corrected on 2025 base`. Do not re-open the completed August 23 remeasurement. Collapse Notes to its **existing** resolved core-core result (six same-month 2025-base pairs, mean −0.13pp; sample window is not publisher-history start), explicitly retiring the older cross-base HOT/exception inference; preserve the full prior text before collapse. The quoting repair did not do this work. The subsidy-wedge remains unmeasured; no new computation proposed.
````

### B-003

- Run 15, opened 2026-09-08, type CORRECT, target `KB-SAM-183`, state: OPEN.
- Reader note: The P6 Topic and rule edits landed (see M2_B_CLOSED.tsv). The last sentence of the source line is the separate ask: "Source refresh to the current plausibility-gated script is still owed." KB.tsv:124 Source field still reads: FXY_OPTIONS.tsv Jun 2 vs Jun 1 (rows 62 / 66); SAM STATUS Jun 1 RR25 caveat. No new string is given in the source.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 321:

````text
- KB-183: recommend retain B2 as a documented warning, not auto-SUPERSEDE merely because September 1 was unreadable. September 8's nearest RR is inside the plausibility bound while later expiries remain implausible. `Topic` → `FXY options proxy — plausibility gates and independent corroboration required`; replace the sign-only operating rule with `Do not infer direction from an implausible or stale quote; a passing plausibility flag alone does not validate ATM IV or RR against the underlying FX-vol market. Require the prior-session and independent benchmark checks before a directional or cheap-vol citation.` Source refresh to the current plausibility-gated script is still owed.
````

### B-004

- Run 15, opened 2026-09-08, type CORRECT, target `KB-SAM-069/120 and KB-SAM-010/040/049/058/112-124/128/141/142/156/172`, state: OPEN.
- Reader note: Cluster flag, not an exact edit: KURA explicitly does not infer SUPERSEDED statuses or change numbers. Carried at KURA.md:445 and KURA_MEMORY.md:424/434/438 ("remain deferred, not silently closed") with no date or condition, so it is classed OPEN, not DEFERRED.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 324:

````text
**Cluster flag, not a bulk rewrite request:** KB-069/120 still say JGB selling proves stress/deleveraging rather than rotation; KB-010/040/049/058/112–124/128/141/142/156/172 contain legacy entry, automatic forced-selling, or deferred-channel language. These are historical model claims on a LIVE surface. SAM should rule a bounded legacy-model status/label sweep; KURA has not inferred individual SUPERSEDED statuses or changed their numbers. KB-152's Q2/Q3 owner-data timing, UST-denominator gap and archive-side KB-200 Topic convention remain SAM rulings, not new defects or autonomous archive candidates.
````

Line 445:

````text
**Queue/backlog reconciliation.** Run-16 246/247/248 and Run-17 258/259 are all landed by ID+Topic. KB-258's September 30 official ¥0 cleared its gate and SAM promoted it October 1 (`95d11fed8`); do not re-propose it. Run-15 proposed 233 remains a different Topic from the live Masu 233, but its semantics are covered by 248/240 and BOJ_OIS_README: recommend SAM disposition `NO NEW ROW — covered`, leaving the unruled text intact now. Run-15 P1–P6 received SAM September 29 application; KB-169 Notes collapse alone remains explicitly deferred. Prior inline claims that those corrections are all unapplied are dated state, not current instructions. Run-17 schema/category/257 and A1–A3 fixes are present; no repeats. Roller run-body substring defect and archive Topic/contradiction conventions remain SAM-side. Older legacy-model label/status sweep (069/120 and 010/040/049/058/112–124/128/141/142/156/172), KB-152 owner-data routing, hedge-ratio and UST-denominator gaps remain carried; no new ruling inferred.
````

### B-005

- Run 15, opened 2026-09-08, type CORRECT, target `KB-SAM-152`, state: OPEN.
- Reader note: The source names the open rulings but gives no exact old/new strings. Run 18 (line 445) restates it as "KB-152 owner-data routing, hedge-ratio and UST-denominator gaps remain carried".

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 324:

````text
**Cluster flag, not a bulk rewrite request:** KB-069/120 still say JGB selling proves stress/deleveraging rather than rotation; KB-010/040/049/058/112–124/128/141/142/156/172 contain legacy entry, automatic forced-selling, or deferred-channel language. These are historical model claims on a LIVE surface. SAM should rule a bounded legacy-model status/label sweep; KURA has not inferred individual SUPERSEDED statuses or changed their numbers. KB-152's Q2/Q3 owner-data timing, UST-denominator gap and archive-side KB-200 Topic convention remain SAM rulings, not new defects or autonomous archive candidates.
````

Line 445:

````text
**Queue/backlog reconciliation.** Run-16 246/247/248 and Run-17 258/259 are all landed by ID+Topic. KB-258's September 30 official ¥0 cleared its gate and SAM promoted it October 1 (`95d11fed8`); do not re-propose it. Run-15 proposed 233 remains a different Topic from the live Masu 233, but its semantics are covered by 248/240 and BOJ_OIS_README: recommend SAM disposition `NO NEW ROW — covered`, leaving the unruled text intact now. Run-15 P1–P6 received SAM September 29 application; KB-169 Notes collapse alone remains explicitly deferred. Prior inline claims that those corrections are all unapplied are dated state, not current instructions. Run-17 schema/category/257 and A1–A3 fixes are present; no repeats. Roller run-body substring defect and archive Topic/contradiction conventions remain SAM-side. Older legacy-model label/status sweep (069/120 and 010/040/049/058/112–124/128/141/142/156/172), KB-152 owner-data routing, hedge-ratio and UST-denominator gaps remain carried; no new ruling inferred.
````

### B-006

- Run 15, opened 2026-09-08, type CORRECT, target `KB-SAM-200 (KB_ARCHIVE.tsv)`, state: OPEN, group archive-conv.
- Reader note: No exact strings in the source. Run 18 (line 445) carries it as "archive Topic/contradiction conventions remain SAM-side". Group archive-conv with the KB-197 item, because one convention ruling settles both.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 324:

````text
**Cluster flag, not a bulk rewrite request:** KB-069/120 still say JGB selling proves stress/deleveraging rather than rotation; KB-010/040/049/058/112–124/128/141/142/156/172 contain legacy entry, automatic forced-selling, or deferred-channel language. These are historical model claims on a LIVE surface. SAM should rule a bounded legacy-model status/label sweep; KURA has not inferred individual SUPERSEDED statuses or changed their numbers. KB-152's Q2/Q3 owner-data timing, UST-denominator gap and archive-side KB-200 Topic convention remain SAM rulings, not new defects or autonomous archive candidates.
````

Line 445:

````text
**Queue/backlog reconciliation.** Run-16 246/247/248 and Run-17 258/259 are all landed by ID+Topic. KB-258's September 30 official ¥0 cleared its gate and SAM promoted it October 1 (`95d11fed8`); do not re-propose it. Run-15 proposed 233 remains a different Topic from the live Masu 233, but its semantics are covered by 248/240 and BOJ_OIS_README: recommend SAM disposition `NO NEW ROW — covered`, leaving the unruled text intact now. Run-15 P1–P6 received SAM September 29 application; KB-169 Notes collapse alone remains explicitly deferred. Prior inline claims that those corrections are all unapplied are dated state, not current instructions. Run-17 schema/category/257 and A1–A3 fixes are present; no repeats. Roller run-body substring defect and archive Topic/contradiction conventions remain SAM-side. Older legacy-model label/status sweep (069/120 and 010/040/049/058/112–124/128/141/142/156/172), KB-152 owner-data routing, hedge-ratio and UST-denominator gaps remain carried; no new ruling inferred.
````

### B-007

- Run 16, opened 2026-09-11, type CORRECT, target `KB-SAM-197 (KB_ARCHIVE.tsv)`, state: OPEN, group archive-conv.
- Reader note: Exact strings named in the source: "STAYS LIVE -- re-specified, NOT superseded" (mid-row annotation) against Status "SUPERSEDED"; and "now SUPERSEDED-pending" said of KB-051. No replacement text is proposed. SAM's calibration (KURA_MEMORY.md:919) mooted only the Run-15 P1 KB-197 legs, not this item.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 362:

````text
**⑤ Archive-side contradictions disclosed at KB-SAM-197, not resolved (see the ARCHIVED stamp).** The archived row simultaneously carries `STAYS LIVE -- re-specified, NOT superseded` in a mid-row annotation and `SUPERSEDED` in its Status; and it calls KB-051 `now SUPERSEDED-pending` while KB-051 is LIVE. Both are Key_Fact/Notes adjudication. **Live cross-refs to KB-197 remain at KB-SAM-051 and KB-SAM-198** — both now point into the archive, which is conventional (archived rows keep their IDs) but worth SAM knowing.
````

Line 445:

````text
**Queue/backlog reconciliation.** Run-16 246/247/248 and Run-17 258/259 are all landed by ID+Topic. KB-258's September 30 official ¥0 cleared its gate and SAM promoted it October 1 (`95d11fed8`); do not re-propose it. Run-15 proposed 233 remains a different Topic from the live Masu 233, but its semantics are covered by 248/240 and BOJ_OIS_README: recommend SAM disposition `NO NEW ROW — covered`, leaving the unruled text intact now. Run-15 P1–P6 received SAM September 29 application; KB-169 Notes collapse alone remains explicitly deferred. Prior inline claims that those corrections are all unapplied are dated state, not current instructions. Run-17 schema/category/257 and A1–A3 fixes are present; no repeats. Roller run-body substring defect and archive Topic/contradiction conventions remain SAM-side. Older legacy-model label/status sweep (069/120 and 010/040/049/058/112–124/128/141/142/156/172), KB-152 owner-data routing, hedge-ratio and UST-denominator gaps remain carried; no new ruling inferred.
````

### B-008

- Run 16, opened 2026-09-11, type ADD, target `unassigned (WALTER consumer_check open at SIG-W-20260810-002)`, state: OPEN.
- Reader note: KURA declined it from a full proposal and listed it "so SAM can overrule". No SAM ruling found in KURA.md, KURA_MEMORY.md CALIBRATION, or the Run 16 apply commit 056bb0f786.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 366:

````text
**⑦ Add-candidates (uncertain) — declined from a full proposal, listed so SAM can overrule.** (a) The **`consumer_check` 🔴 still open at WALTER `BOARD/SIG-W-20260810-002:33`** — a delivered-and-unconsumed correction is a cross-agent state, not a durable fact, and SAM already says it is not SAM's to edit. (b) The **`≥160 count does not exist`** SEARCH-NOT-FOUND correction to DOCKET L328/L34 — real and load-bearing, but it is a correction to another desk's index, already annotated at the owner surface. (c) **The vendor-feed rejection for the Dec-26/Mar-27 futures pair** (Yahoo rounding = 3.06bp of the signal; legs desynchronised by 10h29m46s / 37,786s) — genuinely durable, but KB-SAM-244 already carries both defects inside its own Notes as the *weaker* reasons for the same decline, and a second row would split one decision across two lookups.
````

### B-009

- Run 16, opened 2026-09-11, type ADD, target `unassigned (DOCKET L328/L34 count correction)`, state: OPEN.
- Reader note: KURA says the correction is "already annotated at the owner surface", but PROME/DOCKET.tsv line 328 read today still says "the SAM-39 ≥160 count on one basis" and no "SEARCH-NOT-FOUND" or "does not exist" text was found on that line. The annotation may sit elsewhere (DOCKET L34 not checked). No SAM ruling found.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 366:

````text
**⑦ Add-candidates (uncertain) — declined from a full proposal, listed so SAM can overrule.** (a) The **`consumer_check` 🔴 still open at WALTER `BOARD/SIG-W-20260810-002:33`** — a delivered-and-unconsumed correction is a cross-agent state, not a durable fact, and SAM already says it is not SAM's to edit. (b) The **`≥160 count does not exist`** SEARCH-NOT-FOUND correction to DOCKET L328/L34 — real and load-bearing, but it is a correction to another desk's index, already annotated at the owner surface. (c) **The vendor-feed rejection for the Dec-26/Mar-27 futures pair** (Yahoo rounding = 3.06bp of the signal; legs desynchronised by 10h29m46s / 37,786s) — genuinely durable, but KB-SAM-244 already carries both defects inside its own Notes as the *weaker* reasons for the same decline, and a second row would split one decision across two lookups.
````

### B-010

- Run 16, opened 2026-09-11, type ESCALATION, target `memory/auto/finding_regression_test_pinned_to_a_live_surface_rots_on_the_next_edit.md`, state: OPEN.
- Reader note: Source wording: "recommend appending the instance rather than minting a row or a slug". grep -i "unavailable" in that memory file returns 0 lines; its recorded instance is PROME 2026-09-09 (FleetOps dashboard), not the SAM test. No SAM disposition found.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 370:

````text
The brief named four candidates and **three are already filed by SAM's own hand** — checked at disk, not taken on trust: **August CGPI import prices falling in both currencies with petroleum the largest drag = KB-SAM-241** (including the 7.7%/7.4% PPI vintage correction); **Totan September pinned at 98% across consecutive stamps while the forward path moved = KB-SAM-240**; **bank ADRs rose on the +5.6% Brent day while EWJ fell = KB-SAM-242** (the figures are in its Key_Fact verbatim). The fourth, the **US August CPI print** (core +0.3% m/m, one tick soft), is **declined on Gate 1 and Gate 5**: a monthly US print that expires into the 9/16 FOMC, whose SAM-side consequence (Waller's vote) is Fed-side telemetry the desk already refuses to grade. Also declined: the **MOF weekly 4-week rolling −¥1.55T 🟡** and the third straight JGB inflow week (Gate 4, `MOF_FLOWS.tsv`); the **Sep-10 no-intervention-signature settlement** (telemetry under KB-SAM-211's existing mechanism); **SAM-28's +4.49% magnitude bar clearing with no eligible route** (PREDICTIONS carve-out — a fact about the record, not the world); the **STATUS hot/cold split and `STATUS_REFERENCE.md`** (SAM-internal doc hygiene, the Run-14 STATUS-rotation decline class); and the **`CURRENT UNAVAILABLE` regression-test rot** found 9/9 (calibration carve-out — it is `[[finding_regression_test_pinned_to_a_live_surface_rots_on_the_next_edit]]`, already in auto-memory, recommend appending the instance rather than minting a row or a slug).
````

### B-011

- Run 17, opened 2026-09-29, type ESCALATION, target `AGENTS/SAM/workbook/KURA.md TRUTH MODEL rule 2`, state: OPEN, group placement.
- Reader note: KURA.md:132 still reads "Preserve category-clustering, NOT strict ID-sort." and the queue header (KURA.md:209) still says to paste into the correct category block; Run 19 F3 (line 492) shows the file-end practice continuing. No SAM ruling found. Grouped with the Run 19 F3 placement item.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 387:

````text
**Five-gate rationale.** **258:** a durable reaction-function record in the KB-040 → 170 → 184 → 199 → 208 → 210 lineage. It is reference-grade, because the next intervention read has to ask where T1 actually fired and whether the timing rule held. No existing row holds a T1 observation or the US verbal leg. It is not tsv territory: the session prices are evidence, the sequence is the fact. It sits in Channel 3. ⚠️ **One sequencing condition: promote it after tomorrow's MOF monthly, not before.** **259:** a durable, reproducible measurement that bears directly on SAM's core transmission question (Japanese UST sales → US yields). It is absent from KB (grep: no TLT, no op-day UST row) and carries the CATO-upheld limits in the row itself. The scale correction repairs a figure a reader could draw from KB-229's aggregate. Promoting both would take KB.tsv **193 → 195**; the next free ID afterward is **KB-SAM-260**. **Append position: the end of the file.** `KB.tsv`'s category clustering has not held since about row 100 (rows are appended in date order), so the spec's "append to the category block" rule (§TRUTH MODEL 2) and practice have diverged. SAM rules on which one governs.
````

### B-012

- Run 17, opened 2026-09-29, type ADD, target `unassigned (CME JPY OI step across IMM delivery week)`, state: DEFERRED until the December 2026 IMM delivery week shows the same OI step (SAM held it at n=1).
- Reader note: SAM's ruling, KURA_MEMORY.md:920 (SAM calibration): "candidate (c) held at n=1 as KURA advised". The fact is already in KB-257 Notes; no proposed row text exists.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 414:

````text
- **(c) CME JPY OI steps down across IMM delivery week:** **already filed today in KB-257's Notes by SAM.** A standalone Framework row (extending KB-218's OI discriminator) is **premature at n=1** (SAM's own note says "inference, n=1 comparison"). **Add-candidate (uncertain):** promote if the December IMM week shows the same step.
````

### B-013

- Run 18, opened 2026-10-20, type ESCALATION, target `AGENTS/SAM/scripts/subagent_memory_roll.py (inferred)`, state: OPEN.
- Reader note: Only a one-phrase mention in KURA.md ("Roller run-body substring defect ... remain SAM-side"). The script name is inferred from KURA_MEMORY.md:775 "Memory run-body substring marker defect remains". Carried at KURA_MEMORY.md:424/434/443 with no date. Separate from SAM's 12/10 note on a kura_proposal_roll Topic-matching false alarm (KURA.md:508), which is logged in SAM MEMORY, not in this file's run blocks.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 445:

````text
**Queue/backlog reconciliation.** Run-16 246/247/248 and Run-17 258/259 are all landed by ID+Topic. KB-258's September 30 official ¥0 cleared its gate and SAM promoted it October 1 (`95d11fed8`); do not re-propose it. Run-15 proposed 233 remains a different Topic from the live Masu 233, but its semantics are covered by 248/240 and BOJ_OIS_README: recommend SAM disposition `NO NEW ROW — covered`, leaving the unruled text intact now. Run-15 P1–P6 received SAM September 29 application; KB-169 Notes collapse alone remains explicitly deferred. Prior inline claims that those corrections are all unapplied are dated state, not current instructions. Run-17 schema/category/257 and A1–A3 fixes are present; no repeats. Roller run-body substring defect and archive Topic/contradiction conventions remain SAM-side. Older legacy-model label/status sweep (069/120 and 010/040/049/058/112–124/128/141/142/156/172), KB-152 owner-data routing, hedge-ratio and UST-denominator gaps remain carried; no new ruling inferred.
````

### B-014

- Run 19, opened 2026-11-30, type CORRECT, target `KB-SAM-259`, state: OPEN.
- Reader note: Analysis ask, SAM's call. KURA.md:557 (Run 20): "the registered study.py re-run with 8/3 is still owed." SAM's 12/10 disposition (KURA.md:508) does not mention it. No exact new text: the outcome depends on the re-run.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 472:

````text
- **I2 KB-SAM-259 (A2), Topic + Key_Fact + Notes.** Topic → `UST behaviour around five of the six 2026 MOF yen-buying operation days — Treasuries RALLIED (descriptive, direction only); 8/3 is outside the sample; no significance claim either way [re-titled 2026-11-30: the '~2 days' scale claim was refuted by MOF's Q3 quarterly]` (the standing convention: a palimpsest that supersedes the headline amends the Topic). Key_Fact: replace the whole `SCALE CORRECTION: … not ~1% spread over a month.` passage with `SCALE CORRECTION (re-corrected 2026-11-30): the ¥15,399.3B aggregate (KB-SAM-229) covers a REPORTING window, not a spending schedule. MOF's Q3 quarterly (dated 2026-11-09) puts it on THREE days: 7/30 ¥7,975.6B, 7/31 ¥5,552.3B, 8/3 ¥1,871.4B. The earlier two-day decomposition (~¥8.45T + ~¥6.95T, about $49B/day) is withdrawn; any per-day share of a UST cash session must be recomputed from the official split, not carried.` Notes: replace `The November releases are evidence CHECKPOINTS, not a resolution.` with `The November releases have landed: MOF's Q3 quarterly (11/9) gave the per-op split and added 8/3 as a sixth 2026 operation day, outside this sample; FRBNY Q3 (11/12) put the US leg at ¥79.4B, ESF only.` ⚠️ **The row's own instruction `Once the quarterly gives the Jul-30/31 per-op split, re-run study.py …` FIRED on 11/9 and has not been run (no commit touches the study folder since 10/20).** Re-running it with 8/3 added is analysis, SAM's call; until then the direction claim covers five dates of six.
````

Line 557:

````text
- **KB-SAM-259:** the registered `study.py` re-run with 8/3 is still owed.
````

### B-015

- Run 19, opened 2026-11-30, type REGRADE, target `KB-SAM-261/262/263/264/265/266`, state: OPEN.
- Reader note: Current cells (cut -f7 KB.tsv): 261 "FILING + ESTIMATE, tagged", 262/263/264/266 "THEME", 265 "MEDIUM". Run 20 H4 restates it; SAM 12/10 (KURA.md:508): "H4 and H5 carried." Carried, with no date or condition, so OPEN. Note: KB-160, 225, 243, 244, 245 also hold non-Admiralty grades but were not named in this ask.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 491:

````text
- **F2 Confidence column:** 262/263/264/266 = `THEME`, 265 = `MEDIUM`, 261 = `FILING + ESTIMATE, tagged`, none of them Admiralty grades. If `THEME` is the intended convention for combo rows (WQ-622 A), one line under § KB.tsv FORMAT RULES would make it legal; otherwise grade them. SAM's call. 265's `MEDIUM` is the odd one out either way.
````

Line 550:

````text
- **H4 F2 carried:** 262/263/264/266 Confidence `THEME`, 265 `MEDIUM`; none Admiralty.
````

### B-016

- Run 19, opened 2026-11-30, type CORRECT, target `KB-SAM-258/259/260-266 (row order in KB.tsv)`, state: OPEN, group placement.
- Reader note: No string edit; a row move. Depends on the TRUTH MODEL rule 2 ruling (group placement). KURA.md:514 calls it deferred by SAM, but no SAM-written deferral was found.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 492:

````text
- **F3 Block placement:** 259, 258 and 260–266 are appended at the file end, outside their category blocks (Truth Model rule 2). Cosmetic; move only during a deliberate pass.
````

### B-017

- Run 19, opened 2026-11-30, type CORRECT, target `KB-SAM-225`, state: OPEN.
- Reader note: Run 20 line 556: "Q2 pointer still owed (Run 19, deferred)". SAM's 12/10 disposition does not mention it. The source gives no exact Notes string.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 497:

````text
- BIS GLI 2026-Q2 in `BIS_GLI.tsv` (script-written 11/25): JPY credit to non-bank non-residents ¥70.01T ($441.3B at 158.65), up from Q1's ¥65.91T, about +6.2% in yen terms. Feed value (Gate 4) and not noted in STATUS; SAM may want a one-line Notes pointer on KB-225, which is a correct Q1 record.
````

Line 556:

````text
- **KB-SAM-225 (BIS):** Q2 pointer still owed (Run 19, deferred).
````

### B-018

- Run 20, opened 2026-12-10, type COLLAPSE, target `KB-SAM-262/263/265`, state: OPEN.
- Reader note: KURA proposes nothing now ("SAM's call; nothing proposed now") and times it for after 12/18. SAM 12/10 (KURA.md:508): "H4 and H5 carried." Classed OPEN because SAM carried it without setting the date himself.

Source text, copied verbatim from `AGENTS/SAM/workbook/KURA.md` (whole line):

Line 551:

````text
- **H5 size, for after 12/18:** the combo rows have become running logs: KB-265 Key_Fact 4,187 characters, KB-263 Key_Fact + Notes 6,813, KB-262 Notes 4,989. Once 12/18 resolves the December and 160 themes, they are palimpsest-collapse candidates (theme frame + outcome in the row; members stay in the dated research files). SAM's call; nothing proposed now.
````


## (d) Hard calls, and why

1. **Rolled stubs, Runs 2-12, scored 0 items.** The stubs claim "verified landed". They were written on 2026-08-27 by the first `kura_proposal_roll.py`, which proved landing by ID presence only. Commit 056bb0f786 says so and fixed it on 9/11, and it re-proved only Runs 13 and 14 by content. Under the known ID-collision trap, the Run 2-12 "landed" claims are ID-only and were not re-proved by content. The asks themselves sit in `KURA_PROPOSALS_ARCHIVE.md`, which this reader did not open. A content re-check of that archive is the only way to close this.
2. **Run 7 add-candidates counted as items.** KURA's self-note (KURA_MEMORY.md:295) calls them "declined", but KURA.md:235 points SAM at them as flagged candidates. Two are MOOT on artifacts. The Brent shrug (B-001) has no SAM ruling and stays OPEN.
3. **Run 16 item 7(a) and 7(b) (B-008, B-009) are OPEN.** KURA declined both and listed them "so SAM can overrule". No SAM ruling exists, and silence is not closure. SAM will most likely just confirm the declines.
4. **KB-240 (Run 16 item 4) is APPLIED, although KURA proposed "no change".** The ask was for SAM to rule. SAM ruled, and went further than asked: "MAGNITUDE QUALIFIED — I OVERRODE KURA" (056bb0f786).
5. **B-002 (KB-169 collapse) is DEFERRED, not OPEN.** SAM's own note in the row defers it on a condition (a before-image plus a careful read). The condition has no date.
6. **B-012 (CME OI candidate) is DEFERRED.** SAM's calibration "held at n=1 as KURA advised" adopts KURA's gate, which is the December IMM week.
7. **B-018 (H5) and B-015 (F2/H4) are OPEN, not DEFERRED.** SAM wrote only "carried". H5's own after-12/18 timing is KURA's, and SAM did not restate it as a gate.
8. **Carried items (B-004, B-005, B-006, B-007, B-013) are OPEN.** KURA_MEMORY.md:438 says they "remain deferred, not silently closed", but that deferral has no date or condition. It is also unclear whether SAM or KURA wrote that line.
9. **Run 15 P6 on KB-183 was split.** The Topic and rule edits are APPLIED. The trailing "Source refresh ... still owed" (B-003) is a separate ask, and the row's Source field still cites the June prints.
10. **Run 19 Escalation 2 is APPLIED on the charter half only.** The theme is in `AGENTS/SAM/CLAUDE.md:61`. The "one line to PROME" half was not verified.
11. **The Run 16 item 7(b) owner-surface claim was not confirmed.** KURA said the correction was annotated at the owner surface, but DOCKET line 328 shows no such annotation. Line 34 was not checked.

## (e) Contradictions noticed inside the file

1. **Run 14's stub (lines 263-265) says it was rolled 2026-08-27, but Run 14 is dated 2026-09-02.** Every stub carries 08-27. Commit 42b5777eff ("both rollers stamped their own BUILD date on every archive pointer they ever wrote") explains it: the date is the tool's build date, not the roll date.
2. **Run 3's stub names KB-SAM-184 and 185, and Run 4's stub also names KB-SAM-185.** One ID is credited to two runs. Either one proposal was restated, or the ID-only roller matched a different row. Not resolved here.
3. **Run 7 (line 233) speaks of "Run-6's 6 NEW + 1 v1.6-DRAFT proposals" (7 items) and says the Run-6 blocks "are retained for audit".** The Run 6 stub (line 229) lists 6 rows (195-200), and the block is no longer retained in this file.
4. **Run 16 cites "ESCALATION 1" (lines 338 and 345), but no ESCALATION 1 is written in KURA.md.** It is in `KURA_MEMORY.md:602`.
5. **SAM's Run 20 disposition (line 508) names "Escalation 2 (kura_proposal_roll Topic-matching false alarm)", but the Run 20 block's own escalation (2) (line 593) is `LEDGER_CADENCE.md`.** The roller item is not in this file's Run 20 block.
6. **The queue header (line 209) is contradicted by practice.** It says to paste each row "into the correct KB.tsv category block" and then "delete it from here". In practice, blocks stay with SAM's inline dispositions and are moved out by the roller, and rows are appended at the file end (Run 17 line 387, Run 19 F3). B-011 asks SAM to settle this.
7. **Earlier blocks' "still unapplied" statements are now false.** Run 16 line 372 and Run 17 line 403 say Run-15 P1-P6 are unapplied. Run 18 line 445 already flags this as dated state.
8. **KB-261's Key_Fact still states "25% at Arm about $145".** Its own Notes supersede that figure. Run 19 E3 said collapsing the Key_Fact is SAM's call, but did not ask for it as a separate edit, so it is not queued here.
9. **KURA.md:514 (KURA) says F2, F3 and F4 are "open as SAM deferred them", but no SAM-written deferral of F2 or F3 was found.** Commit ef33056bf3 is silent on them. F4 was later applied on 12/10.
