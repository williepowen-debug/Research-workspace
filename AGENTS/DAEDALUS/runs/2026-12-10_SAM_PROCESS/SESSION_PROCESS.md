# SAM — boot, session and closeout process: as written vs as run
Reader: independent read-only (DAEDALUS-spawned), `date` 2026-12-10 11:30–11:4x EST. Window: 11/10–12/10 (16 sessions identified from commits + session notes; "last 8" = 12/1–12/10).

**The whole picture.** SAM's boot and write-back are run faithfully, and the commits show it: in all 8 completed sessions from 12/1 to 12/10, STATUS, MEMORY, the docket and research/outputs were written; TIMELINE and the NEXUS brief were written in 6 and 7 of the 8. The weak points are elsewhere. Four rules no longer match practice. (1) Step 0 `git pull --rebase` did not succeed in any of the 8 sessions: it was refused on other desks' dirty files or skipped on PROME's word. (2) SAM never pushes; "PROME pushes", although the charter says to run safe-push. (3) Peer packets get drained in every session, although the charter allows that only in a dedicated inbox spawn. (4) The charter's threshold table keeps meanings THESIS has since re-scoped. The boot's overall exit code is noise: rc=1 in 33 of 35 recorded runs, because `boj_ois.py` fails closed by design whenever the Tokyo Tanshi chart changes (32 of 35). The final closeout gate (step 15, `closeout_check.py`) writes no trace, and only 1 run is evidenced in the window. Recurring defects are human-process ones: clocks typed from narrative (≥5 sessions), boot claims corrected later the same day, and launch messages naming the wrong docket line. One stale claim is live at HEAD: STATUS line 10 still waits on TERRY reads that the 12/10 audit found done. The inbox is close to empty: 0 peer packets and 1 WALTER card unprocessed (2 h old).

---

## Q1. Boot: as written vs as run

### As written (OBSERVED, `AGENTS/SAM/CLAUDE.md:39-74`)
| Item | Count / size | Evidence |
|---|---|---|
| Numbered boot steps | 9 (0, 1, 2, 3, 4, 5, 6, 7, 7a), plus 2 inbox lanes (Lane 1 has 3 sub-steps, Lane 2 has 7) | CLAUDE.md:40-72 |
| Pre-boot explicit loads (not in the charter's list; required by root/COMPLETION_SPEC and declared in READS.tsv) | 4 files: root CLAUDE.md 22,549 B · AGENTS.md 3,682 B · USER.md 15,380 B · SAM CLAUDE.md 20,129 B | `PROME/registry/READS.tsv:811-814`; `wc -c` |
| Whole-file reads at boot | 6 files = **108,738 B** (the 4 above + STATUS.md 23,810 B + MEMORY.md 23,188 B), plus each new WALTER card whole | READS.tsv:811-827; `wc -c` |
| Scoped reads | THESIS § CURRENT STATE (lines 3-12, 2,494 B) + section map; CALENDAR forward rows (lines 29-65 of a 32,378 B file); TIMELINE last two blocks; PREDICTIONS preamble before any new prediction | CLAUDE.md:41-46 |
| Scripts | `boot.py --predictions` (step 6); `boot.py` default (step 7), which runs **14** child scripts plus a prediction report and an inventory check; `corrections_boot_check.py` (7a); Lane 2 `validate.py` + `msg.py receipt` when MSG files exist | CLAUDE.md:46-72; `boot.py:63-78` BOOT_SEQUENCE |
| Before work may start | Steps 0–7a and both lanes; step 7 says to "update the STATUS market tables before analysis and report the refreshed levels to Will" | CLAUDE.md:47 |

Note (OBSERVED): step 6 and step 7 both print the prediction report. Default `boot.py` calls `prediction_report()` after the scripts (`boot.py` ~l.345). It is duplicated, but harmless.

### As run: boot-run files (OBSERVED, 35 JSONL files, 9/10–12/10, scratch `br.py`)
| Measure | Result |
|---|---|
| Runs | 35 in 92 days; window 11/10–12/10 = 16 runs over 13 distinct UTC dates (2 on 11/10, 3 on 11/30 UTC) |
| Overall rc | **rc=1 in 33/35**; rc=0 only 20260910T015008Z and 20261130T000009Z |
| Failing scripts (35 runs) | `boj_ois.py` **32** (exit 2, stderr "ALERT BOJ OIS UNAVAILABLE — Unreviewed/ambiguous chart … visual review required"; fail-closed by design) · `oil_roll_check.py` 5 (exit 2, roll UNRESOLVED) · `rate_differential.py` 3 (11/18 URLError, 12/1 and 12/2 HTTPError: "US leg FETCH FAILED — NO VERDICT") · `cftc_jpy.py` 2 (10/09, 10/15) |
| Orphans / missing scripts | 0 / 0 in all 35 summaries |
| Duration | Sum of child `elapsed` 30–104 s (last 12 runs); recent 12/5–12/10: 30–51 s |
| `--tools` now | rc=0; 21 tools, 14 boot-wired, 7 manual-only, matches charter MANUAL-ONLY row (run 11:3x) |
| `--predictions` now | rc=0; "2 OPEN from 36 validated rows" (SAM-33, SAM-43) |

### As run: last 8 sessions (12/1–12/10), step traces
| Step | Evidence of running | Gaps / handling |
|---|---|---|
| 0 pull | **0 of 8 succeeded.** 12/1 and 12/10 refused on other desks' dirty paths (fetch showed origin == HEAD); 12/5, 12/8 ×2 and 12/9 "no pull/push" on PROME's launch | MEMORY.md:37; MEMORY_ARCHIVE.md:7,11,15,19,23. Handled by a fetch-and-compare in 2 of 8; the other 4 PROME wakes skipped it on PROME's word (12/10's two later sessions ran in the same Claude Code session as the boot). |
| Pre-boot loads | "bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, charter 4" on 12/8 and 12/9; 12/10 "root CLAUDE.md and charter taken as read under WQ-822 A" | MEMORY_ARCHIVE.md:7,11; MEMORY.md:37 |
| 1–5 reads | No direct trace; INFERRED from session notes. Explicit only on 11/29 ("THESIS sections + last two TIMELINE blocks read", ARCHIVE:204) | Prose-only steps |
| 6 predictions | No per-session trace; the default boot report embeds the prediction report in every JSONL (`prediction_report` line) | OBSERVED in the JSONL structure |
| 7 boot.py | JSONL file for 12/1, 12/2, 12/5, 12/8 (09:21), 12/9, 12/10. The **12/8 12:41 second wake has no boot-run file** (INFERRED: reused the morning run). Every session handled `boj_ois.py` exit 2 by a manual Totan review + ingest ("Totan … reviewed and ingested" on 11/25, 11/29, 11/30, 12/5, 12/8, 12/9, 12/10) | `ls reports/boot-runs`; MEMORY notes |
| 7a corrections | Receipts committed on 11/25, 12/1, 12/2, 12/8 09:20, 12/9 (only written when rc=1; a clean run leaves no trace) | commit file-touch table (Q2) |
| Lane 1 WALTER | board_log rows + card moves in every market session (12/1: 8 cards; 12/8: 8; 12/10: 1) | board_log.tsv:484 rows; commits 11eaf79313, c76a417b78 |
| Lane 2 MSG | **Not exercised in window:** 0 MSG files at top level; last 3 processed are from July–August 2026 | `ls inbox/processed | grep MSG` |

What failed and how the session handled it (OBSERVED, from session notes): (a) the 12/10 boot report said TERRY had not read the 12/2–12/9 packets. The 10:43 audit found it had and corrected this to Will (MEMORY.md:36,44h). (b) The 12/10 audit said `boot.py --orient` "rc=0 on error". DAEDALUS corrected it at 11:29 to rc=1, because a pipe had hidden the real code (MEMORY.md:65①). (c) The "¥27.1T" web claim was corrected to MOF ¥27,134.2B (MEMORY.md:36).

---

## Q2. Closeout (write-back) as written vs as run

### As written: 9 numbered items + 1 sub-agent rider (OBSERVED, CLAUDE.md:79-90; coverage from `closeout_check.py:59-75`)
| Step | Duty | Mechanical check? |
|---|---|---|
| 9 | STATUS update; rotate superseded blocks | Size only (delegated `read_cap_check.py`); content prose-only |
| 10 | Docket: resolve, add, prune; CALENDAR ⇄ CATALYSTS identical | **CHECKED** A/B/C (docket sync) |
| 11 | THESIS + CHANGELOG on a thesis-level change | Count only (D: derived predictions count); judgement prose-only |
| 12 | TIMELINE + CHANGELOG on an event or view change | **Prose only** (MANUAL) |
| 12a | Consider METSUKE | **Prose only** |
| 13 | research/outputs/ | **Prose only** |
| 13a | NEXUS_BRIEF only on change; last write | ADVISORY F (commit order; since 11/25 never a fail, `closeout_check.py:516-542`) |
| 14 | MEMORY rewrite; promote lessons to auto-memory; ≤100 lines and under budget | **CHECKED** H = line count only (100); bytes via delegated read_cap; promotion prose-only |
| 15 | Run `closeout_check.py` after final commit, before safe-push | Self; **leaves no file trace** (prints only) |
| Rider | `subagent_memory_roll.py`, `kura_proposal_roll.py` after sub-agent runs | Prose only (report-only scripts) |
| Git | Push via `safe-push.sh` | Root receipt line; MANUAL |
Extra checks the gate runs that are not charter steps: E (prediction sidecar hashes = OPEN set), I (ledger field counts, no CRLF), G (clean tree), plus 5 delegated fleet tools (claim_check, read_cap_check, check_memory_length, ledger_staleness, orphan_check) — `closeout_check.py:552-565`.

### As run: file-touch evidence per session (OBSERVED, `git show --name-only` per session's commits; scratch `sess.sh`)
| Session | STATUS | CAL | CATS | THESIS | CHGLOG | TIMELINE | research | NEXUS | MEMORY |
|---|---|---|---|---|---|---|---|---|---|
| 11/29 23:59 presser | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 11/30 09:41 | Y | Y | Y | - | Y | Y | Y | Y | Y |
| 11/30 15:37 CFTC | Y | - | - | - | - | - | - | Y | Y |
| 12/01 | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 12/02 eve | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 12/05 orch | Y | Y | Y | - | Y | Y | Y | Y | Y |
| 12/08 09:20 | Y | Y | Y | - | Y | Y | Y | Y | Y |
| 12/08 12:41 | Y | Y | Y | Y | Y | - | Y | - | Y |
| 12/09 | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 12/10 09:24 boot | Y | Y | Y | - | Y | Y | Y | Y | Y |
| 12/10 10:43 audit+sub-agents | Y | Y | Y | - | - | - | Y | Y | Y |
| 12/10 11:29 (live) | - | - | - | - | - | - | - | - | Y |
CALENDAR and CATALYSTS moved together in every session that touched either (12/12). OBSERVED.

### Steps written but showing no evidence in the window
| Step | Finding | Evidence |
|---|---|---|
| 15 `closeout_check.py` | **1 evidenced run in 16 sessions**: commit 2310e8cfa5 (11/29 01:26, "closeout_check C/C2 fail fixed"). No session note from 11/30 to 12/10 reports a PASS or FAIL; the script writes nothing. The 12/10 note mentions only that KOYOMI broke its B2 boundary heading | `git log` subjects; MEMORY.md:36; `grep closeout_check` in MEMORY*/research outputs = 0 run reports |
| Git push (safe-push) | **0 SAM pushes recorded**; notes say "no pull/push (PROME pushes)" in 6 sessions. SAM's 12/10 09:30–10:58 commits are on origin; e2510bbd0f (11:29) is not yet | MEMORY_ARCHIVE.md:7-25; `git log origin/master..HEAD` |
| 14 lesson promotion | 1 SAM commit to `memory/auto/` since 11/10 (0615b54c42, 12/2) out of 56 fleet memory commits; MEMORY.md:20 (a 9/10 lesson) is 3,487 B ≈ 15% of MEMORY, held 3 months unpromoted | `git log -- memory/auto`; `sed -n 20p | wc -c` |
| 12a METSUKE | THESIS moved in 5 sessions (11/29, 12/1, 12/2, 12/8 pm, 12/9); METSUKE ran once (11/29, Run 26). "Consider" leaves no record of being considered | MEMORY_ARCHIVE.md:26 |
| Sub-agent rider | Rollers recorded on 12/10 ("report-only, ~69K/~44K freeable"). The 11/29 three-sub-agent run records none | MEMORY.md:36; ARCHIVE:26 |

### Work done every session but written nowhere in the charter
| Work | Evidence |
|---|---|
| Manual Totan chart review + ingest because `boj_ois.py` fails closed (7+ sessions) | Written as a step-7 bullet (CLAUDE.md:52), but not as a predictable per-session cost; boot rc=1 is the result |
| Grading the previous USD/JPY session against 160 on completed London sessions | Every session 12/1–12/10; lives in MEMORY NEXT SESSION (a), not the charter |
| SAM-33 op audit at BOJ daily sheets | 11/18, 11/30, 12/8, 12/9; lives in the PREDICTIONS row notes |
| STATUS rotation to stay under cap | 12/1 (24,966→22,774 B), 12/2, 12/5, 12/8, 12/10: 5 rotations in 10 days; step 9 names it, with no trigger number |
| Structural-change log | `MAINTENANCE.md` (147,948 B) has 1 entry since 9/20 (11/30). Script changes on 11/25 (WQ-735, WQ-712), 11/29 (usdjpy Saturday), 12/2 (cftc_jpy API), 12/8 (oil-in-yen proxy) and 12/9 (BRENT pin) are not logged there. Charter line 6 sends structural history to MAINTENANCE, and no write-back step names it |

---

## Q3. Recurring failures (2+ sessions in window)
| Failure | Dates (count) | Evidence |
|---|---|---|
| Clock typed from narrative, corrected later | 11/12 (commit aadac2268f), 11/18, 11/29 ("00:5x" vs `date` 00:44), 11/30 (commit 30721a230f "clock-stamp corrections"), 12/1 ("again twice") — **≥5 sessions** | MEMORY_ARCHIVE.md:23,26,31; git subjects |
| `corrections_boot_check.py --scope` refuses ';' | 12/1 ("again"), 12/8 — 2+ | ARCHIVE:15,23 |
| Launch message cites wrong DOCKET line / stale open items | 12/5 (1302 vs 1183), 12/8 (pieces 1, 3 already done) — 2 | ARCHIVE:15,19 |
| Boot or audit claim wrong, corrected later the same day | 12/10 ×3 (TERRY reads; orient rc; ¥27.1T); 11/18 (negative claim to CYPHER removed before commit); 11/25 (junk-bond bracket carried a week) | MEMORY.md:36,65; ARCHIVE:30,31 |
| Correction not propagated to every surface | **Live now:** STATUS.md:10 "Waiting on … TERRY's reads of the 12/2, 12/5, 12/8, 12/9 packets" at HEAD, though dd8381918c and MEMORY.md:44(h) record them done (NEXUS_BRIEF was cleared) | `grep "TERRY's reads"` |
| `boj_ois.py` fail-closed → boot rc=1 | 32/35 runs (every window session) | JSONL |
| `rate_differential.py` US-leg fetch failed (no verdict) | 11/18, 12/1, 12/2 — 3 | JSONL |
| `oil_roll_check.py` unresolved roll | 9/29, 10/20, 11/6 ×2, 12/5 — 5 (2 in window) | JSONL |
| Vendor hourly bars dropped already-served bars | 11/12, 12/1 — 2 | ARCHIVE:23 |
| Sub-agent edit breaks a gate's parse anchor / rewrite drops a check's perimeter | 11/29 (charter reword hid MEMORY from read_cap_check); 12/10 (KOYOMI pruned the RESOLVED heading that closeout_check B2 needs) — 2 | ARCHIVE:26; MEMORY.md:36 |
| Read-cap pressure | STATUS rotated 5× in 10 days; STATUS_REFERENCE 26,725 B = 82% flagged "rotate" and carried (untouched since 12/1); CALENDAR 32,378 B = 99.5% of cap (scoped read, not declared whole) | `wc -c`; MEMORY.md:46 |
| 11/30 restructure broke scripts later found | `--orient` broken since 11/30 (exits 1); 2 `test_closeout_check` failures from charter rewording; found 12/10 (10 days) | MEMORY.md:65 |

---

## Q4. Where session effort goes (16 sessions, 11/10–12/10 subset; classified by each session note's headline task, INFERRED)
| Primary class | Sessions | Share |
|---|---|---|
| Market read / grading (USD/JPY vs 160, Ueda, BOJ, MOF, CFTC, auctions) | 11/18, 11/29 01:24, 11/29 18:57, 11/29 20:51, 11/30 09:41, 11/30 15:37, 12/1, 12/2, 12/5, 12/8 09:20, 12/9, 12/10 09:24 | ~12/16 (75%) |
| Script repair / maintenance | 11/25 (WQ-735/712 + SoftBank), 12/8 12:41 (oil proxy), 12/10 10:43 (file audit), 12/10 11:29 (DAEDALUS facts) | ~4/16 (25%), all four in the last 16 days |
| Sub-agent runs | 11/29 23:59 (all three, plus the cold-read restructure), 12/10 10:43 (KOYOMI+KURA) | 2 sessions; sub-agents were dark 10/20–11/29 |
| Inbox drain | Embedded in ~10 of 16 (e.g. "inbox 31 → 0" 11/29, 22 on 11/18, 42 WALTER on 11/25, 12 on 12/5) | Secondary in nearly all |
| Replies to other desks | TERRY packets in ≥8 sessions; PROME memos 11/18, 11/29, 12/5 | Secondary |
Diff volume by area (OBSERVED, `git log --numstat` on SAM-subject commits since 11/10): research/outputs 10,386 lines (101 file touches) · STATUS/NEXUS/MEMORY+archives 2,352 (141) · workbook 805 (115) · scripts+tests 800 (20) · thesis 566 (35) · docket 305 (40) · board_log/registry 224 (33) · own-inbox moves 187 touches.

---

## Q5. Conflicting, obsolete or dangling instructions
| # | Quote | Problem | Evidence |
|---|---|---|---|
| 1 | CLAUDE.md:94 "Push at closeout with `scripts/safe-push.sh`" | Practice is "no pull/push (PROME pushes)" in PROME wakes; not written in the charter | ARCHIVE:7-25 |
| 2 | CLAUDE.md:40 "**`git pull --rebase`**" | 0/8 succeeded; the fetch-compare fallback and PROME-hold cases are unwritten | Q1 |
| 3 | CLAUDE.md:74 "Everything else in `inbox/` … is processed only when spawned for it" | Peer and PROME packets are drained in nearly every session (Q6) | inbox/processed dates |
| 4 | CLAUDE.md:183-187 "USD/JPY <147 Forced carry unwind" · ">160 MOF intervention risk" · "JGB 30Y >4.0% Insurer-stress / J-ICS long-end zone" | THESIS.md:112-131 re-scoped these: 147 = "investigation level; require positioning/funding … evidence"; 160 = "No automatic entry"; 30Y 4.0% "~~Severe insurer stress / J-ICS~~ RE-SCOPED v1.6.3: CONTESTED ZONE WITH A NAMED BID". The charter's copy also breaks its own doc-ownership rule (CLAUDE.md:123 "put a figure in its owner doc") | sed THESIS.md:112-131 |
| 5 | CLAUDE.md:45 MEMORY "ends on the NEXT SESSION list" | MEMORY.md ends with "### PRIOR SESSIONS — archived" + DEFERRED (lines 77-79) | MEMORY.md:77-79 |
| 6 | `boot.py --tools` prints "Read-only modes: boot.py --orient [--part N]"; INFRA_AGENDA.md #4 "Explicit read-only `--orient` … shipped; fresh orientation acceptance passed" | `--orient` exits 1 since 11/30 (three anchors removed). Not a charter step | tools.txt; MEMORY.md:65 |
| 7 | `closeout_check.py` docstring: write-back steps are "NEVER described there as a closeout"; the docket duty "is actually written in BOOT step 3 ('undated/past rows are pruned at closeout')" | Charter now says "this list IS the closeout" (CLAUDE.md:79), and step 3 no longer has that text. Docstring only | closeout_check.py:9-26 |
| 8 | CLAUDE.md:88 "🟠 PROVISIONAL, not an accepted gate (CATO 2026-09-19)" | Still provisional 82 days later; no acceptance path named | CLAUDE.md:88 |
| 9 | CLAUDE.md:47 "report the refreshed levels to Will" | In PROME-spawned wakes (6 of 8) the report goes to PROME, not Will | ARCHIVE notes |
| 10 | CLAUDE.md:221 "`SIGNAL_INTAKE.md` Stale since 2026-04-08; not in use" | The file is kept and carried as owed in MEMORY.md:67,79 for months; top-level `OPEN_THREADS_2026-07-09.md` and `V16_RED_DIALOGUE.md` are not in the FILES table at all | `ls AGENTS/SAM` |
| — | Dangling paths | **None found: 27 charter-named paths and sections checked, all exist** (incl. BOARD_CONSUMPTION_SPEC §8.1, NEXUS schema §4.1, STATUS_REFERENCE § USD/JPY MEASUREMENT BASIS, THESIS § OIL-IN-YEN) | existence loop |

---

## Q6. Inbox
| Lane | Definition | Unprocessed now | Age / handling |
|---|---|---|---|
| 1 WALTER `inbox/WALTER/*.md` | Boot: rg signal_id in board_log col 2 → disposition row → `git mv` to processed (CLAUDE.md:58-62) | **1**: `SIG-W-20261210-006.md` (added 919fc571b3 12/10 09:25; boot logged -004 at 09:26:57 but not -006; the 10:43 and 11:29 sessions did not re-check) | ~2 h 10 m at 11:3x. 459 processed; board_log 484 rows |
| 2 MSG `inbox/MSG-*.md` | validate → receipt → per-obligation close → move (CLAUDE.md:64-72) | 0 | Last MSG processed July–August; lane idle in window |
| Everything else | Only in an inbox-processing spawn or when pointed at (CLAUDE.md:74, 107-113) | **0** at top level | 28 packets since 11/06 moved to processed. Arrival → move latency is same day to 5 days (max 11/13→11/18 and 11/20→11/25). 12/2 PROME assignment was acted on 12/2 (SAM-43 cites it) but filed on 12/5 |
What drains "the rest": no dedicated inbox spawn is visible in the window. Ordinary sessions drain it (OBSERVED: "inbox 7 drained" ce0025bb55, "12 drained" 4c0910e5e5, "inbox 31 drained" c587e29aea). The total 591 files = 131 + 459 processed + 1 live.

---

## Strengths (with evidence)
| Process | Evidence |
|---|---|
| Write-back coverage is high and consistent | STATUS + MEMORY in 11/11 completed sessions, research in 10/11; CAL⇄CATS moved together 12/12 (Q2 table) |
| Boot is reproducible and self-recording | 35 JSONL runs, each with per-script rc, stderr, elapsed, stored vintage, and 0 orphans/missing; `--tools` drift gate parses the charter's MANUAL-ONLY row (rc=0 today) |
| Fail-closed instruments work as designed | `boj_ois.py` refuses an unreviewed chart (exit 2, "No current quote written"), and each session then does the review; `rate_differential.py` refuses a non-primary fallback |
| Inbox discipline | 0 peer packets and 1 WALTER card outstanding; board_log keyed by signal_id; lanes separated |
| Self-correction is recorded in place | Each session note carries ⚠️ own-defect lines (e.g. 11/18, 11/29, 12/1, 12/9); 12/10 corrections reached Will the same morning |
| Predictions instrumented | `--predictions` derives OPEN from the file (2 OPEN of 36); closeout E checks sidecar hashes |
| Read caps held | STATUS 23,810 B (73%), MEMORY 23,188 B (71%) and 79 lines, charter 20,129 B: all under cap today, through rotation |
| Closeout gate is honest about scope | Prints MANUAL steps every run; delegated-tool crash becomes a FAIL (closeout_check.py:652-660) |

## Not read / not tested
- Did not run `closeout_check.py`, SAM's tests, or default `boot.py` (brief limits). The 7/133 failing-test figure is SAM's own (MEMORY.md:65).
- Did not read `STATUS_REFERENCE.md`, `CLAUDE_PROVENANCE.md`, `MAINTENANCE.md` bodies (headings only), `thesis/THESIS.md` beyond CURRENT STATE and KEY THRESHOLDS, or the TIMELINE/CALENDAR bodies.
- PROME launch messages for the 12/5–12/9 wakes were not read, so I could not check whether they authorised the peer-packet drains and the no-push rule.
- The outbox was not enumerated in detail.
- Session boundaries were inferred from commit clusters and session-note headers. Steps 1–5 have no mechanical trace, so whether they ran is INFERRED from the notes.
- Sub-agent internals (KOYOMI, KURA, METSUKE) are out of scope.

## Recommendations (one line each)
1. Write the real git practice into the charter: fetch-compare when pull is refused; who pushes in PROME wakes.
2. Make step 15 leave a trace (one line in the session note or a receipt), or drop it from "run every step".
3. Make boot rc distinguish "fail-closed awaiting review" from a real failure, so rc=1 means something again.
4. Replace the charter's KEY THRESHOLDS table with a pointer to THESIS § KEY THRESHOLDS.
5. Re-sync the charter's inbox lane rule with practice (peer packets drained at every session) or stop the practice.
6. Clear STATUS.md:10 "TERRY's reads" wait now; it is stale at HEAD.
7. Re-check Lane 1 at closeout, not only at boot, when one Claude Code session spans several tasks.
