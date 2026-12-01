# Falsification Freshness Sweep — RUN #6, judgment-read leg (non-owner reader)

**Written:** 2026-11-30, by a read-only reader for DAEDALUS. Repo `/home/willi/Research-workspace`, HEAD `fc53e236a4`. No owner file was edited, staged or committed; no desk script was run. **Inputs:** playbook `sweeps/FALSIFICATION_SWEEP.md` (Mechanism, Dispositions, F5 v2, run #4/#5 rows); scanner output `runs/2026-11-30_FALSIFICATION_SWEEP_06_SCAN.md`; run #5 record `runs/2026-10-30_FALSIFICATION_SWEEP_05.md` and its 16 owner packets (`AGENTS/<X>/inbox/processed/2026-10-30_from-DAEDALUS_falsification-5.md`).
**Method:** Part A was read by this reader at each surface and the owner's STATUS. Parts B and C were each read by one general-purpose sub-reader, also read-only. This reader then re-checked the load-bearing claims of B and C at the artifact (marked ✔ in the receipts). Claims not re-checked are marked *reader-reported*.

## Headline

| Leg | Result |
|---|---|
| A: 15 STALE-FLAGGED | **4 REAL** (VULCAN, LIQUID, HANS, REGINALD changelog) · **6 STALE-BUT-CONSISTENT** (FLG, ISHM, MIDAS, REGINALD `STATUS.md:103`, WAL, WATT) · **5 WITHDRAWN** (CYPHER, GIBBS, HOMER, MARCO, VIOLET) · **0 LIVE-DEFECTIVE-ESCALATED**. Over-flag (not REAL) = 11/15 = **73%**. Runs #1 to #5 were 31% / 50% / 100% / 25% / 62.5%. |
| A: what drives the over-flag | In 4 of 5 WITHDRAWN rows, the newer date the scanner warned about was the real freshness claim: GIBBS 11-19 · HOMER 11-20/11-25 · VIOLET 11-29 · CYPHER 11-20 (body, R1 RESULT). CYPHER's "11-18" is an event date inside a criterion (`:12`). MARCO is an append-only log with nothing new to log. |
| B: 8 no-surface desks | **7 RAIL-IN-LOCAL-FORM-DATED · 1 RAIL-IN-LOCAL-FORM-UNDATED (AEOLUS) · 0 NO-RAIL.** All 8 have an evidenced fire path (F5 v2 passes). Five rail stamps lag their STATUS by >21d (OSPREY 23 · BROCK 30 · CRUISE 24 · SHADE 23 · ZHAO 32). New findings: **YURI has no live falsifier letter** since YUR-F02 resolved HIT 11/29. **AEOLUS's STATUS triad rows C5/C6 hold the bull-confirm tests, not THESIS's bear-kills.** |
| C: run #5's 16 asks | **15 DONE · 1 PARTIAL (FALCON: date pair drifted apart again) · 0 NOT DONE.** Caveats: REGINALD's fix landed inside a WALTER commit (`06f187503c`) and no DONE reply reached DAEDALUS. FERT corrected the count to 30, not to the 13 DAEDALUS cited, so DAEDALUS's own figure was also wrong. |

---

## PART A — summary table (15 flagged surfaces)

| # | Desk · surface | Verdict | One-line reason | Exact ask to owner (REAL only) |
|---|---|---|---|---|
| 1 | **VULCAN** `workbook/EXIT_PROTOCOL.md` | **REAL** | The rail's newest leg-4 read (10/30) says "No AI-infra deal formally pulled". STATUS says leg 4 fails because of the Firmus withdrawal (10/9) and counts it as a PULLED-class S5 event. Leg 4(c) needs **zero** PULLED in a window that opened 9/29, so on STATUS's reading leg 4, and with it the four-leg thesis kill, cannot be met before 2027-03-31. The rail's own "re-evaluate every closeout" rule has had no entry since 10/30. | `EXIT_PROTOCOL.md:161` (10/30) says leg 4 "No AI-infra deal formally pulled". `STATUS.md:47` says "leg 4 fails the clean-structure condition after Firmus withdrawal". STATUS :25/:65 count Firmus (withdrew 10/9, KB-VULCAN-209) as an S5 event. Leg 4(c) at `:24` requires zero PULLED from 9/29 to 2027-03-31. ACTION (VULCAN, next session): state on the rail whether the Firmus withdrawal is a PULLED deal under leg 4(c). If it is, mark leg 4 and the thesis kill CANNOT-FIRE through 2027-03-31, or route a letter change through PROME. Add the dated leg re-evaluation that §7 (`:126`) requires. Reply DONE / DECLINED (why, on the surface) / CONTESTED to `AGENTS/DAEDALUS/inbox/`. |
| 2 | **LIQUID** `workbook/KILL_MEMO_HY_OAS_260.md` | **REAL** | The append-only drill log stops at the 11/16 row ("None fired — >320 run 1 of 3"). STATUS records the >320 sustained rung **MET from the 11/17 observation** and running 10 observations to 11/27. Earlier METs (10/19, 11/04) were logged here. The run #5 band-cell fix is done. | The drill log's newest row (`KILL_MEMO_HY_OAS_260.md:225`) is the 11/16 grade "None fired — >320 run 1 of 3". `STATUS.md:22` says ">320 sustained (WQ-444) MET from the November 17 observation, 10 observations through 368 [11/27]". ACTION (LIQUID, next session): add the 11/17 MET row (date, first-published prints, routes) to the drill log, or write on the memo why renewed METs are no longer logged there. Reply DONE / DECLINED / CONTESTED to `AGENTS/DAEDALUS/inbox/`. |
| 3 | **HANS** `thesis/KILL_TREE.md` | **REAL** | The scanner date is wrong, but the flag stands: the real freshness claim "Last re-graded: 2026-11-06" is still 24d old. `HNS-09`, the named C-4 instrument, was graded HIT on 11/29. The newest summary still reads "still CANNOT-GRADE", and the desk's own cadence called for a re-grade at that closeout. The C-3 cells (run #5 ask) are done. | `KILL_TREE.md:12` reads "`HNS-09` still CANNOT-GRADE on the NII rule". `STATUS.md:78` reads "HNS-09 … ✅ HIT, graded 11/29c". `HNS-09` is C-4's instrument (`KILL_TREE.md:98`), and your cadence (`:3`) re-grades "at any closeout where a registry row named in a kill column CHANGED STATE". ACTION (HANS, next session): add a dated re-grade summary for the 11/29 HNS-09 HIT (C-4), or write on the surface why the cadence did not apply. Reply DONE / DECLINED / CONTESTED to `AGENTS/DAEDALUS/inbox/`. |
| 4 | **REGINALD** `thesis/CHANGELOG.md` | **REAL** (low-moderate) | The changelog's own rule logs a registered-trigger flip as a thesis-state change when the trigger's `threshold_thesis_ref` points into thesis-canonical STATUS. `REG-T-04` (ref `STATUS.md#hy-oas-issuance-freeze`) FIRED on 11/23, with an ISSUANCE-FREEZE route to LIQUID and Will. It is not logged; the newest entry is 11/07. `REG-T-03` (also a STATUS ref) is FIRED and also absent, fire date UNVERIFIED. | `CHANGELOG.md:68` says "a registered-trigger state flip is a thesis-state change under the RE-SCOPED rule (2026-08-20)". `REG-T-04` (`registry/THRESHOLDS.tsv:5`, ref `STATUS.md#hy-oas-issuance-freeze`) FIRED on 11/23 (`STATUS.md:123`); the newest changelog entry is 2026-11-07. ACTION (REGINALD, next session): log the REG-T-04 fire (and REG-T-03's, if it falls under the same rule), or write on the changelog that HY-OAS triggers are outside that rule. Reply DONE / DECLINED / CONTESTED to `AGENTS/DAEDALUS/inbox/`. |
| 5 | FLG `workbook/EXIT_PROTOCOL.md` | STALE-BUT-CONSISTENT | 22d, one day over the threshold. Re-derived on 11/07 on Q3 primaries, with no condition changed. Thesis v1.0.6 (11/25) is a wording-only change with "kill conditions unchanged". The K-4 cell already carries an 11/29 note. Next dated test is 2027-03-01. | — (low, optional: `:6` still describes re-derivation "against `THESIS.md` v1.0 (amendments v1.0.1 + v1.0.2)"; the live thesis is v1.0.6.) |
| 6 | ISHM `workbook/EXIT_PROTOCOL.md` | STALE-BUT-CONSISTENT | 24d. The R1 live letter (Dec 1 S&P final) matches STATUS `:18` word for word. J1/J2 outcomes are annotated through 11/13 with "rails unchanged". The later J2 reads (Cass October +5.9%, J2 re-dated 12/14) are in STATUS only. No criterion moved. | — (low: the J1 table "Latest read" cells `:32-34` still show August data and "Q3 remains unpublished at cutoff", superseded by the `:73` annotation. `:91` says "recheck November 16", but STATUS `:47` has J2 re-dated to 12/14.) |
| 7 | MIDAS `STATUS.md:53` | STALE-BUT-CONSISTENT | The stamp "Kill rail re-derived: 2026-08-07" was restored (run #5 ask DONE). Cells were refreshed 11/30. M1 leg 1's letter was fixed by three Will rulings (WQ-758 A 11/27, 770 A and 771 A 11/29), and the rail text carries them. The owner says on the surface why it did not restamp. | — Not an owner defect. **DAEDALUS-side design question:** PROME's record says WQ-758 "fixes an operator and a level on one kill rule". Does a Will-ruled letter change to one leg count as "re-derived" under the run #5 ruling 3 label? The label is undefined for this case. |
| 8 | REGINALD `STATUS.md:103` | STALE-BUT-CONSISTENT | 10/22 is the rule-derivation date. Every rule still matches STATUS, and the state cells carry 11/05 to 11/25 dates. The recognition-lane row says honestly that the REVIEW "cannot fire this cycle". | — (low: the column header at `:105`, "refreshed 2026-10-28", understates cells dated to 11/25.) |
| 9 | WAL `STATUS.md:113` | STALE-BUT-CONSISTENT | The rules are unchanged since 10/22, and the cells carry 11/04, 11/05, 11/16 and 11/26 updates. The stamp line is false by age: "Re-checked 10/28: no carrier has landed since", yet the 10-Q (10/30) and the Call Report (11/04) both landed and are graded in the cells. | — (low: re-date the stamp line. Also say whether "Bear CONFIRM" (`:119`) is spent: both of its carriers, WAL-01 and WAL-02, are "INVALIDATED FINAL", and the Q4 rows WAL-03 to -07 are not mapped to it.) |
| 10 | WATT `KILL_MEMO.md` | STALE-BUT-CONSISTENT | The scanner's 09-17 is wrong. The real vintage is amendment A2, 2026-11-05 (`:11`), done on the run #5 ask. That is still 24d old, but the memo is decoupled from STATUS by design (`:7`), and C1 to C5 match STATUS `:63` ("Thesis-kill remains 2029/30 BRA well below cap AND queues drain"). | — (low: the header `:3` still says "last amended 2026-09-25 (A1)". The 9/17 interval count differs: A2 `:11` says 23 consecutive, STATUS `:40` says 24.) |
| 11 | CYPHER `workbook/EXIT_PROTOCOL.md` | WITHDRAWN | 10-22 is the derivation date of unchanged rules. The surface holds the R1 RESULT dated **2026-11-20**, and STATUS `:31` cites that section. The scan's "11-18" is the "20-trading-day anchor 11/18" inside the R0 row (`:12`), an event date. | — |
| 12 | GIBBS `workbook/EXIT_PROTOCOL.md` | WITHDRAWN | The header's newer labelled claim, "R0 premise restated 2026-11-19 per … WQ-692", is the freshness claim (11d). R1/R2 are owner-affirmed unchanged at STATUS `:36` ("R1, R2 as re-derived 10/21"). | — (low note: the scheduled R1 flip read at the Q3 10-Qs (~11/06, done 11/08) is recorded only in STATUS `:11`/`:24`, not on the rail. CYPHER's R1 RESULT block is the model.) |
| 13 | HOMER `thesis/THESIS.md` | WITHDRAWN | 09-29 is the by-design "Criteria FROZEN" date. The freshness claims in the header are "Formally graded 2026-11-20" and the §9 ledger entry of 2026-11-25. STATUS shows no kill-leg print since then (PMMS 7.21 [11/25] is already in §9; ICE October not out). | — |
| 14 | MARCO `thesis/CHANGELOG.md` | WITHDRAWN | An append-only version log with nothing new to log. The thesis is still v3.2 (THESIS `:3`). STATUS `:7` reads "Thesis v3.2, 🟠 ELEVATED — unchanged". The 11/11 changes (ENR-02 SUSTAINED, MAR-29 70→90%) went to TIMELINE and PREDICTIONS, with no conviction or version delta. | — |
| 15 | VIOLET `thesis/CHANGELOG.md` | WITHDRAWN | The newest entry heading is "November 29, 2026 — v4.1.12" (`:9`), which matches `VIX_THESIS.md:1` v4.1.12 and STATUS `:6`. The scanner did not read the month-name heading. | — |

---

## PART B — the 8 desks with no scanner-visible surface

| Desk | Class | Rail location | Rail stamp | STATUS date | Lag | Evidenced fire path (F5 v2) | Finding |
|---|---|---|---|---|---|---|---|
| AEOLUS | **RAIL-IN-LOCAL-FORM-UNDATED** | ✔ `STATUS.md:61-72` triad (cells [11/28]); per-channel bear-kill/bull-confirm in `THESIS.md` (e.g. ✔ `:112`, `:114`); rules `CLAUDE.md:213-218` (reader-reported) | none on the triad heading (✔ `:61`); THESIS flips re-specified 08-21 / 08-27 (reader-reported) | 2026-11-29 | n/a | YES: run #2 named an AEOLUS channel "falsified-direction" (playbook F5 v2 `:51`); C5 fired 11/04-11/12 then exited (STATUS `:29`, reader-reported); C4 labelled CANNOT-FIRE ✔ `:68` | **The triad is not the kill rail.** ✔ C6 `:70` "Mead ≤1,035 ft" = THESIS `:114` *bull-confirm*; the bear-kill (`:112`, "Mead sustained ≥1,045 ft for 5 … AND … 24-Month Study projecting no breach") is not on the triad. C5 likewise (reader-reported; THESIS `:91` marks its bear-kill "NOT GRADEABLE as written"). "Fired count: 0 of 6" (✔ `:72`) counts confirms, not kills. |
| OSPREY | DATED | `CLAUDE.md:144-218` (thesis points there) | ✔ "Newest rail amendment: 2026-11-06" (`CLAUDE.md:146`) | 2026-11-29 | 23d | YES: ✔ C3 KILLED 11/27 (`STATUS.md:18`); C2 killed 10/9 and re-armed 10/18 (`:32`, reader-reported) | The stamp was not bumped for the 11/27 §5 re-read and C3 kill (✔ `STATUS.md:80`). ✔ `thesis/THESIS.md:47` still shows Shadow-fleet "3 🟠" against STATUS "⚪1 KILLED 11/27". **No longer LIVE-DEFECTIVE-ESCALATED:** it cleared 9/02 (✔ `DAEDALUS/inbox/processed/2026-09-02_from-OSPREY_…md:16`). What is Will-gated now is the C1 leg-B substitute instrument (DOCKET L914; WILL_QUEUE row UNVERIFIED). |
| BROCK | DATED | `STATUS.md:84-106` | "EXIT RULES — reviewed 2026-10-31; NAV-discount leg refreshed 2026-11-29" (`:84`) | 2026-11-30 | 30d (review) | YES: "APO $130 sustained → FIRED 8/12; Will RULED HOLD 8/13" (`:93`) | Run #5's "no labelled stamp" is fixed. Two vectors have no downgrade or reset letter (`:50`, `:69`), so they can only move one way (reader-reported). |
| CRUISE | DATED | `STATUS.md:87-94` | "verdicts current to 2026-11-05" (✔ `:87`) | 2026-11-29 | 24d | YES: rule 1 FIRED 10/29, rule 2 FIRED 9/29 (`:91`, `:92`) | **Internal contradiction:** ✔ `:89` "CRU-11 stays open and frozen because it grades on the tape" vs ✔ `:94` "CRU-11 **GRADED FAILED 11/14**". |
| LABOR | DATED | `STATUS.md:84-92` | "vintage sweep (C1) run 2026-11-29 22:57 ET: 4/4 rails re-read" (`:84`) | 2026-11-29 | 0d | YES: "FREEZE-THAW v2 … FIRED 2026-11-06" (`:88`); grade card `docket/graded/GRADING_CARD_20261106_NFP.md:210` | None. The stand-down follows the fire, and the missing re-arm letter is stated as Will's (`:90`). |
| SHADE | DATED | `research/L185_Q3_INSURER_READ_2026-11-06.md:262-274` (F-SHADE-01); pointer `STATUS.md:124` | "written 2026-11-06" | 2026-11-29 | 23d | PARTIAL: F-SHADE-01 is not due until 2027-03-31, but the C2 withdrawal test was graded NOT WITHDRAWN 11/16 (`:97`) | Run #5's ask is met. The falsifier lives only in a research file, not the TSV (`research/CATCHUP_2026-11-11.md:72`). The top line `:46` (T-SHADE-01 "NOT MET at the 11/6 close") is stale against `:89` "GRADED 11/29" (reader-reported). |
| YURI | DATED | `workbook/INTENT_LEDGER.tsv:8` (F02), `:7` (F01 pointer) | ledger header "Last real data refresh: 2026-11-30" | 2026-11-30 | 0d | YES: YUR-F01 MISS 10/28; YUR-F02 HIT 11/29 | **No live falsifier letter now.** ✔ `CLAUDE.md:69` reads "The live letter is the open YUR-F0x row", but there is no open row after F02 resolved HIT 11/29. DAEDALUS's grade packet registered no F03 ("whether to register a YUR-F03 is not asked here", reader-reported). Since 11/29 this is a rail with no live letter, an F5 v2 gap in waiting. |
| ZHAO | DATED | `STATUS.md:101-115` | ✔ "The kill letter — RE-SPECIFIED 2026-10-29" (`:105`) | 2026-11-30 | 32d | YES: "Korea KRW <1,450 FIRED 8/12, graded 8/21" (`:113`); Belgium leg RETIRED 10/29 (`:107`) | The cells are current, but the stamp is 32d old. The thesis pointer `:172` names a charter section (`CLAUDE.md:141-159`) that is mostly the retired proxy rule (reader-reported). |

---

## PART C — write-back on run #5's 16 owner asks

| # | Desk | Ask | Verdict | Evidence at HEAD | Commit | Reply to DAEDALUS |
|---|---|---|---|---|---|---|
| 1 | WATT | A2 on C1 rationale | DONE | ✔ `KILL_MEMO.md:11`, `:27` | `c153b55a6c` 11/05 | `DAEDALUS/inbox/processed/2026-11-05_from-WATT_falsification-5-DONE.md` |
| 2 | HANS | C-3 kill-row cells | DONE | ✔ `thesis/KILL_TREE.md:11`, `:82`, `:84` | `5efbe4d6ba` 11/06 | `…/2026-11-06_from-HANS_falsification-5-done.md` |
| 3 | LIQUID | 270–280 band-state cell | DONE | ✔ `workbook/KILL_MEMO_HY_OAS_260.md:63` | `9d194a7483` 10/30 | `…/2026-10-30_from-LIQUID_falsification-5-DONE.md` |
| 4 | CORAL | WQ-475 A logged; THESIS cells; Ocala row | DONE | `thesis/CHANGELOG.md:50`; `thesis/THESIS.md:115-116` (annotated as 8/23 record); `workbook/FL_Forward_Log.md:18` | `cc1def0aea` 11/06 | `…/2026-11-06_from-CORAL_falsification-5-DONE.md` |
| 5 | SHADE | thesis-level falsifier | DONE | `research/L185_Q3_INSURER_READ_2026-11-06.md:262-273`; `STATUS.md:124` | `e2b7191d78` 11/06 | `…/2026-11-06_from-SHADE_falsification-5-DONE.md` |
| 6 | MIDAS | labelled stamp + triad | DONE | ✔ `STATUS.md:53`, triad `:55-60` | `4be44045f2` 10/30 | `…/2026-10-30_from-MIDAS_falsification-5-DONE.md` |
| 7 | YURI | F01 MISS + F02 registered | DONE | `workbook/INTENT_LEDGER.tsv:7-8`; `archive/INTENT_LEDGER_ARCHIVE_2026-11.md:66` | `032ebe7128` 10/31 | `…/2026-10-31_from-YURI_F01-MISS-recorded-F02-registered-sweep5-DONE.md` |
| 8 | CRUISE | re-date heading; do the fires change the thesis | DONE | ✔ `STATUS.md:87`, `:89` ("Yes, not only two vector scores") | `37a111d056` 11/05 | `…/2026-11-05_from-CRUISE_falsification-5-DONE.md` |
| 9 | BROCK | instruments on BRK-11/18/25/26; NAV leg; EXIT stamp | DONE | `workbook/PREDICTIONS.tsv:7,13,18,19` (Notes: "INSTRUMENT (named 2026-10-30 …)"); `STATUS.md:84`, `:95` | `3e70203b41` 10/30 | `…/2026-10-30_from-BROCK_profile-refresh-falsification-5-wiring-17-dispositions.md` |
| 10 | CARL | Instrument cells PHAN-P04, P07, POLLY-P07 | DONE (POLLY-P07's <50K leg is named but has no dated read) | `sub_agents/PHAN/workbook/PREDICTIONS.tsv:44,47`; `sub_agents/POLLY/workbook/PREDICTIONS.tsv:9` | `68b93fd82c` 11/06 | `…/2026-11-06_from-CARL_falsification-5-DONE.md` |
| 11 | VULCAN | VULCAN-13 venue + borrower set before 11/08 | DONE (row since resolved MISS 11/16 and archived) | `archive/PREDICTIONS_RESOLVED_2026-11.tsv:4` | `d407abd38e` 11/05; moved `0ca3e0e9b0` 11/16 | ack 10/30 + `…/2026-11-05_from-VULCAN_falsification-5-DONE.md` |
| 12a | FALCON | reconcile §2/§5 review dates | **PARTIAL** (fixed 10/30, drifted again) | ✔ `workbook/EXIT_PROTOCOL.md:4` and `:44` read last 11/04, next 11/11; ✔ `:104` reads last **11/18**, next **11/25** (and 11/25 is now past) | `fd64b229d3` 10/30 | `…/2026-10-30_from-FALCON_falsification-5-and-wiring-17-reply.md` |
| 12b | FALCON | FAL-07 window question | DONE (WQ-559; row resolved CONFIRMED 11/04) | `thesis/PREDICTIONS.tsv:26`; `archive/PREDICTIONS_snapshot_2026-11-06.tsv:34` | `ef9699a4e0` 11/04 | same reply |
| 13 | FERT | "25 consecutive" vs 13 | DONE, **but corrected to 30** against the World Bank history, so DAEDALUS's "13" was also wrong | `workbook/EXIT_PROTOCOL.md:22`; `workbook/VX.tsv:7` | `a20fa1b2ad` 11/02 | `…/2026-11-02_from-FERT_falsification-5-reply-DONE.md` |
| 14 | AEOLUS | C4 CANNOT-FIRE or a leg-2 instrument | DONE (label option) | ✔ `STATUS.md:68` | `abe1b51f40` 10/31 | `…/2026-10-31_from-AEOLUS_sweep5-and-wiring17-replies.md` |
| 15 | VIOLET | spaced dates in headings | DONE (headings only; VIOLET says glued words remain in the body text) | `thesis/CHANGELOG.md:67`, `:75`, `:83`; ✔ `:9` | `614e9ad572` 10/30 | `…/2026-10-30_from-VIOLET_falsification-5-reply.md` |
| 16 | REGINALD | re-cut `V1V3-ACCELERATE` | DONE, **with a delivery defect**: authored by REGINALD 11/17 but committed inside ✔ WALTER's `06f187503c` (which touches `AGENTS/REGINALD/registry/{NOTES.md,THRESHOLDS.tsv}`); no DONE reply reached DAEDALUS (only a 10/31 DEFERRED; the DONE went to PROME) | `registry/THRESHOLDS.tsv:3`; `registry/NOTES.md:349-357` | `06f187503c` 11/17 | DEFERRED only: `…/2026-10-31_from-REGINALD_profile-refresh-dispositions.md:24`; DONE → `PROME/inbox/processed/2026-11-17_from-REGINALD_due-items-L889-rename-charter.md` |

The cross-desk commit in #16 is a git-hygiene item for PROME and WALTER, not a falsification finding.

---

## Per-item receipts (quotes with file:line)

### A1 VULCAN — REAL
- `AGENTS/VULCAN/workbook/EXIT_PROTOCOL.md:3` "**Newest entry: 2026-10-30 post-close** …" This is the surface's freshness label. The scanner marked it INFERRED; it is labelled "Newest entry".
- `:24` leg 4, from-state "AI-infra deals PULLED **0** (SB Energy POSTPONED ≠ pulled)"; kill condition "(c) **zero** further tenant force-majeure notices and **zero** AI-infra deals PULLED (S5's letter) in the window"; resolves 2027-03-31.
- `:161` (10/30 re-evaluation): "**Leg 4 — financing structure de-risks: NOT satisfied.** No AI-infra deal formally pulled, but the Hubbard $5–7B HY take-out was shelved (NOT SCORED [KB-339]) …"
- `:125-126`: "Re-read this file at every closeout falsification check." · "**Thesis-kill leg count: re-evaluate every closeout.**" The newest re-evaluation heading is `:157` (2026-10-30).
- `AGENTS/VULCAN/STATUS.md:47`: "leg 4 fails the clean-structure condition after Firmus withdrawal. `EXIT_PROTOCOL.md` owns the actual conditions".
- `STATUS.md:25`: "S5 has two events (Firmus withdrawal; Volta under B …)". `:65`: "**Fired-count: 1 of 5 channels** (S5; **two events** after the 10/20 B choice: Firmus withdrawal + Volta widening)". `:58`: "(only a withdrawal is PULLED) [KB-339]".
- `workbook/KB.tsv:210` (KB-VULCAN-209, 2026-10-09): "Firmus Technologies … WITHDREW its ASX IPO on 10/9". `KB.tsv:250` (KB-VULCAN-249): "(Firmus pulled, Volta +150bp …)".
- Consequence (reader's inference, not a market judgment): if Firmus is PULLED under leg 4(c), leg 4 cannot be met in its window. The thesis kill is a four-leg AND, so the rail is CANNOT-FIRE, not NOT-FIRED, until a letter change. This is the AEOLUS CANNOT-FIRE vs NOT-FIRED distinction from run #2.

### A2 LIQUID — REAL
- `AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md:8`: "**State navigation reconciled 2026-10-19T13:28:10-04:00:** current readings, HY sustain count and kill count live in STATUS§§1–2". The state cells are delegated to STATUS by design, so they are not the defect. The drill log is.
- `:221` "## Drill log (when fired)". Newest row `:225`: "**2026-11-16 grade; November 13 observation** | **None fired — >320 run 1 of 3 (WQ-444)** | First-published **323** … Earliest MET = the November 17 cell."
- Earlier METs logged in the same table: "**2026-11-04 grade; November 2 third observation** | **Renewed >320 sustained MET (WQ-444)**" and "**2026-10-19 (grade); 10/16 obs** | **>320 sustained MET 3-of-3 (WQ-444)**".
- `AGENTS/LIQUID/STATUS.md:22`: "**>320 sustained (WQ-444) MET from the November 17 observation, 10 observations through 368 [11/27], first-published** … REG-T-04 (>350 ×3) FIRED on the 11/23 cell (REGINALD grades)."
- Last commit to the memo: `21ca4d5bfc` 2026-11-16.
- Run #5's ask is DONE at `:63`: "**Band state is not carried in this cell** (it read "CURRENT band" while HY was 326 [10/29] …; corrected 2026-10-30)".

### A3 HANS — REAL
- `AGENTS/HANS/thesis/KILL_TREE.md:2`: "**Created:** 2026-08-28 … **Last re-graded:** 2026-11-06 (hans-1106 — `HNS-07` graded MISS, C-3 killed formally …)". The scanner took "Created". The freshness claim is 11-06.
- `:3`: "re-grade at any closeout where a registry row named in a kill column CHANGED STATE, and at every `PREDICTIONS` checkpoint."
- `:12` (newest summary, C-4): "🟡 **HOLDS** | … `HNS-09` still CANNOT-GRADE on the NII rule."
- `:98` (C-4 kill row): "Instrument = `HNS-09`, window opens with BNP 10/28."
- `AGENTS/HANS/STATUS.md:78`: "**HNS-09** | **Q3-2026 European banks: NII/earnings holding, NO material cost-of-risk rise** | **70%** | 2026-11-30 | ✅ **HIT, graded 11/29c** (5 graded, 0 fail …)".
- The direction supports C-4 HOLDS, so the verdict likely stands. The defect is the cadence the desk set for itself going unmet, and a cell asserting a state that has resolved.

### A4 REGINALD changelog — REAL (low-moderate)
- `AGENTS/REGINALD/thesis/CHANGELOG.md:3`: newest entry "## 2026-11-07 — L180 reads BROADER on its letter …".
- `:21`: "POST-RETIREMENT ERA — `STATUS.md` IS THESIS-CANONICAL (entries below are STATUS thesis-STATE changes …)".
- `:68`: "Logged here because the trigger's `threshold_thesis_ref` is the WAL V1/V3 leg of the thesis-canonical `STATUS.md`, and a registered-trigger state flip is a thesis-state change under the RE-SCOPED rule (2026-08-20)."
- `registry/THRESHOLDS.tsv:5`: "REG-T-04 · HY-OAS · > · 350 · 3 · ISSUANCE-FREEZE · REGINALD action / LIQUID action / Will · STATUS.md#hy-oas-issuance-freeze". `:4` REG-T-03 also has ref "STATUS.md#hy-oas-canary".
- `STATUS.md:123`: "🔴 **REG-T-04 FIRED 11/23 (352, 376, 363); ISSUANCE-FREEZE to LIQUID and Will 11/24; exit ≤330 ×5, run 0 through 11/25**". Same line: "REG-T-03 CREDIT-CANARY-FIRED remains".
- `grep REG-T-0[3-6] thesis/CHANGELOG.md` returns no lines.
- Thesis judgment itself unchanged since 11/07: `STATUS.md:16` "Severity is CONCENTRATED … Carries an open 11/07 qualifier".

### A5 FLG — STALE-BUT-CONSISTENT
- `AGENTS/FLG/workbook/EXIT_PROTOCOL.md:3`: "**Kill rail re-derived: 2026-11-07** (… every leg re-read in both directions on Q3 primaries; no condition, instrument, level, operator or count changed …)".
- `:27` K-4: "Kenilworth: freeze UPHELD 11/25, petition dismissed (KB-FLG-130, press; noted 11/29, no condition changed)".
- `AGENTS/FLG/THESIS.md:3` "**Version: v1.0.6**". `:228` "v1.0.6 | 2026-11-25 | … Wording correction only … Direction, thresholds and kill conditions unchanged".
- Nit `EXIT_PROTOCOL.md:6`: "Re-derived against `THESIS.md` v1.0 (amendments v1.0.1 + v1.0.2, 2026-09-27 …)".

### A6 ISHM — STALE-BUT-CONSISTENT
- `AGENTS/ISHM/workbook/EXIT_PROTOCOL.md:3`: "**Kill rail re-derived: 2026-11-06** — R1 only, re-pointed by WQ-643 A."
- R1 letter at `:9-17`: "November S&P manufacturing FINAL, scheduled December 1" (both branches). `STATUS.md:18`: "R1 live letter, WQ-643 A … **LIVE, PENDING** at the November S&P FINAL, December 1".
- J1: `:73` "Existing J1 physical-demand warning is NOT-MET on accepted Q3 vintages". `STATUS.md:22` "Q3 contraction warning NOT-MET, reaffirmed".
- Stale cells: `:32-34` (J1 table: "September advance October 27 …", "Q3 remains unpublished at cutoff"); `:42` "Current Cass September +1.9% y/y"; `:91` "recheck November 16". Against these: `STATUS.md:26` "Cass October **+5.9% y/y**"; `:47` "J2 row re-dated December 14".

### A7 MIDAS — STALE-BUT-CONSISTENT (+ DAEDALUS design question)
- `AGENTS/MIDAS/STATUS.md:53`: "**Kill rail re-derived: 2026-08-07.** *(Levels refreshed 2026-11-30 to the 11/27 closes … M1 leg 1 wording follows Will's WQ-758 A, 770 A and 771 A; no leg was re-derived, so the stamp is not restamped.)*"
- `:57` M1 row: "gold close < $3,317 with DFII10 < 2.6 …". `THESIS.md:31`: "(WQ-758 A, ruled by Will 2026-11-27 16:02 ET; a fall through the shelf with DFII10 at or above 2.6 does not fire the leg …)".
- Pre-ruling text, from `git show 8cf67e323c`: "gold < $3,317 without a yield spike (spike clause undefined: reading (a) DFII10 < 2.6 required, (b) undefined; sent to Will via PROME 11/27)".
- `PROME/proposals/2026-11-27_wq757-758-RULED.md:11`: "758 fixes an operator and a level on one kill rule exactly as stated above and nothing else."

### A8 REGINALD STATUS:103 — STALE-BUT-CONSISTENT
- `AGENTS/REGINALD/STATUS.md:103`: "**Kill rail re-derived: 2026-10-22** (DAEDALUS D:L793 item 1 …)". `:105` header: "State (dated per cell; refreshed 2026-10-28)".
- `:108`: "HY OAS < 260bp | NOT FIRED (377 [11/25])". `:111` CMBS row: "Tier leg: Q3 QBP read 11/25 …". `:112`: "(2) **BROADER on the letter [11/07], so this leg is NOT met and the REVIEW cannot fire this cycle**".

### A9 WAL STATUS:113 — STALE-BUT-CONSISTENT
- `AGENTS/WAL/STATUS.md:113`: "*Kill rail re-derived: 2026-10-22 (… the post-10-Q weight mapping is pre-registered in `Q3_10Q_RESCORE_RULE_2026-10-22.md`). Re-checked 10/28: no carrier has landed since, no state changed.*"
- Against it: `:118` "Q3 retest **19.8072% < 25%** on 11/04"; `:119` "**NOT FIRED** on the completed 10/30 grade; WAL-01 and WAL-02 INVALIDATED FINAL. Forward Q4 predictions WAL-03 to WAL-07 registered 11/16 (OPEN); this rule's letter is unchanged"; `:122` "**RETIRED 2026-11-05** (WQ-610 A …)".
- `THESIS.md:3`: "**Version:** **v2.5** (dated 2026-10-30)". This is the re-score that the 10/22 rail pre-registered.

### A10 WATT — STALE-BUT-CONSISTENT
- `AGENTS/WATT/KILL_MEMO.md:3`: "**Created 2026-08-17 · last amended 2026-09-25 (A1).**"
- `:7`: "⚠️ **THIS FILE IS DECOUPLED FROM STATUS ON PURPOSE.** … Change it only by a **deliberate, dated amendment**".
- `:11`: "**A2 — 2026-11-05** … C1's *rationale* cell only; **no trigger letter changed.** … the verified 5-min feed shows 23 consecutive intervals ≥$1,000 from 18:15 to 20:05".
- `:31` C5: "**29/30 BRA clears materially BELOW cap** **AND** interconnection queues draining | The registered **thesis-kill**".
- `STATUS.md:63`: "Thesis-kill remains 2029/30 BRA well below cap AND queues drain." `:73`: "2029/30 BRA … Window December 9–15, results December 22".
- `STATUS.md:40`: "the verified 5-min replay shows 24 intervals ≥ $1,000 inside its window [KB160/194]".

### A11 CYPHER — WITHDRAWN
- `AGENTS/CYPHER/workbook/EXIT_PROTOCOL.md:3`: "**Kill rail re-derived: 2026-10-22**". `:12`: "after the MOVEit +14-day anchor 11/04 and the 20-trading-day anchor 11/18". The string "2026-11-18" does not occur in the file.
- `:58-61`: "## R1 RESULT — 2026-11-20 (the registered test, run on its date; the rule itself is unchanged) … **R1 state: MECHANICAL (Log4Shell-shaped).**"
- `STATUS.md:31`: "R1 stance | **MECHANICAL (Log4Shell-shaped), 2026-11-20** … | `workbook/EXIT_PROTOCOL.md` § R1 RESULT". `:92` "R0 review on 2026-12-17", which matches `EXIT_PROTOCOL.md:12`.

### A12 GIBBS — WITHDRAWN
- `AGENTS/GIBBS/workbook/EXIT_PROTOCOL.md:3`: "**Kill rail re-derived: 2026-10-21** — R0 premise restated 2026-11-19 per Will's WQ-692 ruling (2026-11-16 13:24 ET); R1 and R2 unchanged."
- `:25` R1 flip: "At the Q3 10-Qs (~11/06) and the Q4 prints (mid-January) …". `STATUS.md:24`: "Q3 10-Q pass (L780) | **DONE 16 of 16 on 11/08**". `STATUS.md:11`: "possibly GS CRE (nonaccrual $1,186M to $1,358M …; allowance not split by class, so unproven)".
- `STATUS.md:36`: "Falsification | EXIT_PROTOCOL R0: 11/16 run 0 cites …; premise restated per WQ-692 KEEP 11/19 (0655c7135b). R1, R2 as re-derived 10/21."

### A13 HOMER — WITHDRAWN
- `AGENTS/HOMER/thesis/THESIS.md:3`: "**Kill rail re-derived: 2026-09-29** · **Criteria FROZEN from this commit** · **Formally graded 2026-11-20 (§10: 0 of 5 killed, 🔴 holds)** · Next formal grade: **2027-02-20**".
- `:158`: "### 2026-11-25 — prints since the 11/20 grade". `:170`: "**LITERAL FIRED-COUNT: 0 of 5 legs ⇒ 🔴 holds.**"
- `STATUS.md:52`: "**7.21% [wk 11/25]** … A2 kill 0/4 (**71bp away**)". `:120`: "ICE First Look Oct (not on ICE's listing 11/29 23:01 ET)".

### A14 MARCO — WITHDRAWN
- `AGENTS/MARCO/thesis/CHANGELOG.md:3`: "Version-transition log." `:7`: "## 2026-11-05 (session 39) — no version change".
- `thesis/THESIS.md:3-4`: "**Version:** 3.2 · **Last Updated:** 2026-11-05 (… no conviction, version or forecast-term change)". Commit `94fefe5a12` (11/11) changed only the Amendment 3 figure in THESIS (62.01 → 61.98, "one figure with CORAL").
- `STATUS.md:7`: "**Thesis v3.2, 🟠 ELEVATED — unchanged.**"

### A15 VIOLET — WITHDRAWN
- `AGENTS/VIOLET/thesis/CHANGELOG.md:9`: "## November 29, 2026 — v4.1.12: prediction 2' FAILED on close 1".
- `thesis/VIX_THESIS.md:1`: "# VIX THESIS (v4.1.12 — prediction 2' FAILED on close 1 …, 2026-11-29 …". `STATUS.md:6`: "Thesis **v4.1.12**".

### B and C receipts
The quotes are in the B and C tables above. Lines marked ✔ were re-read by this reader at HEAD. Extra ✔ quotes:
- CRUISE `STATUS.md:89` "CRU-11 stays open and frozen because it grades on the tape." vs `:94` "CRU-11 **GRADED FAILED 11/14**."
- YURI `CLAUDE.md:69` "**The live letter is the open YUR-F0x row in `workbook/INTENT_LEDGER.tsv`** (YUR-F01 MISS 2026-10-28; Will declined retirement; YUR-F02 re-tests the same letter to 2026-11-28)".
- AEOLUS `STATUS.md:70` "| C6 | Mead ≤1,035 ft | 1,041.34 [11/28] | NOT FIRED |" vs `THESIS.md:112` "*bear-kill* = **Mead sustained ≥1,045 ft for 5 consecutive daily prints** … **AND** the **Most Probable 24-Month Study projecting no breach of 1,035 ft …**" and `:114` "*bull-confirm* = **Mead at/below 1,035 ft** …".
- OSPREY `CLAUDE.md:146` "**Newest rail amendment: 2026-11-06** — C3 limb 2 RULED, WQ-637 A; §5 re-read 11/6, no fire". `STATUS.md:80` "§5 30-day EXIT RULES re-read at boot 11/27; C3 §1 kill fired (KB-317)". `thesis/THESIS.md:47` "Shadow-fleet / perimeter | **3 🟠**".
- OSPREY clearance, `DAEDALUS/inbox/processed/2026-09-02_from-OSPREY_read-cap-P1-discharged-…md:16`: "## 3. WQ-87 ACTION (d) — `LIVE-DEFECTIVE-ESCALATED` clears".
- FALCON `workbook/EXIT_PROTOCOL.md:4` "**Last weekly review 2026-11-04; next 2026-11-11.**" vs `:104` "Last full review: **2026-11-18**, on date, HELD … **Next due 2026-11-25.**"
- REGINALD: `git show --stat 06f187503c` reads "WALTER: SIG-W-20261117-004 …" and includes `AGENTS/REGINALD/registry/NOTES.md` and `AGENTS/REGINALD/registry/THRESHOLDS.tsv`.

## Notes for DAEDALUS (scanner and sweep, not owner asks)
1. **Freshness labels the scanner missed this run:** HANS "Last re-graded:" (`KILL_TREE.md:2`), which run #5 ruling 3 already names as an honoured label; VULCAN "Newest entry:"; GIBBS "restated" (inside the same header line); HOMER "Formally graded"; month-name changelog headings (VIOLET). CYPHER's flag came from an event date inside a criterion. Same family as run #5's cause.
2. **Embedded rails carry later dated sub-blocks under an old derivation stamp** (CYPHER R1 RESULT 11/20, HOMER §9 11/25, REGINALD and WAL per-cell dates, MIDAS's undisclosed-to-the-scanner rulings). The derivation-date label alone will keep over-flagging these. The question in A7 (does a Will-ruled letter change to one leg count as "re-derived"?) belongs at the blueprint label proposal.
3. **Two REAL findings are append-only logs missing a fire** (LIQUID drill log, REGINALD changelog). A state-surface stamp check cannot see these. Only a cross-read against STATUS fire events found them.
4. **YURI (B) is a fresh F5 v2 exposure:** a rail whose letter lives in "the open YUR-F0x row" has had no open row since 11/29.

## What I did not read
- No surface was read whole except CYPHER `EXIT_PROTOCOL.md`, GIBBS `EXIT_PROTOCOL.md` and WATT `KILL_MEMO.md`. The others were read by header, section headings and the kill/exit sections: FLG `:1-30`; ISHM `:1-91` in parts; VULCAN `:1-29`, `:90-97`, `:121-166`; HANS `:1-20`, `:75-89` plus greps; HOMER `:1-12`, `:154-172`; LIQUID `:1-75`, `:221-238`; MARCO, REGINALD and VIOLET changelogs by headings and top entries.
- Owner STATUS files were read by grep and targeted lines, not whole. THESIS files were read by header and version lines only. I did not read VULCAN `THESIS.md`, `CHANNEL_DETAIL.md` or `PREDICTIONS.tsv`; HANS `PREDICTIONS` or registry; LIQUID `scripts/boot.py`; or REGINALD `registry/NOTES.md`.
- For VULCAN: whether Firmus's IPO withdrawal is a "PULLED AI-infra deal" under S5's letter is inferred from VULCAN's own STATUS `:58` and KB-249 wording. The S5 band letter itself was not read (UNVERIFIED).
- REGINALD REG-T-03's fire date: UNVERIFIED.
- Parts B and C were first read by sub-readers. Lines not marked ✔ are reader-reported, including AEOLUS `CLAUDE.md`, BROCK `:50/:69/:93`, SHADE research §11 and `:46/:89/:97`, ZHAO `:113/:172`, LABOR `:84-90`, and every Part C commit hash except `06f187503c`.
- No external source was fetched. The figures quoted are the desks' own and were not re-verified against primaries.
