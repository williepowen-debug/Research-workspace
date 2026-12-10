# M2-A notes: KURA_MEMORY.md § PENDING and § STANDING MONITORS, item sort

Reader A for DAEDALUS, 2026-12-10 (`date` 15:24 EST at write). Read-only everywhere except the three M2_A files. This is a draft sort for SAM to rule on; it is evidence for a decision, not the decision.

Files: `M2_A_OPEN.tsv` (53 rows: 46 OPEN, 7 DEFERRED) · `M2_A_CLOSED.tsv` (130 rows: 88 APPLIED, 4 DECLINED, 38 MOOT). Line numbers are `AGENTS/SAM/workbook/KURA_MEMORY.md` as of HEAD `7e53a42085` (the file was 1,020 lines / 247,581 bytes when read). `KURA.md` line numbers are `AGENTS/SAM/workbook/KURA.md` at the same time.

## (a) Coverage

| Range (KURA_MEMORY.md) | What | Read |
|---|---|---|
| 412–560 | § PENDING: Run 20, 19, 18 blocks, the SELF-AUDIT through A6 | whole (Read tool, one chunk) |
| 561–630 | SELF-AUDIT A7–A9, Opened Run 17, 16, 15, 14 | whole |
| 631–704 | SAM RULINGS Run-10 and Run-11, Opened Run 12, 11, 10 | whole |
| 705–763 | Carried from earlier runs; STANDING MONITORS Run-20 and Run-19 layers | whole |
| 764–845 | Run-18, 17, 16, 15 layers; the two struck SPOT-STALENESS blocks | whole |
| 846–908 | `### Monitors` base block to the section end | whole |

Scope fully read: lines 412–908, no gaps. Context read (not whole, for dispositions only): KURA_MEMORY.md 1–45 (header and the Run-12 SAM rulings blockquote at L14–40), 42–98 (CHANGES SINCE, Run 20, 19, 18 blocks), 99–183 (Run 17, 16, 15 blocks, lines cut at 1,500 characters), 909–924 (CALIBRATION Run 18 and Run 17), 1004–1020 (archive pointers), 218–411 by grep only. KURA.md: lines 1–11, 30–63, 108–128, 160–206 (grep for "roll"), 209, 324, 372, 453–504 (Run 19, row bodies skipped), 505–600 (Run 20), 600–625; the rest by grep. KB.tsv and KB_ARCHIVE.tsv by ID with awk; SAM commit messages via `git show -s`. Not read: KURA_MEMORY.md 184–217 (Run 14 LAST RUN block, outside scope), KURA_PROPOSALS_ARCHIVE.md, KURA_MEMORY_ARCHIVE.md beyond a grep. The Run-13 PENDING block that the self-audit mentions is no longer in the file (rolled), so it is not in this sort.

**Counting rules used.** (1) One item = one distinct ask. A block heading is never an item. (2) PENDING items are counted once, in the block where they were first opened inside this section; later restatements ("Carried unchanged", Run-18 reconciliation lines, H4) are cross-references, listed under each block. (3) Monitors are counted once, in the NEWEST layer that mentions them, and take their state from that layer, as the brief instructs; older mentions are listed as lineage. (4) When a PENDING bullet is only a pointer to text in `KURA.md` (C-INT, C-SPR, P1–P6, C1–C3, new-row proposals), it is one pointer item; its state comes from SAM's disposition line, and the row proposal itself is left to reader B. (5) The two "✅ SAM RULINGS" blocks are SAM's rulings, not KURA asks; they hold 0 items and serve as evidence.

## (b) Conservation tables

### § PENDING

| Block heading (line) | Items | OPEN | DEFERRED | APPLIED | DECLINED | MOOT |
|---|---|---|---|---|---|---|
| Opened Run 20 (2026-12-10) — awaiting SAM disposition (L414) | 15 | 1 | 1 | 13 | 0 | 0 |
| Opened Run 19 (2026-11-30) — awaiting SAM disposition (L426) | 14 | 0 | 3 | 11 | 0 | 0 |
| Opened Run 18 (2026-10-20) — SAM DISPOSITIONED (L436) | 3 | 0 | 0 | 3 | 0 | 0 |
| 🔍 SELF-AUDIT 2026-09-11 (L446) | 16 | 12 | 0 | 4 | 0 | 0 |
| Opened Run 17 (2026-09-29) (L589) | 14 | 1 | 1 | 11 | 1 | 0 |
| Opened Run 16 (2026-09-11) (L600) | 12 | 4 | 0 | 8 | 0 | 0 |
| Opened Run 15 (2026-09-08) (L610) | 3 | 1 | 0 | 1 | 1 | 0 |
| Opened Run 14 (2026-09-02) (L620) | 7 | 1 | 0 | 4 | 0 | 2 |
| ✅ SAM RULINGS on Run-10 (L631) | 0 | 0 | 0 | 0 | 0 | 0 |
| ✅ SAM RULINGS on Run-11 (L652) | 0 | 0 | 0 | 0 | 0 | 0 |
| Opened Run 12 (2026-08-20) (L664) | 7 | 0 | 0 | 6 | 0 | 1 |
| Opened Run 11 (2026-08-17) (L678) | 7 | 0 | 1 | 4 | 1 | 1 |
| Opened Run 10 (2026-08-04) (L690) | 13 | 3 | 0 | 10 | 0 | 0 |
| Carried from earlier runs (L705) | 20 | 4 | 1 | 12 | 1 | 2 |
| **PENDING total** | **131** | **27** | **7** | **87** | **4** | **6** |

Cross-references not counted again: Run 20 H3 = Run 19 F4; H4 = Run 19 F2; Run 20 KB-259 checkpoint = Run 19 C-INT re-run; Run 20 and Run 19 "Carried unchanged" lists; Run 18 bullets on the roller marker defect, legacy sweep, archive convention, KB-169; Run 17 flag ④ = Run 15 P1–P6 (the two updates P2/P5 went in with it; KB-206 now carries 4.005); Run 17 L598 self-audit status line; Run 16 flag ② = Run 14 KB-051 dead-Brent; Run 16 P1–P6 restatement and carried list; Run 15 LANDED lines, 169 distinction (= A-026), 183 amendment (inside P1–P6), carried owner decisions; Run 14 KB-176 / KB-206 #2 / KB-199 Topic (= Run 12 items), KB-183 (= Run 10 item); Run 12 KB-152 (= Carried item); Run 11 KB-200 (= Run 10 item).

### § STANDING MONITORS

| Block heading (line) | Items | OPEN | DEFERRED | APPLIED | DECLINED | MOOT |
|---|---|---|---|---|---|---|
| Run-20 monitor audit (2026-12-10) — current layer (L731) | 15 | 15 | 0 | 0 | 0 | 0 |
| Run-19 monitor audit (2026-11-30) (L748) | 1 | 0 | 0 | 0 | 0 | 1 |
| Run-18 monitor audit (2026-10-20) (L763) | 2 | 2 | 0 | 0 | 0 | 0 |
| Run-17 monitor audit (2026-09-29) (L778) | 3 | 0 | 0 | 0 | 0 | 3 |
| Run-16 monitor audit (2026-09-11) (L793) | 2 | 0 | 0 | 0 | 0 | 2 |
| Run-15 monitor audit (September 8) (L808) | 2 | 1 | 0 | 0 | 0 | 1 |
| ⛔ ~~SPOT-STALENESS staging~~ BLOCK STRUCK (L825) | 0 | 0 | 0 | 0 | 0 | 0 |
| ~~🔧 SPOT-STALENESS values staged~~ STRUCK (L835) | 4 | 0 | 0 | 0 | 0 | 4 |
| ### Monitors (L846) | 23 | 1 | 0 | 1 | 0 | 21 |
| **MONITORS total** | **52** | **19** | **0** | **1** | **0** | **32** |

Run-20 layer's 15: intervention record, BOJ December/Totan, oil-in-yen, ME crude share, food-tax bill, long end, insurers, GPIF, SoftBank, BIS, frozen-surface guard, JICPA, hedge ratio, CME OI step, rollers. The Run-20 row "Frozen / long-cycle" also names the UST denominator and KB-152 routing; those are counted once as PENDING items A-032 and A-033. The L825 block is a ruling record; its one live item (wage prints) is re-anchored and counted under Run-16. FLOW-5.02 in the L835 block is the same ask as PENDING Run 11 escalation 2 (counted there).

### Grand total

| | Items | OPEN | DEFERRED | APPLIED | DECLINED | MOOT |
|---|---|---|---|---|---|---|
| PENDING + MONITORS | **183** | **46** | **7** | **88** | **4** | **38** |
| Rows in files | M2_A_OPEN.tsv 53 = 46 + 7 | | | M2_A_CLOSED.tsv 130 = 88 + 4 + 38 | | |

## (c) OPEN and DEFERRED items: what SAM needs to act

### A-001
Run 20 H5, KURA_MEMORY.md L420 (`### Opened Run 20` block). Source text, KURA.md:551: "H5 size, for after 12/18: the combo rows have become running logs: KB-265 Key_Fact 4,187 characters, KB-263 Key_Fact + Notes 6,813, KB-262 Notes 4,989. Once 12/18 resolves the December and 160 themes, they are palimpsest-collapse candidates (theme frame + outcome in the row; members stay in the dated research files). SAM's call; nothing proposed now." SAM 2026-12-10 (KURA.md:508): "H4 and H5 carried." No exact strings exist; KURA proposed none. Earliest useful date: after the 12/18 BOJ decision.

### A-002
KB-225 BIS Q2 pointer, KURA_MEMORY.md L421 (Run 20 checkpoints) and Run-20 monitor L744. Source (KURA.md Run 19 add-candidates): "BIS GLI 2026-Q2 in `BIS_GLI.tsv` (script-written 11/25): JPY credit to non-bank non-residents ¥70.01T ($441.3B at 158.65), up from Q1's ¥65.91T, about +6.2% in yen terms ... SAM may want a one-line Notes pointer on KB-225, which is a correct Q1 record." SAM deferral, KURA_MEMORY.md:64: "DEFERRED: ... BIS Q2 pointer on KB-225." Not in the 12/10 disposition. Verified: KB-225 (KB.tsv:162) contains neither "70.01" nor "Q2". No exact Notes text was drafted.

### A-003
KB-259 re-run, KURA_MEMORY.md L429 (Run 19) and L421 (Run 20). Source: "KB-259's registered re-run of `study.py` fired 11/9 and is unactioned; adding 8/3 is SAM's analysis." SAM, KURA_MEMORY.md:64: "DEFERRED: ... KB-259 study.py re-run with 8/3 (analysis, owed)". KURA.md:514 (12/10): "no commit under `research/outputs/2026-09-20_intervention-ust-study/` in the window". Per-operation dates for the re-run: 7/30 ¥7,975.6B · 7/31 ¥5,552.3B · 8/3 ¥1,871.4B (MOF Q3 quarterly, dated 2026-11-09), plus spring 4/30 · 5/4 · 5/6 (MOF Q2 quarterly 2026-08-07). KB-259's Topic now reads "five of the six 2026 MOF yen-buying operation days ... 8/3 is outside the sample".

### A-004
Run 19 F2, KURA_MEMORY.md L431; carried as Run 20 H4 (L420). Source (KURA.md:491): "Confidence column: 262/263/264/266 = `THEME`, 265 = `MEDIUM`, 261 = `FILING + ESTIMATE, tagged`, none of them Admiralty grades. If `THEME` is the intended convention for combo rows (WQ-622 A), one line under § KB.tsv FORMAT RULES would make it legal; otherwise grade them. SAM's call. 265's `MEDIUM` is the odd one out either way." SAM, KURA_MEMORY.md:64: "DEFERRED: F2 combo-row Confidence convention"; KURA.md:508: "H4 and H5 carried."

### A-005
Run 19 F3, KURA_MEMORY.md L431. Source (KURA.md:492): "Block placement: 259, 258 and 260–266 are appended at the file end, outside their category blocks (Truth Model rule 2). Cosmetic; move only during a deliberate pass." Rows 267–270 have since been appended the same way (KB.tsv lines 204–207). SAM, KURA_MEMORY.md:64: "DEFERRED: ... F3 block placement".

### A-006
Self-audit A2, KURA_MEMORY.md L463–480. Proposed convention (L476): "In prose, never write a heading at its literal depth. Write section references as **`§PENDING`** / **`§PROPOSED ADDS`** (section-sign, no `#` characters); reserve a line-initial `## ` for actual headings." Enforcement grep (L478): `grep -n '^[^#].*##* [A-Z]' AGENTS/SAM/workbook/KURA*.md AGENTS/SAM/METSUKE_MEMORY.md AGENTS/SAM/docket/KOYOMI_MEMORY.md`. Hard rule (L480): "never anchor an edit to these files on a heading string. Address by line number, then verify byte-conservation and the deletion list before writing." Still open at disk: KURA.md:47, 100, 102, 114, 115, 163, 169, 179 write `## PROPOSED ADDS` / `## PENDING` in prose; no anchoring rule found in KURA.md (grep "anchor"). Run 19 hit this exact trap (KURA_MEMORY.md:72, "Own write defect").

### A-007
Self-audit A5 residue, KURA_MEMORY.md L506–512. Current strings in KURA.md: L5 "re-read 119+ rows every session" (A5 proposed: drop the number); L63 "Earned: 9 runs, ~85% promote rate, 1 caught error, zero unauthorized writes." (A5 proposed for L22 and L62: "Earned across the full run history — see §CALIBRATION."; L22 was date-stamped on 9/11, L63 was not); L372 "Note the line currently reads Run 14 / 2026-09-02 and is **correct**" (inside the Run 16 proposal block, a dated assertion with no expiry); L119 hand-kept HANDS-OFF list (A5 L512: "Replace the list with the command"). SAM's own note under it (KURA.md:123) already says "Do not maintain this list by hand going forward — verify it against `boot.py --tools`", yet the list was extended by hand on 12/10 (KURA.md:121). Group kura-spec.

### A-008
Self-audit A6 proposal 2, KURA_MEMORY.md L557: "Add a closeout obligation with a name: the roll report must print `PENDING: N blocks marked closed and still resident`." Not found in `AGENTS/SAM/scripts/subagent_memory_roll.py` (grep "still resident", "marked closed": no hit).

### A-009
Self-audit A6 proposal 3, KURA_MEMORY.md L558: "`### Monitors` needs a KURA-side collapse pass — four audit layers into one current table plus an archived history ... Adjudication-free (no monitor is resolved by it, only de-layered), so I can do it on SAM's word." The section now carries six newer layers (Run 15–20) over the base block L846–905. The KURA v2 migration may make this moot; that is SAM's call.

### A-010
Self-audit A7, KURA_MEMORY.md L564. Exact old string, KURA.md:209: "SAM approves → paste the row into the correct KB.tsv category block → delete it from here." Proposed replacement (L564): "→ the roller moves the block to `KURA_PROPOSALS_ARCHIVE.md` once landing is proven by (ID, Topic)."

### A-011
Self-audit A7, KURA_MEMORY.md L565: "Add step 8b to THE JOB, a DONE= bullet, and a `- Roll preview (report-only):` line to the return template." Verified: KURA.md lines 160–206 (THE JOB, DONE=, RETURN TO SAM) contain no "roll".

### A-012
Self-audit A7, KURA_MEMORY.md L566–567: "Promote it to its own `## STATE-FILE ROLL DISCIPLINE` heading." Verified: the last `## ` heading in KURA.md is L207 `## PROPOSED ADDS`; the roller rule ("### Why this exists", "### The rule", about L600–620) is still inside it.

### A-013
Self-audit A7, KURA_MEMORY.md L568. Current KURA.md:36 "(the one autonomous act, `full` mode)" and L63 "the single autonomous act (archive already-SUPERSEDED rows)"; the precise version is KURA.md:54 ("the only place you write to a live tsv"). Ask: add the "to a live tsv" qualifier, or point to L54.

### A-014
Self-audit A8, KURA_MEMORY.md L572: "Retire it — and doing so repairs the AUTONOMY GRADIENT table in the same edit." The 9/29 repair relocated it instead (KURA.md:56 "Relocated 2026-09-29 by SAM, verbatim"); the blockquote is still at KURA.md:58 ("> ✅ **APPLIED 2026-08-20 — all five rows (KB-SAM-220/221/222/223/224) are now IN `KB.tsv`"). The table half is done; the retire half is open.

### A-015
Self-audit A8, KURA_MEMORY.md L573 (and A6 L551). The lines were L346–347 and L366 on 9/11; now KURA_MEMORY.md:603 "KB-SAM-246 / 247 / 248. ... Not promoted. Promotion takes KB.tsv 181 → 184" and KURA_MEMORY.md:622 "KB-SAM-229 / 230 / 231 — 3 new proposed adds awaiting SAM's ruling." All six rows are LIVE in KB.tsv (lines 166–168, 183–185). KURA declined to clear them itself (L573: "whether SAM's promotion closes a PENDING entry is SAM's clearing call"). The same stale-voice class also applies to the Run 17 heading at L589 ("Still OPEN: KB-SAM-258 held"), the Run 20 and Run 19 headings ("awaiting SAM disposition"); see (e).

### A-016
Self-audit A8, KURA_MEMORY.md L574: "`## CALIBRATION`'s newest entry is Run 13 (2026-08-27). No calibration note exists for Runs 14, 15 or 16." SAM has since written Run 17 (L914) and Run 18 (L911); Runs 14, 15, 16 still have none (CALIBRATION headings at L911–984: Run 18, 17, 13, 3, 2, 1, 9). Runs 19 and 20 also have none in CALIBRATION (their dispositions sit at L64 and KURA.md:508); noted, not added to the ask.

### A-017
Self-audit A8, KURA_MEMORY.md L575 (and A6 L549): "two struck blocks, 6,610 B, superseded 2026-08-20, retained." Still present at L825–833 and L835–843. Their content is MOOT (counted in M2_A_CLOSED.tsv); the ask is removal or roll of the text.

### A-018
Run 17, KURA_MEMORY.md L595: "Before `kura_proposal_roll.py --apply`: Run 16's flags ③/⑤ are unresolved ... Either resolve them first or accept that PENDING § Opened Run 16 is their index and its 'full text → KURA.md' pointer becomes '→ `KURA_PROPOSALS_ARCHIVE.md`'. The roller proves rows, not flags." Status: ③ applied (KB-240), ⑤ still open (A-020). Run 16 has not been rolled (KURA_MEMORY.md:58 receipt still proposes it). Runs 18–20 restate the caution for Runs 16–19 flag text.

### A-019
Run 17, KURA_MEMORY.md L596: "Rule it: ratify age-based rolling for run-history blocks in the spec's rule 4, or key closure to the heading or a dedicated marker line (the PENDING fix `85d79711b`)." SAM, KURA_MEMORY.md:921: "Escalation 2 (roller closure test) DEFERRED with METSUKE Run-21 item 1 as one scoped roller change." Still carried at Run 20 (L424 "roller run-body marker defect").

### A-020
Run 16 flag ⑤, KURA_MEMORY.md L605. Current KB_ARCHIVE.tsv:64 (KB-197, Status SUPERSEDED) still reads "STAYS LIVE -- re-specified, NOT superseded" and "KB-051 (Brent $120 Kharg path — now SUPERSEDED-pending)", with an in-row disclosure that amending either "would be adjudication". KB-051 is LIVE (KB.tsv:94). Possible MOOT reading: SAM's 9/29 note "KB-197 legs moot (archived Run 16)" (L919) refers to the P1 legs, not this flag; see (d).

### A-021
Run 16, KURA_MEMORY.md L606: "Proposed KB-SAM-247 obligates a palimpsest at KB-SAM-211 — its *cannot source or automate* sentence and its *no independent baseline exists* premise are both falsified on the sourcing half (the automation half stands). Adjudication ⇒ flagged, not drafted as an edit." Current KB-211 (KB.tsv:148): "which SAM cannot source or automate (7/11 NOT-BUILD finding), so the projection alone cannot separate an op from a large ordinary fiscal day." No KB-247 or "Yagi" reference in KB-211. No exact new string was drafted.

### A-022
Run 16, KURA_MEMORY.md L607: "APPEND the 9/9 `CURRENT UNAVAILABLE` instance to existing `finding_regression_test_pinned_to_a_live_surface_rots_on_the_next_edit`". The memory file exists; it holds a PROME 9/9 FleetOps instance and no "CURRENT UNAVAILABLE" text. Routing is SAM's or Will's call (auto-memory carve-out ③ applies to the author).

### A-023
Run 16, KURA_MEMORY.md L607: "APPEND ESCALATION 1 as a worked instance to existing `finding_required_field_satisfied_by_a_pointer_passes_every_presence_audit`." The file exists; grep for KB-SAM-233, landed_ids, kura_proposal, "ID collision": no hit.

### A-024
Run 15, KURA_MEMORY.md L617 ("legacy automatic-trigger/model rows need an owner status/label sweep"); first stated in KURA.md:324 (Run 15): "KB-069/120 still say JGB selling proves stress/deleveraging rather than rotation; KB-010/040/049/058/112–124/128/141/142/156/172 contain legacy entry, automatic forced-selling, or deferred-channel language ... SAM should rule a bounded legacy-model status/label sweep; KURA has not inferred individual SUPERSEDED statuses". Carried at Runs 16, 18, 19, 20. L438 (Run 18 block) says "Legacy label/status sweep ... remain deferred, not silently closed", but no SAM line deferring it was found, so OPEN. All named rows are LIVE.

### A-025
Run 14, KURA_MEMORY.md L629: "The judgment question for SAM: is the Topic-collapse convention scoped to LIVE rows only, or does it govern archive-side too?" Current KB_ARCHIVE.tsv:63 Topic: "Convexity-Tail Survival EV Table (v1.6 frame SURVIVED — finalized) — per-route P×move, modal bleed, sensitivity". Carried at Runs 15 ("archive Topic convention remains an owner choice", L177), 16, 18. Pairs with A-020 (Group archive-convention).

### A-026
Run 11, KURA_MEMORY.md L685 (closing parenthesis): "the row's Notes are now a deep multi-generation palimpsest ... ripe for a collapse to a clean Key_Fact plus one-line provenance. Collapse = adjudication ⇒ SAM's call." Restated Run 15 L615 ("P5 proposes a current Topic/clean latest-result view with prior text preserved"). SAM, KURA_MEMORY.md:919: "P5's KB-169 Notes COLLAPSE deferred (8.6K; needs a careful read)." Carried at Runs 18, 19, 20. Proposed text is in KURA.md § Run 15 P5 (reader B's section).

### A-027
Run 10, KURA_MEMORY.md L695: headline "lifers net-SOLD ~¥201B / both buyer pools selling at once" does not survive the two-month window: "Apr **+¥327.2bn** offsets May **−¥201.2bn** = net **+¥126bn BUYING** [DEWEY 7/10, v1.6.7]. The 7/2 overlay softened it to 'rotation sell-leg'; the flow data goes further — the aggregate SIGN is positive. Foreign-outflow leg unaffected." Current KB-205 (KB.tsv:129) Topic: "Demand-Vacuum Flow Confirmation — Lifers Net-SOLD ~¥201B Super-Long May 2026; Foreign First 16mo Outflow"; no "327" or "126" in the row. Not mentioned in the Run-10 rulings (L631–649) or any later block: silence, so OPEN.

### A-028
Run 10, KURA_MEMORY.md L703 (a): "PACKET-C 'marginal-recycling subtraction' — at ~4% JGB vs ~5% UST the FX hedge cost eats the pickup ⇒ the marginal Japanese yield-buyer stays HOME, reducing UST recycling (not selling the stock); a higher JGB floor is mildly UST-NEGATIVE at the margin. Lean: KB-207 palimpsest (5th leg), not a standalone row." KB-207 (KB.tsv:144) has no "recycl" text. No SAM line found.

### A-029
Run 10, KURA_MEMORY.md L703 (b): "Takaichi political ceiling FADING (Reuters via STATUS § BOJ) — touches SAM's #1 failure cluster and the root-CLAUDE.md 'BOJ >0.75% = Takaichi ceiling' threshold, but single-outlet characterisation-grade; wants a primary or 2nd outlet first." No SAM line found. The BOJ has since raised rates twice (KB-270), which may overtake it; that is a thesis question, so it stays OPEN.

### A-030
Carried, KURA_MEMORY.md L712: "Hedge-ratio <30% claim from Jun 1 news sweep conflicts with KB-065/066 authoritative 44.4%. Source: ainvest.com via Jun 1 sub-agent sweep. Needs primary-source verification before any KB update." Related monitor A-047 (Group hedge-ratio).

### A-031
Carried, KURA_MEMORY.md L713: "KB-076 / KB-077 / KB-083 / KB-090 / KB-094 palimpsest collapses — KURA flagged ripe for collapse but SAM elected to defer until next refresh window. (Carried Run-1 → Run-3; no change.)" The deferral is reported by KURA only; no SAM line found, so OPEN, not DEFERRED. All five rows are LIVE with "FY2025 UPDATE 2026-05-28 ... superseded" Notes (KB.tsv). See (d).

### A-032
Carried, KURA_MEMORY.md L714: "UST denominator gap (KB-061/062/139/140) — $450B vs $600-810B not closed by FY2025; status-downgrade to ESTIMATE-RANGE pending or pointer-row consolidation." Also in the Run-20 monitor row "Frozen / long-cycle" (L745). All four rows LIVE.

### A-033
Carried, KURA_MEMORY.md L717; routing angle added Run 12 (L674) and by SAM's Run-10 ruling (L645: "it is BROCK/HANS domain, so SAM should route the read, not grade it off a skim"). Current KB-152 (KB.tsv:120) Notes still contain "RE-GRADE pending Q2-end 2026-06-30 (KURA Run-6)" and "route the Q2-actuals read to BRO[CK/HANS]". Carried at Runs 15–20 as "KB-152 routing". Ask: a one-line spawn to BROCK/HANS, then re-grade.

### A-034
Carried, KURA_MEMORY.md L723: "`finding_counter_frame_3_question_disposition` **DEFERRED to post-BOJ** for its second worked instance (two-instance standard; post-BOJ disposition wave — Branch-C scoring, CH-005, Channel-1 retire — supplies it)." First surfaced Run 4 (KURA_MEMORY.md:320, the OS.1 closure three-question rubric). Will's deferral, not SAM's. No memory file of that name exists in `memory/auto/` (and no "counter_frame" text anywhere there).

### A-035
Monitor, Run-20 layer L735 "Intervention record". Lineage: Run-19 L752, Run-18 L767, Run-17 L788, Run-16 L806, Run-15 L817. State: "MOF 10/29–11/26 ¥0 (11/30, PRIMARY) ... Next official total ~12/30 (window 11/27 to about 12/25–12/28, INFERRED); daily dates only in the Q4 quarterly, February 2027. Japan's funding source OPEN". The C-SPR and K1 residue named there was applied on 12/10 (KURA.md:508).

### A-036
Monitor, Run-20 L736 "BOJ December". Lineage: Totan rows Run-19 L755, Run-18 L770, Run-17 L786, Run-16 L798 (and Run-15 "BOJ source" for the replacement feed). State: "SAM-43 OPEN (PREDICTIONS, never KB). Decision 12/18 with National CPI. After it: KB-270 ... gets its fourth point on the same horizons; KB-263/265 combo rows resolve and become collapse candidates (H5). Never harvest a band or odds figure." Ties to A-001.

### A-037
Monitor, Run-20 L737 "Oil-in-yen / VECTOR-5": "November customs 12/16 08:50 JST: SAM owes PROME the gap read; one print not conclusive. KB-256 N3 pending. The +22% premium stays unresolved." N3 was applied 12/10 (KB.tsv:193), so that clause is stale; the 12/16 read is the live part.

### A-038
Monitor, Run-20 L738 (lineage Run-19 L757): "Aug 62.6 · Sep 62.0 · Oct 79.6%. November prints 12/16. Re-read monthly, never re-carry."

### A-039
Monitor, Run-20 L739 (lineage Run-19 L754, Run-18 L769): "Lower House passed 11/6; Upper House; Diet ends 12/12 (enactment or not is a dated fact for KB-260 next run). Funding unspecified."

### A-040
Monitor, Run-20 L740 (lineage Run-19 L756, Run-18 L771): "30Y 12/8 AMBIGUOUS (BTC 4.432×); 20Y 12/17; FY2027 issuance plan ~12/25 INFERRED. Feed territory; KB-266 members only." KB-266's new matters-if fact names the same two dates.

### A-041
Monitor, Run-20 L741 "Insurers". Lineage: Run-19 L753, Run-18 L768, Run-17 L791, Run-16 L806, Run-15 L822, base L884 ("Mid-tier ESR window", carried with "(No update Run-8)", so opened at or before Run 8; exact opening run not established). State: "TRACKER unchanged in the window; September-end disclosures (TRACKER's 12/07 read date) not seen harvested. Channel 1 test unmet. ... November investor-type release ~12/8–12/10 INFERRED, not yet in STATUS."

### A-042
Monitor, Run-20 L742 "GPIF". Lineage: base L898 ("GAP LARGELY CLOSED (Run 10), downgrade to low-priority carry ... Carry only for a genuine GPIF policy-weight change"), Run-15 L822. State: "FY2026 Q2 landed 11/06 ... no SAM reading yet (KB-236 checkpoint). Q3 ~early February 2027." The KB-236 pointer was applied 12/10.

### A-043
Monitor, Run-20 L743 (lineage Run-19 L758): "KB-262 review lapsed (H1). Q3 results ~mid-February 2027. Own-basis LTV is a rolled estimate; never 'SoftBank reported'." H1 applied 12/10 (new review 2026-12-21).

### A-044
Monitor, Run-20 L744 (lineage Run-19 L759): "Q2 ¥70.01T in BIS_GLI.tsv; KB-225 pointer owed. Q3 ~late Feb/March 2027 INFERRED." Pointer = A-002.

### A-045
Monitor, Run-20 L745 first clause; lineage Run-19 L760, Run-18 L772, Run-17 L791, Run-16 L805, Run-15 L814/815, ⛔ block L827. Rule: no refresh, re-stage or re-escalate; `VX.tsv` unfreeze condition "a script or boot step actually READS this file — a consumer, not an intention" (L827). KURA.md commit 106b428e7c (12/10) stopped KURA loading FLOW and VX. A standing guard rather than an event monitor; SAM may convert it to a spec rule and close it.

### A-046
Monitor, base L882 "JICPA finalization (KB-108, KB-125) — no FINAL standard reported post comment-close (Mar 17)"; still named in Run-20 L745 "JICPA ... persist". Opened at or before Run 8.

### A-047
Monitor, base L886 "FY2026 hedge ratio — Mar-2026 full-year aggregate not released. Surface when next industry aggregate prints. Next trigger: H2 FY2026 plans (~Oct-Nov 2026)." Still named Run-20 L745. The H2 plans landed (KB-173 E4, applied 11/30) without an aggregate hedge ratio in the KB-173 append text. Group hedge-ratio with A-030.

### A-048
Monitor, Run-17 L790 (add-candidate watch, n=1), still named Run-20 L745: "December IMM-week CME OI step ... is mid-December, still future." Test: "Tuesday-before-delivery OI vs the following week. Promote to a Framework row extending KB-218 only if it repeats."

### A-049
Monitor, Run-20 L746 "Rollers: Report-only; see Run 20 receipt." Lineage Run-19 L761, Run-18 L775. Run 20 receipt (KURA_MEMORY.md:58) adds a new false alarm: the proposal roller marks Run 17 "ID COLLISION — KB-SAM-259" because re-titled Topics fail the Topic match; SAM logged it "in SAM MEMORY as owed tool work" (KURA.md:508). Related asks A-008, A-018, A-019 (Group roller).

### A-050
Monitor, newest mention Run-18 L773 "CFTC drift instrument": "Latest October 13 WoW −12,118 is within ±12,160; no two-consecutive-B0 result demonstrated in harvested evidence. Older one-more-run monitor has no named consumer; park as instrument guard, not a new research task or gate." Lineage: base L855 residue (B0 ≥3 prints triggers a two-print check), Run-15 L821, Run-16 L801 (KB-243 code), Run-17 L789 ("Carry once more, then drop unless SAM names a consumer"). Parked by KURA, never closed by SAM.

### A-051
Monitor, newest mention Run-18 L774 "Oil / proxy": "named December contract guard passed, but oil-slate benchmark repair remains owed. No owner sustain ruling harvested; price alone does not fire. Funding proxy remains expired/manual-only; direct offshore basis missing." Lineage: base L853 (third $90 crossing), Run-15 L819, Run-16 L802, Run-17 L787. Not in the Run-19 or Run-20 layers, which do not say it closed. The "oil-slate benchmark repair" may be the 12/8 oil-in-yen proxy repair (KURA_MEMORY.md:44); not verified as the same thing.

### A-052
Monitor, newest mention Run-15 L821 "CFTC deadband / JGB month-boundary: KB231/230 landed. Keep their existing conditional checks". Origin base L854: "any future dark period spanning a month boundary is a re-verification trigger — the fail-closed basis control depends on the LAST KNOWN-GOOD SESSION being genuinely known-good". A standing guard; SAM may close it as carried by KB-230 and the script's fail-closed control.

### A-053
Monitor, base L903: "NISA retail outward flow reconciliation (Run-6) — KB-SAM-193 added with reconciliation flag. Surface until reconciliation resolves. (No update Run-8.)" No newer layer mentions it; KB-193 (LIVE) Notes still carry the reconciliation nuance. Silence, so OPEN.

## (d) Hard calls

1. **Self-audit A1–A8 as 16 separate asks.** The self-audit (L446–586) is one block with sub-proposals; I split it into one item per concrete proposal and found 12 still open at disk. Of the 12, A-007, A-010 to A-014 are KURA.md spec edits that the KURA v2 rewrite may supersede wholesale; A-009, A-015, A-017 concern this state file, which the migration itself replaces. If SAM rules the v2 spec replaces KURA.md and KURA_MEMORY.md, about nine of these become MOOT by that ruling, not before.
2. **"Carried" without a SAM deferral line.** Run 20 H5 (A-001), the legacy sweep (A-024) and KB-076 collapses (A-031) are described as deferred or carried, but the only deferral text is KURA's own or a bare "carried", so they are OPEN. Items where SAM wrote "DEFERRED" without a date (A-002 to A-005, A-026) are marked "DEFERRED no date given"; SAM may prefer OPEN.
3. **KB-197 archive contradictions (A-020) and KB-209 perimeter palimpsest (CLOSED, MOOT).** A-020 could be read as moot under SAM's "KB-197 legs moot (archived Run 16)", but that line is about the P1 legs; the row still contradicts itself, so OPEN. The Run-12 KB-209 perimeter palimpsest was approved (L28) but its text never appears in KB-209; the perimeter answer lives in KB-229 and 209 was later consolidated, so MOOT, not APPLIED.

Also hard: monitors parked or dropped by KURA without SAM closure (A-050, A-051, A-052) stay OPEN; the Run-16 fiscal-baseline residue "Sep-7/8 attribution remains OPEN" I treated as closed with the monitor, since MOF's Q3 quarterly lists only 7/30, 7/31 and 8/3 as Q3 operation days (KB-269 Source, KURA.md:512); that reading is mine and SAM should confirm. A7(vi) (the spec omits KURA's auditor role, L569) and A9 (what KURA cannot self-verify) carry no ask and are not counted.

## (e) Contradictions noticed

1. **Stale headings.** L414 and L426 say "awaiting SAM disposition", but SAM applied Run 20 today (commit e0994b8e2e, KURA.md:508) and Run 19 on 11/30 (L64). L589 says "Still OPEN: KB-SAM-258 held for the MOF monthly", but KB-258 was promoted 10/01 (commit 95d11fed84). L603 and L622 still say "Not promoted" and "awaiting SAM's ruling" for six LIVE rows (A-015).
2. **KURA's own status line over-claims.** L598 (Run 17) says A5 "(transcribed values at L5/L7/L22/L62/L89) **applied** (`42b5777ef`)". The commit diff changes L7, L22 and the L89 gate cell only; KURA.md:5 still reads "re-read 119+ rows" and L63 still reads "Earned: 9 runs, ~85% promote rate" (A-007).
3. **A4 on-disk residue.** The roller code fix landed, but KURA_MEMORY.md:1008 still says "rolled 2026-08-20" for a roll the self-audit (L500) measured as the 8/27 event, and all 12 `ROLLED TO` stubs in KURA.md still read 2026-08-27, including the Run 13 and 14 stubs A4 says were written 9/11. Only L1012 was hand-corrected. Not counted as a separate item; SAM may want it.
4. **HANDS-OFF list.** KURA.md:123 says "Do not maintain this list by hand going forward"; KURA.md:121 records a hand extension on 12/10. KURA.md:182 (DONE=) still says "10 as of 2026-08-04" (self-caveated) while the list now has 15.
5. **Run-20 monitor rows already partly overtaken the same day.** L737 "KB-256 N3 pending", L742 "no SAM reading yet (KB-236 checkpoint)", L743 "KB-262 review lapsed (H1)" were all applied by SAM's 12/10 disposition.
6. **Self-audit table line numbers are 9/11 numbering.** A2's table (L467–472) and A5/A7 cite line numbers that no longer match either file (for example "`## PENDING` ... L342"); anyone acting on them must re-locate by text.
