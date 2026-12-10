# Fleet Production Review — Playbook (DAEDALUS recurring)

**Owner:** DAEDALUS · **Cadence:** every **14 days** (Will 2026-07-04) **— OR on-demand right after a session where Will actively worked multiple agents** (that's when the map drifts fastest). · **Trigger:** boot cadence-check (`scripts/sweeps_due.py`) + on-demand · **Registry:** `sweeps/REGISTRY.tsv` · **First run:** 2026-07-04.

**What it does:** keeps `FLEET_MAP.tsv` + `profiles/` honest by diffing each agent's **production** (commits + STATUS) since the last review — catching mis-grades (under- *or* over-rated), stale profile notes, resolved open-questions, and new/refined patterns. **Fully autonomous: it touches ONLY DAEDALUS's own map** (FLEET_MAP / profiles / PATTERNS) — no cross-agent mutation, so **no approval gate** (unlike the Staleness Sweep, which freezes others' surfaces). Enforces the design fact that an agent's maturity/notes **drift within hours of active work**, so the map is only trustworthy when re-diffed against real production (PAT-024 under-rating cuts both ways; PAT-029 the re-read IS the re-verification).

> **Why the on-demand trigger matters as much as the 14-day tick:** the map drifts by **WORK VOLUME, not calendar time.** Will, 2026-07-04: *"I've been working those specific agents this entire time — they moved very far from their status this morning."* A morning FLEET_MAP read was already stale by afternoon (the consume-loop). **Run this right after any heavy Will-active session, not only on the calendar.**

---

## Procedure

### 1. Detect (read-only)
> **Self-inclusion (2026-07-12, PAT-050):** DAEDALUS is IN SCOPE like any shipped agent — own FLEET_MAP row currency, own STATUS/EVOLUTION banner-truth, own cards/batch-doc dispositions, own outbox `delivered/` hygiene. The 7/12 self-sweep exists because the architect's surfaces rot in exactly the classes it polices; never skip self.
```bash
LAST="<last_run from REGISTRY>"
# the period's commits, newest first
git log --after="$LAST 00:00" --pretty=format:"%h | %cd | %s" --date=format:"%m-%d %H:%M"
# who shipped (agent-prefix tally)
git log --after="$LAST 00:00" --pretty=format:"%s" | sed -E 's/^([A-Z]+).*/\1/' | sort | uniq -c | sort -rn
# scripted L0-L2 floor (wired 2026-08-17, self-audit F10 — this scan previously had NO invocation
# site anywhere; run it here every review, diff hints against FLEET_MAP before step 2)
python3 "$(git rev-parse --show-toplevel)/AGENTS/DAEDALUS/scripts/maturity_scan.py"
```

**Profile clocks (WQ-654 A, Will 2026-11-07):** run the retained instrument here at each Production Review, separately from the boot cadence check:
```bash
python3 "$(git rev-parse --show-toplevel)/AGENTS/DAEDALUS/scripts/profile_clock_check.py"
```
Record its actual exit code and output. rc 0 certifies only evaluated dated predicates; rc 1 reports fired clocks for the profile-trigger disposition below; rc 2 refuses certification of malformed, missing or ambiguous metadata while retaining any valid alerts. DAEDALUS must verify the refused metadata before certifying that profile. Content/event triggers and undated profiles remain agent-judged. A valid delta disposition does not reset the whole-profile vintage; the September 8 contract in `UPGRADE_PROTOCOL.md` still applies. The separate profile-refresh queue is complete and retired; Step 0 before upgrade, build or section work remains the refresh occasion; since WQ-877 B (2026-12-09) the 14-day review checks and banners only.

### 2. Per active agent (shipped since last review): read the STATUS delta + key commits, assess via the maturity/structure lens
- Did it **clear or slip a gate?** (L-level change — PAT-024 under-rating is the common case; PAT-030 grade content-not-filename; don't over-grade mechanically — flag *confirm-read owed* if you didn't do a full firming.)
- Did a **profile open-question resolve**, or a **profile/row note go stale?**
- **REACHABILITY (added 2026-09-17, PR#6 — R2 finding 2 / R6 finding 1):** for every `Next_upgrade` leg and Conf gate ask *can the DESK do this in its own tree, and can the trigger fire at the right time?* Keyed to a retired instrument (the zero-YEYOU leg), to another desk's work, to a read the charter makes unreachable (CREED's TRADE leg), or to an expected-event date with no occurrence precondition (CRUISE's demote) ⇒ **re-cut at the review, never carried** — a gate no one can clear is a HOLD, not a standard (PAT-080), and a cell asserting an absence against a live desk carries a Resolve_By (PAT-115).
- **Profile-trigger check (added 2026-07-12, self-sweep T3-1):** read the agent's `profiles/<AGENT>.md` **Staleness:** line and test the NAMED trigger against the period's commits/STATUS. Trigger fired, or `profile_clock_check.py` reports the profile past its own declared clock → **banner it, never refresh it in the review (WQ-877 B, Will 2026-12-09; the whole refresh happens at Step 0 before upgrade, build or section work on that desk).** Banner form, exactly: a blockquote line `> **⚠️ STALE <date>: <fired trigger or clock>**` under the title, never on or as a metadata-labelled line (`Date:`, `Staleness:`, `Profile vintage:`, `Body:`), because the clock parser reads those (a banner starting `Date:` falsely cleared a clock in the 12/09 outside read). Banner only NEW alerts; on a repeat, update the date in place. An already-bannered profile's rc 1 is expected, not a finding. The 7/12 self-sweep found 7/24 profiles past-due by their own named triggers because nothing checked them between ad-hoc firmings; this step is that checker.
- Did it surface a **new pattern**, or let me **reconcile an existing one?**
- Any **cross-agent thread** (something *another* agent should act on)?

### 3. Classify → disposition (all DAEDALUS-own-file → autonomous)
| Finding | Action |
|---|---|
| **Mis-grade** | re-grade the FLEET_MAP row (conf per depth of read; `confirm-read owed` if not a full firming) |
| **Row-gap marked RESOLVED** | **also stamp the originating card/assessment doc with a one-line closure, SAME pass** (7/22 self-sweep: the 7/12 fixbatch fixed the STOCK of record-lag; review-time resolutions re-seeded the FLOW — PAT-058) |
| **Stale note / resolved open-Q** | update the row; profile: banner only (WQ-877 B; the profile's text is corrected at its next Step 0) |
| **New or refined pattern** | `PATTERNS.tsv` |
| **Cross-agent observation** | **note it / route via `outbox/`** — never edit their files here |

### 3b. Coverage + check-register pass (added 2026-08-03 — the two cheapest steps in this playbook)

**Run the coverage doctor** — it is INFO-severity and roster-derived, so a review cadence is its correct home, not a boot step:
```
python3 "$(git rev-parse --show-toplevel)/scripts/lane_coverage_check.py"
```
It reads `PROME/ROSTER.md` at runtime, so it does **not** rot as the roster changes; its findings are coverage FACTS to relay (route to WALTER/PROME), never alarms to action here. **Why it lives here:** it was built 2026-07-16 and wired to nothing, so its findings sat unread for 18 days — including that both single-name bank specialists (OZK, WAL) have no autonomous lane, because *a spinout does not inherit one*. Any promotion or spinout since the last review is a reason to expect a new INFO row.

**Run the canon-conformance check** — finds docs that *prescribe* a command root canon forbids:
```
python3 "$(git rev-parse --show-toplevel)/scripts/canon_check.py"
```
Suppresses same-line prohibitions, historical/mail surfaces, dormant agents' docs, and any doc that forbids the command elsewhere in itself (a doc with a stance is explaining, not instructing). **Re-verify its `PROHIBITIONS` table against root `CLAUDE.md` § Git Protocol on this pass** — the table is a restatement of prose canon, so if canon adds a prohibition the table does not know.

**Review `CHECKS.tsv`** — every row's `Invoked_by` and `Last_verified_run`. **Clock (WQ-877 A, Will 2026-12-09): this register review, and only it, runs at every SECOND Production Review; `lane_coverage_check` and `canon_check` above still run at every review. The review record says `3b register questions: run` or `3b register questions: not this review`; run them whenever the previous review's record lacks the `run` line, and at once when root session-end text moves between files. It replaces the four retired 21-day queue rows (check-registry, invocation-mapping, unwired-checks, roster-health), so their methods are written here.** Method first, then three questions, in order:
0. **Mechanical legs (the retired queues' method, `runs/2026-12-05_HOUSEKEEPING.md:9-10`):** cite-check EVERY row's `Invoked_by` cell at its named file and line, and re-read each miss by hand (a moved step, a renamed file and a shifted line all count); confirm each row's `State` still matches what the cite-check found (a cell that correctly names no invoker is clean); confirm every row has 10 columns and names no missing file. The cite-check is a hand method: no saved resolver exists. A stale cell is corrected in this pass, old cell to `CHECKS_HISTORY.tsv`. Roster agreement needs no step here: `render_directory.py` exits nonzero on a mismatch and `sweeps_due.py` prints DIRECTORY-STALE at every boot and closeout.
1. Did any check within `CHECKS.tsv`'s declared scope land since the last review **without** a row — repo-root scripts plus qualifying agent-local checks without an owner boot invoker, including DAEDALUS's own? (a new check with no row is the register's own blind spot)
2. Is any row still `UNWIRED` that is not `MANUAL-BY-DESIGN`? **An UNWIRED load-bearing check is a finding, not a backlog item.**
3. Does any row's `Null_meaning` still describe behaviour the script no longer has? (a fixed check with a stale null-meaning is worse than no row — it certifies a guarantee that lapsed)

> ⚠️ **This step exists because the register would otherwise become the thing it measures.** `CHECKS.tsv` was created 2026-08-03 off the finding that two load-bearing checks had no invocation site; a register with no invocation site is the same defect wearing the auditor's badge. **The fix for an unwired check is almost never a new protocol step — it is attaching it to a step that already fires.** Adding steps is what produced the invocation problem; prefer folding into an existing conditional step, a sweep, or a harness hook (the only invocation model an agent cannot skip by forgetting).

### 3c. Distillation / canon-graduation pass (added 2026-08-21 — memory-retrieval disposition ④'s standing question, encoded at this playbook touch as committed; ELEVATED same day by PROME's flow-pass falsification: this is the ONLY sustainable byte-pressure release for the hot memory index, not hygiene — see PAT-123)

**Standing question, every run:** *"Which hot index rows and PATTERNS entries are now INSTANCES of a rule that has since been canonized? Each match: demote the instances, leave one row pointing at the canon."*

- **Candidate surfacer is mechanical:** `python3 scripts/memory_citation_census.py` — rows whose text cites a PAT/§ that now exists, plus the promotion queue's `[embedded → …]` annotations (an embedded row heavily cited is duplication evidence, not recall evidence).
- **Why load-bearing (PAT-123):** the hot index runs BOTH a byte cap (≥75% ⇒ demote to <70%) and an evidence bar (v2: cold-on-both-sources) — and on 8/21 day-one calibration they nearly bound jointly (73% of cap with only a 5-row legitimate queue). When the cap squeezes and the evidence bar holds, the ONLY principled relief is **EMBED-THEN-DEMOTE** — graduate the lesson into structure, then demote the instance — never evidence-defying demotion (PROME's 8/21 flow pass demoted 14 rows single-source; v2 measured 12 of 14 = 86% false-cold; all 12 returned same afternoon, `be7289b77`).
- Worked example on file: the verdict-line lifecycle (FERT donor → ZHAO glyph-collision → ⑤b → Class 9 ruled 8/21). This is also the honest answer to Will's forced-context concern: **the injected set shrinks by GRADUATION, not by age.**

### 4. Record
REGISTRY `last_run` + `last_findings`; the Run Log below; STATUS/EVOLUTION if material; PATTERNS if it taught something durable. **`CHECKS.tsv` rows touched this pass** (state changes, new rows, corrected null-meanings). **The `3b register questions:` line, in the Run Log row below: `run` only if leg 0 and questions 1 to 3 ALL ran; a partial run is recorded `not this review`, so the next review runs them (WQ-877 A).**

### 5. Regenerate the directory
After any FLEET_MAP row change, regenerate the readable fleet directory so it stays in sync with the source:
```
python3 "$(git rev-parse --show-toplevel)/AGENTS/DAEDALUS/scripts/render_directory.py"
```
`FLEET_DIRECTORY.md` is GENERATED (joins `PROME/ROSTER.md` + `FLEET_MAP.tsv`) — never hand-edit it; edit the sources then re-run. The script fails loud if ROSTER's format changes or a new FLEET_MAP agent is unhandled (add it to the SPECIAL map or DROP set). Also re-run whenever ROSTER's active/tier-2/dormant classification changes.

---

## Run Log
| Date | Who shipped | Map changes | Notes |
|---|---|---|---|
| 2026-12-02 | 3,276 commits 11/18 to the cutoff `46bee4f26c` (PROME 887 · WALTER 304 · TERRY 126 · BRENT 115 · LIQUID 113 …); eight Opus readers | RUN11: 43 re-cuts; **CARL L4/H→L5/M**, **SHADE L3/H→L4/M**, **YURI L2→L3/M** up; **BRENT L5→L4/M**, **OTTO L5→L4/M** down (closeouts in the period passed stale surfaces as current); GIBBS Conf to H; all others RETAIN | Bounded reader depth; every level change verified by DAEDALUS at the artifact. **34 profile bodies whole-refreshed** (the 23 owed since review 10 plus 11 more past their own clock), 2,158 of 2,158 citations re-found at the cutoff; 4 desks unprofiled (checkpoint 12/16). 3b Q3 WALKED; **3c census NOT RUN** (tool held 6.8 GB on 11/18). Four map cells carried an incomplete open-prediction list (LABOR, SHADE count, CARL, ZHAO), corrected same day: next review, run `runs/2026-12-02_PR11/open_list_compare.py` before the re-cut is committed. Packet: `PROME/inbox/processed/2026-12-02_from-DAEDALUS_PR11-grades-and-routed-observations.md` (consumed f42fbd0d81). upgrades/PRODUCTION_REVIEW_2026-12-02.md |
| 2026-11-18 | 3,443 commits 11/02 to 11/16 at the checkpoint (PROME 1,071 · WALTER 335 · TERRY 140 · REGINALD 129 · LIQUID 128 …); readers to 208bd704ea | RUN10: 43 re-cuts; **FLG L3→L4/M**, **CRUISE L3/H→L4/M** (reading A branch 1: feeds TERRY's construction); all others RETAIN | Begun 11/16, readers B/C/D/F lost in the restart and re-run 11/18 (C and D split); 37 profile Δ annotations, 0 body refreshes, checkpoint PR11; 3b Q3 not walked; census held 6.8 GB on the shared desktop (defect). upgrades/PRODUCTION_REVIEW_2026-11-18.md |
| 2026-11-02 | 43 live map rows at bounded current-state depth | RUN9: 30 re-cuts, HOMER L4/H independently verified, other grades retained | Twelve targeted deltas complete; 37 profile annotations, no body resets. L889 exact-hash PASS; fourteen proposals dispositioned, two wording alignments. PROME counterpart d501d47fb with #3 independence limit. November 4 post-cutoff work retained. `upgrades/PRODUCTION_REVIEW_2026-11-02.md` |
| 2026-10-21 |41live rows;3530period commits;bounded delta reads | RUN8:GIBBSL1/M,HOMERL3/M,AEOLUSL4/M independently read; five held-L4 A legs verified |37profile deltas/34stale banners,0body resets;56CHECKS rows. Owner/fullprofile debt retained. `upgrades/PRODUCTION_REVIEW_2026-10-21.md` |
| 2026-10-01 | 40 desks, 3,125 commits in 14d (PROME 981 · WALTER 244 · CATO 229 · BOND 111 · SAM 107) | **Run #7 (on time): CORAL L3→L4 M · FERT L3→L4 M · YURI L1→L2 M · Conf up OSPREY/CREED/CRUISE · MARCO Conf H→M · 0 demotions · 40/40 re-cut · rulings A (L4 trade-leg local form) + B (L1 current-judgment local form) → Will · full record `upgrades/PRODUCTION_REVIEW_2026-10-01.md`** | 6 opus readers + opus re-cut drafter, DAEDALUS rulings applied over the draft (VIOLET Conf gate reverted to a dated reviewer read). Own lane again: 31 profile triggers fired / 7 scheduled; 5 held-L4 desks unverified under ruling A → PR#8. |
| 2026-09-17 | 40+ prefixes, **2,476 commits in 16d** (PROME 771 · DAEDALUS 217 · WALTER 208 · BRENT 125 · VIOLET 90) | **Run #6 (+2d, 6-reader opus fan-out + map re-cut drafter over 39 desks): OSPREY L2→L3 M · HANS L4→L5 M · VIOLET/OSPREY/HANS conf → M · BRENT L5 CONFIRMED (H not earned) · LABOR SUSTAIN · CARL L5 denial REFUTED · 37 rows re-cut, 112 refuted claims → HISTORY · register −25% · full record `upgrades/PRODUCTION_REVIEW_2026-09-17.md` + 6 reader files** | Governing finding = my lane: register untouched 9d under a firing SELF-ROW; `render_directory.py` dead 2d behind ROSTER's CATO section (fixed; DIRECTORY-STALE boot line, 3 paths watched); 3 desks gated on unreachable legs → **REACHABILITY step added (§2)**; WQ-181 ② encoded at CLAUDE.md:122; VULCAN/MIDAS promotions never packeted (my consumer_check miss). 4 profiles installed verified, 2 in flight, 12 triggers fired-unserviced. PAT-178/179 minted. Packets: ~25 desks + PROME |
| 2026-09-01 | 40+ prefixes, **2,993 commits in 15d — heaviest period on record** (PROME 672 · DAEDALUS 301 · WALTER 231 · BRENT 145 · BOND 112) | **Run #5 (+1d, 6-reader fan-out over 40 desks): BRENT/RED L4→L5 M · VULCAN/WAL/CREED L3→L4 M · AEOLUS/FLG L2→L3 M · MIDAS conf M→H · NEXUS L5→L4 DEMOTED · CRUISE conf H→M + dated demote trigger · DAEDALUS L5 conditions MET (Will's word) · ~14 rows re-cut off REFUTED prior claims · full record `upgrades/PRODUCTION_REVIEW_2026-09-01.md` + `_READER_REPORTS.md`** | Governing finding = my lane: ~22/35 profiles past their own triggers, unread between reviews → `profile_clock_check.py` BUILT + wired into `sweeps_due.py` (rc1 + rc2 watched live, rc0 unobserved — fleet never clean), 27 profiles bannered, 0 refreshed. 7 reviewer-side defects owned (HAWK self-contradicting row, TERRY ×3 copied past fix stamps, FALCON/HOMER premises, RAV expired, own STATUS header). CHECKS duplicate merged + fetch_feeds RETIRED + 1 row; SURFACES READS.tsv registered. 9 PATTERNS extended, 0 mints. Packets: TERRY · FALCON · NEXUS · PROME |
| 2026-08-17 | 20+ prefixes, 1,177 commits in 10d (PROME 309 · DAEDALUS 135 · WALTER 117 · BRENT 75 · SAM 59) | **Run #4 (on-demand, 4d early): NEXUS L4→L5 M · FERT L1→L2 H · 0 downgrades · 21 rows re-cut · VIOLET Conf H→M · CARL L5 DENIED (3 boot false-greens) · dark-desks = the period's governing fact (8 desks ≥5d) · PAT-112/113 · full record `upgrades/PRODUCTION_REVIEW_2026-08-17.md`** | First wired maturity_scan run; register passes (On_FAIL fill + Q1 catch) ran in-line; 2 of the reviewer's own same-day cells refuted and owned |
| 2026-08-07 | 30+ shippers / 1,766 commits — heaviest period on record | **Run #3 (9-reader fan-out): 3 promotions (VULCAN L2→L3 · WATT L2→L3 · FALCON L3→L4), 0 downgrades, 36 rows re-banked; LABOR L5 SUSTAINED; PAT-078..087 banked; full record `upgrades/PRODUCTION_REVIEW_2026-08-07.md`** *(row backfilled 2026-08-17, self-audit F18 — the run predated only the registry cell; this playbook log is the register-of-record and was missing the largest run)* |
| 2026-07-22 | EVERYONE — 30+ prefixes (PROME 275 · WALTER 110 · TERRY 59 · REGINALD 38 · +26 more) | **7 level moves:** WATT/VULCAN/OSPREY L1→L2 · MIDAS/FALCON L1→L3 · CORAL L2→L3 · TERRY L3→L4 (boot) + **OZK first-ever row L4** + NEXUS PROVISIONAL lifted + BOND conf M→H; 3 L5 promote-on-verify staged (BRENT/LABOR/VIOLET); 0 downgrades; HAWK sunset armed | Ran +4d over (7/18→7/22 — the slip = own L5 blocker). 6-reader cohort fan-out. PAT-051..057 banked (spawn-driver gap / build-vintage fossilization / frozen-frame grading standard+ledger-leg failure / consumer-mutated state / compress-regrow / packet-clears-debt-books / condition-cited banners). 12 profiles trigger-fired → bannered-w/-deltas per playbook path, 4-priority refresh-at-touch queue. KOSPI gap dispositioned 3-way. Routing: PROME spawn-flag bundle (VULCAN same-day, CARL POP 7/24, HOMER/WATT/AEOLUS/MIDAS/HAWK) + OZK & BROCK task packets. Full report: `upgrades/PRODUCTION_REVIEW_2026-07-22.md` |
| 2026-07-04 | WALTER 8 · CREED 8 · PROME 4 · (DAEDALUS 5) | **CREED L1→L2** (conf M, confirm-read owed — cleared the live-accruing-ledger gate via its native source-pack/thesis-rails, PAT-030) | Consume-loop rollout **resolved** (WALTER+PROME per-recipient: CARL drop+doctor-exempt / REGINALD keep+drain / SAM install / RED done / CREED drained) → **PAT-034 reconciled**; WALTER spine-lag + I3-kill-retract **self-resolved**; asymmetric-records class recurring + fleet-acknowledged ([[finding_asymmetric_records_need_reconciliation]], [[finding_complete_vs_selective_scan_drop_safe]]). Open thread: NEXUS intake lane not in the WALTER rollout scope (spec'd-ahead-of-wiring?). No other classification changes. |
