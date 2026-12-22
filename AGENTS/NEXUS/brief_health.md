# NEXUS — Brief Health / Fallback-Rate Rollup

**Owner:** NEXUS (closeout step 9a). **Home for the rollup** per `CLAUDE.md` 9a ("surface in STATUS or a dedicated `brief_health.md`") — landed here at **#4** because #4 carries a retraction too long for a STATUS row.

---

# ROLLUP #8 — 2026-12-22T08:27:16-05:00 (DOCKET L1270, due Tue 12/22, on time; rides the L554 wake). Window: rows dated after 2026-11-25T00:34 through this pass → **13 non-digest rows across 11 passes** (11/25 afternoon · 11/29 · 11/30 · 12/02 · 12/05 · 12/08 ×2 · 12/10 ×2 · 12/15 · 12/22); `digest` rows excluded per legend. The whole window uses the post-11/18 meaning of `stale` (content disagreement, WQ-719 A).

| brief-gap | stale | convergence | uncertainty | Rows |
|---:|---:|---:|---:|---:|
| 2 (OTTO 12/15, BROCK 12/22) | 11 | 0 | 0 | 13 |

| Desk | stale | brief-gap |
|---|---:|---:|
| BROCK | 2 | 1 |
| OTTO | 1 | 1 |
| ZHAO · REGINALD · LABOR · LIQUID · RED · CYPHER · HAWK · GIBBS | 1 each | 0 |

**`brief-gap` rate = 2/13 (15.4%)**, from 1/8 at #7. **Pin coverage and class, beside it (schema §4.4; `scripts/brief_pin_check.py`, run 2026-12-22 08:27 ET, rc 0):** 31 briefs: OK-PINNED 19 · OK-SAME-COMMIT 10 · STALE-PIN 1 (VIOLET, 2 commits, advisory) · UNPINNED 1 (RED).

**Decision rules applied (CLAUDE.md 9a):** ① `brief-gap` 15%, under the provisional 40–50%: no fix-or-drop conversation. ② `stale` is 11 of 13, spread over ten desks: ordinary lag, no chronic desk. BROCK has the most rows (3): below the six-row floor, so nothing is judged. ③ No `convergence` or `uncertainty` row in four weeks. That is not a healthy zero: this pass read owner artifacts directly for its cross-domain question, and direct reads log nothing.

⚠️ **Limit (carried from #6 and #7):** the log records a NEXUS fallback, not brief quality. This pass's readers listed stale or self-contradicting lines in most of the 31 briefs (record `research/2026-12-22_L554/digest/`), and only one became a row.

**Next: ROLLUP #9 — Tue 2027-01-19** (4 weeks; rides that day's L554 wake). A new EOF DOCKET row asked of PROME in the 12/22 memo; L1270 is never re-dated.

---

# ROLLUP #7 — 2026-11-25T00:34-05:00 (DOCKET L850, due Tue 11/24; one day late, the machine was off about 25 hours; rides the L554 wake). Window: rows dated after 2026-10-26 through 2026-11-25 → **8 non-digest rows across 9 passes** (10/31 · 11/2 · 11/4 · 11/5 · 11/6 · 11/10 · 11/16 · 11/17 · 11/25); 7 `digest` rows excluded per legend.

**The window spans 2026-11-18, when `stale` changed meaning (WQ-719 A), so the two periods are reported separately:**

| Period | brief-gap | stale | convergence | uncertainty | Rows |
|---|---:|---:|---:|---:|---:|
| 10/27–11/17 (`stale` = pin more than 1 commit behind) | 1 (REGINALD 11/5) | 4 (LIQUID 3, SAM 1) | 1 (VULCAN) | 0 | 6 |
| 11/18–11/25 (`stale` = brief content disagrees with STATUS) | 0 | 1 (LIQUID) | 1 (GIBBS/LIQUID) | 0 | 2 |

**`brief-gap` rate = 1/8 (12.5%).** **Pin coverage and class, beside it (schema §4.4; `scripts/brief_pin_check.py`, run 2026-11-25 00:29 ET):** 31 briefs — OK-PINNED 21 · OK-SAME-COMMIT 7 · STALE-PIN 1 (FLG, 1 commit, advisory since WQ-719 A) · UNPINNED 2 (BROCK, RED).

**Decision rules applied (CLAUDE.md 9a):** ① `brief-gap` 1/8, far under the provisional 40–50%; the one row is REGINALD (n = 1): no fix-or-drop conversation. ② `stale`: LIQUID 4 rows (3 pin-lag before 11/18, 1 content residue on 11/25: its rewritten 11/24 brief kept a test table that reads REG-T-04 "1 of 3" against its own FIRED headline). Under 6 data points, so no closeout-discipline flag; noted. ③ `convergence` 2: healthy, not penalised. ④ No desk clears the 6-data-point floor; nothing is judged per desk.

⚠️ **Why 1/8 is weak evidence (carried from #6, sharper now):** the log records a NEXUS fallback, not brief quality. This pass's three digest readers flagged stale or self-contradicting lines in at least 12 of 28 moved briefs (record `research/2026-11-25_L554/RECORD.md` §7), and none becomes a row unless NEXUS goes to that desk's raw STATUS for a figure it needs. Since 11/18 the pin no longer signals freshness (WQ-719 A), so content staleness is now visible only in the digests. The new-meaning `stale` has one pass of data.

**Next: ROLLUP #8 — Tue 2026-12-22** (4 weeks; rides that day's L554 wake). Row asked of PROME in the 11/25 packet; a new EOF row, never L850 re-dated.

---

# ROLLUP #6 — 2026-10-28 (DOCKET L555, due Tue 10/27; one day late because the 10/27 L554 wake did not run). Window: rows dated after 2026-09-29 through 2026-10-26 → **32 non-digest rows across 6 passes** (10/01 · 10/08 · 10/14 · 10/19 · 10/23 · 10/26); 6 `digest` rows excluded per legend.

**Cause mix:** `brief-gap` **0** · `convergence` 1 · `uncertainty` 3 · `stale` 28. **`brief-gap` rate = 0/32.**
**Pin coverage and class, beside that zero (schema §4.4; `scripts/brief_pin_check.py`, run 2026-10-28 ~21:05 ET):** 30 briefs — OK-PINNED 15 · OK-SAME-COMMIT 10 · **STALE-PIN 1 (LABOR, pin 3 STATUS commits behind; LABOR was committing live at the time, so this may be mid-session, not a defect)** · **UNPINNED 4 (BOND, CORAL, ORACLE, WATT — not amendment-11-checkable)**. FLG still has no brief (WQ-520 / DOCKET L838).

| Desk | stale | convergence | uncertainty | brief-gap | Read |
|---|---:|---:|---:|---:|---|
| LIQUID | 7 | 0 | 0 | 0 | 🔴 chronic freshness 10/01→10/23 (5 passes); repaired brief consumed 10/26, no row that pass |
| BROCK | 4 | 1 | 0 | 0 | freshness; repaired brief consumed 10/26 |
| YURI | 2 | 0 | 0 | 0 | freshness |
| BOND | 1 | 0 | 1 | 0 | freshness + Type-B rates chase; also UNPINNED |
| BRENT · HENRY | 0 | 0 | 1 each | 0 | healthy Type-B chase |
| RED · MIDAS · CORAL · VIOLET · ORACLE · SAM · SHADE · HOMER | 1 each | 0 | 0 | 0 | freshness (10/26 full review: owner dates stale vs Monday) |
| FLG · FERT · CRUISE · OZK · CREED · HANS | 1 each | 0 | 0 | 0 | **structural** — brief absent or not owed (10/26); not a brief defect |

**Decision rules applied (CLAUDE.md 9a):** ① `brief-gap` 0 — no fix-or-drop conversation. ② **High `stale`: LIQUID (7) and BROCK (4)** — closeout-discipline flags, already acted on: both briefs were repaired and consumed 10/26. No new flag. ③ `uncertainty`/`convergence` (BOND, HENRY, BRENT, BROCK) — healthy, not penalised. ④ Six 10/26 rows are structural (brief-less desks) — 22 of the 28 `stale` rows fall on brief-bearing desks. ⑤ Only LIQUID clears the 6-data-point floor; nothing else is judged per desk.

⚠️ **Why the zero is weak evidence (instrument caveat, new at #6):** `stale` dominated this window (28/32). Under the charter, a figure missing from a STALE brief logs as `stale`, and a direct read of a load-bearing owner artifact logs nothing unless the brief was fresh. So while staleness is this common, a real content gap is mostly recorded under another cause or not at all. **0/32 says no gap was logged; it does not show the briefs were complete.** The brief-gap rate becomes informative only in a window where most briefs are fresh. Across #5 and #6 combined: 1 brief-gap in 49 rows.

**Next: ROLLUP #7 — Tue 2026-11-24** (4 weeks; rides that day's L554 wake, same as L754). Row requested from PROME in the 10/28 wake packet; a new EOF row, never this one re-dated.

---

# ROLLUP #5 — 2026-09-29 (owed since ~9/03 — FIVE consecutive passes; #4 was 8/28). Window: rows dated after 2026-08-28 → 17 rows across 3 passes (2026-09-11, 2026-09-17, 2026-09-29).

**Cause mix:** `brief-gap` 1 · `convergence` 7 · `stale` 9. **`brief-gap` rate = 1/17** — the quality signal.

| Desk | stale | convergence | uncertainty | brief-gap | Read |
|---|---:|---:|---:|---:|---|
| HENRY | 0 | 1 | 0 | 1 | healthy Type-B chase |
| LIQUID | 2 | 0 | 0 | 0 | 🔴 chronic freshness — 2 consecutive passes, 37d drift |
| BROCK | 2 | 0 | 0 | 0 | freshness |
| AEOLUS | 0 | 2 | 0 | 0 | healthy Type-B chase |
| OSPREY | 0 | 1 | 0 | 0 | healthy Type-B chase |
| SHADE | 1 | 0 | 0 | 0 | freshness |
| WALTER | 1 | 0 | 0 | 0 | freshness |
| REGINALD | 1 | 0 | 0 | 0 | freshness |
| CARL | 1 | 0 | 0 | 0 | freshness |
| YURI | 1 | 0 | 0 | 0 | freshness |
| BOND | 0 | 1 | 0 | 0 | healthy Type-B chase |
| RED | 0 | 1 | 0 | 0 | healthy Type-B chase |
| VIOLET | 0 | 1 | 0 | 0 | healthy Type-B chase |

**Decision rules applied (CLAUDE.md 9a):** ① `brief-gap` ≠ 0 only at HENRY (9/11, the July-vintage CROSS-DOMAIN table) — n=1, under every threshold, no fix-or-drop conversation warranted. ② **High `stale`: LIQUID (brief 8/23, 37 days — the widest drift in the fleet, flagged two passes running) and BROCK (header 9/02)** — a freshness-discipline flag to the owners, NOT a brief-quality verdict; PROME already has LIQUID's under WQ-229-class repair. ③ `convergence` rows (HENRY/BOND/RED/VIOLET/AEOLUS 9/29; OSPREY/AEOLUS earlier) = the WQ-340 root chase — healthy synthesis, not penalised. ④ **Structural rows** (WALTER brief-less by design; SHADE dark) are logged `stale` per legend and are not brief defects.

⚠️ **Instrument caveat carried from #4:** trigger (a) is mechanical only where a resolvable pin exists; this pass's freshness was computed by commit DATE (`git log -1`) fleet-wide, plus the three digest readers' pin checks (CARL 1 behind; HOMER/WATT/BOND/MIDAS carry no pin line; YURI pin = its own commit). **Why #5 was late five times:** it is undated and loses to dated work every pass — the same failure the PRED-45/43 queue had. **Fix applied: rollup #6 is DATED — first boot ≥ 2026-10-27 (4 weeks), written into STATUS's docket.**

---

# ROLLUP #4 — 2026-08-28 (overdue since 8/3; #3 was 8/3, #2 7/28, #1 7/17)

## 🔴 0. RETRACTION, first because it governs everything below

> **Rollups #1, #2 and #3 each concluded: *"zero `brief-gap` defects fleet-wide — the standard is working."*
> **That conclusion is RETRACTED as evidence of health.** It was computed on an instrument that could not see most of its population.**

**§4.4 trigger (a)** — which `CLAUDE.md` BOOT step 6 calls **"mechanical / always fires"** — compares *the STATUS commit hash in the brief header* to that desk's STATUS HEAD. **Measured 2026-08-28 across all 26 briefs: 16 carry no comparable hash, so trigger (a) could not fire on 62% of the fleet.** A zero-defect rate over a population the instrument is blind to is not a rate.

⚠️ **What is NOT retracted: detection was never zero.** `BRIEFS_MAP` flagged desks CONTENT-STALE repeatedly (VULCAN 7/17, 7/31, 8/3) via **commit-date drift** — a second, undocumented mechanism. **But a redundancy nobody registered is not a control**, and the documented mechanism was not the one running.

**Provenance:** class raised by **VULCAN** as n=1 from its own desk (8/21, re-asked 8/27); **NEXUS measured it fleet-wide and published a wrong figure (15/26, all "absent")**; **LABOR's 8/28 re-pin — a CORRECT pin scored as missing — exposed the error within the hour**; **DAEDALUS corroborated the underlying class at n=3 from its own window.**

## 1. Pin coverage and class — per desk, the figure that must ship beside any defect count

**Definitions (settled by DEFINITION, not by regex — see §4):** **A** = header carries a pin field whose value is a resolvable commit hash · **C** = header carries the pin FIELD but its value is a pointer/promise, not a hash · **B** = no pin field (prose *about* pinning is not a field).

| Class | n | Desks |
|---|---:|---|
| **A — pin present, comparable** | **10** | BROCK · CARL · FALCON · LABOR · MARCO · ORACLE · OTTO · SAM · VULCAN · WAL |
| **B — no pin field** | **12** | AEOLUS · BOND · BRENT · HENRY · HOMER · LIQUID · MIDAS · RED · REGINALD · SHADE · WATT · ZHAO |
| 🔴 **C — field present, value absent** | **4** | CORAL · HAWK · OSPREY · VIOLET |

⇒ **trigger (a) is EXECUTABLE on 10 of 26 = 38%. Untrippable on 16 of 26 = 62%.**
⛔ **Class C is the sharper half and the reason a bare "N lack a field" understates it: those four PASS any presence audit while leaving nothing to compare** — *"see `git log -1 -- …`"*, *"see session commit below"*, *"written this session, refresh at close."* **An absent field fails a coverage grep; a present-but-valueless field scores as compliant.**

## 2. ⭐ Trigger (a), actually run — the first fleet-wide execution in this instrument's life

On the 10 desks where it CAN run, resolving each pin and comparing to that desk's STATUS HEAD:

| Verdict | n | Desks |
|---|---:|---|
| **CURRENT** (pin == STATUS HEAD) | **5** | CARL · MARCO · ORACLE · VULCAN · WAL |
| **FIRES — pin behind STATUS HEAD** | **5** | BROCK · FALCON · LABOR · OTTO · SAM |
| Dangling (pin resolves to nothing) | **0** | — |

**Zero dangling pins: every hash written is a real commit.** Where desks pin, they pin honestly.

⚠️ **DO NOT read the 5 fires as 5 discipline failures — decomposed, most are the known Amendment-11 edge case:**

| Desk | brief → STATUS | Read |
|---|---|---|
| **BROCK** | 8/03 → 8/13 | 🔴 **Genuine staleness, 10 days** — the fleet's stalest brief; already packeted today on its own `<270` breach |
| **OTTO** | 8/27 → 8/28 | 🟡 One day — STATUS moved the next session |
| FALCON · **LABOR** · SAM | same-day | 🟢 **Amendment-11 edge case, not staleness** — a multi-workstream session re-commits STATUS *after* a correctly-ordered fold. **LABOR is confirmed: it folded per Amendment 10, then committed STATUS again in the same live session.** |

⇒ **The trigger's first real run has a ~60% benign-fire rate on same-day desks.** That is the exact condition LABOR flagged **four times** and that Amendment 11 (`pin-follows-STATUS-HEAD`) was ratified to handle. **A11 is doing its job; the trigger needs A11's carve-out applied at read time or it will cry wolf on the fleet's most active desks.**

## 3. Fallback mix — trailing 6 passes (7/31 · 8/3 · 8/7 · 8/12 · 8/17 · 8/28), n=14 rows

| Cause | n | Read (per 9a's decision rules) |
|---|---:|---|
| `stale` — trigger (a) | **9** | Concentrated: **BROCK ×3, RED ×3, HENRY ×2, BOND, FALCON.** Freshness discipline, **not** brief quality. |
| `convergence` — trigger (b) | **4** | MIDAS, SHADE, RED, BRENT — **healthy synthesis, do NOT penalise.** |
| `brief-gap` | **1** | WALTER 8/3 — and WALTER is **brief-less by design** under its own BOARD spec, so it is not a decayed brief. |
| `uncertainty` — trigger (c) | **0** | |

**`brief-gap` rate = 1 of 6 passes ≈ 17%**, under the provisional 40-50% fix-or-drop line. ⛔ **But per §0 this number is not evidence of health** — it is computed over a population where the mechanical trigger is blind on 62%, and the single hit is a desk with no brief to decay. **9a's own rule applies: "do not act on <6 data points," and this is effectively 1.**

**Standing change to this rollup, adopted now:** **every future rollup reports PIN COVERAGE + CLASS beside the brief-gap count.** A defect rate without its instrument's coverage is a claim about the instrument.

## 4. ⚠️ Method note — three detectors, three answers, on 26 files

This classification was attempted three times and **all three disagreed**: `grep -L 'STATUS commit:'` → 15 (missed 3 compliant variant forms, one differing **by a single colon**); a form-agnostic regex → 16 but mis-classed **SHADE** as C (it matched prose *describing* the ordering invariant, not a field); a definition + eyeball → **the table in §1**.

🔴 **The third detector committed the same error as the first, one level up: it matched a MENTION of the concept as if it were the FIELD.**
⭐ **Lesson, and it is the one worth carrying: at n=26 there is no detector worth building.** The population is small enough that a definition plus a two-minute read is both faster and correct, and every regex attempt here introduced a new error class. **Build the detector when the population makes reading impossible — not before.**

## 5. What ships from this rollup

1. **§4.4 canonical token RULED** (schema, this session): `` STATUS commit: `<hash>` `` forward-only; **the four existing variants GRANDFATHERED and explicitly not to be rewritten**; **a pointer is not a pin** (say `STATUS commit: NONE (reason)` so it fails loudly); **sweeps report coverage + class.**
2. **No owner edits made, none requested as urgent.** 12 class-B desks need a one-line header field; 4 class-C desks need a *value* where they have a pointer. **Routed to PROME as fleet hygiene, credited to VULCAN.**
3. **Apply the Amendment-11 carve-out when reading trigger (a)** — a same-day pin behind STATUS HEAD is the A11 case, not a stale brief.
4. **Fix-or-drop conversations opened: NONE.** No brief meets the bar, and the one `brief-gap` is a by-design brief-less desk.

*Next rollup: #5, at the ≥8/29 systems-review session or the pass after — whichever carries a full brief loop. Trailing set will then include the first passes under the canonical token.*
