# Production Review #11 — reader A (PROME, WALTER, ORACLE, DEWEY)

**Cutoff:** `46bee4f26c` · **Period start:** `916e683f5d` (2026-11-16 20:57 ET) · every file read at the cutoff with `git show 46bee4f26c:<path>`; no repository script or test was run; this file is the only write.
**Order written:** DEWEY, ORACLE, WALTER, PROME (smallest first, so partial work survives an interruption). Period commit counts (`git log --oneline 916e683f5d..46bee4f26c -- <dir> | wc -l`): PROME/ 1474 · AGENTS/WALTER/ 442 · AGENTS/ORACLE/ 63 · AGENTS/DEWEY/ 65.
Ladder used: `AGENTS/DAEDALUS/OPERATIONS.md:39-54` at the cutoff (reading A incl. the WQ-803 A sentence at :48; reading B at :43; mechanical-QC leg N/A at :49).

---

## DEWEY (Utility, map L4 / M, last scored 2026-11-18)

### (a) Commits in period: 65

| Date | Event | Evidence |
|---|---|---|
| 11-18 | United Fidelity funding report corrected in place on the PROME reader's rows 1, 6, 9; INDEX row annotated | `ffd40891c1` |
| 11-26 | Florida county-counts pilot delivered; closeout; `brevard_counts.py` kept on Will's word | `5e04e9bad6`, `68c1cd6dd3` |
| 11-27/28 | United Fidelity legs 2, 3, C (second-bank screen, sponsor creditors, weak-bank pool) delivered | `8760a598c0`, `ac21c3f48f`, `14826e52aa` |
| 11-29 | Weak-bank-pool summary corrected on PROME's CATO RC29-1 packet | `7ce39dac5e` → `9e903e65a3` |
| 11-30 | Four Will-commissioned MARCO deep-research reports (WQ-780) and Canadian-owner sales (C9) delivered same day | `22b7fe1915`, `a568b1ca10`, `e908918403`, `08cf741243`, `3bbb21dea2` |
| 11-30 | Weak-bank backtest pre-registered before any pull; PROME independent read DEFECT (1 blocking wording, 6 minor); fixes applied | `82582dc0bc`, `f91aa35b15`, `56ff9375d7` |
| 12-02 | OTTO loan-level Invisible Exit study: pre-registration, design fixed on Will's word, synthetic control test before real output, bug fixed before outcome, NO VERDICT delivered; then corrected after PROME's PARTIAL independent read | `d1ca5d2f4a`, `042108fd60`, `f7030cd9b1`, `cf17fc4f67`, `3fe7520799`, `c06c99da34` |
| 12-02 | Collier run stopped at machine switch with state recorded; closeout with CONTEXT continuity paragraph | `2711980bab`, `eab516469b` |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| G1 | Stateless by design; INDEX.tsv reconciles clean (119 rows, 11/16) | STALE FORM | INDEX now 139 data rows, all 140 lines 8 fields; 141 files in `output/` vs 139 indexed: zero indexed-but-missing; the 2 unindexed files are the 10/22 report's companion data TSVs (`output/2026-10-22_bank-legacy-technology_breach-notices.tsv`, `..._kre-tech-map.tsv`). Reconciles clean on reports. |
| G2 | No labeled contract | STILL-TRUE | No "contract" string in `AGENTS/DEWEY/CLAUDE.md` (grep at cutoff); substance sits in IDENTITY :12, OUTPUT FORMAT :107-137, WALTER lane :148-160, CLOSEOUT :186-239 |
| G3 | Consumer evidence exists; PROME reader found two United Fidelity errors DEWEY owes a correction for | RESOLVED (correction) | `ffd40891c1` 11-18 corrected in place, INDEX annotated |
| G4 | 10 of 16 reports since November 2 drop the Source Quality Assessment heading | OVERTAKEN | Of 17 non-draft research reports dated 11-18 to 12-02, 4 lack a source-quality heading (`2026-11-18_plaza-continental-hearing-result`, `2026-11-28_ufb-bh-projects-county-records`, `2026-11-28_weak-bank-pool`, `2026-12-01_canadian-vs-out-of-state-owner-sales`); all 17 carry Counter-evidence and Process report headings. (Method note and two PUBLIC DRAFTs excluded as different genres.) Template at CLAUDE.md:119-137 still names all three. |
| G5 | Three-output firming not performed | STILL-TRUE | No DAEDALUS commit in period touches DEWEY firming (`git log 916e683f5d..46bee4f26c -- AGENTS/DAEDALUS/` filtered for DEWEY: only `803078436e`, a HOMER script read) |
| N1 | Conf-H requires a DAEDALUS read of the local contract form and actual consumer artifacts | STILL-TRUE, now REACHABLE | Consumer artifacts exist and I checked two at the artifact: OTTO wrote an ML.tsv row and THESIS edit from the loan-level result (`133486d008`); TERRY read it NO CARD with reasons in `research/2026-12-02_preopen/NOTE.md` (`a4695c1758`). Read needed: CLAUDE.md :12-22, :107-137, :148-160, :186-239 plus those two consumer commits. |
| N2 | L5 requires clean closeouts and the United Fidelity correction applied | PARTLY RESOLVED | Correction leg done (`ffd40891c1`). Clean-closeout leg not met: two deliveries in the period needed post-delivery correction after independent reads (`f91aa35b15` DEFECT → `56ff9375d7`; `c06c99da34` "corrected after independent read", incl. design A3 flag break "found after graded run" `f6cda84806`), and a typed stamp was corrected (`4e0422f01b`). The closeouts themselves (`68c1cd6dd3`, `eab516469b`) are recorded and carry next actions. |
| N3 | Whole-profile refresh unscheduled; set a new checkpoint | STILL-TRUE | Profile body is the 8/7 build (`profiles/DEWEY.md:11`); no checkpoint set in the 11-18 Δ beyond "PR#11" (`:2`) |

### (c) Proposed replacement cells

**Gaps:** `Stateless by design; current state is CONTEXT.md's dated continuity paragraphs (12/02 names the open loan-level sensitivity and the Collier run due 12/03). INDEX.tsv reconciles with output/ (139 reports, 2026-12-02). No labeled contract. Boot step 4 still reads only inbox/WALTER while PROME commissions land in the inbox root. Two period deliveries were corrected after independent reads.`

**Next_upgrade:** `Conf-H requires a DAEDALUS read of CLAUDE.md IDENTITY, OUTPUT FORMAT, WALTER lane and CLOSEOUT beside two consumer artifacts (OTTO 133486d008, TERRY a4695c1758). L5 requires a run of deliveries that pass the independent read without post-delivery correction. Profile needs a whole refresh; checkpoint the next Production Review.`

### (d) Grade verdict: RETAIN L4 / M

| Leg | Verdict | Basis |
|---|---|---|
| L0 skeleton | PASS | `AGENTS/DEWEY/CLAUDE.md` present (266 lines) |
| L1 live + current judgment (reading B) | PASS (by ruling) | Stateless by design (CLAUDE.md RULES; profile DO-NOT-TOUCH #1); current judgment stated in `CONTEXT.md:7` (12/02) and `:11`-area 11/26 paragraph |
| L2 structured log accruing | PASS | `output/INDEX.tsv` 140 lines × 8 fields, 119 → 139 rows in period |
| L3 role rubric applied consistently | PASS | Counter-evidence + Process in 17/17 period research reports; source-quality heading 13/17; pre-registration before pulls on every study in the period (`82582dc0bc`, `95407aec0a`, `d1ca5d2f4a`, `fc5625a02a`) |
| L4 output consumed by others | PASS | OTTO `133486d008` (ML.tsv row, THESIS), TERRY `a4695c1758` and `14036b40c6` (NO CARD with reasons), PROME independent reads `f91aa35b15`, WALTER handoffs consumed `35c0c92af8` |
| L5 clean closeouts, current | NOT MET | Closeouts current, but two deliveries corrected after independent read (see N2) |
| L5 mechanical-QC | N/A | OPERATIONS.md:49 |
| Conf H | NOT-ADJUDICATED | Requires the DAEDALUS read named in N1; I read the artifacts, not the full charter |

### (e) Profile

Date-age: body built 2026-08-07 (`profiles/DEWEY.md:11`), 117 days. Content trigger "re-read after the next 2+ DEWEY sessions or any intake-mechanism change" (`:11`): **FIRED** (sessions 11-18, 11-23, 11-26, 11-27/28, 11-30, 12-02 by commit).

Three profile statements most wrong today:
1. `profiles/DEWEY.md:26` "`inbox/` root | **the ACTUAL live commission queue** (10 open, 3 senders…)" — inbox root holds zero open packets at the cutoff (`git ls-tree 46bee4f26c AGENTS/DEWEY/inbox/` shows only `WALTER/` and `processed/`). The underlying mismatch it names is STILL TRUE: boot step 4 (`AGENTS/DEWEY/CLAUDE.md:169`) scans only `inbox/WALTER/`, while PROME's commissions land in the root (`3355a430b7`, `f91aa35b15`, `7ce39dac5e`); it works because PROME launches the session with the task.
2. `:39` "**the commission queue is SERVICE state … and it has no surface** — nothing anywhere in the tree states queue posture" — false now: `CONTEXT.md:7` (12/02) and the 11/26 paragraph state open items with DOCKET line references (D:L1349, D:L1296, D:L517).
3. `:28` "`output/` + `INDEX.tsv` | 46 reports" and `:25` "`scripts/` ×7" — now 139 indexed reports and 22 `.py` scripts; the corpus the profile's "34/34/34 compliance" audit (`:33`) rests on is under a third of today's.

### (f) Cross-agent observations

- **PROME / DEWEY:** PROME's commissions to DEWEY land in `AGENTS/DEWEY/inbox/` root (`3355a430b7`), which DEWEY's boot step 4 (`CLAUDE.md:169`) does not scan. Either DEWEY's step 4 names the root, or PROME writes to `inbox/WALTER/`-style naming. Low risk while PROME spawns with the task in the prompt; a cold boot would miss it.
- **DEWEY:** two `output/` companion TSVs from 10/22 have no INDEX row; a one-line note in the parent row would make the reconcile exact.

---
## ORACLE (Utility, map L4 / H, last scored 2026-11-18)

### (a) Commits in period: 63 (13 are the 10:15 routine daily-pull commits)

| Date | Event | Evidence |
|---|---|---|
| 11-18 | WQ-704 market-vs-fleet gaps document; December FOMC read; 7 stale KB rows retired, 6 refreshed | `2eef85ad28` |
| 11-26 | Thanksgiving session: inbox drained, backlog graded, STATUS rewritten, **F-1 Brier built**; NEH full-rules PDF read; TRADE.md regenerated; boot check prints band touches | `a89c2f5efe`, `2c3b0320e6`, `120954ff5e`, `c3cdccd610` |
| 11-29 | 11/27 read graded; any-bank market resolved YES on United Fidelity; DAEDALUS band-scan review (3 defects) answered same night, re-read ACCEPT WITH RESIDUE | `db3a3a4a38`, `63f647a7d2`, `e432ba5368`, `52f35d29c0` |
| 12-01 | Band-scan repair after PROME's independent read; VX-ORC-04 lapsed on PROME's C3 ruling; closeout with SCRATCH and NEXUS_BRIEF folded | `327035ec7f`, `4a5a136d4d`, `bae79bbed7` |
| period | Odds packets to TERRY, SAM, BRENT; TERRY and BRENT filed them | `9284f83f46`, `e5ac0395a5`, `b8d1935b66` → `ba56543e84`, `14036b40c6` |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| G1 | Owns the December FOMC priced path under WQ-671 A | STILL-TRUE | `AGENTS/ORACLE/STATUS.md:20` "ORACLE owns this figure (WQ-671 A)"; dated read KB-ORC-178 at `:14` |
| G2 | F-1 Brier for the bank-failure family remains carried | RESOLVED | `workbook/F1_BRIER.tsv` built 11/26, 6 resolved rows, SUMMARY 11/29 mean Brier 0.224 (n=6) vs 0.250 at 50% (`F1_BRIER.tsv:9`); checked at the artifact |
| G3 | NEH linked PDF remains carried | RESOLVED | `workbook/KB.tsv` row KB-ORC-150 (2026-11-26): 5-page rules PDF read; STATUS.md:123 |
| G4 | Settled-pin outcome helper reported 6 of 6 live by owner November 5, not replayed | STILL-TRUE (not re-checked) | No tools/ commit in period touches it (`git log -- AGENTS/ORACLE/tools/`: 4 commits, all band-scan/spread); I did not replay it |
| G5 | Routine daily pulls log but do not grade; reads between owner sessions stay ungraded | STILL-TRUE, with a measured consequence | `STATUS.md:125` "The routine still pulls and never grades": reads 11/13-11/25 graded only on 11/26; two Critical pairs (Iran −23.0 11/16→11/18, AI +31.8 11/19→11/20) "nobody saw"; WQ-599 daily-grading owner still unowned |
| G6 | Signed Kalshi lane is desktop only | STILL-TRUE | `STATUS.md:128`, "Kalshi lane is per-box: laptop = UNSIGNED" |
| G7 | STATUS dashboard and matrix vintage November 6, alerts folded November 12 | STALE FORM | Header updated 12/01 (`STATUS.md:4`); alerts current to 12/01 (`:12-20`); dashboard and Convergence Matrix are the 11/26 pull (`:36`, `:102`), stated as such at `:4` |
| N1 | L5 requires F-1 Brier and NEH evidence from the owner | OVERTAKEN | Both delivered (G2, G3) |
| N2 | …a current STATUS dashboard at closeout | PARTLY MET | 12/01 closeout `bae79bbed7` kept alerts and BOTTOM LINE current; tables carried at 11/26 with the vintage declared |
| N3 | …and a DAEDALUS read of the utility legs | STILL-TRUE | No such read in period; DAEDALUS did read the band-touch scan (`63f647a7d2`, `52f35d29c0`), which is a tool review, not the utility legs |
| new | Band-scan repair is implemented and tested by ORACLE only; PROME's independent re-read is owed | OPEN, not on the row | `STATUS.md:124`; PROME DOCKET line 1332 (due 2026-12-04) |
| new | The standing rule "If prediction markets consistently wrong (track accuracy over time), reduce signal weight" (`CLAUDE.md:177`) still names no instrument, though F1_BRIER now exists and reports errors that "still run ONE way" (`F1_BRIER.tsv:9`) | OPEN | `CLAUDE.md:177`; grep for brier/F1 in CLAUDE.md returns nothing |

### (c) Proposed replacement cells

**Gaps:** `Owns the December FOMC priced path (WQ-671 A). F-1 Brier exists for the bank-failure family (n=6, mean 0.224, errors one way), but the charter's reduce-weight rule does not cite it. The routine pulls but never grades: reads between owner sessions wait up to 13 days and two Critical moves went unseen in November. Band-scan repair awaits PROME's independent read (DOCKET line 1332). Signed Kalshi lane is desktop only.`

**Next_upgrade:** `L5 requires a daily-grading owner (WQ-599), PROME's read of the band-scan repair, and a DAEDALUS read of the utility legs: CLAUDE.md CONTRACT and reduce-weight rule, PREDICTION_MARKET_METRICS.md, and F1_BRIER.tsv. Profile needs a whole refresh: the calibration-loop trigger fired November 26.`

### (d) Grade verdict: RETAIN L4 / H

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | `AGENTS/ORACLE/CLAUDE.md` (249 lines) |
| L1 (reading B) | PASS | `STATUS.md:10` Alerts, `:134` BOTTOM LINE dated 12/01 |
| L2 | PASS | KB.tsv 183 lines at cutoff; ODDS_LOG accrues daily (routine commits `0e411fc64d` … `2ed5c392e3`) |
| L3 role rubric applied consistently | PASS | Thin-book ⚠️ and platform/date/depth on each figure in alerts `:12-30`; resolution terms read before marking (KB-ORC-179) |
| L4 output consumed | PASS | TERRY NO CARD on ORACLE packets (`14036b40c6`); BRENT filed the oil-leg packet (`ba56543e84`); PROME relies on ORACLE's dated Fed read (WQ-671 A) |
| L5 clean closeouts, current | NOT MET | Closeouts recorded (`c3cdccd610`, `3db684ea71`, `bae79bbed7`) but the routine leaves Critical moves ungraded (G5) and the 11/29 tool fix shipped with 3 defects found by review (`63f647a7d2`) |
| L5 mechanical-QC | N/A | OPERATIONS.md:49 |
| Conf H | RETAIN | Owner evidence for F-1 and NEH checked at artifacts |

### (e) Profile

Date-age: body 2026-09-05 (`profiles/ORACLE.md:11`), 88 days. Content trigger "refresh when the calibration-loop status changes … or >45d" (`:14`): **FIRED** on both (F1_BRIER built 11/26; 88 > 45).

Three profile statements most wrong today:
1. `profiles/ORACLE.md:45` (§3 table, CALIBRATION LOOP row): "**DOES NOT EXIST** — 0 hits for `brier` anywhere in the tree" — false: `AGENTS/ORACLE/workbook/F1_BRIER.tsv` has 6 resolved rows and a dated summary (`:9`).
2. `:70` "**F-1 — The registered downgrade trigger has no instrument that can ever fire it.**" — half true now: the instrument exists (F1_BRIER) and shows one-way under-pricing, but `CLAUDE.md:177` still does not cite it, so the rule still cannot fire mechanically.
3. `:33` Record row "`KB.tsv` 79 … `ODDS_LOG.tsv` 1,233" and `:29` Live state "dense and current (9/4)" — KB.tsv is 183 lines at cutoff and STATUS is 12/01 with tables at 11/26; and the profile has no line on the routine's no-grading gap (`STATUS.md:125`), which is today's main weakness.

### (f) Cross-agent observations

- **PROME:** the band-scan repair (`327035ec7f`) is a boot-gate tool tested only by its author; DOCKET line 1332 (due 2026-12-04) holds the read. 
- **PROME / Will:** WQ-599 (daily-grading owner) is still unowned (`STATUS.md:125`); the measured cost in the period was two Critical moves graded 6 to 10 days late.
- **ORACLE:** cite `workbook/F1_BRIER.tsv` in the reduce-weight rule (`CLAUDE.md:177`) and state what one-way error means for weight; until then the rule is the same untrippable trigger the profile flagged.

---
## WALTER (Utility, map L4 / H, last scored 2026-11-18)

### (a) Commits in period: 442 (cards, corrections and delivery-log reconciles are most; 19 subjects say Tier 2 full closeout, 18 say light closeout — `git log --format=%s 916e683f5d..46bee4f26c -- AGENTS/WALTER/ | grep -ci`)

| Date | Event | Evidence |
|---|---|---|
| 11-17 | READS re-attest; REG-T-02 token mirrored in four specs | `29404f53d6`, `27ee9f525d` |
| 11-18 | Tier 2 full closeout; dispatcher refuses long names | `a22458d10f`, `d006c30dca` |
| 11-23 | Charter: routing v0.52 and new flood-alert boot step 7j; routing v0.53 (secondhand releases); resumption refresh (CATO revision) | `f801437643`, `2714158a44`, `6d982989d2` |
| 11-23 | WQ-735 honest client name in watch_for_harness | `424559a6bd` |
| 11-27 | WQ-757 A: FORMAT_SPEC v0.30, dispatch_card prompts DOORBELL rows, intake_scan shows stale flag | `11a2f40101`, `59559ec7b2`, `85e6be4aad` |
| 11-29 | WQ-P1 and WQ-P2 approved by Will (staleness_sweep filter; CHECKLIST v0.58); United Fidelity news report for Will | `4724820819`, `67af280a21` |
| 11-30 | READS attestation flagged stale after USER.md change; PROME re-dated it | `b7ed3a54ae`, `642d197faa` |
| 12-02 | WQ-809 D: step 7j narrowed, FLOOD_LINES.tsv, flood_alerts.py fails closed on unknown gauge; AEOLUS review names two alert kinds the narrowing would miss | `1a354afcdd`, `fbff7a02ff`, `d4e6b5cb3e` |
| 12-02 | Two Tier 2 full closeouts; delivery 155/155 after reconcile | `1f4d992c03`, `d462abf6c1`, `4fd424ecb3` |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| G1 | Push rule is single since BCS v0.37 (charter step 16, BOOT_PROTOCOL §16, MEMORY #50 agree) | STILL-TRUE | `design/BOARD_CONSUMPTION_SPEC.md:3` "v0.37"; `CLAUDE.md:105` step 16, `:108` §7 push at every closeout and FLASH/IMMEDIATE. MEMORY #50 not re-read |
| G2 | Boot coverage routinely PARTIAL at first leg and completed later; Tier 2 FULL closeouts ran 11/11-16 | STILL-TRUE (dates STALE FORM) | 12 BOOT-RECEIPT files under `research/` dated 11-17 to 12-02: first status word PARTIAL in 6 (11-17, 11-20, 11-23, 11-29, 12-01 walter-77b, 12-02 walter-e2), COMPLETE in 6. STATUS 12/02 says the 13:38 boot was PARTIAL, completed in session (`STATUS.md:6`). 19 full closeouts in period |
| G3 | READS attestation renewed 2026-11-16 after the intake_scan changes | OVERTAKEN | Re-attested 11-17, 11-25, 11-27, re-dated 11-30 (`642d197faa`); attestation dated 12/01 is again behind the 12/02 boot change (WQ-809 D): PROME DOCKET line 1386 (12/03) asks WALTER to attest at its next window (`75d74aa15a`) |
| G4 | Floor scan reports 15 bare boot invocations not cwd-proof (PAT-031) | STILL-TRUE in form, mitigated | My grep: 18 `python3 <relative>.py` invocations in `CLAUDE.md`, 6 in `design/BOOT_PROTOCOL.md`; none use `$(git rev-parse …)`. `CLAUDE.md:11` declares "Commands are written from the repository root", but root CLAUDE.md's launch example is `cd AGENTS/<NAME> && claude`, so a fresh session starts in the desk dir. I did not run the floor scan (its count of 15 is the scan's) |
| G5 | Utility L5 firming not performed | STILL-TRUE | No DAEDALUS commit in period on WALTER firming (DAEDALUS-path log filtered for WALTER: none) |
| G6 | Profile body is August 26 and predates the November 11 charter cut | STILL-TRUE | `profiles/WALTER.md:11` dated 2026-08-26 |
| N1 | L5 requires a DAEDALUS confirm-read of the current charter (post November 11 cut) | STILL-TRUE, but the target moved | Charter changed again 11-23 (`f801437643`, `2714158a44`, `6d982989d2`) and 12-02 (`fbff7a02ff`); the read must be of the cutoff charter, 138 lines / 26,730 B |
| N2 | Profile needs a whole refresh against the cut charter and BCS v0.37 | STILL-TRUE | see (e) |

### (c) Proposed replacement cells

**Gaps:** `Push rule single since BCS v0.37. Boots are often PARTIAL at first leg and completed in session (6 of 12 receipts November 17 to December 2); full closeouts run most days. READS attestation is dated December 1, one boot change behind (WQ-809 D, December 2; DOCKET line 1386). Charter commands are repository-root relative while the launch directory is the desk. SESSION_LOG.md is 1.49 MB with no cap. Utility L5 firming not performed.`

**Next_upgrade:** `L5 requires a DAEDALUS confirm-read of the cutoff charter (CLAUDE.md boot order line 11, steps 7g to 7j, closeout 12 to 16) against two recent Tier 2 closeouts (1f4d992c03, d462abf6c1) and their boot receipts. Profile needs a whole refresh against the current charter and BCS v0.37.`

### (d) Grade verdict: RETAIN L4 / H

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | `AGENTS/WALTER/CLAUDE.md` 138 lines |
| L1 (reading B) | PASS | `STATUS.md:4` BOTTOM LINE dated 12/02 |
| L2 | PASS | BOARD cards, `routed/delivery_log.tsv` reconciled each closeout (`4fd424ecb3` 155/155) |
| L3 role rubric applied consistently | PASS | Cards carry priority and owners; corrections issued as numbered cards with R1 IDs (`35f9ba242c` COR-20261202-02, `7f231cba99`) |
| L4 output consumed | PASS | TERRY logs BOARD cards at boot (`a4695c1758` "BOARD 009 logged"); owners send rows back for WALTER files (AEOLUS `6149b61cbe`) |
| L5 clean closeouts, current | NOT-ADJUDICATED | Closeouts are frequent and recorded; boot coverage half PARTIAL at first leg; the confirm-read that would adjudicate it (N1) has not been done |
| L5 mechanical-QC | N/A | OPERATIONS.md:49 |
| Conf H | RETAIN | Delivery counts and closeout receipts checked at commits named above |

### (e) Profile

Date-age: body 2026-08-26 (`profiles/WALTER.md:11`), 98 days. Machine trigger legs (`:15-19`): P1 (>300 commits since 8/26) FIRED (442 in this period alone); P2 (BCS ≠ v0.20) FIRED (`BOARD_CONSUMPTION_SPEC.md:3` v0.37). **FIRED.**

Three profile statements most wrong today:
1. `:36` "`CLAUDE.md` **66,691 B / 231 ln** … 19-step BOOT … **TIERED CLOSEOUT**" — the charter is 138 lines / 26,730 B at cutoff (`git show 46bee4f26c:AGENTS/WALTER/CLAUDE.md | wc -lc`), boot order is now 0 → 0.5 → 1–6c → 7–7d → 7g → 7i → 7e → 7f → 7h → 7j → 8–9b (`CLAUDE.md:11`), including the 11/23 flood step 7j.
2. `:44` "`design/` … **BOARD_CONSUMPTION_SPEC v0.20** (91 KB)" and `:45` "`tools/` 7 scripts … walter_doctor.py 30 checks" — BCS is v0.37 at 144,421 B; `tools/` holds 44 `.py` files.
3. `:39` "`MEMORY.md` … **110 ln vs 100-line cap — OVER CAP**" and `:40` "`SESSION_LOG.md` **745,964 B**" — MEMORY.md is 81 lines / 23,435 B (under cap); SESSION_LOG.md has doubled to 1,493,373 B, still uncapped and still the STATUS rotation destination (`STATUS.md:10-30`).

### (f) Cross-agent observations

- **PROME:** WALTER's READS attestation is one boot change behind (DOCKET line 1386, due 12/03, `75d74aa15a`); the 12/02 step 7j change also re-attested the boot basis per `fbff7a02ff`, so the READS row is the only stale leg.
- **WALTER / AEOLUS (closed, recorded for the profile):** AEOLUS's review named two alert kinds the narrowing would miss (`d4e6b5cb3e`); WALTER answered their workability to PROME (`b6c57079b7`), Will ruled 809 D with both as legs (d) and (e) (`fbff7a02ff`), and AEOLUS's gauge rows were inserted (`d64a8f01a7`). A clean owner-to-owner loop inside one day; no action owed.
- **WALTER:** SESSION_LOG.md at 1.49 MB is a rotation sink that nothing reads whole; not a read-cap breach (not a boot read), but it doubled in 98 days.

---
## PROME (Meta, map L4 / M, last scored 2026-11-30)

The row was re-cut 11-30 from spine sweep #5 (`deffeea046`), so the live question is what moved between 11-30 and the cutoff. 1474 commits in period were sampled by subject (closeout, spine, sweep, HEARTBEAT, BOOT, AUTONOMY, READS), not read one by one.

### (a) Commits in period: 1474 (PROME/ path)

| Date | Event | Evidence |
|---|---|---|
| 11-16 | WQ-701 RULED B applied to root CLAUDE.md and PROME charter | `a68a32d8ca` |
| 11-17 to 12-01 | Standard end-of-day closeouts most days, each followed by an ARGUS baseline/review receipt (11/22, 11/24, 11/26, 11/29, 11/30, 12/01) | `65cab096d0`, `e02a7757da`, `7ab197ee09`, `3ff545dba2`, `7e8b72c6c1`, `b92f12e252` |
| 11-22 | Closeout recorded PARTIAL (two laptop sleeps) | `2603420d1d` |
| 11-23 | Boot runner gives commands for mandatory reads (WQ-729); one BOOT.md sentence — the only BOOT/CLOSEOUT/CLAUDE edit in period after 11-16 | `34b17c0392` |
| 11-25 | Spine audit 21 (own weekly): 7 of 9 blocking fixed, 2 HEARTBEAT findings open; HEARTBEAT 44th base | `e0ff542606`, `0fd7db9218` |
| 11-30 | DAEDALUS spine sweep #5: 1 URGENT, 7 STANDARD; PROME amended HEARTBEAT the same hour with a blind cold read, and put the 7 STANDARD items on one DOCKET row dated 12-04 | `deffeea046`, `62fb324c70` |
| 12-01 | WQ-803 A ladder sentence relayed to DAEDALUS; OTTO boot-repair reads (3 reads, blocking found then cleared) | `ea975b6ee3`, `588464bdeb`, `0066645376` |
| 12-02 | Intra-day closeout for the machine switch, freeze receipt "audit deferred"; restart checkpoints (not closeouts) | `40f64d5c7a`, `6476227fe7`, `da473c8572` |

### (b) Current Gaps / Next_upgrade claims (each sweep #5 item checked at the cutoff file)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| G1 | Spine sweep #5: zero-own-rule leg not satisfied, 6 own-rule-unexecuted | STILL-TRUE | No re-sweep since; the six map to S1-S6 below, five of which I found still open |
| G2 | HEARTBEAT's 47th base contradicts WQ-786 A | RESOLVED | `62fb324c70` (11-30) amended HEARTBEAT lines to match WILL_QUEUE 784-786; cold read 0 blocking, 6 minor declared as residue in `PROME/proposals/2026-11-30_wq784-785-786-RULED.md` |
| G3 | GATE-ORC-12 mirror cell stale since October 28 | STILL-TRUE | `PROME/GATES.tsv:29` field 6 still "read 1 (ET 10/28…) reads ≥50.0: 1 of 2", field 7 "2026-10-28"; ORACLE's own row says ALERT HELD as of 12/01 (`AGENTS/ORACLE/STATUS.md:14`) |
| G4 | DOCKET L247 past due and hidden from the overdue view | STILL-TRUE | `PROME/DOCKET.tsv:247` date 2026-09-09, state "IN PROGRESS — RED F1 v0.3+ RECHECK RE-KEYED…"; classifier claim (`docket_view.py:122-128`) is the sweep reader's, not re-checked by me |
| G5 | No ACTIVE_DECISIONS row for either approved TERRY card | STILL-TRUE | `git show 46bee4f26c:PROME/ACTIVE_DECISIONS.md | grep -iE 'CoreWeave|HYG'` returns nothing |
| G6 | Two autonomy grants unlogged or unmirrored | STILL-TRUE | `PROME/AUTONOMY.md` change-log ends at `:116` (2026-11-17, WQ-709); no row for USER.md:62 "Desks do not stay dark" (2026-11-27); no "dark"/WQ-709 hit in `PROME/CLAUDE.md` |
| G7 | BOOT step 8 not reconciled with the November 22 Brief shape | STILL-TRUE | No "Brief shape" string in `PROME/BOOT.md`; `:72` still carries the WQ-525 research-first wording |
| G8 | WILL_QUEUE roll-off stopped November 9 | STILL-TRUE | `PROME/WILL_QUEUE.md:67` "RECENTLY DONE (rolls off ~7d)" followed by about 350 table lines; oldest dates 2026-10-02/03/04 (rows 383, 384); `:44` still says "the gate flags overdue roll-offs" |
| G9 | Run #4's four findings DONE; Helm and Deck retired; profile predates the NOW-page migration | STILL-TRUE | `PROME/HANDBOOK.md:3` "RETIRED / FROZEN — WQ-461"; READS row `PROME/HANDOFF.md RETIRED-2026-11-09`; SCRATCH.md:1 "NOW" page |
| N1 | L5 requires a spine sweep with zero own-rule-unexecuted findings plus clean current closeouts; next sweep due December 21 | STILL-TRUE, REACHABLE | Sweep registry `PROME Spine … 21 … last_run 2026-11-30` (`AGENTS/DAEDALUS/sweeps/REGISTRY.tsv`); the fixes are all in PROME's own tree; the seven items sit on `PROME/DOCKET.tsv:1345` dated 12-04 |
| N2 | Profile needs a whole refresh against the post-NOW-migration layout | STILL-TRUE | see (e) |
| new | SCRATCH.md (whole boot read) is 32,502 B at cutoff, 48 B under the 32,550 B read cap; its header says rotation is owed at the end-of-day closeout | OPEN | `git cat-file -s 46bee4f26c:PROME/SCRATCH.md`; `PROME/SCRATCH.md:9` |
| new | 52 DOCKET rows are dated 2026-12-04; 40 name PROME in the owner cell and are not RESOLVED | OPEN (load) | awk over `PROME/DOCKET.tsv` at cutoff |

### (c) Proposed replacement cells

**Gaps:** `Spine sweep #5 (November 30): HEARTBEAT conflict fixed the same hour; at the cutoff five STANDARD items stand open in PROME's own files: GATE-ORC-12 mirror cell at its October 28 read, DOCKET L247 dated September 9 and non-terminal, no ACTIVE_DECISIONS row for the two approved TERRY cards, the November 27 dark-desk grant not in AUTONOMY, WILL_QUEUE RECENTLY DONE holding rows back to October 2. All seven sit on DOCKET L1345, due December 4, beside about 40 other PROME rows that day. SCRATCH is 48 bytes under the read cap.`

**Next_upgrade:** `L5 requires spine sweep #6 (due December 21) to find zero own-rule-unexecuted items, and closeouts audited at the time (the December 2 intra-day closeout deferred its audit). Profile needs a whole refresh against the NOW page, the retired Helm and HANDOFF, and the current READS set.`

### (d) Grade verdict: RETAIN L4 / M

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | `PROME/CLAUDE.md` (80 lines, 28,021 B) |
| L1 (reading B) | PASS | `PROME/SCRATCH.md` NOW page ("what PROME is doing, waiting on and limited by", `:1`); STATUS "Where current state lives" `:7` |
| L2 | PASS | DOCKET append-only to 1393 lines; ORCH_LOG 3582 lines; WQ_LEDGER (`registry/WQ_LEDGER.tsv`) |
| L3 conformance checks run; map current | PASS | Own spine audit 21 (`e0ff542606`); ARGUS after each Standard closeout (receipts above); READS registration kept current for new desks (`c4b701c327`) |
| L4 builds/retirements executed clean; PATTERNS accruing | PASS (RETAIN, not re-adjudicated in depth) | HANDOFF retired with READS row (11-09, before period); OTTO/WINTERKORN reads registered (`c4b701c327`, `f2d46dcc3e`) |
| L5 zero own-rule-unexecuted | NOT MET | G3-G8 open at cutoff |
| L5 clean closeouts, current | NOT MET | 11/22 closeout PARTIAL (`2603420d1d`); 12/02 audit deferred (`6476227fe7`); ARGUS fixes applied after most closeouts (subjects of `e9e6f88807`, `30be3cca76`, `0fd7db9218`), i.e. clean after audit, not at freeze |
| L5 mechanical-QC | N/A | OPERATIONS.md:49 |
| Conf M | RETAIN | I sampled by subject; Conf H would need a closeout walked end to end |

### (e) Profile

Date-age: body vintage 2026-09-03 (`profiles/PROME.md:15`), 90 days. Triggers (`:16`): "any commit touching BOOT.md or CLOSEOUT.md that changes a step count" — not established in period (only `34b17c0392`, one sentence); "READS.tsv PROME whole-read rows ≠ 7" — the count is still 7 (USER, BOOT, SCRATCH, CALENDAR, STATUS, HEARTBEAT, inbox/*.md) but the SET differs (HANDOFF retired, CALENDAR and inbox added); "Day clock 21d → 2026-09-24" — FIRED long ago. **FIRED** (day clock; and the count-only leg is a trigger that passes while the thing it guards changed).

Three profile statements most wrong today:
1. `:26` "**Boot whole-reads (READS.tsv, 7)** … HANDOFF 22,503 (69%, unmetered) … Σ 126,246 B" — HANDOFF.md is 707 B and its READS row is `RETIRED-2026-11-09`; the whole-read set is now USER 14,272 · BOOT 23,025 · SCRATCH 32,502 · STATUS 13,642 · HEARTBEAT 23,996 · CALENDAR · inbox/*.md.
2. `:19` and `:37` "the **Will-facing publisher** (THE HELM: `will_handbook.py` + `HANDBOOK.md` + `BRIEF.md` …)" / "Delivery: THE HELM (handbook + brief tab, Standard+ mandatory)" — `PROME/HANDBOOK.md:3` "RETIRED / FROZEN — WQ-461, 2026-10-19"; the Will-facing surface is the NOW page and chat brief.
3. `:27` "**Decision rails** | `DOCKET.tsv` 255,948 (251 rows) · `GATES.tsv` 51,849 (20 rows) · `WILL_QUEUE.md` 71,327" and `:28` "`state/ORCH_LOG.tsv` 114,667 B" — at cutoff DOCKET is 2,942,517 B / 1393 lines, GATES 136,384 B / 33 lines, WILL_QUEUE 348,367 B, ORCH_LOG 3,388,832 B: the rails the profile calls the silent-rot candidate grew about 30× with no rotation rule named in the sections I read.

### (f) Cross-agent observations

- **PROME / ORACLE:** GATE-ORC-12's PROME mirror (`GATES.tsv:29`) still shows the 10/28 read while ORACLE holds ALERT and the gate retires at the 12/09 statement; the mirror should catch up before 12/09.
- **PROME:** 40 open PROME-owner rows plus the sweep's seven items all fall on 2026-12-04 (`DOCKET.tsv:1345` and others); a session that day cannot work them all, so expect re-dates. Not a defect by itself; worth a triage order.
- **PROME:** SCRATCH.md at 32,502 B is one session line from breaching the read cap; rotation is noted as owed at the end-of-day closeout (`SCRATCH.md:9`).
- **DAEDALUS (own surface):** PROME's profile trigger "READS whole-read rows ≠ 7" stayed quiet while the set changed; re-cut it to name the set.

---

## Not read / limits

| Item | Why |
|---|---|
| PROME's 1474 commits read one by one | Sampled by subject; structural events only |
| PROME closeouts walked end to end; ARGUS records | Not opened; L5 closeout leg judged from commit subjects and receipts only |
| `docket_view.py` classifier lines for L247 | Sweep reader's claim, not re-checked |
| sweep #5 item S7 (post-freeze edits) | Judgment item, not adjudicated |
| WALTER MEMORY #50, BOOT_PROTOCOL §16 text | Not re-read; G1 verdict rests on BCS:3 and CLAUDE.md:105,108 |
| WALTER floor scan, ORACLE settled-pin helper, any repository script | Brief forbids running scripts; counts are from my own greps |
| ORACLE `PREDICTION_MARKET_METRICS.md`, `CLAUDE.md` CONTRACT block | Not read; Conf/L5 utility-leg read stays with DAEDALUS |
| DEWEY full report bodies | Headings and commit messages only; per-source tags in the four reports without a source-quality heading not inspected |
| Profiles | PROME and ORACLE bodies read in full; WALTER lines 1-46 and section headings; DEWEY lines 1-32 |

END OF REPORT
