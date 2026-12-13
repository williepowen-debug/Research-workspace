# Shared-guard-standard floor check: reader report (2026-12-12)

**Written:** 2026-12-12, started 21:42 ET, written ~21:55 ET (`date`), by a read-only reader for DAEDALUS (Claude Code, claude-opus-5-5). **Scope:** `BLUEPRINTS/STRICT_TEXT.md` (35 lines, 11,730 B), `BLUEPRINTS/STATE_VOCABULARY.md` (311 lines, 42,037 B) and `BLUEPRINTS/CHECK_STANDARD.md` (128 lines, 27,694 B). Each was read whole to its final line (STATE_VOCABULARY in three bounded reads: 1-120, 120-219, 220-311). **Registry row:** `sweeps/REGISTRY.tsv:12` (cadence 45d, last_run 2026-10-28). **HEAD at start:** `2bfa92190d`. **HEAD at write:** `56cd98ffac`. A live session made 6 commits during this run, none touching the three files or a graded surface (`git diff --stat 2bfa92190d HEAD -- <graded paths>` empty). md5: STRICT `c73c2ee4…` (unchanged since 10/28), STATE_VOCABULARY `eb68be2e…`, CHECK_STANDARD `ac521574…`. **Writes:** this file only. No git write was made.

Claim tokens follow STATE_VOCABULARY Class 13: `VERIFIED` = checked at the artifact in this run; `SEARCH-NOT-FOUND` = the pattern returned rc=1 read bare, with a positive control on the same surface returning a hit.

## Summary

| Leg | Verdict | Count |
|---|---|---|
| 1. Internal integrity | DEFECT | 17 in-file defects (0 HIGH · 6 MED · 11 LOW). Of the 12 fixes claimed applied on 10/28: 10 fully applied, 2 partly (F3, F11). F6, F14 and F15 are still open |
| 2. Drift since last service | DEFECT (record gap) | 3 commits since 10/28 00:00: the 10/28 SERVICE (recorded), a 10/30 CORRECTION and a 12/02 SERVICE. The last two are not in the registry row |
| 3. Consumer conformance | DEFECT | CLEAN: PATTERNS, FLEET_MAP Conf, gate verdicts, KREW/QUBE PREDICTIONS and pattern labels. Unregistered tokens in use: REGISTRY `retired` ×7 · CHECKS 3 cells · CHART_MARKS `MET`/`FILLED` (machine-read) + `CORRECTION`/`NOTE` · ROSTER cadence `UNDECLARED` · 31 Basis cells off their header enum |
| 4. Glyph registration | DEFECT (narrow) | USER.md and Class 9 ext agree on all 12 entries. Gaps: `⛔ waits: <who>` (machine-parsed) is registered nowhere; ⏰ ❓ ℹ️ ✍️ are registered but not declared in USER.md. STATUS.md and WILL_QUEUE.md first 80 lines: no unlisted state glyph |
| 5. CHECK_STANDARD citations | CLEAN (0 dangling) | 444 lines in 250 files; 336 section/line cites in 179 files; every § cited exists. 3 open advisories |
| 6. STRICT_TEXT self-conformance | DEFECT | 8 packets, 17 findings: R2 ×9 (6 minor) · R5/Class 9 ×3 · R1 ×2 · R6 ×2 · R9 ×1. 13 of the 102 DAEDALUS packets since 12/01 use a colored circle as the priority mark |

**Size re-measure (STATE_VOCABULARY.md:9):** 42,037 B = 77.5% of the 54,250 B single-read cap (129.1% of the 32,550 B boot budget; exempt as a REFERENCE REGISTRY, `READ_CAP.md:48`). It grew +3,844 B in 45 days (38,193 → 42,037). At that rate the cap is ~143 days (about 3 sweeps) away. **No split is needed now.** G1 below adds about 1 KB. Suggested re-trigger: split by class if the file passes ~48,000 B (88%).

---

## Leg 1: Internal integrity

**Numbering.** STRICT rules 1-10 + 6b are contiguous (`:17-27`). CHECK_STANDARD §1-§14 are contiguous (`:9 … :120`). **STATE_VOCABULARY is not:** Classes 1-13 (`:15 … :254`) are followed by Class 15 (`:269`), with no Class 14. `grep -n -E 'Class 1[45]'` over BLUEPRINTS/*.md, CLAUDE.md, OPERATIONS.md, STATUS.md and HANDOFF.md hits only `:269`. F13 was numbered on the assumption that F6 would be Class 14, and F6 was deferred. `VERIFIED`.

**Cross-references (`VERIFIED`, 46 targets checked for existence):** all named ruling records, design docs, ledgers and scripts resolve. That includes SL-5, REGISTRATION_CHECKLIST row 15 (`:25`), READ_CAP rule 7 (`:13`) and its registry row (`:48`), PREDICTION_DISCIPLINE's WQ-298 bullet (`:39`), DESK_HARDENING_PATTERNS H-6 (`:75`), AUTO_MEMORY § Writing memory files (`:121`) and the MACHINE_LOCAL ugrep 7.8.4 fact (`:13`; `ugrep --version` = 7.8.4). Exceptions: CHECK_STANDARD:113 cites `MEMORY.md`, which is not at the root (`memory/auto/MEMORY.md` exists); `fleet_triage.py` does not exist (1-2).

| # | Sev | Where | Defect | Evidence |
|---|---|---|---|---|
| 1-1 | MED | STATE_VOCABULARY.md:254→:269 | A numbering gap, and the STRICT rule 7 tokens are still unregistered (= F6). STRICT rule 5 (`STRICT_TEXT.md:21`): "State tokens come from `BLUEPRINTS/STATE_VOCABULARY.md`" | `grep -n -E 'GRADE-AT-PUBLICATION\|GRADE-ON-REVISION\|STAND-WITH-ANNOTATION'` rc=1; control `grep -c FIRED` = 11. The tokens are live in 38 non-archive files. `SEARCH-NOT-FOUND` |
| 1-2 | MED | STATE_VOCABULARY.md:161, :300, :305 | Names a non-existent reader: `:161` "instrument = `fleet_triage.py`", `:300` "read by `fleet_triage.py` (post-sweep build)", `:305` "`fleet_triage` (post-8/28 build) reads DELIVERED-age". `PROME/DOCKET.tsv:292` RESOLVED 2026-09-19: "No separate fleet_triage.py build is required". The real reader is `PROME/tools/spawn_list.py:289` | `find . -name 'fleet_triage*'` = 0 (the same find locates spawn_list.py). `grep -rln delivered_unread PROME/tools scripts AGENTS/DAEDALUS/scripts` rc=1; control `def main` rc=0. `SEARCH-NOT-FOUND` |
| 1-3 | MED | STATE_VOCABULARY.md:163 | The desk cadence enum is DAILY · WEEKLY · MONTHLY · EVENT-DRIVEN · ON-DEMAND. The live ROSTER uses `UNDECLARED` (ROSTER.md:211 "EVERY DESK STARTS `UNDECLARED`"; `:213` "reads as *CANNOT-EVALUATE* in `spawn_list.py`"; `spawn_list.py:290` `NO_CLOCK`) | `grep UNDECLARED` over STATE_VOCABULARY + PROVENANCE rc=1 (control `ON-DEMAND` = 1). It is also absent from `design/2026-09-08_DESK_CADENCE_SPEC.md` (rc=1; control `WEEKLY` = 2). `SEARCH-NOT-FOUND` |
| 1-4 | MED | STATE_VOCABULARY.md:275 | The Class 15 SURFACES row points to "`SURFACES.tsv` line 4". Line 4 is now a comment and the enum sits at `:5`, shifted by the banner `:1` "FROZEN 2026-12-10 — not maintained". The row does not say the register is FROZEN | `VERIFIED` |
| 1-5 | MED | STATE_VOCABULARY.md:284 | The CHART_MARKS Status enum omits `MET` and `FILLED`, which were added 12/03 (WQ-828 A; `KREW/workbook/CHART_MARKS.tsv:5`) and are machine-read (`PROME/tools/levels_page.py:137` `startswith("FILLED")`, `:139` `startswith("MET")`). In use: MET ×2, FILLED ×3 | `VERIFIED` |
| 1-6 | MED | STATE_VOCABULARY.md:190 | ⛔ is registered as "prohibition / kill-on-sight" and "a blocking rule in a header". `PROME/WILL_QUEUE.md:42` defines a third meaning that machines parse: "**Blocked rows** carry `⛔ waits: <who>` at the start of Notes … *(DAEDALUS W3.)*". It is parsed by willq_view, prome_gate, wq_ledger, decision_deck, will_brief and queue_parser_selftest | `VERIFIED` (grep -l) |
| 1-7 | LOW | STATE_VOCABULARY.md:277 | REGISTRY status is listed as "`active / paused`", but 7 rows read `retired` (`REGISTRY.tsv:9,10,11,13,14,15,21`, since `d166f661d7` on 12/10). Effect is benign (`sweeps_due.py:193` skips any row that is not `active`) | `VERIFIED` |
| 1-8 | LOW | STATE_VOCABULARY.md:287 | "The `CHECKS.tsv` header has owed this registration since 2026-08-03" reads as still owed, but this class discharges it. The 12/02 sub-table (`:280-285`) now splits this paragraph from its table | `VERIFIED` |
| 1-9 | LOW | STATE_VOCABULARY.md:289-309 | (= F14) The enforcement map is out of order: 1, 2, 3, 4, 5, 7, 8, 8-ext, 2, 9, 10, 6, 11, 12, 13, 8, 1-ext. It has duplicate rows for 1 (`:293`, `:309`), 2 (`:294`, `:301`) and 8 (`:299`, `:300`, `:308`). It has no rows for the Class 2 companion family, the Class 9 ext glyphs or Class 15 | `VERIFIED` |
| 1-10 | LOW | STATE_VOCABULARY.md:298, :301, :303 | Plans that have happened are still written as plans. `:303` "gains a grading leg at run #4 ~9/1": the leg exists (`STALENESS_SWEEP.md:50`) and run 8 ran 12/02. `:298` "queued after docket_view": `scripts/docket_view.py` exists. `:301` "checked 2026-10-08": still true today (`grep -c CANNOT-FIRE falsification_scan.py` = 0, rc=1; control `def ` = 14) | `VERIFIED` |
| 1-11 | LOW | STATE_VOCABULARY.md:299 vs :157 | F3 is partly applied. `:157` says `--all`/`--days` are now covered too; the map row `:299` still says `--nudge` only. The two lines disagree | `git show 0291ecac27` touched only `:157` |
| 1-12 | LOW | STATE_VOCABULARY.md:195, :197 | ⏰ ❓ ℹ️ ✍️ are called "legacy", but `daedalus_gate.py:51` was built 2026-09-17, after the 2026-08-21 register-first rule. `:197` requires a USER.md declaration first; USER.md:91-99 does not declare them | `VERIFIED` |
| 1-13 | LOW | CHECK_STANDARD.md:120 | §14 "PROVISIONAL, ratify-after-first-live-use" has no state note. F11 covered §14 too; EVOLUTION.md:44 records the note for "§10/§11/§13" only | `VERIFIED` |
| 1-14 | LOW | CHECK_STANDARD.md:89, :96, :111 | "ratification owed via PROME" has stood 45 days with no row carrying it: a Class 10 assertion with no artifact and no date | grep `CHECK_STANDARD.{0,80}(PROVISIONAL\|ratif)` (both orders) over DOCKET, WILL_QUEUE, PROME/inbox/*.md and DAEDALUS STATUS/HANDOFF: rc=1; control `grep -c CHECK_STANDARD PROME/DOCKET.tsv` = 2. `SEARCH-NOT-FOUND` |
| 1-15 | LOW | CHECK_STANDARD.md:94 | "14 one-line fixes proposed, none applied … go to Will in a batch" is stale. `upgrades/PRODUCTION_REVIEW_2026-11-02.md` disposed of all 14: "Two minimal wording corrections applied; twelve proposals rejected, deferred, combined or already satisfied" | `VERIFIED` |
| 1-16 | LOW | CHECK_STANDARD.md:109 | (= F15) The "**C5 —**" label inside §12 | `VERIFIED` |
| 1-17 | LOW | STRICT_TEXT.md:24 | "**Fleet needed before 2026-08-28 (MIDAS-06 grades).**" is a deadline 106 days past, still written as pending | `VERIFIED` |

No rule-vs-rule contradiction beyond 1-11.

## Status of the 10/28 fixes

| Fix | Claimed | At the file today | Verdict |
|---|---|---|---|
| F1 | applied | SV:232 "(MINTED 2026-08-28, wiring-sweep ②; defined at Class 8)" | APPLIED, correct |
| F2 | applied | SV:302 "§8 rule 6 (GLYPH-VS-COUNT, RULED 2026-08-21, `0416eaa40`)" | APPLIED, correct |
| F3 | applied | `:157` done; `:299` not | PARTIAL (1-11) |
| F4 | applied | SV:51 "BEFORE any fire … `Response: STOOD-DOWN <ruling>`"; SV:64 re-arm reworded | APPLIED, correct; the contradiction is gone |
| F5 | applied | SV:265 same-spelling note | APPLIED, correct |
| F6 | deferred | no Class 14 | STILL OPEN; it now also leaves a numbering gap (1-1) |
| F7 | applied | CS:86 rc ≥ 3; CS:87 hooks. `pipeline_rc_guard.py:81-82` declares hook-mode always-0 and has `--selftest`, so it conforms | APPLIED, correct; A5-2 closed |
| F8 | applied | CS:47 "carries it in the `On_FAIL (PAT-084)` column" | APPLIED, correct |
| F9 | applied | CS:116 "row OWED". The row is still absent: `grep -i -E 'prior.art\|§13\|searched, novel' builds/REGISTRATION_CHECKLIST.md` rc=1, control `PAT-047` = 3 | Text APPLIED and still true; the debt is unpaid at 45 days |
| F10 | applied | CS:94 plus the RAN 10/30 pointer | APPLIED; its tail is stale (1-15) |
| F11 | applied | CS:89, :96, :111 yes; :120 no | PARTIAL (1-13) |
| F12 | applied | SV:183-197 | APPLIED. Missing: the `⛔ waits:` meaning (1-6); ⭐ and 🔨 are not rowed (seen only in the FROZEN `outbox/delivered/`) |
| F13 | applied | SV:269-287 | APPLIED. Drifted since: 1-4, 1-5, 1-7 |
| F14 | deferred | unchanged | STILL OPEN (1-9) |
| F15 | deferred | CS:109 "C5 —" | STILL OPEN (1-16) |

## Leg 2: Drift since last service

**Method note:** `git log --since=2026-10-28 -- <3 files>`, run at 21:42 ET, returned **2** commits. Git reads a bare date as that date at the current clock time, so the 21:35 commit on 10/28 fell outside the window. `--since='2026-10-28 00:00'` returned **3**. `VERIFIED`.

| Commit | Date | Files | Change | Class | In REGISTRY:12? |
|---|---|---|---|---|---|
| `0291ecac27` | 10-28 21:35 | SV, CS | F1-F5, F7-F13 | SERVICE | YES |
| `5245549a17` | 10-30 12:40 | CS | §10 retroactive leg "RAN 2026-10-30" pointer; no rule change | CORRECTION | NO (EVOLUTION.md:38-40 has it, "RECORDED LATE") |
| `d10512ee8f` | 12-02 22:00 | SV (+ market-agent.md) | Class 15 instrument-desk rows: new tokens `TESTED-HELD`, `TESTED-BROKE`, `SEEN`, `TESTED, NO EDGE`, … | SERVICE | NO (EVOLUTION.md:13 has it, "PAIRING RECORDED LATE") |

**Verdict:** the row's SERVICE RULE ("serviced at any DAEDALUS spawn that touches any registry") was missed twice more. EVOLUTION caught both commits; the registry row did not. The 12/03 ruling (WQ-828 A) extended the 12/02 tokens, and the registry was never serviced for that (1-5).

## Leg 3: Consumer conformance

| Surface · column | Tokens (count) | Registered at | Unregistered / off-enum |
|---|---|---|---|
| FLEET_MAP · Level (47) | L4 29 · L5 8 · L2 6 · L3 2 · RETIRED 2 | Class 15 :273 | none vs Class 15. The canon it points to, `FLEET_MAP.tsv:39` "Level L0-L5", omits RETIRED (`:26`, `:29`) |
| FLEET_MAP · Conf | M 24 · H 23 | Class 15 | none |
| PATTERNS · Type/Conf (198) | PATTERN 110 · ANTI 88 / A1 89 · A2 51 · B1 43 · B2 15 | Class 15 :274 | none. CLEAN |
| CHECKS · State (56) | WIRED-SINGLE-INVOKER 20 · MANUAL-BY-DESIGN 12 · WIRED 11 · WIRED-HARNESS 5 · SETUP-ONLY 3 · NOT-A-CHECK 2 · +3 | Class 15 :276 → `:3` | `:22` RETIRED · `:31` WIRED-MANUAL · `:60` compound of two tokens. Down from 5 on 10/28. `CHECKS.tsv:3` still says "STATE_VOCABULARY.md has no class for invocation state — registry extension owed" |
| REGISTRY · status (18) | active 10 · retired 7 · paused 1 | Class 15 :277 | `retired` ×7 (1-7). Column comment `:8` still `(active\|paused)` and still omits `resolve_by` |
| `daedalus_gate.py:50-52`, `:703` | CLEAN · DUE · ADVISORY · BLOCKING · UNKNOWN · NOT-APPLICABLE · ENUMERATED · DECLARED · WITH-DEBT | Class 15 :278 | none. CLEAN (`"PASS"` at `:1022` is a selftest fixture) |
| KREW/QUBE PREDICTIONS · Status | OPEN 7 · HIT 2 | Class 3 | none. CLEAN |
| KREW/QUBE STATUS § Patterns forming | SEEN / TESTED, NO EDGE / TESTED, INFORMATIVE | Class 15 :285 | none. CLEAN (KREW :46-49; QUBE :33-49) |
| KREW/QUBE CHART_MARKS · Status | OPEN 21 · TESTED-BROKE 2 · MET 2 · FILLED 3 · CORRECTION 2 · NOTE 2 | Class 15 :284 | MET/FILLED (1-5). `CORRECTION` (KREW `:15`, `:16`) and `NOTE` (QUBE `:18`, `:20`) are in neither the header nor Class 15 |
| KREW/QUBE OBSERVATIONS, RELATIONSHIPS · Basis | header `SETTLED \| INTRADAY \| REPORTED-ONLY \| REPRODUCED` (OBS `:2`) | **no class** | 31 lead tokens off-enum. KREW OBS 15: `INTERPRETIVE` :70, :127; `RULING` :73, :75; lowercase :85-87, :99-105; `R` :88; `INTRADAY-SESSION` :110. QUBE OBS 10: `INTERPRETIVE` :27; lowercase :73-81. QUBE REL 6: `INTERPRETIVE` :36, :50, :63, :83, :96, :109 |
| KREW/QUBE EXPECTED_MOVES · Outcome/Basis | OPEN · INSIDE · OUTSIDE-DOWN · UNAVAILABLE / REALIZED · MID · INDEX | **no class** | all; read by the desks' `expected_move/*.py`. ADVISORY |
| ROSTER cadence (read by `spawn_list.py`) | WEEKLY 36 · EVENT-DRIVEN 22 · ON-DEMAND 10 · UNDECLARED 6 · DAILY 3 · MONTHLY 2 (mentions) | Class 8-ext | `UNDECLARED` (1-3) |

SURFACES.tsv contents were not graded (FROZEN 2026-12-10); only the Class 15 pointer to it was checked.

## Leg 4: Glyph registration

`USER.md:68-99` declares ⚖️ (`:74`), ATTENTION + circle (`:80`), 🟢 🟡 🟠 🔴 (`:84-87`) and ⛔ ⚠️ 🧊 ★ ✅/❌ (`:93-97`); `:99`: "A new glyph is declared here and registered in … STATE_VOCABULARY.md before first use."

| Check | Result |
|---|---|
| USER.md entries vs Class 9 ext rows (SV:187-194) | 12/12 agree on prose meaning. `VERIFIED` |
| Registered but not declared in USER.md | ⏰ ❓ ℹ️ ✍️ (SV:195); one side of the two-sided rule at SV:197 (1-12) |
| Glyph used as machine-read state with an unregistered meaning | `⛔ waits: <who>` (WILL_QUEUE.md:42; 3 live; 6 PROME parsers) (1-6) |
| Severity circle used as priority (SV:171, :179; USER.md:89) | 13 DAEDALUS packets since 12/01 (Leg 6) |
| `AGENTS/DAEDALUS/STATUS.md` (all 76 lines) | ⚠️ ×1 at `:66` ("residue ⚠️6", a finding label rather than a caveat; ADVISORY). No unlisted glyph |
| `PROME/WILL_QUEUE.md:1-80` | ⚖️ :35, :38 · ⛔ :42, :45, :55 (the `waits:` form) · ⚠️ :46, :57. Unlisted: → and ≤ (operators) |

Method: a Python scan of Unicode categories So/Sm/Sk at or above U+2000 and at or above U+1F000, excluding the 12 listed glyphs; each hit was read in context. A ugrep context extraction hit the §14 box-fact error (rc=2, no output) and was re-run in Python, never read as absence.

## Leg 5: CHECK_STANDARD citations

`grep -rn --exclude-dir={archive,_archive,processed,.git} CHECK_STANDARD scripts/ AGENTS/ PROME/ docs/ *.md` returned rc=0, 444 lines in 250 files. A Python parse found 336 section/line cites in 179 files: §3 family 99 · §9 55 · §8 family 44 · §12 18 · §1 14 · §2 14 · §14 family 14 · §10 13 · §13 6 · §6 5 · §7 4 · §4 3 · §11 3 · line numbers 36. **Every cited section exists** (§1-§14, §3(b)(c)(e), §8 rules 3-6, §14(a)(b)). **Dangling: 0.** `VERIFIED`. The line-number cites sit almost entirely in dated run, report and history records. Both live-code ones still land: `scripts/pipeline_rc_guard.py:14` ":37" = §3(c)(d) "Read the rc bare", and `upgrades/LEDGER_STALENESS_RC_CONTRACT_2026-08-17.md:1` ":82" = the §9 producer half. All ~70 §1/§4/§6/§7/§10-§14 citers outside `runs/` were spot-read, and each cites the section for what it says (e.g. `scripts/validate_all.py:24/36/51/91/96` → §13/§10/§12/§1/§11; `DEWEY/scripts/gie_pull.py:48` → §7).

| Advisory | Where | Note |
|---|---|---|
| A5-1 (carried, unchanged) | `scripts/corrections_boot_check.py:24` "SS9", `:31` "SS3(e)" · `AGENTS/DAEDALUS/scripts/walter_route_check.py:28` "sec3", `:33` "sec9" · `PROME/tools/table_check.py:34` "section 9" · `AGENTS/DAEDALUS/CHECKS.tsv:40` "CHECK_STANDARD 9)" | A `grep '§9'` consumer survey (CS:84) misses these |
| A5-3 (carried, unchanged) | `PROME/tools/will_handbook.py:17` "CHECK_STANDARD draft norm, honored voluntarily" | §13 is RULED (PROVISIONAL) |
| A5-4 (new) | `AGENTS/DAEDALUS/BLUEPRINTS/utility-agent.md:33` "per `BLUEPRINTS/CHECK_STANDARD.md` §1–§11" | §12-§14 also bind; the range is stale |

## Leg 6: STRICT_TEXT self-conformance

Population: 102 DAEDALUS-authored inbox packets added since 12/01. 8 were graded at their as-added content (`git show <commit>:<path>`), spread across recipients and dates. Two packets the live session added at 21:44 (`9bef6eca95`) came after the enumeration and were not graded.

| # | Packet (commit) | Rule | Line | Finding |
|---|---|---|---|---|
| p1 | TERRY `2026-12-12_…_wq904-base-rate-script.md` (`c7f5955b68`) | R2 minor | :15, :22 | "copy the script's own words …" and "use another source" have no actor. ACTION :8-13 is exemplary |
| p2 | SAM `2026-12-10_…_process-analysis-ten-findings.md` (`1f710100f9`) | R5/Class 9 | :3 | "Priority: 🟡" with no P-token |
| | | R6 | :18 | "about 113K removable" has no unit |
| | | R2 minor | :24 | "Do not retire or rebuild METSUKE before the ruling" has no actor |
| p3 | KREW `2026-12-10_…_routine-whole-read-four-items.md` (`19b05ad55e`) | R5/Class 9 | :3 | "Priority: 🟡, item 2 before Mon 2026-12-14" |
| | | R1 | :13 | Two instructions in one sentence ("makes `--append` move … and corrects the script name") |
| | | R2 | :11, :16 | "read it, do not edit it"; "Send DAEDALUS one line … Also say where …" have no actor |
| | | R9 | :16 | "DAEDALUS did not find it" does not say what was searched |
| p4 | HENRY `2026-12-02_…_KREW-QUBE-levels-seam-ASK.md` (`2bc5dc29e2`) | R2 | :14 | "A DECLINE goes to Will." does not say who takes it. Otherwise exemplary (verbatim Will quotes with times at :3; actor named at :11) |
| p5 | PROME `2026-12-01_…_ladder-text-one-sentence-ASK.md` (`7eabb82115`) | R2 + R1 | :5 | "ASK: rule ADD or DECLINE …; if it needs Will, register the row and I will not edit before his word" has no named actor and two instructions in one sentence |
| p6 | LIQUID `2026-12-01_…_gate-basis-sweep-4-five-gates.md` (`c9507c0aa4`) | R2 minor | :5 | "a change to a level … goes to Will through PROME first" is passive |
| | | R6 (advisory, INFO) | :17 | "HY 2026-11-17 read 3.43" has no unit. The verified-by column in the table is exemplary |
| p7 | CORAL `2026-12-10_…_declared-flat-mark-now-read-and-lapses.md` (`742c49094f`) | R5/Class 9 | :3 | "Priority: 🟢 INFO". ACTION :9-10 is clean |
| p8 | PROME `2026-12-09_…_wq877-applied-diff-read-ask.md` (`0694e2bb55`) | R2 minor | :22 | "The reader should get the diffs …" (the instruction is to PROME). The verbatim table :9-13 is exemplary (R10) |

**Totals:** 17 findings across 8 packets (the 10/28 run found 13 across 5). **The finding that matters:** the regex `Priority:?\**\s*(🟢|🟡|🟠|🔴)` over all 102 packets hits 13 files (11 distinct texts). Only 1 of the 102 carries any `P1/P2/P3`. No template prescribes the circle (grep over MESSAGING/, COMPLETION_SPEC, ORCHESTRATION_PLAYBOOK, BLUEPRINTS/ and OPERATIONS.md hits only a 7/5 WALTER design doc), so it is a desk habit. STRICT rule 5 binds DAEDALUS (charter § OUTPUT RULES, PAT-075).

---

## Proposed fix text (inside the three BLUEPRINTS files only)

| Fix | Defect | File:line | Exact change |
|---|---|---|---|
| G1 | 1-1 (F6) | SV, insert before `:269` | `## Class 14 — Threshold revision policy *(registered 2026-12-12 from STRICT_TEXT rule 7; ruling PROME/proposals/2026-08-12_rule-batch-RULED.md row 36b; post-fire default Will-ratified 2026-08-14; definitions live in STRICT_TEXT rule 7)*` + table: `GRADE-AT-PUBLICATION` "grades once at first print; never re-opens; the default when none is stated" · `GRADE-ON-REVISION` "a revision that newly crosses the line COUNTS AS A FIRE" · `REGRADE-ON-REVISION` "re-grades from scratch on revision; may un-fire" · `STAND-WITH-ANNOTATION` "post-fire default: the fire stands, the revision is annotated beside it" |
| G2 | 1-2 | SV:161 | `instrument = \`fleet_triage.py\`, PROME applies the column` → `reader = \`PROME/tools/spawn_list.py\` (\`CADENCE_TOKENS\`, built 2026-09-19 under WQ-269; DOCKET L292: no \`fleet_triage.py\` was built), PROME applies the column` |
| G3 | 1-2 | SV:300 | `read by \`fleet_triage.py\` (post-sweep build)` → `read by \`PROME/tools/spawn_list.py\` (since 2026-09-19; \`fleet_triage.py\` was never built, DOCKET L292)` |
| G4 | 1-2 | SV:305 | `` `fleet_triage` (post-8/28 build) reads DELIVERED-age as its `delivered_unread` metric `` → `` no script reads DELIVERED-age today (`fleet_triage` never built, DOCKET L292; `delivered_unread` has no code reader, SEARCH-NOT-FOUND 2026-12-12) `` |
| G5 | 1-3 | SV:163 | After `` `ON-DEMAND` *(Tier-2 / special; never overdue by clock)* `` insert `` · `UNDECLARED` *(every desk's starting state until its owner declares; reads as cannot-evaluate, never as a lapse — ROSTER § cadence, `spawn_list.py` `NO_CLOCK`)* `` |
| G6 | 1-4 | SV:275 | `` `SURFACES.tsv` line 4 `` → `` `SURFACES.tsv` `# --- State:` header line — FROZEN 2026-12-10 (its line 1); cite rows as history only `` |
| G7 | 1-5 | SV:284 | Enum → `` `OPEN` (with its hindsight note) · `MET <date> close <x>` · `FILLED <date>` · `TESTED-HELD` · `TESTED-BROKE` · `RETIRED` — MET/FILLED added 2026-12-03 (WQ-828 A), read by `PROME/tools/levels_page.py` `` |
| G8 | 1-6 | SV, after `:194` | Row: `\| ⛔ waits: <who> \| — \| WILL_QUEUE Notes lead: row BLOCKED on a named owner, excluded from the Will cap; parsed by PROME's queue tools (WILL_QUEUE.md header, DAEDALUS W3). A third meaning of ⛔; readers key by position \|` |
| G9 | 1-7 | SV:277 | `` `active / paused` `` → `` `active / paused / retired` (`retired` since 2026-12-09; `sweeps_due.py` skips every non-`active` row) `` |
| G10 | 1-8 | SV:287 | Last sentence → `This class discharged the registration the \`CHECKS.tsv\` header had owed since 2026-08-03.` Move the paragraph up to follow `:278` |
| G11 | 1-9 (F14) | SV:291-309 | Re-sort by class. Merge 1+1-ext, 2+`:301`, 8+8-ext+`:308` into one row each. Add rows for the 2-companion family (reader: PROME ORCH_LOG tools), 9-ext (reader: the WILL_QUEUE ⛔ waits parsers only), 14 (reader-side) and 15 (each register's own reader) |
| G12 | 1-10 | SV:303 | `Staleness Sweep gains a grading leg at run #4 ~9/1` → `Staleness Sweep carries the grading leg (\`sweeps/STALENESS_SWEEP.md\` §3c, since run #4)` |
| G13 | 1-10 | SV:298 | `queued after docket_view` → `not built (docket_view shipped; no current queue date)` |
| G14 | 1-10 | SV:301 | `checked 2026-10-08: 0 occurrences` → `checked 2026-10-08 and 2026-12-12: 0 occurrences` |
| G15 | 1-11 | SV:299, end of reader cell | Append `; \`--all\`/\`--days\` since 2026-09-01 (WQ-147, \`b5494ecac\`)` |
| G16 | 1-12 | SV:195 | `(legacy; retire on next write or register here)` → `(in use since 2026-09-17, after the 2026-08-21 rule; registered here, not yet declared in USER.md — that declaration is Will's)` |
| G17 | 1-13 | CS:120 | After `PROVISIONAL` insert ` (state 2026-12-12: first live use has occurred — \`scripts/ledger_staleness.py\` §14 fixtures; no ratification recorded; ratification owed via PROME)` |
| G18 | 1-14 | CS:89, :96, :111, :120 | `ratification owed via PROME` → `ratification owed via PROME — no DOCKET/WILL_QUEUE row as of 2026-12-12; DAEDALUS registers one, or this note is re-checked at the next guard floor check` |
| G19 | 1-15 | CS:94 | `14 one-line fixes proposed, none applied: the shared-script ones change behaviour and go to Will in a batch.` → `14 one-line fixes proposed; dispositioned 2026-11-02 (\`upgrades/PRODUCTION_REVIEW_2026-11-02.md\`): 2 wording corrections applied, 12 rejected, deferred, combined or already satisfied.` |
| G20 | 1-16 (F15) | CS:109 | `**C5 — SPECIFIED-BUT-NONEXISTENT is the ZEROTH instrument state** *(WQ-254 D1, …)*` → `**(a) SPECIFIED-BUT-NONEXISTENT is the ZEROTH instrument state** *(WQ-254 C5/D1, …)*` |
| G21 | 1-17 | STRICT:24 | `**Fleet needed before 2026-08-28 (MIDAS-06 grades).**` → `*(Fleet deadline 2026-08-28 for MIDAS-06 grades — passed; the rule stands.)*` |

G1, G5, G8 and G9 register tokens or meanings that are already ruled or already in use, the last two by PROME's tools. Under SV:11, minting is DAEDALUS's call; whether any of them needs PROME's or Will's sign-off is DAEDALUS's decision. G16's USER.md half is Will's.

## Routing candidates (ranked; owned outside the three files)

| Rank | Sev | File:line | Defect | Owner |
|---|---|---|---|---|
| 1 | MED | DAEDALUS packets since 12/01: 13 of 102, e.g. `SAM/inbox/2026-12-10_…ten-findings.md:3`, `KREW/inbox/2026-12-10_…four-items.md:3`, `CORAL/inbox/2026-12-10_…lapses.md:3` | A colored circle is used as the priority carrier, with no P-token. Fix forward; history is grandfathered | DAEDALUS |
| 2 | MED | `sweeps/REGISTRY.tsv:12` | Omits `5245549a17` and `d10512ee8f`, so the SERVICE RULE was missed twice; this run's result is owed to the row | DAEDALUS |
| 3 | MED | `KREW/workbook/CHART_MARKS.tsv:15,16`, `QUBE/workbook/CHART_MARKS.tsv:18,20` | `CORRECTION`/`NOTE` Status tokens are in neither the header nor Class 15, on a ledger a PROME script reads | KREW, QUBE; DAEDALUS (pointer row) |
| 4 | MED | KREW OBS (15 rows), QUBE OBS (10), QUBE REL (6) | Basis lead tokens off the header enum: lowercase forks plus `INTERPRETIVE`/`RULING`/`R`/`INTRADAY-SESSION`. Two desks 10 days old are already forking their own vocabulary | KREW, QUBE |
| 5 | MED | `CHECKS.tsv:3`, `:22`, `:31`, `:60` | The header's "no class … extension owed" now contradicts Class 15; 3 cells off the header enum | DAEDALUS |
| 6 | LOW | `USER.md:91-99` | `⛔ waits:` and ⏰ ❓ ℹ️ ✍️ are not declared | Will / PROME |
| 7 | LOW | `sweeps/REGISTRY.tsv:8` | The column comment omits `resolve_by` and `retired` | DAEDALUS |
| 8 | LOW | `FLEET_MAP.tsv:39` | "Level L0-L5" omits RETIRED | DAEDALUS |
| 9 | LOW | `builds/REGISTRATION_CHECKLIST.md` | The §13 prior-art row is still OWED, 45 days after F9 | DAEDALUS |
| 10 | LOW | PROME DOCKET / WILL_QUEUE | No row carries the §10/§11/§13/§14 ratification | DAEDALUS to register; PROME |
| 11 | LOW | `AGENTS/DAEDALUS/CLAUDE.md` § OUTPUT RULES | Still lists SURFACES (FROZEN 12/10) among the cells to write | DAEDALUS |
| 12 | LOW | A5-1 citers; `PROME/tools/will_handbook.py:17`; `BLUEPRINTS/utility-agent.md:33` | Non-`§` spellings; "draft norm"; the stale "§1–§11" range | DAEDALUS; PROME (PROME/tools) |
| 13 | ADVISORY | KREW/QUBE `EXPECTED_MOVES.tsv` | Unregistered machine-read Outcome/Basis tokens; consider Class 15 rows | DAEDALUS |

## Not read / coverage limits

- **Read whole:** the three registers (final lines :35, :311, :128) and the 10/28 report. **Read in part:** REGISTRY (columns 1-6), FLEET_MAP / CHECKS / PATTERNS (headers and state columns), `daedalus_gate.py:35-75` plus greps, `levels_page.py:124-139` plus greps, `spawn_list.py` (greps), ROSTER `:209-213` plus a token count, `USER.md:68-103`, `WILL_QUEUE.md:1-80`, DAEDALUS STATUS (all 76 lines, scanned for glyphs only), KREW/QUBE ledger headers and state columns and their STATUS pattern tables. The 8 graded packets were read whole.
- **Not read:** `STATE_VOCABULARY_PROVENANCE.md` (grep only); the bodies of the cited ruling records (checked for existence only); `[[finding_…]]` slug bodies; whether CHECK_STANDARD citers' code complies with the section they cite, beyond `pipeline_rc_guard.py:81-82` (Leg 5 CLEAN proves only that sections exist); 94 of the 102 packets (priority regex only); the two packets added at 21:44.
- **Absence claims** (1-1, 1-2, 1-3, 1-14, F9) are `SEARCH-NOT-FOUND`, each with a bare rc and a positive control; none is upgraded. One scan errored (rc=2, a non-existent `AGENTS/WALTER/scripts` path) and was re-run without that path before being read.
- **Self-scope (CHECK_STANDARD §10):** DAEDALUS's own directory is IN scope and was read.
- **Not proved:** owner consumption; external truth of any figure; approval of any fix.
