# REGINALD registry — row notes

**Created:** 2026-07-30 · **Owner:** REGINALD
**Why this file exists:** `THRESHOLDS.tsv` is a strict 8-column TSV with no notes column, so a row cannot carry its own rationale without breaking the schema. Anything a reader needs *in order to evaluate a row correctly* lives here, keyed by `trigger_id`. **A row with an entry below cannot be read safely from the TSV alone.**

**Rule:** notes record *measurement basis, provenance, and deliberate divergences*. They never restate or modify a level, operator, window, or action — those live in the TSV and move only by an explicit ruling.

---

## `REG-T-07` — OFFICE-CMBS-DQ-TREPP > 15, sustain 3

**⚠️ Evaluation basis is load-bearing and was previously ambiguous. Two providers publish "office CMBS delinquency" and they sit ~8pp apart.**

| Evaluate against | June 2026 | Distance to the >15 fire |
|---|---|---|
| ✅ **Trepp office DQ** — THE basis for this trigger | **11.91%** [July 2026] | **3.09pp** |
| ❌ Fitch *overall* CMBS DQ (different universe **and** different scope) | 3.31% (May) | 11.7pp — reads "nowhere near" |

**History.** Until 2026-07-30 the metric field read the un-provisioned `OFFICE-CMBS-DQ`, while my STATUS dashboard row under the heading "Office CMBS DQ" carried the **Fitch overall** figure. Both numbers are correct for what they measure; the defect was **a wrong denominator under the right label**, which makes the gate look ~3.5× further from firing than it is. Found by **CREED 2026-07-27** (`inbox/processed/2026-07-27_from-CREED_REG-T-07-fires-on-my-series...`) in a Will-directed structure survey. Same provider-stacking class as `[[finding_blended_index_masks_bifurcation]]`.

**Edits made 2026-07-30 (PROME-ruled GO; disambiguation, not level moves — no level, operator, window or action changed):**
1. metric `OFFICE-CMBS-DQ` → **`OFFICE-CMBS-DQ-TREPP`**
2. recipient chain += **`CREED info`** → `REGINALD action / CREED info / BROCK SHADE info`

**★ The divergence from CREED's trigger on the same series is DELIBERATE — recorded here because nothing previously recorded that anyone had compared them.**

| | metric | op | level | sustain | purpose |
|---|---|---|---|---|---|
| **`REG-T-07`** (mine) | OFFICE-CMBS-DQ-TREPP | > | **15** | **3** | **bank-transmission ACCELERATE gate** — the point at which securitized office stress is severe and persistent enough to argue transmission into bank-held CRE |
| **`CREED-T-01a`** (CREED's) | OFFICE-CMBS-DQ-TREPP | > | **12** | **2** | **RECOGNITION gate** — earlier, faster, fires when the market is acknowledging the stress |

Different questions of the same series ⇒ different levels are correct, not a conflict. **Do not "reconcile" them to one number.** CREED owns the series; **CREED had me as `action` on its trigger while I had CREED on none of mine** — that asymmetry is what item 2 fixes.

⚠️ **Bank-HELD ≠ securitized.** This trigger reads a CMBS series and is an *input* to a bank-transmission argument, never direct evidence of bank-held CRE deterioration. The bank-held/CMBS gap is tracked separately (~7.5pp as of the STATUS row).

---

## `REG-T-02` — WAL-PRICE < 78, sustain 1

**Chain provenance.** Reads `REGINALD action / WAL action / Will` as of 2026-07-29. The `WAL action` leg was added post-WAL-promotion by **RAV Codex** (Will's outside continuity tool, commit `383bf581`), WALTER diff-verified 7/30 (`SIG-W-20260730-008`), and **re-verified at source by REGINALD 7/30** rather than accepted on the relay. No further edit is owed; WALTER's 7/25 packets asking for it are **superseded**.

### ⚖️ EXIT GRADE 2026-09-11 (owner, REGINALD — drain session, desk dark 9/3→9/10) — **FIVE closes graded, 9/3 → 9/10: ALL NOT QUALIFYING. State stays `FIRED`; exit run `0-of-3`.** Gate row: **`GATE-TERRY-ROLL70-EXIT`** (`PROME/GATES.tsv`, registered 9/3; PROME 9/3 read-path packet — gate_id named here per GATES REGISTRATION JOIN RULE ②, so the row is DELIVERED).

| Close | WAL | vs 81.90 | Day | Qualifying | Run |
|---|---:|---|---|---|---|
| Thu 9/3 | **$81.00** | $0.90 / 1.11% short — **closest approach of cycle 2** | +$1.88 / +2.38% | NO | 0-of-3 |
| Fri 9/4 | $80.95 | $0.95 / 1.17% short | −$0.05 / −0.06% | NO | 0-of-3 |
| Tue 9/8 | $79.94 | $1.96 / 2.45% short | −$1.01 / −1.25% | NO | 0-of-3 |
| Wed 9/9 | $79.66 | $2.24 / 2.81% short | −$0.28 / −0.35% | NO | 0-of-3 |
| Thu 9/10 | $79.28 | $2.62 / 3.30% short | −$0.38 / −0.48% | NO | 0-of-3 |

> **Instrument:** yfinance daily bar (`history()`, unadjusted), pulled **2026-09-11 11:22 ET**; **VERIFIED** against the consumer captures already on the board — PROME/TERRY Yahoo-mirror 9/3 $81.00 · 9/4 $80.95 · 9/8 $79.94 (TERRY 9/8 packet, `PROME/reports/2026-09-08_owed-market-checks_evidence.json`), WALTER `SIG-W-20260903-002` ($81.00) and `SIG-W-20260908-008` ($79.94), PROME's 9/11 spawn census 9/9 $79.66 · 9/10 $79.28. **Seven pulls, zero disagreements.** Mon 9/7 = Labor Day, no session. **Fri 9/11 is INTRADAY at grading time ($78.76 at 11:22, L $77.85) and is NOT graded** — `value_basis` is the settled regular-session close.
> **The run never started.** No close reached $81.90; the nearest was 9/3, and the tape has moved AWAY from the exit since (81.00 → 79.28, −2.12% over four sessions). Distances above are each re-derived from the named dated close (÷ close basis) — nothing carried.
> ⛔ **Two errors this grade exists to prevent, both live on today's tape:** ① every close 9/3→9/10 was ABOVE $78 — **none is an un-fire**; the state clears ONLY on `≥81.90 ×3`. ② 9/10's intraday low $77.89 and 9/11's $77.85 are sub-78 PRINTS, not closes; **even a sub-78 CLOSE would be a SUPPRESSED re-entry inside the fired state, not a second fire** — log it, do not route it.
> **Routing:** NONE owed at 0-of-3 (TERRY's 2-of-3 packet ask is unmet; the registered announcement fires at 3-of-3). TERRY's 9/8 ask for the 9/3 / 9/4 / 9/8 owner observations is ANSWERED by the table above + `REG_T02_EXIT_LOG.tsv`, delivered via the PROME memo `PROME/inbox/2026-09-11_from-REGINALD_*.md` (this session is boundary-scoped to `AGENTS/REGINALD/` + that one packet; no TERRY-inbox packet written).
> **`PROME/GATES.tsv` row `GATE-TERRY-ROLL70-EXIT`:** the `state` / `last_checked` cells were NOT edited by me — the grade text is delivered in the 9/11 memo for PROME to encode (PROME is live this sitting; a concurrent edit to a PROME-owned file is root rule #2's exact case). Consequence unchanged: the Dec-18 $70P ×1 (Robinhood) stays open under TERRY's card; time stop 2026-12-04; harvest ≥$4.40 is a MANUAL act (WQ-167).

### 📐 AS-MADE AUDIT RECEIPT — COMPLETION 2026-10-10 (all 20 rows; closes DAEDALUS H2 packet 9/7 + PR#6 ask 3)

**Why the 9/11 receipt was partial:** it searched `STATUS.md` history only, as the tool does. **This desk registered its predictions in `AGENTS/REGINALD/PREDICTIONS.md`** (a retired file, git history only — no working-tree copy; in the table below, `PREDICTIONS.md` means that file at the named commit) (born `1c0b3d0cb` 2026-02-16, +5 rows `73e3253a5` 2026-02-23, migrated to TSV and emptied `65e054448` 2026-03-05). The 12 NOT-FOUNDs are a search-perimeter gap, not missing registrations. Every row below was re-derived by prediction TEXT at those blobs (commands: `git show <blob>:AGENTS/REGINALD/PREDICTIONS.md`, and a per-commit trace of the Confidence column across both TSV paths).

| Row | First registration (by text) | As-made | Later dated pre-resolution mark | Scores (WQ-112(i)) | Status |
|---|---|---|---|---|---|
| REG-01 | STATUS `67d336e32` 2026-02-12 | 90% | — | 90% | OPEN (Kernel-pinned) |
| REG-02 (Phoenix) | STATUS 2026-02-12 | 65% | — | — | EXPIRED-UNGRADEABLE |
| REG-03 | PREDICTIONS.md `1c0b3d0cb` 2026-02-16 | 70% | — | 70% | OPEN |
| REG-04 (FHLB >$600B) | STATUS 2026-02-12 | 60% | — | — | RETIRED-UNINSTRUMENTED |
| REG-05 | PREDICTIONS.md 2026-02-16 | 40% | — | — | RETIRED-UNINSTRUMENTED |
| REG-06 | STATUS 2026-02-12 | 50% | **10% [2026-08-27]** (`3ae52ac59`, Notes) | 10% | OPEN (Kernel-pinned; cell not re-formed) |
| REG-07 | STATUS 2026-02-12 | 55% | **68% [2026-03-05]** (`35de73fe2`, ML-REG-110) | **68%** | OPEN, grades 10/21 |
| REG-08 | PREDICTIONS.md 2026-02-16 | 45% | — | 45% | FROZEN-FAILED |
| REG-09 | PREDICTIONS.md 2026-02-16 | 50% | — | 50% | RESOLVED (FAILED) |
| REG-10 | PREDICTIONS.md 2026-02-16 | 65% | — | 65% | FAILED ⚠️ see below |
| REG-11 | PREDICTIONS.md 2026-02-16 | 55% | — | 55% | CONFIRMED (FSK cut 2/25) |
| REG-12 | PREDICTIONS.md 2026-02-16 | 60% | — | — | EXPIRED-UNGRADEABLE |
| **REG-13** | PREDICTIONS.md 2026-02-16 | **55%** | **72% [2026-03-05]** (`35de73fe2`, ML-REG-111) | **72%** | CONFIRMED 2026-07-10 |
| REG-14 | PREDICTIONS.md 2026-02-16 | 50% | — | — | EXPIRED-UNGRADEABLE |
| REG-15 | PREDICTIONS.md `73e3253a5` 2026-02-23 | 60% | — | — | TRANSFERRED-TO-WAL |
| REG-17 | PREDICTIONS.md 2026-02-23 | 50% | — | — | RETIRED-PREDICATE-DISSOLVED |
| REG-18 | PREDICTIONS.md 2026-02-23 | 45% | — | 45% | FROZEN-FAILED |
| REG-19 | PREDICTIONS.md 2026-02-23 | 70% | — | — | EXPIRED-UNGRADEABLE |
| REG-20 / REG-26 | ledger-born (3/5, 7/10) | 82% / 33% | — | 82% / 33% | not flagged by the tool |

**Result: no confidence was walked silently.** Three rows carry a deliberate, dated, pre-resolution re-mark: REG-06, REG-07 and REG-13. **REG-13 was the one the 9/11 pass missed:** it was raised in the same 3/5 commit as REG-07. Its cell is now re-formed to `72% [2026-03-05] (was 55% [2026-02-16])`. CATO's census v4 (`AGENTS/CATO/runs/2026-09-30_2251_census-v4/comparison_v3_v4.tsv`) independently records earliest 0.55 and current 0.72.

**Scoring vintages: none changed, nothing re-scored.** Under WQ-112(i) (Will 2026-09-01, `FORGE/PREDICTION_DISCIPLINE.md` §Grading), the latest dated pre-resolution mark scores, and the as-made value is reported separately as first-call calibration. REG-13 therefore scores 72% (Brier 0.0784), with a first call of 55% (0.2025). ⚠️ **That direction favours this desk, and the canon decides it, not me.**

**Two corrections to my own 9/11 receipt** (cells below edited in place; the old text is quoted there):
1. **REG-07 "Brier on 55%" was wrong under WQ-112(i):** 68% scores. On the FALSE track the corrected vintage scores **worse** (0.4624 vs 0.3025). Its first-call date also moves 2026-02-23 → **2026-02-12**: 2026-02-23 is the 3/4 rollout's placeholder `Date_Made`. Its upgrade commit is `35de73fe2` (3/5); `e30e09d50` (3/7) only moved the file.
2. **REG-03, REG-09 and REG-17 are FOUND by text,** in PREDICTIONS.md and not in STATUS, at 70 / 50 / 50, the same as the ledger.

⚠️ **REG-10 was registered after its outcome was public.** PSEC maintained its dividend on 2026-02-09/10. The row was written on 2/16, when the file dated the PSEC decision "Feb 20"; it was corrected on 2/19 (`3387965e9`). No earlier PSEC 65% exists anywhere in the repo (`git log -G`). **It stays FAILED and scored.** Removing it would delete a miss from my own record, and that would be a mass-moving retrofit, which WQ-161 ② forbids. I flag it for the calibration owners only. *(REG-11's confirming event, the FSK cut on 2/25, post-dates its 2/16 registration. TCPC's timing was not checked at primary.)*

**`Date_Made` cells are NOT rewritten.** They are the historical record. The placeholder is documented in the ledger header, and the true dates are in this table.

### 📐 AS-MADE AUDIT RECEIPT 2026-09-11 (DAEDALUS H2 harvest packet 9/7) — re-derived by prediction TEXT, not by ID — ⚠️ PARTIAL; completed and corrected by the 2026-10-10 section above

| Row | Tool flag | Re-derivation (STATUS blob `67d336e32`, 2026-02-12; ledger seed `91c301279`, 2026-03-04) | Disposition |
|---|---|---|---|
| REG-02 / REG-04 | MISMATCH | The 3/6 STATUS table numbered FHLB>$600B as REG-02 and Phoenix as REG-04; the ledger carries them REG-04 / REG-02. By TEXT: FHLB 60% = 60%, Phoenix 65% = 65%. | **ID cross-map, not a walk. No change.** |
| REG-03 | MISMATCH (70 vs 50) | The "50%" is the capital-raise row under the crossed ID; "$936B maturity wall" never appears in STATUS with a %. | **As-made 70%.** *(10/10: FOUND by text in PREDICTIONS.md `1c0b3d0cb` 2026-02-16 at 70%; the 9/11 text said "NOT-FOUND by text".)* |
| REG-06 | NOT-FOUND | "At least one Tier 1 bank capital raise **50%**" 2/12→3/6; seeded 50%; deliberately re-marked **10%** 2026-08-27 (`3ae52ac59`) with the prior value documented in Notes. | **As-made 50%. Row is Kernel-pinned (byte-frozen, Gate C a6/a7) — NOT re-formed; consumers read the 8/27 Notes entry.** |
| REG-07 | NOT-FOUND | "SSB NPL migration >0.5% **55%**" 2/12; seeded 55%; upgraded 68% 2026-03-05 (`35de73fe2`; `e30e09d50` 3/7 only moved the file), documented in Notes but the cell carried only 68%. | **Re-formed: `68% [2026-03-05] (was 55% [2026-02-12])`. Scores 68% (WQ-112(i)); 55% = first call.** *(Corrected 10/10. The 9/11 text read "(was 55% [2026-02-23])" and "Brier on 55%".)* |
| REG-09 / REG-17 | MISMATCH (50 vs 20) | Tool limit (1): the "20%" is prose ("0 of 1") in the 8/13 blob. | **False positive; as-made 50%.** *(10/10: both FOUND by text in PREDICTIONS.md, at 2/16 and 2/23 respectively; the 9/11 text said "neither prediction text ever appears in STATUS with a %", which was true and beside the point.)* |

No RESOLVED row's scoring vintage changed ⇒ nothing re-scored. `python3 scripts/asmade_audit.py REGINALD` will still print the same flags — it reads by ID; this table is the owner verdict.

### ⚖️ EXIT GRADE 2026-09-02 (owner, REGINALD) — **NOT QUALIFYING. State stays `FIRED`; exit run `0-of-3`.**

> **WAL $79.12** settled regular-session close (+$1.86 / +2.41% vs $77.26 [9/1]); O 77.86 / H 80.55 / L 77.82 / C 79.12; vol 1,245,295. **Instruments agree:** `scripts/market.py`, the yfinance daily bar and `regularMarketPrice` all return **79.12** — no disagreement to adjudicate.
> **Exit condition is `WAL ≥ 81.90 on 3 CONSECUTIVE daily closes`. 9/2 closed $2.78 / +3.51% short of leg 1 ⇒ not a qualifying close; the run stays 0-of-3 (it was 0, so nothing reset).**
> ⛔ **THE ERROR THIS GRADE EXISTS TO PREVENT: WAL closed back ABOVE $78 and that is NOT an un-fire.** `REG-T-02` is a state machine, not an event counter — once `FIRED`, it clears **only** on the registered exit condition. A close above the $78 trigger line looks like a reversal and is not one; anyone reading "WAL $79.12 > $78, so the trigger is clear" has read the trigger, not the state. Sub-78 re-entries stay suppressed for the same reason.
> ⚠️ **Intraday is not gradeable, demonstrated by today's own tape:** the 14:23 print was **$79.51** and the settled close came in **LOWER at $79.12**. `value_basis` is *regular-session close* — same-day readable, so this grades at the close and never off a last-trade.
> **NEW ARTIFACT — `registry/REG_T02_EXIT_LOG.tsv` (append-only, one row per settled close).** The run count had been living in prose on `STATUS.md`, i.e. carried from session to session by memory — the same shape as the CCC/HY row that read *"NOT ARMED … FALLING"* on stale data for three weeks. **The count is now COUNTED from the log, not remembered.** `[[finding_mechanize_the_cap_not_the_ritual]]`
> **Routing: NONE OWED and none sent.** The registered announcement fires on the 3rd qualifying close; TERRY asked for a packet at 2-of-3. The count is 0. Per the standing rule: log the close, move on — do not re-alert a non-event.
> ⚠️ **Consequence note:** `GATE-TERRY-ROLL70` filled 9/2 14:21 ET, so this grade now guards a LIVE position (1× WAL Dec-18 $70P @ $2.20) rather than a staged card. A grading error costs money in both directions.

### ⚖️ STATE RULING 2026-09-01 (owner, REGINALD) — **`REG-T-02` is `FIRED`. Fired 2026-09-01 (cycle 2 start). Exit condition `WAL ≥ 81.90 ×3 consecutive daily closes` is now LIVE.**

**State token for cross-desk records: `FIRED (fired 2026-09-01 on the 9/1 regular-session close $77.26; cycle 2 open; prior cycle 2026-05-11 → 2026-06-30; exit ≥81.90 ×3 consecutive closes LIVE, run 0-of-3)`.**

> **Graded at the registered instrument, not inherited from PROME's consumer read** (`scripts/market.py` → Yahoo `WAL`, regular-session close, unadjusted; re-run Tue 2026-09-01 ~17:0x ET, `marketState: POST`). **Daily bar 9/1: Open 77.94 · High 78.93 · Low 77.05 · Close `$77.26` · Vol 1,044,298** (yfinance `history()`); `regularMarketPrice` 77.26 / `regularMarketPreviousClose` 78.13 — the two reads AGREE, and they agree with PROME's `fetch.py` read ($77.26, −1.11%). **Instrument disagreement: NONE.**
> **Graded against the registered spec:** `WAL-PRICE < 78`, sustain 1. **$77.26 IS < 78.00 ⇒ FIRE. First sub-$78 close since the 6/30 exit ⇒ FIRST FIRE OF A NEW CYCLE (cycle 2), exactly the forward clause the 8/20 ruling wrote and 8/23 / 8/28 re-anchored. No duplicate-suppression applies to THIS close; every subsequent sub-$78 close is a RE-ENTRY inside the fired state and IS suppressed.**
> **Distance, derived from the CLOSE and from nothing else: `$78.00 − $77.26 = $0.74` BELOW the line = `0.74 ÷ 78.00 = 0.95%` below the threshold (÷ threshold basis) / `0.74 ÷ 77.26 = 0.96%` (÷ close basis). Day: `$77.26 − $78.13 [8/31] = −$0.87 / −1.11%`.** ⚠️ Intraday low $77.05 is the deepest print of cycle-1-exit-to-now (beats 8/27's $77.13); recorded, not gradeable. Volume 1.03× 3-mo average (1,044,298 vs 1,016,884) — **no volume tell.**
> ⛔ **KILL-ON-SIGHT from this ruling forward: every buffer figure this desk published 8/21→8/28 (`2.10%` · `0.50%` · `0.91%` · `0.70%` · `$0.55 above`) is HISTORY. WAL is BELOW the line, not above it; there is no "buffer" to quote. The only live distances are the two above and the exit distance: `$81.90 − $77.26 = $4.64` = WAL must RISE `6.01%` (÷ close) to print ONE qualifying exit close, and needs THREE in a row.**
> **Consequence executed (registered action `V1V3-ACCELERATE` → `REGINALD action / WAL action / Will`):** ① REGINALD action = this ruling + `STATUS.md` state flip + attribution below; ② WAL action = packet `AGENTS/WAL/inbox/2026-09-01_from-REGINALD_REG-T-02-FIRED-WAL-77.26-V1V3-ACCELERATE-single-name-leg.md`; ③ Will = packet `PROME/inbox/2026-09-01_from-REGINALD_REG-T-02-FIRED-WAL-77.26-V1V3-ACCELERATE-will-leg-Sep-18-pair.md` (⚖️ line on the Sep-18 67.5/70P pair; any trade = Will [Approve] + TERRY construction + live broker book; nothing self-executes). `AGENTS/SIGNALS.md` row appended (carve-out ②). `PROME/GATES.tsv` is PROME's to sync from this ruling — not edited here.
> **⚠️ ATTRIBUTION — the fire is a LEVEL event on a SECTOR day; the V1/V3 MECHANISM is NOT in the tape (VERIFIED at the instrument, 9/1 closes vs 8/31):** WAL **−1.11%** vs KRE **−1.28%** · KBE −1.27% · IWM −1.14% · XLF −0.88% · SPY −0.69%. **WAL fell LESS than its own sector ETF** (beat KRE by 17bp). Inside my 26-bank NDFI cohort (`workbook/NDFI_COHORT.tsv`) the 9/1 move ran **mean −1.13% / median −1.15%, range −2.71% (SBCF) → +0.75% (WFC)**; **WAL −1.11% ranks 14th of 26 = the median.** Worst were SBCF −2.71 · CUBI −2.25 · RF −1.97 · VLY −1.91 · BKU −1.89 · FLG −1.88; money-centres were flat-to-up. **Spearman ρ(PC-NDFI % of loans, 9/1 move) = +0.253, n=26; ρ(total NDFI %) = +0.298** — the SIGN is wrong for a private-credit repricing (higher exposure fell LESS; it is a size effect), so **the 8/20 result (ρ −0.255) is REPRODUCED in kind: banks are not being repriced for NDFI exposure today either.** The day's epicentre was the ALT-MANAGER complex — BX −4.59% · OWL −4.58% · APO −3.58% · ARES −2.85% (ARCC only −0.80%) — with VIX +13% to 16.34, crude +5.7%, 10Y 4.80%. ⇒ **Sector-wide risk-off with a private-credit-manager epicentre that did NOT transmit to bank-level sorting. WAL-specific component ≈ 0.** ⛔ **Do not narrate this fire as "the hidden-CRE thesis accelerating" — the letter fires on the LEVEL and the routing is mechanical; the MECHANISM leg (`V1` MI3 disconfirmed 8/7 at <25% ×12 quarters; `V3` 11-for-11 no reserve build Q2; BROCK 8/28: WAL's $126.4M First Brands receivables charge-off is H1-2026, in the 7/31 10-Q, a collateral-perfection failure not a credit-selection one, and does NOT fire `BRK-31`) is UNCHANGED by a price crossing a fixed line on a day the whole cohort fell.** `[[finding_registered_trigger_can_fire_on_an_unnamed_mechanism]]` — metric hit, cause unnamed: the FIRE is real under the letter (no mechanism clause exists in this spec), the ACCELERATE is a routing obligation, and the attribution travels WITH it so nobody downstream reads the routing as evidence.
> **Base rate, closed:** TERRY's ~1-in-5 (from $79.15) was an upper bound from $79.67; the event realised on the 7th evaluable close of the near-band (8/21→9/1: 79.67 · 78.39 · 79.63 · 79.60 · 78.71 · 78.55 · 78.13 · **77.26**). Precedent from cycle 1 (9 sub-78 closes 5/11→6/03): expect re-entries; suppress them.
> **Instrument note (VERIFIED 9/1, not a defect in this grade):** the yfinance daily `history()` for WAL and KRE returned NO 2026-08-28 bar today (8/27 → 8/31); the 8/28 closes ($78.55 / $74.31) were graded live on 8/28 and stand. The 9/1 bar is present and agrees with the quote endpoint.
> **`REG-T-01` graded the same close: `UN-FIRED`.** KRE **$72.62** [9/1 close, −$0.94 / −1.28% vs $73.56 (8/31); O 73.36 / H 73.82 / L 72.42; vol 14.0M]. **$12.62 above $60.00 = 21.0% above the line (÷ threshold) / KRE must fall 17.4% (÷ close).** Nowhere near.

### ⚖️ STATE RULING 2026-08-20 (owner, REGINALD) — **`REG-T-02` is `UN-FIRED`. Exited 2026-06-30.**

**State token for cross-desk records: `UN-FIRED (exited 2026-06-30; prior cycle 2026-05-11 → 2026-06-30; state re-graded and CONFIRMED UN-FIRED at the 2026-08-21 close)`.**

> ⚖️ **GRADING ADDENDUM 2026-08-23 (owner, REGINALD) — re-graded at the instrument, not inherited from a summary.**
> **Fri 2026-08-21 close: WAL `$79.67` (+0.66%)** [`scripts/market.py` → Yahoo `WAL`, regular-session close, unadjusted — the registered grading instrument, re-run this session; markets closed 8/22-23, so this is final-for-week and no intervening close exists].
> **Graded against the registered spec:** `WAL-PRICE < 78`, sustain 1. **$79.67 is NOT < 78 ⇒ NO FIRE. State is `UN-FIRED` and unchanged.** Exit condition (`≥ 81.90 ×3 consecutive`) is irrelevant while un-fired — a no-op, as on 7/27-28 and 8/05.
> **Distance, derived from the CLOSE and from nothing else: `$79.67 − $78.00 = $1.67` above the line = `1.67 ÷ 79.67 = 2.10%`.**
> ⛔ **KILL-ON-SIGHT: "WAL is 2.00% from `REG-T-02`."** That figure is wrong and it is wrong in the DANGEROUS direction — it understates the buffer, so it makes the trigger look nearer than it is. **2.10% is the number; anything else must be re-derived from a named close before it is repeated.** ⚠️ Equally kill-on-sight: **any WAL-to-`REG-T-02` distance not re-derived from a specific dated CLOSE.** An intraday print, a percentage carried forward from a prior session, or a distance quoted without its close is not a grade of this trigger. `[[finding_distance_to_a_threshold_is_a_claim_about_its_basis]]`
> **The 8/20 ruling's forward clause is UNCHANGED and now re-anchored one session later:** the 8/21 session came and went without a sub-78 close, so **a close <78 from Mon 2026-08-24 onward is still a FIRST FIRE OF A NEW CYCLE** — full `V1V3-ACCELERATE` to `REGINALD action / WAL action / Will`, **no duplicate-suppression**. Re-entries *after* such a fire are suppressed; the first one is not.
> ⚠️ **The base rate moved with the price and it moved the RIGHT way, slightly.** TERRY's measurement (49/248 sessions ≤ −1.45%) was taken from **$79.15**, needing −1.45% to reach $78. From **$79.67** the required one-day move is **−2.10%**, a strictly rarer event — so **~1-in-5 is now an UPPER bound, not the estimate.** ⛔ Do not re-cite the 1-in-5 figure as if it were computed at this price; it was not, and I have not re-run TERRY's distribution.
> **Nothing was registered, no band moved, no level changed.** This is a state annotation at my own surface. `PROME` owns the fleet ledger sync (`GATES.tsv` is not mine to edit and I did not touch it).

**Asked by PROME 8/20 with WAL at $79.15 (+$1.15 from the line) and a live fire procedure staged. Ruled on the TAPE, not on the record conflict — the exit condition is a number and the number is gradeable.**

**Full state history, graded close-by-close against the registered spec** (`WAL-PRICE < 78`, sustain 1 daily close; exit `WAL ≥ 81.90 on 3 consecutive daily closes`), instrument `market.py` → Yahoo `WAL`, regular-session close unadjusted:

| Date | Close | Event |
|---|---:|---|
| **2026-05-11** | **76.95** | 🔴 **FIRED** — first close <78. **WALTER's 7/27 claim that it fired 5/11 is CORRECT.** |
| 5/12 → 6/03 | 77.56 · 74.97 · 75.93 · 74.42 · 76.59 · 76.11 · 77.03 · 77.75 | **8 further sub-78 closes — these are RE-ENTRIES INSIDE the fired state, NOT 8 separate fires.** A trigger with an exit condition is a state machine, not an event counter. |
| 6/26 · 6/29 | 82.05 · 82.88 | exit run 1, 2 |
| **2026-06-30** | **82.20** | ✅ **EXITED — 3rd consecutive close ≥ 81.90.** State returns to `UN-FIRED`. |
| 7/27-28 · 8/05 | — | exit condition satisfied twice more — **no-ops, already un-fired.** |
| **2026-08-20** | **79.15** | `UN-FIRED`, **+$1.15 above the line.** |
| **2026-08-21** | **79.67** | `UN-FIRED` — **+$1.67 / 2.10% above the line.** Re-graded 8/23 at the registered instrument. Week's final close; **no fire, no state change.** |

⇒ **A close <78 from 2026-08-21 onward is a FIRST FIRE OF A NEW CYCLE — a fresh signal. Full `V1V3-ACCELERATE` alert to `REGINALD action / WAL action / Will`. NO duplicate-suppression applies.** (PROME's Reading A.)

**⚠️ I am adopting the reading TERRY declined *because it was convenient* — so the grounds matter, and they are not convenience:**
1. **It is what the tape says.** The exit is a registered number; it was met on 6/30 and twice since. This is a measurement, not a judgment.
2. **It is also the SAFER error.** Reading A produces MORE alerting (a fresh full-chain alert), Reading B produces LESS (suppressed as duplicate). On a trigger whose action is `V1V3-ACCELERATE` with Will on the chain, **the costly error is the missed signal, not the extra one.** Convenient and conservative point the same way here; that coincidence does not make it wrong.

**⚠️ Retroactivity, addressed rather than assumed.** The exit spec was written **2026-08-13**; the exit event was **2026-06-30**. I rule the spec applies retroactively, because it was written as a **definition of when this trigger's state resets**, not as a policy with an effective date — and the alternative is absurd: with no retroactive application the trigger would be **permanently fired from 5/11 with no reachable reset**, which was plainly not the intent of writing an exit at all. *(This is the `finding_threshold_level_is_a_measurement_not_a_constant` family — the level was FROZEN; the state derived from it is TRACKED.)*

**⚠️ Both halves of WALTER's live board are wrong, in opposite directions** — *"ZERO FIRES"* (it fired 5/11) and *"still between fire and exit"* (it exited 6/30). **Neither is a reading of the tape; both are artifacts of a fire-ledger that recorded neither the fire nor the exit.** ⇒ **`REG-T` fire-ledger state must be graded against the instrument, never inherited from a board summary** — flagged to PROME for WALTER, not fixed here (not my file).

⚠️ **Base rate, for whoever sizes the alert:** TERRY measured 49/248 sessions ≤ −1.45% ⇒ **~1-in-5 chance of firing on any given day from $79.15.** This is a near-trigger band, not a remote tail. **The 9 sub-78 closes in the 5/11→6/03 cycle are the precedent: when it fires it tends to STAY in the band, so expect re-entries and suppress them under this ruling, not fresh alerts.**

⚠️ **Sustain is 1 — if it fires, it fires SAME-DAY**, with REGINALD + WAL + Will all on `action`. WAL has been oscillating around the ~5% near-trigger band. **WAL-specific analysis belongs to `../WAL/`;** REGINALD keeps the matrix row and cohort context only.

---

## `REG-T-03` / `REG-T-04` — HY-OAS > 320 / > 350

**⚠️ Two standing interpretation caveats — the levels are UNCHANGED by both; carry them when citing either row:**
1. **Composition drift (SIG-723-002, 7/23):** the thresholds are NOMINAL and the HY index has improved since calibration (CCC weight ~10% vs 16%, secured ~37% vs 18%) — the same print now represents MORE stress than at calibration. Flagged as anchor-drift family, not moved.
2. **Blended-index tail-lag (SIG-717-003, WALTER 7/15; promoted from SCRATCH 8/10):** the blended HY index can sit at a benign percentile while the CCC constituent sits at a stressed one (measured 7/15: blended at the 8.3 pctile of its 3-yr range, CCC at 87.8) — so a tail-led credit break may fire late against these blended-level triggers. Companion instrument = the CCC/HY RATIO tripwire `VX-REG-18.04` (spec pinned to the ratio 7/30), which is the tail-sensitive leg; sub-index (BB/B) collection is a fleet gap flagged to PROME by WALTER.

**Downstream-of-bank caveat (7/30 attribution, standing):** HY sits DOWNSTREAM of bank credit in my chain — an HY move without a bank-credit leg is not my chain firing. Before treating any HY level as bank transmission, run the bank-credit cross-check (`reports/2026-07-30_bank-side-HY-attribution.md`).

**Non-session bars (owner reading, 2026-10-16, on WALTER's 10/14 ask):** "consecutive daily closes" means market sessions. A FRED `BAMLH0A0HYM2` bar dated on a SIFMA full close or NYSE holiday (e.g. Columbus Day 10/12, Veterans Day 11/11) is a forward-fill, not a close: it is EXCLUDED and the run BRIDGES it (it neither counts nor resets). Reading of the existing letter only — no level, operator, instrument, sustain length or consequence changed; matches RED FT-02 (`AGENTS/RED/scripts/nonsession.py`) so one crossing counts identically on both rows. Applies to REG-T-03 and REG-T-04.

**Single-issuer attribution rider — `REG-T-04` only (WQ-512 RULED APPROVE A, Will 2026-10-23 17:01 ET in PROME's window, verbatim "okay A"; also approved by Will ~16:59 ET in the REGINALD session, verbatim "yes"; proposal `PROME/inbox/2026-10-23_from-REGINALD_REG-T-04-single-issuer-rider.md`, commit `5aeb9c582`).** At a REG-T-04 fire, before the consequence runs, state each named single-issuer restructuring's contribution (issuer weight × its spread change over the 3-close window, from the latest saved HY holdings file) and the index level without those issuers. **The fire stands on the letter either way.** If the level without them is ≤ 350, the Will-facing consequence must say the fire rests on the named issuers. **Disclosure, not a gate:** no level, operator, instrument, sustain length, exit or recipient chain is changed. Basis at ruling: CSC/Optimum 0.47% of HYG market value at 10/22 (`AGENTS/LIQUID/research/2026-10-22_after-close/hyg-download.xls`), so +1,000bp on CSC ≈ +4.7bp on the index. Caveats: HYG is a proxy for the ICE index; spreads on bonds priced at 18–50 are unstable; defaulted bonds leaving the index at a month-end rebalance can lower the spread mechanically, which matters for the exit (≤ 330 ×5) as well.

---

# SCHEMA CHANGE 2026-08-13 — audit-convention encode (8 cols → 13, APPEND-ONLY)

**Authority:** `PROME/proposals/2026-08-12_audit-convention-RULED.md` (Will-approved 2026-08-12, FLEET SCOPE) — *"a stored value must carry its unit and basis; a threshold must name the instrument that grades it (a continuous series is not a contract); and 'zero' must be distinguishable from 'unknown' and from 'not applicable.'"* Encode requested of REGINALD via PROME's 2026-08-13 spawn brief off DAEDALUS's `THRESHOLDS.tsv` findings (**zero exit conditions · zero instrument/basis columns**).

**⚠️ FLAG-BEFORE-ENCODE — the tension I resolved, stated rather than assumed.** DAEDALUS's own REGINALD profile records **"THRESHOLDS 8-col contract"** as a HELD invariant and **"NOTES.md is a companion, never folds into the TSV."** The convention needs machine-readable per-row instrument/basis; NOTES is prose keyed by `trigger_id` and only two rows carry entries. **Resolution: APPEND-ONLY extension.** Columns 1-8 are **byte-identical to `de75ab659`** (verified by `cut -f1-8` diff), so the 8-col contract survives as an exact prefix and any positional reader is unaffected; the five new columns are appended at the end. **No level, operator, sustain window, action, recipient chain or thesis ref moved.** Grep for script consumers before the edit returned **zero** — this file is read by humans and packets only.

| New column | Carries |
|---|---|
| `grading_instrument` | The named series/tool that grades the row. *A continuous series is not a contract* — so the row names FRED `BAMLH0A0HYM2`, not "HY OAS." |
| `value_unit` | Unit of `threshold_value` (USD / bps / percent / thousands of persons / USD billions). |
| `value_basis` | What the number measures — close vs intraday, SA vs NSA, rate vs balance, first-release vs revised. |
| `sustain_unit` | **The defect this closes:** `sustain_window` was a bare integer meaning *daily closes* on REG-T-01/02/03/04/08, *weekly prints* on REG-T-05, *monthly prints* on REG-T-07 and *quarterly prints* on REG-T-06. One column, four different clocks, none written down. |
| `exit_condition` | What un-fires the row. Previously **every row was a one-way auto-fire with no recorded un-fire**, so a fired row could only ever be un-fired by undocumented judgment. |

**Exit conditions are NEW SPEC, pre-registered here, and are deliberately conservative.** Construction rule, applied uniformly: exit requires the metric back on the benign side **by a stated margin** (5% hysteresis on the two price rows; 20bp on HY; a proportionate step on the rest) sustained for a window **≥ the entry window**, graded on the **same instrument** as entry. This is asymmetric by design — harder to un-fire than to fire — because a fired row escalates other agents and an oscillating gate would thrash the whole chain. **These are not levels moved: no entry threshold changed, and before this edit the exit was not "something else," it was *nothing*.** They are gradeable and executable inside the window their instruments quote (`finding_executability_is_a_separate_audit_axis`). If any owner on a recipient chain thinks an exit is mis-set, argue it before it fires, not after.

**Not registered, deliberately.** MI3 / hidden-CRE has **no row in this registry** and I did not add one on the day I re-ran the screen. The cohort re-run (`reports/2026-08-13_MI3_cohort_rerun.md`) found the legacy `>20%` flag catches one name on the legacy basis and **zero on the uniform basis** — so a new MI3 trigger would need its base rate and separation established first, and *"don't build it"* is a real answer (`finding_base_rate_the_threshold_before_building_it`). Recorded as a candidate on ROADMAP, not as a gate.

---

# MI3 HIDDEN-CRE SCREEN — HARDENING + FLAG DISPOSITION (2026-08-13, PROME follow-up, Will-directed)

**Why this section is in the registry file:** the 8/13 re-run was correct partly because the operator hand-caught the traps *in flight*. That is not a control. This records what moved out of session memory and into the instrument, plus the two judgment calls that are mine and not the script's. **Instrument:** `scripts/mi3_cohort_screen.py` (runbook now lives in its header — cohort definition + rationale, quarters convention, credentials, cadence, and the five traps). **Falsifier:** `scripts/mi3_guard_selftest.py`.

## What is now enforced by the tool rather than remembered

| Guard | Catches | Behaviour |
|---|---|---|
| `coverage_guard` | a bank-quarter silently dropped from the run | **exit 2, nothing written** |
| `schema_guard` | a blank/None in a scored cell — the class that would render a 031-filer's unresolved `RCON1766` as an implied **zero**, i.e. *"six banks have no hidden CRE"* | **exit 2, nothing written** |
| `repro_guard` | **the 37.6% class** — a previously published bank-quarter that no longer reproduces against the prior **committed** vintage (read from `git show HEAD:`, never the working tree) | **exit 2**, unless the restatement is DECLARED via `--accept-restatement "<why + source>"`, which records it on the row and in the summary |

Real FFIEC amendments happen, so restatement is *allowed* — but it can never be *silent*. **The defect that poisoned the OZK cell for months was found by archaeology; it is now found by the machine on the next run.**

**Fail-loud, never fail-partial.** Output is written to `.tmp` + `os.replace` only after all three guards pass, so a tripped guard leaves the previous good vintage in place rather than a half-written one.

**State vocabulary (8/12 convention).** `status` ∈ {OK, OK-V1-ONLY | NOT-REPORTED, DENOM-MISSING, PULL-FAILED}; scored statuses must carry every required cell, unscored statuses must carry **none**. `mi3_zero_class` ∈ {REPORTED-ZERO, NONZERO, UNKNOWN} — SBCF and AMTB file a **reported 0**, which is data, not a gap. A YoY off a zero base is recorded `N-A-ZERO-BASE`: **a third state, not a missing number.**

**Standard output is dual-basis AND absolute dollars, by construction.** `MI3_COHORT.tsv` carries `v1_pct`, `v1a_pct`, `item9_share_of_base_pct`, `mi3_k` and `mi3_yoy_pct` on every row; the script also generates `workbook/MI3_COHORT_SUMMARY.md`, which ranks the cohort **three ways** (v1 · v1a · dollar level) and auto-emits a warning whenever the two bases disagree on the top name or the largest absolute book is not the top ratio. **The up-cap migration is visible in default output — an analyst cannot fail to compute it, because nobody computes it.**

> ## ★ BASIS-NAMING RULE (binding on every claim sourced from this screen)
> **No cross-bank statement without its basis named.** `v1a` (÷ item 4 + item 9) governs **all** cross-bank claims. `v1` (÷ item 4) is retained **only** for continuity against v1-vintage records and is **not cross-bank comparable**. And **never quote a ratio without its dollars.**

**Guards are falsified, not assumed.** `mi3_guard_selftest.py` asserts each guard trips on the exact defect it exists to catch (8 cases: 5 trip, 1 declared-restatement passes, 1 no-false-positive on the live output). **8/8 at 2026-08-13.** A guard nobody has watched fail is an assumption. Re-run it whenever the script changes.

## ★ RULING 1 (mine, owner-lane) — the legacy `>20%` v1 flag is **RETIRED as a cross-bank screen**

**Status: RETIRED 2026-08-13, not re-scoped and not silently kept.** Two independent reasons, either sufficient:

1. **Its basis is non-comparable.** The flag reads `v1`, and the item-9 share of the base ran **5.5% → 65.8%** across the cohort at 2026Q2. The flag therefore ranks banks partly by their funding/bucket mix. It is the defect, not a victim of it.
2. **It no longer discriminates.** At 2026Q2 it catches **one** name (WAL 21.20%, falling), and on the uniform basis it catches **none** (cohort max EGBN 10.77%).

**What "retired" means concretely:** no surface may cite a `>20%` MI3 hit as a signal; `v1_pct` stays in the TSV as a continuity column only. **No level was moved** — this flag was never in `THRESHOLDS.tsv`; it lived inside the screen's own recipe, which is why it outlived its own validity without a publisher (`finding_retired_threshold_has_no_publisher`). It is now retired **in writing, with a date and a reason**, where a reader travelling against the link will find it.

## ★ RULING 2 (mine) — **no successor threshold is registered. Spec + base rate only; the numbers go to Will, not the registry.**

Base rate over the 56 scored bank-quarters (2025Q2 · 2025Q4 · 2026Q1 · 2026Q2):

| `v1a` cut | Fires | Rate | Banks that ever clear it |
|---|---:|---:|---|
| >5% | 22/56 | 39.3% | CFG · CUBI · EGBN · MTB · OZK · VLY · WAL |
| >7.5% | 14/56 | 25.0% | EGBN · MTB · OZK · WAL |
| >10% | 9/56 | 16.1% | EGBN · MTB · OZK · WAL |
| >12% | 4/56 | 7.1% | EGBN · OZK |
| >15% | 4/56 | 7.1% | EGBN · OZK |
| >20% | 2/56 | 3.6% | EGBN · OZK |
| >25% | 0/56 | **0.0%** | — |

Distribution: min 0.00 · p25 1.70 · median 4.34 · p75 8.99 · p90 10.77 · max 23.46.

**⚠️ And the reason I am NOT proposing a level off that table — it is the more important finding:**

| Per-bank `v1a` spread across the 4 quarters | |
|---|---|
| **EGBN 10.77 → 23.46 = 12.69pp · OZK 5.46 → 21.83 = 16.37pp** | the two widest |
| Every other bank | **≤ 2.15pp** (WAL 1.31 · MTB 0.88 · CUBI 1.10 · VLY 0.62 · CFG 1.01 · FLG 1.65 · BKU 2.15 · HBAN 1.05 · ZION 0.84 · SSB 0.16 · SBCF/AMTB 0.00) |

**Any cross-sectional level between ~12% and ~20% fires on exactly two banks' own quarter-to-quarter volatility and on nothing else.** That is not a screen, it is a re-description of EGBN and OZK — and it would have been very easy to publish as one, because the base-rate table alone looks respectable at those cuts.

**`n=56` is also not 56 independent observations.** Twelve of fourteen banks move less than 2.2pp across a full year, so the series are strongly autocorrelated and the **effective n is nearer 14** — well short of what a level calibration needs (`finding_base_rate_the_instrument_before_its_event_table`, `finding_cohort_too_small_to_move_the_index`).

**Recommendation of record — "don't build it" is the answer, for now:**
- **Do NOT register a `v1a` level trigger.** ≥25% has fired 0/56 (jointly unsatisfiable on this record); 12–20% is two-bank noise; ≤10% fires a sixth of the time on names nobody calls stressed.
- **The promising successor is a WITHIN-BANK CHANGE instrument, not a level** — e.g. a sustained multi-quarter rise in a bank's own `v1a`, which is what the *original* discovery (classification migration) was actually about. **Data requirement before it can be spec'd: ≥12 quarters** so a change threshold can be base-rated against its own history. The pull is cheap and cached; the quarters are not yet there.
- **Any level, when it comes, goes to Will as a numbers proposal with its base rate and separation attached — never straight into `THRESHOLDS.tsv`.**

## ⚠️ OPEN QUESTION — carried, not solved: does the up-cap finding change the COHORT?

The cohort was selected under **ratio-era priors**: MTB, HBAN and VLY were admitted as *clean large-cap benchmarks*. The 2026Q2 run then found **MTB holding the largest absolute MI3 book in the cohort ($4.95B, ~2× WAL's) and HBAN's dollars up 100% YoY** — i.e. the names admitted as the control group are where the dollars went.

**If the screen's question is "which bank is most concentrated," the current cohort is fine. If it is "where is hidden CRE pooling," the selection rule is measuring the wrong population** and a size-ranked or dollar-ranked frame is the right one (`finding_ranked_head_sample_is_not_the_population` — a cohort chosen by the ranked head of one metric cannot answer a question about a different metric).

**Deliberately not closed this session**, because re-cutting the cohort mid-instrument would silently change what every prior figure means. **Read-path so it cannot rot:** carried on ROADMAP as a dated thread and named in the script header beside `COHORT` (*"do not silently grow the list"*), so the next runner meets the question at the point of temptation. **Decide it before the 2026Q3 run**, so any change lands on a quarter boundary with both cohorts reported once.

---

## 2026-08-27 — CLASS RULING CONSUMED: lagged-publication series grade-date (Will, option (i))

**Record:** `PROME/proposals/2026-08-27_lagged-series-grade-date-RULED.md` — Will in-session ~14:0x ET, verbatim *"Approve option (i) as the class ruling - go ahead."* Arrived via PROME 8/27. **Consumed here, not re-derived.**

**The rule.** Where a registered row's criteria name a metric from a lagged-publication series *"on `<date>`"*:
1. **The observation DATED `<date>` governs.** No substitute observation — an earlier print merely *available on* that date does not instantiate the cell.
2. **The grade WAITS for that observation to publish.** The strike time slips to the publication moment; **the referent never moves.** A publication lag is a transport artifact, not a spec term.
3. Non-lagged legs of the same row read at their own time and are **held**, with the grade marked **PROVISIONAL on its face** until the lagged leg publishes.
4. **It is a READING RULE for existing frozen letters, not an edit to any of them.**

**Which REGINALD surfaces this governs — audited 8/27, not assumed:**

| Row / vector | Series | Lagged? | Effect |
|---|---|---|---|
| `REG-T-03` HY OAS >320 | FRED `BAMLH0A0HYM2` | ✅ **T+1** | governed |
| `VX-REG-18.04` CCC/HY >3.6× ×3 consec | FRED `BAMLH0A3HYC` ÷ `BAMLH0A0HYM2` | ✅ **T+1** | governed |
| Claims >300K | FRED `ICSA` | ✅ weekly + lag | governed |
| Funding plumbing SOFR−IORB | FRED | ✅ T+1 | governed |
| 30Y level reads | FRED `DGS30` | ✅ T+1 | governed |
| `REG-T-06` FHLB advances | FHLB OF combined report | ✅ **quarterly, ~30d** | governed — and this is the one with a live forward fire (leg 3, ~Nov) |
| **`REG-T-01` KRE <$60** | yfinance regular-session close | ❌ same-day | **NOT governed** |
| **`REG-T-02` WAL <$78** | yfinance regular-session close | ❌ same-day | **NOT governed** |

⚠️ **The distinction that matters at fire time:** `REG-T-02`'s `value_basis` is *regular-session close* — same-day readable, so it is graded **on the day, at the close, and never off an intraday print**. **The lagged-series rule does NOT license waiting on it, and does NOT license grading it early off a last-trade.** Two different disciplines, opposite directions, and conflating them would be the expensive error.

⚠️ **Practical effect on my consecutive-session counting** (`VX-REG-18.04`): a run counted *"through 8/26"* is legitimate only once the 8/26-dated observation has published — which for a T+1 series is 8/27. **Count dated observations, never "latest available."** *(My 8/27 recount satisfies this: 19 sessions through the 8/26 observation, published 8/27.)*

**Not ruled, and I am not assuming it:** MIDAS's ask ② (observation-date and read-date as two separate registered fields) stays OPEN. Until it lands, `THRESHOLDS.tsv` carries no read-date column and this note is the read-path.

## `REG-06` — INSTRUMENT (2026-10-10; DAEDALUS Falsification #4 negative-resolution ask, overdue since 9/30; Will "go ahead" 11:57 ET)

**Why it is recorded HERE, not in the row:** `workbook/PREDICTIONS.tsv` row `REG-06` is **Kernel-pinned, byte-frozen** (Gate C a6/a7). Editing the row would break the Kernel record, so the instrument lives in this file. The row's text, its 10% confidence and its 8/27 re-mark basis are UNCHANGED.

**Letter (as made):** "At least one Tier 1 bank (EGBN, WAL) capital raise", H2 2026, 10%. Invalidation: "Both avoid capital raise through 2026."

**What counts (specified 10/10, before any H2 raise was observed):**
- **Counts:** issuance of **common or preferred equity** by EGBN or WAL, in any amount, including stock issued as acquisition consideration. The 8/27 re-mark names an equity-funded acquisition as the 10% residual path.
- **Recorded, but not counted:** subordinated debt, senior debt, an S-8 (employee or inducement plans) and DRIP/ATM maintenance. ⚠️ Sub-debt is a reading choice. If either bank issues Tier 2 sub-debt, it is flagged to Will rather than graded silently.

**Instrument:**
1. **EDGAR submissions** (`data.sec.gov/submissions/CIK<padded>.json`, UA header). WAL CIK 1212545, EGBN CIK 1050441. Forms to read:
   - **424B1–424B5** (offering prospectuses)
   - **S-1, S-3** and shelf takedowns
   - **S-4** (stock-for-stock acquisition)
   - **8-K** items 1.01 / 3.02 / 8.01, read for any equity issuance
2. **Daily backstop:** `scripts/8k_monitor.py`, which since `8255c2d13` checks WAL and EGBN identity and has no false all-clear.
3. **Press releases:** WAL on Business Wire, EGBN on GlobeNewswire, read when an 8-K lands.

**Dated attempts:**
- **2026-10-10, window 7/1–10/9 = NONE.**
  - WAL: 10-Q, 8-Ks 7/21 (2.02) and 7/30 (8.01), Forms 4, 13G. No 424B, S-1/S-3/S-4 or 3.02.
  - EGBN: 10-Q, 8-Ks 7/06 (5.02) and 7/22 (2.02), 8-K/A 9/14 (5.02), **S-8 8/07 (CEO inducement plan — recorded, not a raise)**, Forms 3/4, 13G.
- **2026-10-31 09:39 ET (`date`), window 10/9–10/31 = NONE** (EDGAR submissions API; filer names verified WESTERN ALLIANCE BANCORPORATION / EAGLE BANCORP INC).
  - WAL: 8-K 10/19 (2.02, Q3 results), Forms 4 ×10 10/19, 10-Q 10/30 (acc 0001628280-26-068599), 8-K 10/30 (8.01: common dividend $0.46 and Series A preferred dividend; acc 0001628280-26-068622), SC 13G/A 10/30. No 424B, S-1/S-3/S-4, 8-K 1.01 or 3.02.
  - EGBN: Form 4 10/19, 8-K 10/21 (2.02/7.01/9.01, Q3 results; acc 0001050441-26-000110). No 424B, S-1/S-3/S-4, 8-K 1.01 or 3.02. No sub-debt issuance seen at either bank, so nothing to flag to Will.
  - Row state unchanged: OPEN, 10%. Counted issuance H2 to date: none.
- **2026-11-30 16:09 ET (`date`), window 10/31–11/30 = NONE** (EDGAR submissions API; filer names verified WESTERN ALLIANCE BANCORPORATION / EAGLE BANCORP INC).
  - WAL: Forms 4 ×9 on 11/17 (acc 0001628280-26-074486 to -074495). No 424B, S-1/S-3/S-4, 8-K 1.01 or 3.02.
  - EGBN: 10-Q 11/05 (acc 0001050441-26-000113), Forms 4 ×5 11/10 to 11/13, Forms 144 ×4 11/06 to 11/13, SC 13G 11/10 and 13G/A ×2 11/13, 11/16. No 424B, S-1/S-3/S-4, 8-K 1.01 or 3.02. No sub-debt issuance at either bank, so nothing to flag to Will.
  - Row state unchanged: OPEN, 10%. Counted issuance H2 to date: none.
- **2026-12-22 15:58 ET (`date`), window 11/30–12/22 = NONE** (EDGAR submissions API; filer names verified WESTERN ALLIANCE BANCORPORATION / EAGLE BANCORP INC). An added attempt inside the window, not a registered scan date (WQ-952).
  - WAL: 8-K 12/10 (8.01: a $400M common stock REPURCHASE program, the opposite of a raise; acc 0001628280-26-078267), Forms 4 ×10 12/15 to 12/16, 4/A 12/17. No 424B, S-1/S-3/S-4, 8-K 1.01 or 3.02.
  - EGBN: Form 144 12/11, Form 4 12/15, 8-K 12/22 (5.02: director A. Leslie Ludwig retires effective 3/01/2027, no disagreement; acc 0001050441-26-000117). No 424B, S-1/S-3/S-4, 8-K 1.01 or 3.02.
  - Row state unchanged: OPEN, 10%. Counted issuance H2 to date: none.
- **WQ-952 A (Will 2026-12-22 10:29 ET, record `PROME/proposals/2026-12-22_wq952-RULED.md`; encoded 2026-12-22 16:10 ET):** a forecast graded on something NOT happening needs at least one dated search inside its window; the grade may be written later, and the later read must cover the days from that search to the window's end and grade the world-state. REG-06 meets the first part (scans 10/10, 10/31, 11/30, 12/22). The registered final scan of 2027-01-05 is unchanged and covers 12/22 through 12/31. No registered date or evidence requirement moves. No other open REGINALD row resolves on a search for something not happening: the rest are graded on a printed figure or a price.
- **Next scans:** ~~2026-10-31~~ (done) · ~~2026-11-30~~ (done) · **2027-01-05 (final, covering through 12/31).**

**Resolution:** TRUE on the first counted issuance in H2 2026. FALSE if the 2027-01-05 scan returns none.

## `REG-T-02` — action token `WAL-PRICE-STRESS`

**Renamed 2026-11-17 11:51 ET (REGINALD, owner ruling on a label only).** `registry/THRESHOLDS.tsv` REG-T-02 `action` = **`WAL-PRICE-STRESS`**; **retired alias `V1V3-ACCELERATE`** (every fire before 2026-11-17, every route-log row, BOARD card, packet and receipt keeps the old name; grep BOTH tokens for the full fire history). Level `<78`, sustain 1, recipient chain `REGINALD action / WAL action / Will`, exit `>=81.90 ×3` and consequence are UNCHANGED. `threshold_thesis_ref` moved from the removed `STATUS.md#wal-v1v3-thesis` to this section. Coordination: WALTER confirmed 11/07 that no machine join reads the token (`inbox/processed/2026-11-07_from-WALTER_V1V3-rename-join-read.md`); WALTER edits its four prose mirrors and carries the alias line; TERRY noticed for `REG-T-02_FIRE_PROCEDURE.md:62`; PROME flagged for its test fixture.

*History (2026-10-10; DAEDALUS Falsification #4 flag): the `V1V3-ACCELERATE` action token was a LEGACY NAME, not an attribution.*

- **The defect:** the token's name pre-attributes any WAL <$78 fire to the hidden-CRE (V1) and V3 thesis legs. A fire is a PRICE event, and its cause is attributed at the fire, never by the label.
- **Already re-labelled 10/10:** the human labels in `CLAUDE.md` §KEY THRESHOLDS and `scripts/thresholds.py`. Both now read "WAL price stress (`REG-T-02`); cause not pre-attributed". The `threshold_thesis_ref` anchor `STATUS.md#wal-v1v3-thesis` also points at a section that no longer exists.
- **Deferred 10/10, done 11/17:** the token rename waited for a coordinated change with WALTER, then believed to read it by machine; WALTER's 11/07 check found prose mirrors only. Read the retired alias `V1V3-ACCELERATE` as **"REG-T-02 fired (price)"** and nothing more.

## REG-T-06 — REVIEW (WQ-414, 2026-10-11)

Will approved option B in `PROME/proposals/2026-10-11_wq414-409-RULED.md`. The prior consequence EARLY-CRISIS is historical from this ruling onward.

REGINALD grades system-wide period-end advances from the FHLB Office of Finance Combined Financial Report, all 11 banks combined, in USD billions. Three consecutive official quarterly observations strictly above $700B produce REVIEW. Exit remains advances <=$650B on two consecutive official quarterly observations. A debt-based nowcast, monthly debt total, H.8 borrowings proxy or borrower subtotal cannot count as an official quarterly advance observation.

REVIEW requires REGINALD to record both breadth measures before proposing escalation: (1) the top-four borrowers' contribution to aggregate advance growth and (2) the borrower-side median percentage change. Record source, observation endpoints, publication/read dates, borrower identities, comparison basis and coverage beside each measure. No numerical breadth cutoff is registered. Neither measure automatically produces a crisis label, trade or capital action.

For positive aggregate growth, top-four contribution equals the four largest identified positive borrower changes divided by aggregate system advance growth over the same endpoints and basis. Show numerator and denominator in USD billions and the ratio in percent. Do not cap a ratio above 100%; offsetting borrower declines can produce that result. Distinguish identified contributors from a verified system-wide top four. If disclosure cannot establish the ranking, label coverage incomplete. Do not substitute a district's concentration share or a stock share for growth contribution.

Borrower median is the median borrower-level percentage change on the documented matched two-date SEC-filer panel. Name the concept, coverage, exclusions, sample size and missing observations; size alone does not newly exclude a reporting borrower. The existing frame includes PNC and misses several other large banks and non-SEC members. It is not a system-wide or all-member median. A zero starting balance has no defined percentage change: report such borrowers separately rather than converting undefined growth to zero. Compare the two breadth measures over named, matching endpoints; differing frames remain explicit and are not evidence of system-wide breadth.

Missing borrower data, incomplete ranking, incomparable endpoints or valuation bases, or changed panels leave the breadth read incomplete. State the exact uncertainty and withhold a breadth-supported escalation. The official level rule may still produce REVIEW. Obtain the missing comparable evidence or refer the unresolved judgment to PROME; do not fit a replacement gate.

When aggregate growth is zero or negative, the growth-contribution percentage is not an interpretable share of positive growth. Record the signed aggregate and borrower dollar changes. Mark the percentage NOT-APPLICABLE; do not divide by zero, reverse the denominator, use its absolute value, or infer broad stress from contraction. Continue REVIEW and the separately qualified median read; any escalation requires an explicit evidence-based owner judgment, not an automatic consequence.

Revision policy is GRADE-AT-PUBLICATION, preserving the legacy default. Grade dated official observations when published; annotate later revisions without silently adding a quarter, retro-firing or un-firing. Preserve a historical fire with annotation. Missing or incomparable quarterly observations cannot prove an uninterrupted entry or exit run: state UNKNOWN for the affected run until comparable official observations are available. A revision is not another quarterly print. No historical grade is reconstructed from today's latest-vintage series.

As of this ruling, the recorded official run remains 2 of 3 through 2026Q2. Q3 has not been officially graded. The 2026-10-10 Q3 debt nowcast does not increment that count. Read composition evidence at `research/FHLB/README.md`; historical research retains its dated as-made alarm description.

## Prediction resolve-by sidecar (added 2026-10-22, DAEDALUS D:L793 item 5)

`registry/PREDICTION_RESOLVE_BY.tsv` carries one dated `Resolve_By` per OPEN row in `workbook/PREDICTIONS.tsv`, with its anchor type: IMMOVABLE (statutory or contract deadline) or CHOSEN (an explicit decision date), per FORGE/PREDICTION_DISCIPLINE.md `finding_resolver_anchored_to_expected_event_inherits_slip_risk`. EXPECTED_EVENT anchors are not allowed; the 12:3x ET first version used them and was corrected 13:2x ET 10/22. The ledger itself is not edited because REG-01 and REG-06 are byte-frozen. `scripts/boot.py` reads the sidecar at every boot:
- an OPEN row past its date → ALERT
- an OPEN row with no sidecar row → INCOMPLETE

**New predictions get a sidecar row in the same commit that registers them.** A slipped expected event is recorded in the sidecar Notes; the date is never moved silently.

**2026-11-25, WQ-512 rider wording at the 11/23 REG-T-04 fire, corrected (no level, operator, instrument or consequence moves):** the widening looks broader than CSC, but whether the three-close run survives an issuer adjustment is UNMEASURED (CATO RC24-1, accepted 11/25: the first close was 2bp over the line, and at CSC's 0.47% weight a 500bp move is 2.35bp; my +2,770bp bound tested only the last day). The fire and the REG-34, REG-37 grades stand; the rider is a disclosure, not a gate.

## REG-T-01 grading route (written 2026-12-16 14:31 ET; answers DAEDALUS wiring sweep 17 run 6; no level, operator, instrument or consequence changed)

**Letter (unchanged, `THRESHOLDS.tsv`):** KRE regular-session close, unadjusted, per share, strictly under $60.00, one close. Instrument: Yahoo Finance ticker KRE.

| Question | Answer |
|---|---|
| Which figure | The 4:00 PM ET regular-session close, rounded to the cent. $60.00 exactly does not fire. Never a live, pre-market, after-hours or intraday price |
| Which route | **Yahoo's daily bar for that date**, read at or after 16:15 ET. The registry cell names this route since 2026-12-16 (wording only; it named `scripts/market.py`, which prints a live quote, and a live quote is never a grade) |
| Same-evening grade | `reports/<date>_after-close/grade_settled.py` (Yahoo daily bar, with Nasdaq's 4:00 PM figure as the witness). Under $60.00 on Yahoo = FIRED, sent to TERRY and PROME the same minute |
| When Nasdaq is missing or on the other side of $60.00 | The state carries UNCONFIRMED and the message says so. It settles next morning on the revised Yahoo bar and Nasdaq historical (`scripts/settled_bars.py KRE`). Evening bars do move: 12/14 went from $61.53 to $61.55 |
| Next-morning re-read | Every evening grade, by `settled_bars.py`. A revision that crosses $60.00 is reported as a data correction, dated |
| What `scripts/thresholds.py` does | Reads the last settled close only, and prints the live quote as "not a grade"; a missing or lagging bar returns rc 2. It never grades the day's own close |

**Ex-dividend days.** KRE goes ex-dividend **Mon 2026-12-21** (record 12/21, payable 12/23), and the schedule holds a "potential excise distribution" date of Thu 12/31 (State Street "Dividend Distribution Schedule, Calendar Year 2026", sha256 `7453b14ef380`, read 2026-12-16; the amount is not announced; the last three December payments were $0.431 in 2023, $0.412 in 2024 and $0.418 in 2025, and the three 2026 quarters paid $0.364, $0.417 and $0.412; Yahoo dividends, read 2026-12-16).
- **`REG-T-01` is unadjusted, so it makes no allowance for a dividend.** A close under $60.00 on 12/21 fires it, even if the dividend alone explains the fall. The notice then states three figures: the close, the dividend, and the close plus the dividend. If close plus dividend is $60.00 or more it says in words that the dividend alone carried the price under the line and that this is not fresh bank stress.
- The same holds on every later close: from 12/21 the price sits lower by the dividend, for the $60.00 line and for the $63.00 exit alike.
- **`REG-39` does not read KRE at all.** Its ten names are bank preferreds and its letter adds back any dividend with an ex-date inside the window. KRE's ex-dividend day cannot make or hide a REG-39 result. PFF, printed beside it, is context; its own ex-dates are not added back.
- Whether the line should allow for dividends is a change of letter, so it is Will's.
