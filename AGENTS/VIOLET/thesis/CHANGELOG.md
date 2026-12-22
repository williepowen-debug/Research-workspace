# VIX_THESIS Changelog

Old view → new view at each version bump. Major (X) = structural change / phase transition / conviction reversal. Minor (Y) = refinement.

Trigger to log here: any closeout that updates `thesis/VIX_THESIS.md`.

---

## December 22, 2026 — v4.2.1: the cheap-tail alert has no measured edge

**Basis:** KB-VIO-453, `research/2026-12-22_cheap-tail/`; design fixed before the run, Will's go 18:21 ET.
**Old view → new view:** a cheap window worth buying ahead of an event, with a pooled 60-session edge (KB-VIO-207) → **a description of a calm surface**. VIX rises 50%+ within 60 sessions after 60% of 35 episodes, against 51-55% of comparable calm days. A modelled 45-day call spread lost 44% of premium on average and won 23%.
**Unchanged:** the alert, its four legs and its lines as a description. **Will ruled 12/22, 18:32 ET: information only; an OPEN no longer comes to him as a decision.** The vehicle menu and its route are retired. GATE-VIO-RV1 stays retired.

## December 22, 2026 — v4.2: the coiled spring has no measured edge

**Basis:** KB-VIO-452, `research/2026-12-22_L1-retest/`; design fixed before the run. Prompted by PROME's base-rate question and Will's file review of 12/22. This corrects this desk's own work; it opens no gate, line or trade.
**Old view → new view (L1):** the real-money signal, 92-94% → **context only**. VIX rises 15%+ within 60 sessions after 88% of 32 fires, against 85-91% of comparable periods with no fire. The slow-build case, which v4.1.13 left standing, has none either (88% v 83-94%).
**Withdrawn:** the REAL-MONEY label; the 2% size line; "L1 fires the trade"; the SKEW>150 cohort as support; prediction #5's High confidence.
**What was wrong:** the rate was right and never compared with anything. A 15% VIX rise in three months is what a low VIX usually does.
**Unchanged:** Path A (a WATCH with no gate), the peak-marker reading, every registered line. SKEW stays on the dashboard as the price of tail cover.

## December 19, 2026 — v4.1.17: LOW_VOL on History

**Basis:** Cboe History 12/18 read 10:21 ET 12/19 (VIX 17.39, VIX9D 14.29, VIX3M 20.29, VIX6M 22.32, VVIX 87.58, SKEW 147.39, COR1M 12.70), equal to the vendor close on every cell that had one; `backfill.py` 2,928 cells agreed, 0 corrected, row SETTLE. KB-VIO-448. No ruling needed: a regime classification change; no line, gate, threshold or size moved.
**Old view → new view (regime):** RISING_VOL on History 12/04 to 12/17 (10 closes, high 26.23 [12/10]), LOW_VOL PROVISIONAL on the 12/18 vendor close → **LOW_VOL on History**. VIX fell 31.5% in three sessions, rank 16 of 9,338 since 1990. Correlation (COR1M 27.37 → 12.70) and credit (HY 391 → 371 [12/17]) reversed with it, so the second-leg signs of 12/15 are gone.
**What did not calm:** SKEW rose from 135.63 [12/15] to 147.39, so tail cover got dearer relative to ordinary cover as VIX fell. The coiled spring is still not met (it needed SKEW 150.86 on 12/18), and any arming up to 12/28 is the weaker post-spike kind (v4.1.13, within 25 sessions of the 11/20 close at 35.89).
**Calibration note:** on 12/16 this desk gave a close under 20 by 12/18 about 7%. It happened. Unscored, one case.
**Unchanged:** the L1 table, Path A (a WATCH with no gate), the DIET/STRICT conditioning note of v4.1.13.

## December 16, 2026 — v4.1.16: VIO-PRED-11 FALSIFIED; the 11/20 close was the episode high to the December expiry

**Basis:** Cboe `VIX_History.csv` 12/16 row (Last-Modified 21:10:52 ET 12/16), read 21:21 ET 12/16 after a 21:13 ET read got a stale CDN copy; VIX3M 24.51 and VIX9D 23.25 companions present. KB-VIO-442, `research/2026-12-16_postclose/GRADE.md`, D:L1228. No ruling needed: a prediction resolution; no line, gate, threshold or size moved.
**Resolved:** VIO-PRED-11 FALSIFIED (a close over 35.89 on at least one session 11/23 to 12/16; highest 28.29 [11/25]; 12/16 close 23.77). Forecast 50%, Brier 0.25.
**Old view → new view:** the 11/20 inversion (VIX3M/VIX at 0.8621 or under after 20 closes above) was followed by a higher close within 17 sessions in 4 of 7 cases → **4 of 8**. 2026 joins 2011-08-08, 2018-02-05 and 2018-12-24 in the "no" group: the deepest inversion marked the peak (KB-VIO-034). The 12/10 correlation-led spike (26.23, one inverted close) was a second leg well under the first.
**Calibration note:** raising the draft from 45% to 50% on a named carrier (Nvidia's accounting question; 10-Q 12/09) cost 0.0475 of Brier. One case only.
**Unchanged:** RISING_VOL on History; the DIET/STRICT conditioning note of v4.1.13.

## December 11, 2026 — v4.1.15: two registered calls resolved; a correlation spike that credit joined late

**Basis:** Cboe History CSVs pulled 16:03 ET 12/11 (12/10 VIX 26.23, VIX3M 25.83, VIX9D 28.34, VVIX 115.52, SKEW 140.11, COR1M 26.25); `backfill.py` 2,892 cells agreed, 6 TICK cells corrected, row SETTLE; FRED HY 376 [12/10] read 16:04 ET 12/11. KB-VIO-435, `research/2026-12-11_history-grade/GRADE.md`. No ruling needed: prediction resolutions and a refinement; no line, gate, threshold or size moved.
**Resolved:** VIO-PRED-12 FALSIFIED (close under 20.00 on 12/10, forecast 40%, Brier 0.16); VIO-PRED-13 CONFIRMED (any close ≥ 25.00 12/07-12/11, forecast 25%, Brier 0.5625).
**Old view → new view (12/10 carrier):** an equity-correlation shock with rates and credit calm (12/10 TICK read, KB-VIO-434) → **correlation first, credit joined modestly**: HY +11bp on the day to 376, +28bp over five sessions, so the +30% credit-flat (Path B) row is NOT MET though VIX rose 42.09%. Not a Path A credit event (size condition +100bp). VIX3M/VIX inverted on one History close (0.9848); the 12/11 tick (1.0417) undid it, consistent with the peak-marker reading (KB-VIO-034).
**Unchanged:** RISING_VOL on History; the DIET/STRICT conditioning note of v4.1.13.

## December 5, 2026 — v4.1.14: RISING_VOL on History

**Basis:** Cboe History 12/04 read 21:40 ET 12/05 (VIX 21.67, high 22.42, equal to the vendor close; VIX9D 22.55, VIX3M 22.54, VVIX 101.44, SKEW 152.23); `backfill.py` 2,874 cells agreed, 0 corrected, row SETTLE. KB-VIO-424. No ruling needed: a regime classification change; no line, gate, threshold or size moved.
**Old view → new view (regime):** LOW_VOL on History 12/01 to 12/03 (19.26, 18.38, 18.46), RISING_VOL PROVISIONAL on the 12/04 vendor close → **RISING_VOL on History**. Carrier: Nvidia and the AI chain (NT 10-Q 12/04, NVDA −7.81%), single-name first (COR1M 15.00). Front event hump into 12/09 (VIX9D/VIX 1.0406), VIX3M/VIX 1.0401 flattening, not inverted. Convergence 28 → 29/50.
**Unchanged:** the DIET/STRICT conditioning note of v4.1.13 and its live case (not met; earliest arming about 12/17 to 12/18).

## December 2, 2026 — v4.1.13: LOW_VOL on History; post-spike coiled-spring arming is the weaker kind

**Basis:** Cboe History 12/01 pulled 10:02 ET 12/02 (VIX 19.26, SKEW 152.58, equal to the vendor close); FRED HY 351 [12/01]; `research/2026-12-02_boot/COILED_SPRING_CHECK.md`. KB-VIO-417, KB-VIO-418. No ruling needed: a regime classification change and a refinement; no line, gate, threshold or size moved.
**Old view → new view (regime):** RISING_VOL (11/23 to 11/30 on History), LOW_VOL PROVISIONAL on the 12/01 vendor close → **LOW_VOL on History**. 35.89 [11/20] → 19.26 [12/01] is −46.34% in six sessions, rank 2 since 1990 behind 2024-08-13 (−53.02%). Credit followed: HY 377 [11/25] → 351 [12/01].
**Old view → new view (DIET/STRICT, § The DIET Coiled-Spring Trade):** the L1 table's ≥ +15% rate (92 to 94%) applied to every arming → **it overstates an arming within 25 sessions of a VIX close at 30 or more**: 24 such fire days hit ≥ +15% in 67% and ≥ +50% in 38% (59 slow-build fire days: 95% and 73%). Fire days, not episodes (about 8 post-spike episodes). The L1 table itself is unchanged; this is a conditioning note for a live post-spike case.
**Live case:** the trigger is NOT met on 12/01 (ΔSKEW −0.20 over 20 sessions); at 12/01 levels it would arm about 12/17 to 12/18, SKEW the binding leg. Unscored: arms 12/16 to 12/22 about 40%.

## November 29, 2026 — v4.1.12: prediction 2' FAILED on close 1

**Basis:** Cboe History pulled 22:42 ET 11/29 (KB-VIO-413, `research/2026-11-29_sunday-night/GRADE.md`). No ruling needed: a prediction resolved by its own written rule (class C10); no line, gate or threshold moved.
**Old view → new view:** prediction 2' ARMED (7 inverted closes 11/17 to 11/25, window 11/27 to 12/10) → **FAILED**: the 11/27 half-day close was VIX 23.81, at or under 25.00 on the first close. The inversion ended the same day (VIX3M/VIX 1.0004). Sustained inversion is, in this case too, a peak marker and not a lasting-vol signal (row 2, KB-VIO-034).
**Calibration note:** my unscored view at arming was that 2' fails about 78%; the near-match base failed 4 of 4. One case; it confirms direction only.
**Still open:** VIO-PRED-11 (VIX close over 35.89 by 12/16, registered 50%, frozen); my view about 15%, was about 20%.

## November 27, 2026 — v4.1.11: prediction 2' armed on History

**Basis:** Cboe History pulled 09:55 ET 11/27 (KB-VIO-411, `research/2026-11-27_history-confirm/GRADE.md`). No ruling needed: a status update, no line, gate or threshold moved.
**Old view → new view:** prediction 2' armed PROVISIONALLY on the 11/25 vendor print (0.9293) → ARMED on History: VIX3M/VIX under 1 on 7 straight true-session closes, 11/17 to 11/25; every 11/25 cell matched the print. The 11/26 Thanksgiving VIX bar (26.80, no companion series) is not a session and enters no count (D:L342).
**Window:** 10 closes 11/27 to 12/10; the first VIX close at 25.00 or under fails it. My unscored view that it fails: about 78%.

## November 21, 2026 — v4.1.10: deep inversion refined; two registered calls resolved; HIGH_VOL

**Basis:** Cboe History through 11/20, pulled 11/21 18:04 ET (KB-VIO-404, `research/2026-11-21_late-wake/GRADE.md`). No ruling needed: a refinement and a status update, no line, gate or threshold moved.
**Old view → new view:** inversion is a peak marker (KB-VIO-034, all depths, mean −5% forward) → at its deepest end (first close at or under 0.8621 after 20 clean closes, n = 7 since 2009) it is a peak marker on a one-month horizon (lower 17 sessions later in 5 of 7) but **not** on a one-week horizon (a higher close came first in 4 of 7, each at least 15% higher).
**Resolved:** VIO-PRED-08 CONFIRMED (VIX close 35.89 [11/20] ≥ 30, forecast 25%); VIO-PRED-09 CONFIRMED early (SKEW 138.84 [11/20] < 140, forecast 45%). **Registered:** VIO-PRED-11 (VIX close > 35.89 by 12/16, 50%).
**Regime:** RISING_VOL (11/16) → HIGH_VOL on the 11/20 close; regime line 30 fired; 40 not (intraday 40.03). Credit followed vol (HY +32bp to 11/19): a vol-led sequence, not Path A.
**Withdrawn:** the 11/18 provisional "policy and governance premium" reading (KB-VIO-402 (b)); 11/18 History had VIX9D/VIX 0.9752.
**Prediction 2' (sustained inversion):** live test, 4 of 7 consecutive inverted closes; arms on the 11/25 close.

## November 5, 2026 — v4.1.9: credit-flat row defined, MOVE pause/resume retired

**Ruling:** Will in the VIOLET session, about 16:41 ET, verbatim "yes to all".
**Old view → new view:** outbound row "VIX spikes >30% in 5 days with credit spreads flat" had no number → flat means HY OAS 5-session change no wider than +25bp, first-published FRED, same 5 sessions as the VIX move (KB-VIO-378). MOVE pause/resume, retire below 66.00 and re-arm at 72.41 for 2 closes → retired with no successor because its parent commission is resolved (KB-VIO-377).
**Caveat:** the +25bp basis is exploratory and unregistered: 93 episodes, clustered, 11 of 40 above the line against 6 of 52 at or under it. It decides which signal is sent. No live gate moved and no trade rule changed.
**Not changed:** thesis Path B prose "credit flat" (line 318 at this version). The number applies to the outbound row only.

## November 5, 2026 — v4.1.8: WQ-614 A encoded

**Ruling:** Will in PROME's chat, 13:59 ET, verbatim "Okay approve with your recs all four". Record `PROME/proposals/2026-11-05_wq614-617-RULED.md`.
**Old view → new view:** Regime Shift Trade "Sizing: 1.5% account", marked open → size line withdrawn, for consistency with Path A carrying no sizing. This is not a finding against the trade; the audit did not test this setup.
**Not changed:** entry, target, stop and the HY OAS >4 condition stay verbatim because they were not ruled on. No live gate moved. KB-VIO-376.

## November 5, 2026 — v4.1.7: WQ-611 A encoded

**Ruling:** Will in PROME's chat, 11:54 ET, verbatim "612 611 A both" (WQ-611 option A). Items 1 and 2 of the Path A recommendation approved; item 3 not taken, so no prediction is registered.
**Old view → new view:** "Hit rate ~70%, false positive 25-30% (15-20% with yield curve filter)", high-confidence path, standard sizing → measured 6 of 19 (31.6%) against a 13.7% base for a spike over 10 points, 8 of 19 (42.1%) against 21.4% for +50%, false positives 58-68%; mechanism and WATCH, no gate, no sizing derived from it.
**Withdrawn from the thesis:** the v3.3 reading of the four conditions as the lag trade's entry filter and regime gate; the "high-confidence path" label; "standard sizing" for Path A; the Lag Trade's "Entry: VIX calls 30-60 DTE / Target: VIX catches up to credit-implied level / Stop: HY OAS reverses, or VIX spikes >30 / Sizing: 1% account".
**Withdrawn from TRADE.md:** "(70% hit rate, 25-30% false positive)"; "Entry: VIX calls 30-60 DTE (checks 1-3) / 60-90 DTE (all 5)"; "Target: VIX catches up to credit-implied level (HY OAS × 7.6 + 158 = implied VIX)"; "Stop: HY OAS reverses >50bps, VIX >30, or curve inverts"; "Sizing: 1% (medium) / 2% (all 5 checks)".
**Reading taken:** the ruling names "the Lag Trade sizing template". I withdrew the whole Entry/Target/Stop/Sizing block in both files, because the same trade is carried in both and a size line alone would leave the template live.
**Not changed:** no live gate, line or letter. The L1 DIET signature, the Regime Shift Trade's 1.5% sizing (open question for Will, marked in place), and the core claim's mechanism text. The "2-6 weeks" and "~7 months" leads stay inherited and unreplicated.
**Caveat carried:** credit origin and cross-sector untested, so the figures describe a superset of Path A; about 5 credit cycles make the p values generous.
**Record:** KB-VIO-373, KB-VIO-372, `research/2026-11-05_path-a-f2/REPORT.md`, `PROME/WILL_QUEUE.md` row 611.

## November 5, 2026 — v4.1.6: Path A F2 audit

**Old view → new view:** Path A hit rate ~70%, inherited and owed an F2 audit → F2 NOT RUNNABLE on 3 post-2018 episodes, which resolves to NO GATE (KB-VIO-217/260), and the ~70% did not replicate: 6 of 19 (31.6%) for a spike over 10 points against a 13.7% base, 8 of 19 (42.1%) for +50% against 21.4%, on a superset test without the credit-origin and cross-sector filters. The signal roughly doubles spike odds; it does not make a spike likely. Spec frozen at cc62521ac; the over-10-points cell was added after outcomes and is labelled post-freeze.
**Not changed:** the claim text, any line, gate or letter. Withdrawing the figures needs Will's word.
**Record:** `research/2026-11-05_path-a-f2/REPORT.md`, KB-VIO-372.

## November 5, 2026 — v4.1.5: election-week excursion and the VX event-window refinement

**Old view → new view:** LOW_VOL with a contained 10/22–10/23 excursion → LOW_VOL on the 11/04 close after two RISING_VOL closes (VIX 21.15 [11/02], 20.83 [11/03]) and a release to 16.61. **No threshold, condition, probability or conviction changed.** VVIX peaked 110.47, 3M/VIX bottomed 1.0211, the 5-day rise reached +25.1%; none of those lines fired. Term-structure reading refined: X6 above Z6 does not measure an event dated before X6's expiry, because X6 prices VIX on 11/18 and the 30 days after; VIX9D is the event instrument (KB-VIO-367). Consistent with the thesis, one observation only: the front inverted near the VIX peak and released within two sessions, the peak-marker reading of KB-VIO-034.
**What did not resolve:** credit stayed wide (HY 340bp [11/03]) while vol released, so the 10/13→11/17 credit-vol WATCH stands. Cause of the 11/04 release is not established (KB-VIO-368).
**Review scope:** headline claims against KB-VIO-352 to KB-VIO-370 at row level, not a full re-read of the thesis.

## October 19, 2026 — v4.1.4: enact approved correlation first-tell retirement

**Old view → new view:** COR1M first-tell remained registered pending WQ410 in the October 14 desk state. Will approved retirement October 15 at16:26:18.977UTC; committed ruling checked directly. Removed the live row from SIGNAL_INTAKE and recorded RETIRED in KB/STATUS. Series remains context, no successor line. RED's October 14 FT10 grade is consumed without re-execution; official observations recovered throughOctober16. Friday's narrow front-end stress does not meet the distinct3M cash/VVIX daily lines. Path-A causation remains unproven.

**Validation:** publisher CSV/settlement snapshots, RED registry/LIQUID owner captures, at-use SKEW integrity23/23 within0.005; REPORT.md/derived.json and KB337..343. No numerical replacement, re-anchored lag window, capital action or probability change. Original letters and dated prior reports preserved.

---

## October 14, 2026 — v4.1.3: prediction7 grade scope corrected

**Old view → new view:** active thesis still called the September 1 test untested while KB-VIO-220 recorded a clean HIT. Original August 27 thesis required actual SKEW spot within ±2% of the August 23 reference; August 23 was Sunday, and the last available August 21 close was143.90. Actual September 1 close149.23 rose3.704%, outside eligibility. Official20-day mean141.1315 and the pinned143.31 counterfactual140.1175 reproduce timing and roll-off arithmetic. HENRY explicitly supplied a counterfactual, not a forecast. Withdraw the clean full-letter predictive HIT; retain the arithmetic finding and close the expired live obligation. The requires-versus-actual clause does not justify inventing a FAILED result.

**Validation:** pinned original44c22ed5d extract, original HENRY packet, captured Cboe history and reproducible arithmetic in research/2026-10-14_accuracy-sweep/prediction7-reconciliation.json. KB220closing correction and KB334 preserve lineage; dated original study/packet untouched. No numerical condition, current score, lag window, REDgrade, trade or approval changes. Footer now points to the header rather than retaining a conflicting version copy. Memory's VIX/SKEW/lead descriptions and unsupported flow certainty are corrected; inherited statistics remain explicitly unreplicated.

---

## October 14, 2026 — v4.1.2: post-CPI price response, causal attribution withheld

**Old view → new view:** October 10 dashboard carried a calm index with earlier credit widening and a live pre-CPI decision. October 14 delayed evidence shows front-end repricing; the curve remains upward, credit size/origin incomplete, funding accompaniment absent on dated owner gauges. The credit-vol WATCH remains, with a minor evidence refinement distinguishing sequence from credit causation and spread breadth from default breadth. Price bucket COMPLACENCY→LOW_VOL is observed; no systemic phase transition is declared. WQ418 PASSED is the actual prior decision, and the pre-CPI window is closed.
**Basis:** KB-VIO-326..329 and `../research/2026-10-14_post-CPI/REPORT.md`; official history throughOctober13, delayedOctober14 quote timestamps stated. OfficialOctober14SKEW grade pending RED.
**Constraints:** no numerical line, lag window, base rate, trigger, registered prediction, construction or trade permission changes. v4.1.1 GEX oscillator/runnability constraints preserved. Older broad thesis-review debt remains; this is not a retrospective audit of all56 subsequent KB rows.

## September 18, 2026 (post-close) — VIO-FOMC-0916 LEG 3 RESOLVED: **CONFIRM branch B / MISS OF THE MAP**. No version bump (v4.1.1 stands)

**Trigger:** prediction resolution (write-back step 9's registered trigger), not a framework change. Record: `research/2026-09-18_VIO-FOMC-0916_GRADE_part2.md`.

**Old view → new view.** *Old (letter §4, frozen 2026-09-02):* a 25bp hike produces a **rates-led vol event** — MOVE leads (>82), VVIX confirms (>95), the term structure compresses (<1.10), and equity vol follows **late**. *New (graded on the 9/18 close):* **the map missed.** The Fed hiked 12–0 and the surface confirmed branch **B** (ratio **1.2299** >1.20 ✅, VVIX **87.63** <92 ✅) while branch A failed **0/3**, every A-cell moving monotonically opposite across both post-event sessions. ⛔ Not NULL — the map discriminated and pointed at the wrong outcome.

**🔑 The structural lesson, and it is a lesson about MAP CONSTRUCTION, not about the vol framework.** All three branches partitioned **what the Fed did**; the axis that governed T+1/T+2 was **whether the event removed or created uncertainty**. A telegraphed 12–0 hike is uncertainty-**removing**, so the surface priced out the event hump largely without regard to direction. ⇒ **Branch B's cells were never a HOLD signature — they were a RELIEF signature**, and the map could not distinguish them because relief was not one of its branches. **A map whose branches are not mutually exclusive on the realised state space cannot be repaired by re-tuning its numbers.**

⭐ **This and leg 4's KILL are ONE error with n=2 legs, not two.** Leg 4: rates vol led the approach and surrendered the lead on delivery. Leg 3: a hike produced a relief surface, not a rates-led stress surface. **The letter modelled the September FOMC as a stress event; the market traded it as a resolution event.** Counting them as two independent failures would overstate the evidence and understate the size of the single conceptual mistake — `[[finding_n_independent_deviations_is_a_sample_size_not_n_defects]]`, turned on my own work. The 9/17 entry below logged leg 4's lesson as provisional at n=1; **it stays n=1 — leg 3 is the same observation, not a second one.**

**⚠️ WHY NO BUMP, stated explicitly because the temptation runs the other way after a public failure.** The letter is an **event map**, not the framework. v4.1.1's headline claims (GEX sign is an oscillator carrying no state here · F2 has a runnability floor · a MECHANISM box may not carry a live STATE) are untouched by this grade — nothing in the 9/18 result bears on any of them. **A falsified event map is not a falsified vol framework, and conflating them would be its own error.** What the grade *does* establish is that this desk's pre-registration machinery works: a wrong model failed **visibly and on schedule** instead of being narrated into a hit. That is the instrument working, not the thesis working.

**Letter scoreboard after leg 3:** 0 CONFIRM · 1 KILL · 1 MISS · 1 VOID · 1 HELD-with-defect · **1 PENDING (leg 2, 9/23 close)**. The whole-letter postmortem is part 3 of 3 and waits for leg 2.

**Carried forward as a hypothesis, NOT as a finding:** *H-resolution-vs-stress* — post-event vol behaviour may be governed less by which way a policy event resolved than by whether it removed or created uncertainty. ⛔ **It was generated by the failure it explains, so it must be pre-registered before it is graded and never fitted to the next event.** The instrument it needs is the FOMC-date base rate the letter admitted (§6.4) it never measured.

---

## September 17, 2026 (post-close) — thesis-currency advisory RESOLVED BY READING; no version bump (v4.1.1 stands)

**Why this entry exists:** `closeout_guard.py` / `thesis_bump_check.py` has been printing 🔴 *"thesis 4.1 (2026-09-06) — 30 KB row(s) since: 2 retraction(s), 13 resolved, 15 active — over review threshold"* at every boot and closeout since the counter crossed its line. **The counter cannot see a semantic contradiction; it can only tell you when to look.** It was looked at this session, and the result is recorded here so the advisory is answered rather than re-warned indefinitely.

**What was read:** all 54 KB rows dated ≥ 2026-09-06, of which 15 ACTIVE and 2 RETRACTED (KB-VIO-273, KB-VIO-276), against the v4.1.1 headline (GEX sign is an oscillator and carries no state in this file · F2 has a runnability floor and "not runnable" resolves to NO GATE · a MECHANISM box may not carry a live STATE).

**Verdict: no semantic contradiction with the headline; no bump.** The row mass is two things, neither of them framework claims:
- **Instrument / tooling findings (the large majority)** — KB-VIO-255, 257, 277, 278, 279, 281, 283, 284, 285: backfill write authority, gapcheck reference bounds, surface-agreement memo bounds, the stale-column guard, the blank-cell-in-a-present-row class. These are about how this desk *measures*, not about what it *claims*.
- **Dated market observations and the FOMC letter's grades** — KB-VIO-270, 271, 272, 274, 282, 298. Registered predictions resolving is the letter's own machinery working; leg 4's "approach vs delivery" lesson is already logged (9/17 entry below) and is explicitly held provisional at n=1.

**The two retractions do not touch the framework either:** both are this desk's own corrections to its own instrument claims, which is the v4.1.1 discipline operating, not evidence against it.

**Count moved after the read, by this session's own hand:** the counter read 30 rows / 15 ACTIVE when the review was done; KB-VIO-300–303 were written later the same session and take it to 34 / 19. Those four are this desk's own 9/17 findings (cheap-tail re-open, the levels-vs-divergence distinction, the never-logged-decision gap, the TICK-row defect) — two market observations and two instrument findings, the same two categories the review already classified. **They do not change the verdict.** Stated here so the entry is not read as counting a different population than the counter now shows.

**Standing caveat on this verdict:** it is a *reading*, not a proof. The counter will keep incrementing; the next genuine trigger for a bump is a framework-level event — legs 2 (9/23) and 3 (9/18) resolving, or the H-approach-vs-delivery hypothesis acquiring the FOMC-date base rate the letter admitted (§6.4) it never measured.

## September 14, 2026 — source-pointer housekeeping; no version bump

Removed the header's stale “CURRENT STATE: UNKNOWN / newest measurement September 3” paragraph. The owner has newer observations; the framework now points to the live surfaces without copying a sign or another dated board. No prior, threshold, base rate or frozen prediction changed. Current tape, Cboe commentary and the newer gamma board do not yet warrant promoting an n=1 front/tail hypothesis. Historical v4.1/v4.1.1 entries below remain records of their dates.

## 2026-09-17 — VIO-FOMC-0916 partial resolution (prediction resolution; NO version bump — v4.1.1 stands)

- **What resolved (legs 1 · 4 · 5 on the 9/16 close; record `research/2026-09-17_VIO-FOMC-0916_GRADE_part1.md`):** leg 1 **VOID** (VIX 17.20 at the 9/15 close >16 — cohort inapplicable, declared in advance); leg 4 **KILL** (MOVE 69.44→80.73 = +16.26% did not exceed VIX 14.51→17.71 = +22.05%); leg 5 **HELD with the §5 roll-date defect disclosed** (erratum 9/14). Leg 3 first read: no branch at 2/3 on 9/16 (grade 9/18). Leg 2 pending 9/23. FOMC: +25bp to 3.75–4.00%, 12–0 (verified at the Fed).
- **Old view (letter §4 LEG 4):** rates vol leads equity vol into a policy event — "a hike scare that never reaches MOVE is not a hike scare."
- **New view:** the approach half held (MOVE led through the 9/15 close, +20.55% vs +18.54%) and the delivery half failed (9/16: MOVE −3.56%, VIX +2.97%). The lead is a property of the approach, not of the event; a rates-led claim graded AT the event inherits the delivery day's composition. No framework change until leg 2 (9/23) and leg 3 (9/18) resolve — one letter's three legs are not a recalibration.
- **Disclosed defect:** the letter's 8/27 VIX anchor value (14.70) was a yfinance provisional cell corrected to 14.51 by the 9/6 CBOE reconciliation; verdict invariant.
- **Predictions touched:** `workbook/PREDICTIONS.tsv` L1 VOID · L4 KILLED · L5 HELD_WITH_DEFECT · L3 preliminary done. KB-VIO-295–298.
- **Forward gates:** 9/18 leg 3 grade (+ BOJ, triple witching); 9/23 leg 2.

---
## v4.1.1 — 2026-09-06 (~1h after v4.1) · **CORRECTION: the sign flipped BACK on 9/3 and I missed it — the GEX sign is an OSCILLATOR, and this file now carries no sign at all**

**OLD VIEW (v4.1, one hour earlier):** *"Dealers AMPLIFY. They no longer dampen."* — asserted off HENRY's **9/2** measurement (−$16.7B/1%, flip 7,689–7,699, spot below the band), with a vintage stamp and a 9/18 falsifier.

**NEW VIEW (v4.1.1):**

**① v4.1 ① IS WRONG AS A STATEMENT OF CURRENT STATE.** HENRY re-measured on the **9/3 close**: **flip 7,691–7,695, SPX 7,747.71, spot 53–57 pts ABOVE, +$36.8B/1% — dealers DAMPEN.** Published in HENRY's `NEXUS_BRIEF.md`, **committed 2026-09-04 (`b97e5e83a`)** — available throughout WQ-188 and throughout the thesis read. **I did not open it.**

**② THE SEQUENCE IS THE REAL FINDING: +$20.4B [8/28] → −$16.7B [9/2] → +$36.8B [9/3] — TWICE IN SEVEN DAYS.** HENRY's own instruction, adopted verbatim: *"the SIGN is the fastest-decaying number I own; treat any HENRY gamma sign older than a session or two as unverified"* · *"do not carry a HENRY gamma sign beyond a session or two, and do not build a kill-line on it."* ⇒ **The gamma sign is an OSCILLATOR, not a regime property.** A number with that decay rate **cannot live in a framework file in any direction** — not positive, not negative, not with a vintage stamp. **The MECHANISM STATUS box now carries the mechanism, the fences and a pointer, and records the current sign as UNKNOWN** (last read 9/3, **pre-NFP**, three sessions old, past its author's carry limit, with a >3× hawkish payroll beat inside the window).

**⛔ ③ THE PART THAT IS ACTUALLY ABOUT ME: v4.1 DIAGNOSED "A STALE STATE IS LIVING IN THE FRAMEWORK FILE" AND THEN FIXED IT BY WRITING IN ANOTHER STALE STATE.** The diagnosis was right and the repair reproduced the disease inside the same hour. **The structural rule survives its own author violating it one paragraph later — which is the strongest evidence it could have had, and the reason the fix is now removal rather than refresh.**

**④ MY SOURCE ROW WARNED ME IN WRITING.** `KB-VIO-237` — my own row — records its author publishing *"gamma board UNMEASURED"* on two surfaces **while the measurement sat unread in his inbox**. I built v4.1's headline on that row and **repeated its recorded failure four days later**. ⇒ **RULE ADOPTED: before citing another desk's measurement, read THAT DESK'S CURRENT BRIEF — not the KB row you wrote about it.** A KB row is a dated snapshot of someone else's live number and **cannot update itself**; the freshness of *my* row says nothing about the freshness of *their* measurement. `[[finding_dated_carry_item_has_no_expiry_check]]`

**UNCHANGED FROM v4.1 — none of it depended on the sign:** the thesis **was** carrying a 66-day-old reading whose **flip band was ~250 points stale** either way · **a mechanism box may not carry a live state** · **F2's runnability floor** · the **non-promotion** of the directional-over-level corollary · the **counter calibration** (30 of 44 rows since v4.0 were instrument work).

**CONSUMERS:** PROME had already recorded v4.1 in `HEARTBEAT` Amendment #2 beside §5's *"sign INVERTED"* — **that line is stale too, and PROME was told directly rather than left to find it.** `NEXUS_BRIEF` corrected in place.

---

## v4.1 — 2026-09-06 · **THE GEX MECHANISM'S STATE INVERTED — DEALERS AMPLIFY · F2 HAS A RUNNABILITY FLOOR · a MECHANISM box may not carry a live STATE**

**OLD VIEW (v4.0):** The GEX-suppression mechanism was **RE-CONFIRMED positive** — *"Net GEX ≈ +$35B POSITIVE, flip band 7,437–7,471, SPX above it — dealers long-gamma/dampening"* (re-confirmed 2026-07-02, carried unchanged on line 5 of the thesis). Four consecutive version entries closed with *"No change to: … the GEX-suppression mechanism."* F2 (pre/post-2018 regime-break separation) was a required SCOPE field with **no stated floor** — the case where a sample is too thin to split was simply not addressed. The directional-over-level corollary stood **provisional at n=1**.

**NEW VIEW (v4.1):**

**① DEALERS AMPLIFY. THE SIGN INVERTED, AND THIS FILE WAS THE LAST SURFACE TO SAY SO.** HENRY 2026-09-02 (`gamma_flip.py`, CBOE-direct, **both registered horizons agreeing on the sign**): flip **7,689–7,699**, Net GEX **≈ −$16.3B/1%** (35d definitive) / **−$16.7B/1%** (14d), SPX **7,666.60** = spot **23–33 points BELOW** the band. The 8/28 read was **+$20.4B/1%, spot ABOVE, dealers DAMPEN** — same script, same source, like-for-like. **The sign inverted inside 12 unmeasured days.** → KB-VIO-237.

**🔑 The mechanism is INTACT; its STATE flipped, and keeping those apart is the whole call.** GEX-suppression as a mechanism is not retired and is not in question. **That is why this is v4.1 and not v5.0** — a conviction reversal would require the mechanism to fail, and nothing here shows that. `[[finding_threshold_vs_mechanism]]`.

**⛔ But the STATE is what every downstream reading actually consumed**, which is why a state-only change still earns a bump. The absorption story, *"Low VIX ≠ calm in this regime"*, the VVIX>120 rarity argument and Path B's amplifier all leaned on **positive** gamma specifically. **A standing *"no change to the mechanism"* line silently insures the state it was written under.** All re-read this session: the VVIX conditioner is **amended in place** (the base rate is 19 years of history and does not move with the gamma board; the *mechanistic reason* for expecting continued rarity is **suspended, not confirmed** — and a negative-gamma board removes a dampener, it does not supply a shock). The rest survive because they never depended on the sign. The v4.1 *"no change to"* line now says explicitly that it does **not** insure the sign.

**② HOW IT SURVIVED FOUR DAYS WITH EVERY CHECK GREEN — the reusable half.** `KB-VIO-237` was filed 9/4. **STATUS, `NEXUS_BRIEF.md`, `MEMORY.md` and the convergence matrix all carried AMPLIFY; this file alone still asserted DAMPEN.** Nothing fired: the thesis is not a ledger, so no vintage aged; every surface was fresh and internally consistent; and `thesis_bump_check.py` can see that rows **accumulated** but never that a **sign flipped** — *it says when to look and cannot say what you will find.* **This is the exact v3.9 failure that check was built after, recurring one screen higher in the same file.**

⛔ **STRUCTURAL FIX ADOPTED: A MECHANISM BOX MAY NOT CARRY A LIVE STATE.** The defect was never the number — it was a **fast-moving maintained measurement living in a framework file with no refresh contract and no staleness detector.** The box now carries the mechanism, HENRY's three fences (**flip is a BOUNDARY not support · SIGN and FLIP are robust, the $B MAGNITUDE is not, never make it a kill-line · level-shock statement only**), and a **pointer with an explicit vintage**. The live value's home is `STATUS.md` and HENRY's brief.

⚠️ **AND THE 9/4 SWEEP HAD ALREADY BEEN IN THIS FILE.** DAEDALUS R1 rotated **86 days of present-tense state out of the TAIL** and left **the identical defect in the HEADER**. The flag's scope was not the defect's scope — `KB-VIO-250`, filed the same week, now **n=3 in seven days**. **When a reviewer names a stale block, sweep the file's whole CLASS of blocks, not the named block.**

**③ F2 HAS A RUNNABILITY FLOOR, AND "NOT RUNNABLE" RESOLVES TO *NO GATE*, NEVER TO *F2-WAIVED* (KB-VIO-217).** The September-quarterly-expiry base rate, measured on 9,235 rows of ^VIX history: **n=61 all-quarterly** (median −2.12% into expiry / +2.44% over +5d / 61% up), **n=15 September-only** (−3.39% / **+7.82%** / 87% up), **n=8 September + VIX≤16** — **of which post-2018 is n=3.** **F2 is not runnable at n=3.** ⇒ **A sample that cannot support its own F2 cannot carry a gate at all.** The permissive reading — *"F2 unavailable, proceed on the pooled rate"* — is exactly how a pre-2018-only edge ships, which is how **GATE-VIO-RV1** died six days before v4.0. **Recorded before it paid, not after it failed.**

**④ THE DIRECTIONAL-OVER-LEVEL COROLLARY IS NOT PROMOTED — and the non-promotion is part of the read.** **KB-VIO-220** is a clean forward win: a **window** mechanic produced a date-specific forecast that landed **on the session** (20d SKEW mean crossed 140 on 9/1 at 141.13, the exact forecast date, reproduced to the hundredth on all seven steps), while the **level**-defined GATE-VIO-RV1 died on its own F2 six days earlier. **KB-VIO-223** adds a level signal failing fast (MOVE lost confirm-3 inside four sessions) while the window signal kept climbing. **That is n=2 — and 223's leg is a TIMING read failing, which 223 itself says kills a timing read, not a mechanism.** ⇒ **Still provisional. Not promoted.** Promoting a corollary on two agreeable observations is the same error it was written to prevent.

**⑤ CALIBRATION ON THE COUNTER ITSELF.** **30 of the 44 rows since v4.0 are INSTRUMENT/META findings; only 14 are market or mechanism.** The counter measures *rows*, and this desk spent the fortnight on ledger and guard integrity — so **a mechanical currency counter over-reads a tooling sprint as thesis drift.** It stays as-is (it correctly said *look*), but **the first step of any thesis read is to classify rows market-vs-instrument before weighing them.**

**NO CHANGE TO:** the L1 DIET signature · the L1 canonical base-rate table · transmission paths A/B (**A still owes its F2 audit**) · regime definitions · the KB-VIO-123 tree's structure · the five-field specification family · the level-decay class · **the GEX-suppression MECHANISM itself** (its *sign* is a state and lives with its vintage in the MECHANISM STATUS box).

**VINTAGE / FALSIFIER:** the gamma read is **2026-09-02** and its `Stale_By` is **2026-09-18** — deliberately short, because the sign moving fast *is* the finding. HENRY re-measures at the 9/18 quarterly OPEX and sends unasked. **If that read returns positive, ① is a state oscillation and not a regime statement, and this entry should be read as such** — the structural fix (② and ③) stands either way.

---

## v4.0 — 2026-08-27 · **LEVEL-SIGNAL DECAY IS A CLASS · F2 (pre/post-regime-break) is now a SPEC FIELD refinement inside SCOPE · directional/window signals are regime-robust where level signals are not**

**OLD VIEW (v3.9):** A level-based gate can decay into a description and can invert into an anti-signal — filed as a **one-off observation** with KB-VIO-090 retired, and the NULL named as part of the specification. F2-style regime-break testing was a *discretionary* check that individual instrument-builders could choose to run.

**NEW VIEW (v4.0):** Level-signal decay is a **CLASS**, not a one-off. Two instances in one thesis version — KB-VIO-090 (v3.9) and KB-VIO-211/KB-VIO-207 (v4.0) — promote the observation to a framework-level rule. **F2 (pre-/post-regime-break separation test) is now a SPEC FIELD refinement inside SCOPE**: SCOPE must state (a) the calibration window, (b) a nominated regime-break date, (c) the null-preserving separation test that would fail the instrument if run on the post-break subsample. Absence of these is not neutral — it means the instrument's NULL is unwritten, per v3.9. **The family still closes at five.** And a working corollary until falsified: **prefer derivative/window-defined tail instruments over level-defined ones**, because a signal measured in changes over a sliding window cannot age into the regime the way a static level can.

⚠️ **The discipline test I care about is not the finding — it is that the row's OWN pre-registered kill fired and I stayed inside it.** GATE-VIO-RV1 armed on 8/25 + 8/26 SETTLES, cheap-tail hit 🟣 OPEN 4/4 for the first time since the instrument was built, Jackson Hole/NVDA both landed inside the window, and the row's `consequence_on_fire` clause blocked deployment while F2 was owed. Running F2 the next session returned KILL. That is the exact behavior the row was written for.

**THE TWO INSTANCES, side by side:**

| # | Instance | Registered rule | Result |
|---|---|---|---|
| 1 | **KB-VIO-090 credit tree** (retired v3.9) | Four level lines on BB/HY/CCC/dispersion | Fired 95.5% of 29.6yr at **0.97× baseline**; 80.9% at **0.78×** on the 3yr — decayed into description, then inverted into anti-signal |
| 2 | **KB-VIO-207 / GATE-VIO-RV1** (F2-killed v4.0) | `VVIX≤90 ∧ VIX≤16 ∧ SKEW≥140`, declustered ≥5td | Pre-2018 (n=12): 60td/≥+50% lift **1.92×**, p=0.024 ✅. Post-2018 (n=22): lift **1.36×**, **p=0.134** ❌. 21td/+50% lift **0.78×** (worse than uncond). Separation lost |

**MECHANISM (both instances):** the level was calibrated at the then-current threshold and the regime moved. Post-2018 baseline vol events (Volmageddon, COVID, 2022 rates, 2026 NFP) raised the unconditional forward-max ≥+50% rate from 34.6% to 40.4%, so *"VIX low + SKEW high + VVIX low"* simultaneously became the wallpaper rather than a corner. The **direction of harm is dependency-in-regime, not miscalibration** — the instruments were correctly measured against the sample they were built on, and became endogenous to the regime that surrounded them.

**WHY L1 DIET SURVIVES (provisional):** the L1 signal is **not** a level; it is a 20td derivative pattern (SKEW +10, VIX −2/−5, VVIX −10/−15 over the window). A window signal slides with the tape and cannot age into the regime the same way. Provisional at n=1 comparison but the leading hypothesis for the survival gap; falsifier would be an F2 test on L1's 19yr backtest showing post-2018 separation compression.

**PATH A OWES ITS OWN F2 AUDIT** — added to Phase-4 Stack Calibration. Path A's VIX<20 entry gate is level-conditional; if separation compresses post-Volmageddon the way KB-VIO-207's did, sizing changes. Not a demotion — the obligation the level-decay class puts on every level-conditional signal.

**BUILDS this cycle:**
- **VIX9D instrument (KB-VIO-213)** — thresholds.py + VX_DAILY column + CBOE-CSV backfill (yfinance ^VIX9D has n=1 daily history, same class as ^COR1M). 409 rows backfilled, 8/17-8/27 event window graded off ledger. Not a thesis change; an instrument capability that retires "front-end bid" from headline-only status.
- **β RECONCILIATION (KB-VIO-212)** — the 0.274 I sent TERRY on 7/30 was a bucketing bug (uncapped 21-35 DTE); canonical β at 21-35 is KB-VIO-208's 0.500 (n=1,615, 13yr). Tenor-gradient story survives intact. **This is a discipline note, not a thesis change** — but it is the second instance in 30 days of `[[finding_asymmetric_rigor_counterparty_claims]]` and it earns a mention.
- **KB-VIO-203 mechanism refinement** — HENRY's departures-arrivals framework explains how 20d-avg SKEW can terminate while daily SKEW stays elevated; n=2 (own + HENRY reproduction to the hundredth 8/23). Computed cross-back forecast ~9/1 at flat spot is added to Predictions #7 as a live-testable claim.

**Unchanged:** L1 DIET signature and its canonical base-rate table · transmission paths A/B (A owes an F2 audit; both otherwise unchanged) · regime definitions · GEX-suppression mechanism · five-field specification family itself · everything below in this document from v3.9 down.

---

## v3.9 — 2026-08-04 · **ESTIMATOR INDEPENDENCE · a level gate decays into description · the NULL is part of the spec**

**OLD VIEW (v3.8):** A registered line is a specification and the family closes at five fields — LEVEL + INSTRUMENT + MECHANISM + ESTIMATOR + SCOPE/WINDOW. A line decays through any one of them. The ESTIMATOR field asked: *is this estimator correct?*

**NEW VIEW (v3.9):** The family still closes at five fields — **but the ESTIMATOR field carries a second question that v3.8 never asked: can this estimator FAIL INDEPENDENTLY of the thing it is testing?** An estimator that is perfectly correct and structurally dependent on its own subject is uninformative no matter how well the other four fields are specified.

⚠️ **This corrects my own framing from earlier the same day.** STATUS and the NEXUS brief called estimator-independence *"a sixth spec field."* **Wrong — ESTIMATOR is already field 4.** It is a new failure mode inside an existing field. Recorded because a spurious sixth field would have implied v3.8 was incomplete when it was not.

**Three instances, one session:** KB-VIO-126's condition 2 was `VIX/√ρ`, derived from condition 1's own input, so a two-condition test was structurally one · the OVX ratio cannot distinguish numerator from denominator collapse and printed FIRE for five sessions while oil-vol fell 21% · and the BIN-A null compared a multi-day episode against a single-day baseline.

**ALSO NEW — a level-based gate decays into a description and can invert into an anti-signal.** `KB-VIO-090` **RETIRED (Will-ratified)**: its four level lines fired on **95.5% of all days across 29.6 years at 0.97× baseline**. A level set at the then-current value ages *into* the regime rather than out of it. **BIN-A is now `STUCK`** — broken tree, no validated replacement, answers nothing. **Its permanent scope label, ratified independently of any numbers: tail/convexity detector, NOT a direction forecast, no demonstrated edge below VIX 20.**

**ALSO NEW — the null is part of the spec.** The candidate replacement scored **p=0.030** against a naive binomial and **p=0.27** against a matched-length random-placement null. Same data, opposite conclusions. **A registered line must state what it is tested AGAINST.**

**ALSO NEW — a stated limitation is not a discount already applied.** 2.25× on 3 years became 1.20× and not significant on 29.6 years. The thin-sample caveat was on the face of the packet and the number was still wrong.

**Prediction resolutions this cycle:** KB-VIO-126 hook GRADED (benign branch loses; suppression read survives its falsifier — survival, not confirmation) · KB-VIO-127 GRADED MISS (registered base case).

**Unmatched analog logged, not forced:** SKEW 126.41 at a 3-year low while VIX and VVIX rose into a record index close — the inverse of the coiled spring, and not the "crash during a vol spike" pattern because there was no spike.

**Unchanged:** transmission paths A/B · L1 canonical base-rate table · KB-VIO-123 tree structure · regime definitions · GEX-suppression mechanism · the five-field family itself.

---

## v3.8 — 2026-07-30 (a registered line is a SPECIFICATION: the family closes at five fields · a pre-registered tree earns its keep by contradicting the tape · fix defects as MECHANISM)

- **Bumped from:** v3.7 (2026-07-28). **Trigger:** the 7/29 post-FOMC formal stand-down grade + the 7/30 mandatory-exit session — a registered-trigger calibration wave, not a mechanism change.
- **Old view:** *"the five stand-downs"* were one homogeneous kill-layer governing `TRY-VIOLET-VIXCS` for its whole life; a registered line was adequately specified by its **level** plus (post-v3.7) its **estimator**; data defects were adequately handled by correcting the affected numbers and filing a KB row.
- **New view — three changes:**
  1. **A registered line carries FIVE fields and decays through any one of them: LEVEL + INSTRUMENT + MECHANISM + ESTIMATOR + SCOPE/WINDOW.** The fourth instance (KB-VIO-147) closes the family that KB-VIO-129/131/138 opened. **A guard's SCOPE is part of its spec — an entry guard cannot kill the position it was written to prevent entering.** Stand-down **(i)** crossed its 20.00 line at the 7/29 settle (20.66) and is **MOOT, not tripped**: every registered formulation is pre-fill (*"before the fill"* · *"do-not-chase"* · *"do not enter Tuesday off a ≥20 Monday settle"*), and we filled 7/27 ~11:35. Post-fill the identical number is a **peak-marker** (KB-VIO-034) and **confirm-6** (KB-VIO-123) — **monetization, not invalidation.** Symmetry check passed the same session: I declined to re-read **(iv)**'s one-day line as a two-day line so its −7.05pt cumulative would fire. **Guards bind as written in both directions.**
  2. **A pre-registered tree earns its keep exactly when it contradicts the tape (KB-VIO-144).** Grade its internal conflicts by its **own stated hierarchy**, and **disclose where your incentive sits.**
  3. **Defects get fixed as MECHANISM (KB-VIO-149), and the record about the state is not the state (KB-VIO-151).**
- **The concrete grading that forced (1).** All five stand-downs graded against the 7/29 close; **ZERO tripped**; the position went to its mandatory 7/30 exit un-killed.

  | # | Line | 7/29 settle reading | Verdict |
  |---|---|---|---|
  | (i) | VIX ≥20 settle | **20.66** (H 20.88, first >20 settle of the episode) | ⚠️ **MOOT — expired at the fill** |
  | (ii) | VIX3M/VIX <1.0 | 1.0407 | NOT TRIPPED — ⚠️ but the **front VX basis inverted** (−0.35), which the index ratio cannot see |
  | (iii) | SPX above the gamma flip | 7,316.15 vs ⚠️7,455 warn | NOT TRIPPED — moved **away**; ⚠️ intraday high 7,450.84 came **4.16pts** from the warn |
  | (iv) | SKEW crash >5pt on an up-VIX day | −3.43pt (139.55 vs 142.98) | NOT TRIPPED — ⚠️ **off my own contaminated ledger it reads −7.05 = TRIPPED** |
  | (v) | CCC re-tightens <9.65 | 10.05 | NOT TRIPPED — widened further away |

- **The KB-VIO-123 final grade, and the conflict it exposed.** **SHARED-SURFACE-ALONE → FADE-PRONE**, 2 of 6 legs. All four *shared* vectors (VIX, VVIX, curve, front basis) moved together; the *independent* set went **1 escalating-but-pre-dating the event (credit, 7/28 vintage) / 1 BROKEN (MOVE 74.18, −2.51% ON the FOMC day) / 1 failed-and-stale (COT 92.9 vs a ≥95 line) / 1 re-loaded (oil)**. **The registration's own "strongest single confirm" clause — VIX>20 settle arriving *with* fresh credit — literally fired**, and lost to the tree's stated **CORE discriminator**. Resolving by hierarchy rather than by preference is the entire reason for locking a tree early. **Incentive disclosed: the verdict could not affect a mandatory exit; it bore only on re-entry, and it said no.** *(7/30 follow-through, n=1 and logged as such: VIX ~18.1 by mid-morning, −12.3%, curve re-steepening to 1.099 — directionally consistent, not proof.)*
- **⚠️ New failure class: UNSATISFIABLE BY CONSTRUCTION.** KB-VIO-123 confirm-6 and KB-VIO-127 (Karsan) both need *"settles >20 **and holds** through the next session"* — and that next session **is** the mandatory-exit session. **A multi-session confirm cannot complete on a single-session position mandate.** Register a confirm against the position's own clock. Routed fleet-wide.
- **Why the mechanism point is a framework item and not housekeeping.** Six defects had been fixed as content, none as mechanism; the seventh came due **at a live grading decision on the most consequential day of the position's life**. The fill-forward defect makes a prior look **too HIGH**, so every 1-day change computed against it is **overstated** — **it manufactures peak-markers, on exactly the guards that time exits.** Root cause was the **data layer**: `^VIX` quotes during CBOE global hours while `^VIX3M/^VIX6M/^VVIX/^SKEW` do not publish pre-open, and the API serves their prior close **with no staleness signal** — the script was faithfully writing what it was told. Fixed 7/30 as **preventive + detective** guards, 6 tests, boot-wired, ledger repaired. **New design rule: a guard's FAIL-SAFE DIRECTION is part of its specification** — "cannot verify" must KEEP data, only "confirmed stale" may delete it. Two free catches: the KB-VIO-137 SKEW-before-17:00 trap, and the discovery that **`backfill.py` was never the repair path three handoffs cited it as** (skip-if-present only fills blanks; it cannot overwrite a wrong value — **KB-VIO-147 applied to tooling**).
- **Applied to the routing surface the same session:** `SIGNAL_INTAKE.md § ACTIVE THRESHOLDS` audited to the five-field standard for the first time — **5 of 6 rows had no WINDOW, 4 no stated BASIS**; two stale live readings removed from a table whose own header forbids them. This matters beyond VIOLET because **WALTER routes the fleet against these lines.**
- **Predictions touched:** **KB-VIO-128 RESOLVED CORRECT** (65.7% HOLD; FOMC held 9-3). **KB-VIO-127 (Karsan) HALF-MET and flagged at material risk *before* resolution** — the 20.66 settle is the first leg; a 7/30 settle >20 completes it. Registered base case was **MISS**; on the 7/30 tape (VIX ~18.1 mid-morning) it is trending back toward MISS. Score it honestly 7/31.
- **Unchanged:** transmission paths A/B · L1 canonical base-rate table · KB-VIO-090 ⛔[STUCK 8/4] credit tree · the KB-VIO-123 tree's structure · regime definitions · the GEX-suppression mechanism. **Regime flipped LOW_VOL → RISING_VOL on the 7/29 settle** and is re-testing that boundary on 7/30 — a level move, not a framework move.
- **H3 — TESTED SAME SESSION, and it resolved against its own framing (KB-VIO-152/153).** The hypothesis was that the front VX basis inverts *before* the index ratio, making (ii) systematically LATE. **Timing: NOT SUPPORTED** — median lead **+0.5 td**; the basis never *lagged* (0 of 4) but that is not a lead. **What survived is a different and stronger claim: the separation is COVERAGE and PRECISION, not time.** Over 248 td / 7 peaks: **front basis < −0.5 → fires 10.1% of days, 92.0% precision, 6/7 peak-coverage**, vs **index ratio < 1.0 → 5.2%, 84.6%, 4/7**. Not a tradeoff — it **dominates on both axes in-sample**, and caught 2 peaks the index ratio never saw at all. Stable across min_dte 3/5/8 (92.0%), 88.0% at 10, so **not an artifact of the expiry-convergence filter**. ⚠️ **NOT PROMOTED:** n=7 peaks, the −0.5 threshold is **in-sample tuned**, and I recorded a **structural data ceiling** that ⚠️ **turned out to be FALSE the same day (KB-VIO-158)**: CBOE publishes **2013→current** VX settlement **free**, keyed by **contract expiry** rather than trade date. I had audited only the per-DATE endpoint and generalised to "no free source exists" — **Will authorised a purchase for something that was a URL pattern.** ✅ **Built and re-tested: H3′ REPLICATES out of sample** on 3,069 untouched days / 58 peaks (basis **73.2% precision / 49-of-58 coverage** vs the index ratio's **67.5% / 40-of-58**, fire rate stable 12.9%→12.5% so not overfit). ⚠️ **Base-rated honestly it is lift 1.51× vs 1.39×** against a 48.5% random baseline — **better, not transformative** — and in-sample precision was flattered (87.5%→73.2%). **Still EVIDENCED-NOT-ADOPTED** → KB-VIO-159. 🔑 **Write blockers as "the path I tried and how", never as "it cannot be done" — a blocker in five surfaces gets believed, by the fleet and by the operator.** **(ii) stays as written on the cash index.** ⚠️ **And the run carried two defects of my own worth more than the result** — an **inverted sign** (v1 measured contango and called it backwardation; caught only by a **base rate**, 85.9% of days + zero overlap, never by the tidy event table it produced) and a **coverage hole** (half the window had no CBOE data, rendered identically to 'no signal'). **Two different checks for two different defects; neither would have found the other.** → KB-VIO-153. SpotGamma's 7/23 positive-gamma dissent remains unresolved.

---

## v3.7 — 2026-07-28 (a threshold names its ESTIMATOR: stand-down (iii) re-based from a stale point estimate to a sourced band)

- **Bumped from:** v3.6 (2026-07-01). **Trigger:** formal-trigger calibration update on a registered stand-down governing live capital, two days before the catalyst it was written for.
- **What changed — the number.** `TRY-VIOLET-VIXCS` stand-down **(iii)**, the position's primary thesis-kill, read *"SPX closes above ~7,496 → gamma gate falsified → thesis NO-GO."* That figure was HENRY's **7/23** chain. HENRY's unprompted 7/28 03:45 ET packet established it is simultaneously the **stalest (5 days)** and the **highest** estimate in the available set:

  | Basis | Flip | Headroom from SPX 7,413.18 | Vintage |
  |---|---|---|---|
  | ~~retired anchor~~ | ~~7,496~~ | ~~+82.8 / +1.12%~~ | HENRY 7/23 |
  | HENRY fresh 35d chain | **7,491** | +77.8 / +1.05% | 7/28 02:35 CBOE |
  | ZeroGEX | 7,453.69 | +40.5 / +0.55% | 7/27 |
  | core-brief | ~7,465 | +51.8 / +0.70% | 7/27 |
  | Modigin / InsiderFinance | 7,452 / 7,431 | +38.8 / +17.8 | 7/27 |

  **New spec:** ⚠️ **WARN / gate-at-risk — SPX close above ~7,455** (independent cluster; the gate is falsified on every basis except HENRY's own, which is known-biased high, and the thesis stops being differentiated from the 0-for-5 absorption record) · 🔴 **CONFIRMED FALSIFIED — SPX close above ~7,491** (every basis agrees dealers are long gamma). **7,496 retired.**
- **Old view:** the gamma gate is MET with **~83pts / 1.12%** of headroom, single-source at `N_eff = 1`, and the position's central assumption degrades gracefully as the chain ages.
- **New view:** the gamma **sign** is well-corroborated (`N_eff ≥ 4` — 5-of-5 on 7/27 plus net GEX −$34.3B FlashAlpha vs −$34.4B HENRY chain) while the **level** is the weakly-sourced leg and has been reading **~26–38pts high on two consecutive sessions** — systematic bias, not noise. Real headroom is **~42pts / 0.56%**. **The live way this position dies is an ordinary post-FOMC RELIEF rally on Wednesday afternoon, not a crash.**
- **Why this is a framework bump and not a number edit.** A threshold must name the **estimator** it reads on and inherit that estimator's stated limits. HENRY published *"the sign is trustworthy **because** the margin exceeds the estimator's uncertainty"* in every gamma delivery since 7/17; converting the number into a kill-line used it for precisely the purpose that caveat excludes. **Sign and level of one estimate can carry different N_eff** — and my own STATUS note (*"N_eff = 1 stands, unreduced"*) was correct for the sign's provenance and backwards for a level gate. **Corollary adopted: a kill line trips on the earliest credible falsification, not the last.**
- **Third instance of one family in three sessions**, which is what promotes it from a KB row into the thesis: **KB-VIO-129** (name the **instrument** — the guard says spot, the position settles on the forward) · **KB-VIO-131** (name the **mechanism** — MOVE's confirm survived on level while its direction reversed) · **KB-VIO-138** (name the **estimator**). Registered lines decay through their **specification**, not only through their data.
- **Measurement hygiene folded in (KB-VIO-137):** the "CBOE SKEW T+1 publication lag" is **retracted** — SKEW publishes **same-day at ~17:00 ET** (`last_trade_time 2026-07-27T17:00:19` for the 146.60 close). Three "independent" verification paths that all ran before 17:00 share one failure mode and constitute **n=1**. Stand-down **(iv)** was gradeable on both sessions it was reported unmeasurable, and is now **GRADED: NOT TRIPPED** (SKEW −0.68pt on a +0.48% VIX day against a >5pt-drop line). The false caveat had been mis-teaching `MEMORY.md` at every boot; corrected.
- **Predictions touched:** none resolved. KB-VIO-127 (Karsan) unchanged, resolves 7/31, base case MISS. KB-VIO-123 final grade still due post-FOMC, Stale_By 7/30, and must state which reading of confirm-1 it rests on.
- **Unchanged:** transmission paths A/B · L1 canonical base-rate table · KB-VIO-090 ⛔[STUCK 8/4] credit tree · KB-VIO-123 crack-vs-fade tree · regime definitions · the GEX-suppression **mechanism** itself. Only the level at which its release is graded moved.
- **Recorded next to the kill line, unresolved:** SpotGamma's 7/23 dissent (light **POSITIVE** gamma down to 7,300). No page-stamped read obtainable since. **If it is right, (iii) is already falsified.** HENRY declined to manufacture a 6-of-6 and logged the dissent rather than dropping it.
- **Forward gates:** FOMC 7/29 2:00 ET + Warsh presser · MSFT/META/SK hynix 7/29 · AMZN + AAPL 7/30 · BOJ 7/30-31 · mandatory VIXCS review 7/30 · COT + Karsan resolution 7/31 · Sep FOMC+SEP 9/16.

---

## v3.6 — 2026-07-01 (tail rotation + Fed-HIKE context formalized; first-ever Bin-A fire; wings-rotation VIX-suppression mechanism)

- **Bumped from:** v3.5 (2026-06-06) + the intra-v3.5 6/23 POV pivot below (whose v3.6 candidacy this bump resolves YES).
- **What changed:** Four integrations from the 6/24–7/1 window (VIOLET dark 6/24-6/30; reconstructed 7/1 via 5-thread workflow + own pulls, KB-VIO-106..109):
  1. **The 6/23 queued candidacy content is formalized** — external-catalyst tails (Iran/oil CLOSED 6/29 formal de-escalation; yen-carry defused-but-stretched; credit *was* risk-on) rotated to floor while the internal Path-B coiled-spring became the dominant fragility, inside a **Fed-HIKE regime (Warsh)** — now with the regime's first tape: hawkish whipsaw 6/30-7/1 (Sintra, ~70% Sep-hike odds, 10Y +14bp/2 sessions, yen 40-yr low, **no haven bid through an Asia stress window**).
  2. **First-ever BIN-A fire of the KB-VIO-090 ⛔[STUCK 8/4] tree (KB-VIO-107)** — cross 6/23, A-escalator + A3 dispersion 6/25, A2 touch 6/26; CCC stuck 9.70 / disp new-high 8.06 while VIX crushed. The falsifier architecture worked as designed: it killed the Post-Path-B Reversion Fade **whose directional call was paying** (VIX hit the 16-17 target) — that asymmetry (credit tree outranks a paying tape) IS the design, recorded as a calibration datum on the tree's cost. **Tree refinement candidate registered (NOT retro-applied): no single-issuer mask** — DISH DBS's pre-negotiated Ch11 (largest-CCC-structure class) can mechanically fire the escalator + dispersion lines. LIQUID breadth = the registered discriminator (KB-VIO-098); do not soften the verdict post-hoc.
  3. **Wings-rotation VIX suppression (KB-VIO-108)** — measured flow-level mechanism: equity P/C collapsed 0.85→0.64 while SKEW ramped 139.4→154.82 (+15.4/3 sessions, top-decile) = hedge demand rotated from ATM protection into far-OTM crash wings (put spreads/collars), which suppresses headline VIX while repricing the tail. A flow-level sibling of the GEX-suppression absorption story: **a low VIX print in this regime is partly hedge structure, not calm.** Formal DIET/STRICT NOT fired (VVIX flat = binding leg) — configuration monitored, not L1-sized.
  4. **Absorption stress-tested at a new level:** a broadening, multi-cause semis unwind (SOX −8.8% week, two −10% single-name days, narrative inverted capex-slowdown→capex-flood→antitrust/demand-destruction) + hawkish whipsaw left SPX +0.1% and VIX LOWER. Offshore, the same unwind REALIZED (KOSPI CB ×2 in one week — KRX first; standing 2x-ETF mechanical amplifier ~$9B, policy response jawboning-only; Taiwan record margin defaults). The framework's read: absorption intact onshore, fragility realized offshore, tail repricing underneath.
- **Old view:** Path-B dominant with external legs defused; credit gate OPEN (Bin-B block lifted, CCC 9.47, "Path A dormant"); VIX fade-able on a clean setup; SKEW elevated-but-mechanical (margin +2.47 roll-off).
- **New view:** Path-B unresolved and broadened; **credit tree in Bin-A state — Path-A re-activation question is LIVE** (hawkish-Fed-cracks-the-tail hypothesis has supporting tape, pending DISH decomposition + LIQUID breadth); all short-vol/fade entries structurally dead while Bin-A stands (KB-VIO-096 asymmetry); SKEW fresh at cycle-2nd-highest with a measured suppression mechanism under the VIX print; hedge flag strengthened (long-vol side), still Will-gated.
- **Predictions touched:** #6 re-arm watch LIVE (SKEW >150, 1/4 td — note this instance is post-partial-fire/during-crush, a framing variant to adjudicate if it sustains). #5/L1: no formal fire (VVIX leg).
- **Forward gates:** post-DISH CCC prints 7/2-7/3 · LIQUID breadth · June jobs ~7/2 (NFP-class trigger into this configuration) · SKEW 4-td sustain · 7/15 VIX exp · 7/29 FOMC · 9/16 FOMC+SEP.

---

## Intra-v3.5 dated note — 2026-06-23 (POV pivot: catalyst window resolved; tail rationale rotated external→internal; Fed-HIKE regime context; v3.6 candidacy queued)

- **Trigger:** 9-day-dark boot (last data 6/12). The 6/16-17 catalyst window fired entirely in the gap; reconstructed via fleet-doc harvest (SAM/BRENT/HENRY/LIQUID) + FOMC web-verify + authoritative VIX-path backfill.
- **Old view (6/14):** Three-leg external structure — rate-shock deflated, AI-unwind open, Iran/oil de-escalating-on-tape — sitting in a thin-margin R12 regime into a stacked BOJ(6/16)+FOMC(6/17) window; fade gated by Bin-B credit + economics; coiled-spring branch-weight rotated toward long-vol/tail; deferred hedge waiting on HAWK closure-credibility.
- **New view (6/23):** The window RESOLVED and the fragility source ROTATED, it didn't disappear. (1) **Absorbed at LEVEL:** BOJ as-priced (no carry unwind, yen weakened); FOMC held 12-0 but dot-flipped hawkish (median 3.4→3.8%, 9/18 project a hike) at **Warsh's first meeting** — VIX +12% on 6/17 then faded to 16.40 (6/18), counter 0/5. GEX-era absorption held even through a hawkish surprise. (2) **External tail legs DEFUSED:** credit (Bin-B block LIFTED — CCC 9.47, <9.55 since the 6/12 print, no Bin-A, credit risk-on, Path A dormant); Iran/oil channel CLOSING (OVX 54.10→47.87, Brent fell on the Hormuz re-closure, HAW-11 kinetic kill-switch resolved UNFIRED, OFAC 60-day license — resolves the owed HAWK closure read directionally); yen-carry DEFUSED (Fed's +40bp dot re-widened the rate differential, killing the compression leg; 60d unwind 24-28%, now a Sep-18 convexity tail). (3) **Structural Path-B coiled-spring INTENSIFIED into the dominant live fragility:** record levered-long ETF $464bn + AI 47% concentration + negative gamma + SOXL/SOXS record reversal into a complacent sub-19 VIX (6 WALTER signals); SKEW held + popped 146.72 on 6/18; deep-tail VIX call OI grew into Aug. (4) **New macro CONTEXT: Fed-HIKE regime (Warsh)** re-arms the rate-shock leg previously marked deflated, and raises a forward question — does hawkish policy eventually crack the low-quality credit tail (CCC) and re-activate the dormant Path A?
- **Posture change:** Event-Premium Fade DISSOLVED (its catalyst window passed; no near-term event hump; M1:M2 normalized +6.54%; sub-19 economics poor) → stand-aside, not gated. Deferred hedge rationale ROTATED Iran→Path-B (concentration/leverage unwind under hawkish Fed); still a Will-flag, not an execution. Branch-weight stays long-vol/tail-leaning, now anchored to Path-B.
- **Convergence:** 22→20/45 at the boot pivot — external-catalyst vectors eased (oil→vol, front complacency-extreme, credit-escalation), structural-fragility vectors held (SKEW elevation, concentration/leverage). *(Later same day → 21/45 as the Path-B/concentration vector crossed 🟠→🔴 on the 6/23 fire, KB-VIO-105.)*
- **Caveats:** dealer flip-level still unpublished (HENRY partial-revived 6/15 pre-FOMC); all 6/23 vol values TICK. **[Credit gate RESOLVED later same session — Bin-B block LIFTED, CCC 9.47, no Bin-A; the boot's "fred broken" note was a read-side glob bug, not a fetch failure — fred_fetch rewritten, KB-VIO-103 CORRECTED → KB-VIO-104.]**
- **Why no bump (yet):** branch-weight redistribution + regime-context update inside the existing two-path (A/B) + KB-VIO-039 external-catalyst framework — no new transmission mechanism, no conviction reversal. **BUT v3.6 candidacy queued:** the "external tail defuses while structural Path-B tail intensifies under a regime shift" pattern may warrant its own phase label (decide next session; the fred fix that was blocking it is now done). KB-VIO-102/104.

---

## Intra-v3.5 dated note — 2026-06-14 (scope correction: GEX-suppression MECHANISM stale-marked; signal/mechanism/trigger decomposed; no version bump)

- **Trigger:** Orc flagged that the GEX-suppression premise (KB-VIO-062/067) underpinning the coiled-spring read draws on HENRY's gamma/flip reports, which have been dark since ~6/9 (HENRY STATUS frozen 6/9; no HENRY NEXUS_BRIEF), yet was carried as standing-current — violating VIOLET's own stale-marked > carried-current discipline.
- **Old view:** "GEX-suppression era" cited as the live operative mechanism behind catalyst absorption, unqualified, in the thesis intro/v3.2 framing and the VVIX rare-trigger caveat.
- **New view (decomposed):** Three distinct objects, only two HENRY-dependent — (1) **coiled-spring SIGNAL** (L1 DIET base-rate framework, KB-VIO-067): self-computed from VIOLET's own surface, EMPIRICAL/real-money, **self-validated current 6/14** (vol crushed 22.2→17.7 through the 6/10 Iran spike = absorption signature, measured without HENRY; IV now sub-RV10); (2) **suppression MECHANISM** (KB-VIO-062, dealer positive-gamma = the "why"): **UNCONFIRMED since HENRY dark ~6/9 — stale-marked** in thesis intro; (3) **release TRIGGER** (dealer flip level): HENRY-only, named as a required cross-domain input (NEXUS_BRIEF WAITING-FOR), NOT VIOLET-built. Per KB-VIO-070, a dark mechanism degrades the explanation, not the base-rate signal — **continue sizing off L1.**
- **VRP self-validation (HENRY-independent, banked to STATUS):** VIX 17.68 below RV10 19.57 (VRP −1.89) but above RV20 15.49 (+2.19); sub-RV10 is spike-loaded (6/5 + 6/10 in the lookback) with a roll-off half-life — RV20 is the cleaner 30d-implied comparison (Orc 6/14). IV crushed below recent realized into a 4-catalyst window = coiled-spring sharpened.
- **Boundary note (parked, NOT decided):** whether VIOLET should consume a dealer-VEGA (vol-supply) cut from HENRY — distinct from gamma (price-amplification) — is a deliberate gamma/vega boundary call for Will/PROME. Resolved this session: VIOLET does NOT stand up a second SPX options pipeline (re-duplicates HENRY's chain); the self-owned expansion path is deepening `vix_options.py` (VIX call skew / vol-complex implied flip). 
- **Why no bump:** scope/qualification correction + dependency hygiene inside the existing framework; no new mechanism, no conviction reversal.

---

## Intra-v3.5 dated note — 2026-06-12 AM (POV pivot: branch-weight rotation; fade weakened / coiled-spring strengthened; no version bump)

- **Old view (6/11 EOD):** Fade-leaning posture with stand-down reinforced; KB-VIO-091 distribution fade ~20-26% / stand-aside ~50-60% / tail 15-25% upper-half. Entry waiting on gate 1 (VIX9D ratio ≤1.05) + Bin-B block lift (CCC <9.55 print or clean 6/17 re-check). Ladder spot-clauses STALE-marked pending re-derivation. Coiled-spring component re-forming flagged as a "watch, not fire" (3rd-day SKEW margin widening +0.85 noted but pattern not yet adjudicated as formal).
- **New view (6/12 AM):** Ladder re-derivation (KB-VIO-099) surfaced a structural finding — the same −12.5% war-premium crush that produced the 6/11 settle simultaneously **hurt the fade economics and strengthened the coiled-spring setup**. Fade: from a sub-20 entry, the fade target 16-17 offers only ~10-15% reward room while the unchanged historical retest precedent (24-25 = +24-31% from spot) means the same adverse-move risk — and the "budget zone 24-25" framing assumed a near-peak entry, so it's structurally retired for sub-20 entries (concept doesn't translate by re-marking distances). Coiled-spring: vol crushed harder, SKEW didn't participate (textbook compression-divergence signature), 20d-avg margin widening into the crush is the structural component re-forming under deflated spot. Net: **branch weight shifts toward long-vol / tail expression** and AWAY from the fade's clean economics. **KB-VIO-091 numbers HELD per pre-registration discipline** (no formal re-mark trigger fired — HAWK / BOJ 6/16 / FOMC 6/17 / Hormuz leakage are the registered triggers). Convergence matrix +1 to 23/45 (SKEW elevation 🟡→🟠 on the compression evidence; script-verified).
- **Methodology by-catch (KB-VIO-099):** the "retest budget zone" framing was anchor-bound to a near-peak entry; from a deflated entry the same VIX levels become tail events, not budget. Concept FAILURE on re-marking, not just numerical drift — the entry-anchored ladder needs to be derived AT pricing time for sub-20 entries, not pre-registered against a hypothetical. Also: L1 canonical +50% line anchor-bifurcates (VIX 26.16 from first-fire 17.44 vs ~29 from current spot) — KB-VIO-083/084 anchor-discipline reinforced; canonical-table rates pair ONLY with lowest-base levels.
- **Predictions touched:** None resolved; fade-entry decision still gated.
- **Why no bump:** Branch-weight redistribution inside an existing two-branch framework (fade + coiled-spring/external-catalyst tail = KB-VIO-039) is a POV pivot, not a structural change. No new mechanism; the same tape move produced asymmetric effects on the two existing branches.

---

## Intra-v3.5 dated note — 2026-06-10 PM (POV pivot: two-leg → three-leg, war-gated fade; invalidation re-graded close-and-hold; no version bump)

- **Old view (6/9 EOD):** Fade-leaning two-leg read (rate-shock deflated + AI-unwind open) into the 6/10 CPI gate; pre-registered Event-Premium Fade entry adjudicates post-print. Invalidation "VIX >23 sustained" read informally. Conversational tail ~10-15% for VIX-30-class.
- **New view (6/10 PM):** **Three legs** — CPI resolved non-tail (KB-VIO-080: energy >60% of monthly increase, oil→Fed channel confirmed) but Iran tit-for-tat opened a live war leg overnight (KB-VIO-081); fade gate FAILED #1 (front re-armed, ratio ~1.15) → entry deferred, NO short-vol while war leg live. **Invalidation re-graded LOAD-BEARING close-and-hold:** path-conditioned cut (KB-VIO-082, `research/2026-06-10_diet_path_conditioned_cut.md`, Orch-verified) shows 6/6 historical episodes with our shape (early ≥+40% print) touched ≥+50% ≈ VIX 23.0 on the table-consistent anchor — a 23-touch is the *expected* path, so touch-kills would invalidate on the modal path. Right tail re-weighted: VIX-30-class 17-33% conditional (anchor-dependent, n=6) vs prior conversational 10-15%. **Scenario distribution must be written decomposed** — P(fade | Iran stabilizes) × P(Iran stabilizes), Iran prior tagged unowned (catalyst-vs-consequence conditional discipline); numbers land at 6/10 EOD as KB row.
- **Methodology by-catch (KB-VIO-083/084):** live-episode % claims were anchored inconsistently (thesis "+40% at td-4" = last-fire base 15.32; canonical-table episode rates = max-over-fire-days, verified by exact reproduction → lowest-base fire day governs → operative +50% = VIX ≈ 23.0, not ~26). Anchor-naming rule added to canonical table + MEMORY METRIC SEMANTICS.
- **Predictions touched:** None resolved; fade-entry decision deferred to 6/10 EOD / 6/11.
- **Why no bump:** A new external catalyst is a scenario input populating the existing KB-VIO-039 external-catalyst branch, not a framework change. The invalidation re-grade is a calibration of an existing line, not a new mechanism.

---

## Intra-v3.5 dated note — 2026-06-09 PM (Prediction #6 trigger lapsed; no version bump)

- **Old view (6/6):** Post-spike SKEW rebid live at 152.25 — possible *second* vol-event rebid forming on top of the 6/5 spike; Prediction #6 (>150 sustained 4+ td → back-to-back vol event within 60d) armed and watching daily.
- **New view (6/9 EOD):** Rebid faded in 2 td — 145.00 (6/8), 141.97 (6/9). Trigger condition unfired; back-to-back-cluster test never activated. Favors exhaustion / same-trade-structurally-repeating over a true 2nd rebid. One fewer non-fade tell into the 6/10 CPI gate. Not FAILED (consequent never armed); re-arms on any future post-spike >150 sustained 4+ td. KB-VIO-077.
- **Also corrected same session:** "VIX spot sticky" framing from the 6/9 midday read was wrong — Monday 6/8 closed 18.92 (−2.59, ~42% of the spike given back) but the row was missing from VX_DAILY.tsv, so the midday session compared Tuesday intraday (~21.2) directly against the 6/5 close. Actual shape: Monday giveback → Tuesday CPI-eve re-bid (intraday ~21.2) → faded to 19.87 close. Spot is participating in the fade, not resisting it. KB-VIO-076.

---

## v3.5 — 2026-06-06 (Tier-3 follow-up refinements)

- **Bumped from:** v3.4 (2026-06-06 same-day — Regime Shift Trade Path A tagging + DIET disambiguation).
- **What changed:** Three discrete refinements, all clarity/discipline cleanup, no substantive thesis change. (1) **System thesis "Scenario D 82%" de-attributed** — Apr-era stale-copy of another agent's metric removed; replaced with explicit reference to CARL/PROME as owners. (2) **Path A description gains 1-line trade cross-reference** — Lag Trade and Regime Shift Trade named as the operational expressions within the Path A framework, so readers can connect framework → trades without scanning. (3) **Current Status section "VIX lag window opens when (Path A)" renamed to "Regime Shift Trade status check (Path A)"** — the three conditions listed there are Regime Shift Trade entry conditions specifically, not a generic Path A signal checklist (and definitely not Lag Trade conditions, which involve VIX 20-30 + fast HY widening, not these). Mislabeling was a v3.3 carryover; v3.5 fixes the label and adds a sub-bullet clarifying the section's scope.
- **Why:** Tier-3 flags from the v3.3 tightening pass needed individual review. Two were confirmed and applied. Third (Lag Trade vs Path A "overlap") was walked back on re-read — they're NOT redundant; Path A is the framework, Lag Trade is a tactical entry within it, different regimes and signals. Walking back the false flag is itself part of v3.5's discipline.
- **Old view:** System thesis carried a stale-Apr Scenario-D 82% number that VIOLET was propagating without verification. Path A framework described in transmission-chain section without naming the trades that operationalize it. Current Status section's "VIX lag window" check listed conditions that were neither a complete Path A check nor matched the Lag Trade — they were Regime Shift Trade conditions under a misleading label.
- **New view:** System thesis attributed to its owner (CARL/PROME). Path A description names its operational expressions inline. Current Status section's status check correctly identified as the Regime Shift Trade entry check, with explicit note that it's not a generic Path A or Lag Trade check.
- **Predictions touched:** None.
- **Walked-back flag (documented for trail):** v3.3 tightening pass flagged "Lag Trade vs Path A overlap" as Tier 3. On re-read, these are not redundant — Path A is the framework (regime + conditions for the lead-lag relationship to exist), Lag Trade is a tactical entry within Rising Vol regime when HY widens >50bps/wk and VIX hasn't caught up yet. Different regimes, different signals, different time horizons. No prune needed; flag retracted.
- **No substantive change** to thesis, trade setups, predictions, or research agenda — clarity and discipline refinement only.

---

## v3.4 — 2026-06-06 (Regime Shift Trade refinement — Path A tagging + DIET disambiguation)

- **Bumped from:** v3.3 (2026-06-06 same-day — 6/5 NFP-shock live test integration; L1-L4 stack discipline; Path A / Path B transmission split; DIET Coiled-Spring Trade added as 3rd pattern).
- **What changed:** Regime Shift Trade entry (lines 275-296 of VIX_THESIS.md) refined to align with v3.3's Path A / Path B framing. (1) Tagged as **Path A specialization** — credit-confirmation required, not a generic regime-shift entry. (2) Added explicit **"vs. DIET Coiled-Spring Trade"** disambiguation note: DIET is the single-signal divergence trade (mechanism-agnostic); Regime Shift Trade is the compound Path A setup (persistent calm + emerging credit + divergence). (3) Added **rare-trigger caveat** — VVIX>120 historically uncommon and especially scarce in the current GEX-suppression era. (4) **Style cleanup:** removed inline strikethrough residue of term-structure-flattening falsification (record lives in Predictions #2); dropped `not KB-VIO-023` negative cross-reference noise.
- **Why:** v3.3 introduced Path A / Path B without retroactively tagging the pre-existing trade entries. Reader scanning the Regime Shift Trade after the v3.3 read couldn't tell which path it belonged to or how it related to the new DIET trade. Tier-3 flag from the v3.3 tightening pass surfaced this; Will-approved revision.
- **Old view:** Regime Shift Trade as a standalone three-condition entry (long calm + credit emergence + VVIX>120 divergence), implicitly Path A but unmarked, with no explicit relationship to the new DIET trade.
- **New view:** Regime Shift Trade explicitly tagged Path A specialization. DIET Coiled-Spring Trade is the single-signal companion; both can be in the watchlist simultaneously but they're not interchangeable. Rare-trigger nature explicitly noted so the watchlist isn't sized as if it fires monthly.
- **Predictions touched:** None (Prediction #3 was already closed INCONCLUSIVE in v3.3; this revision clarifies that the Regime Shift Trade entry condition is structurally different from Prediction #3's standalone threshold).
- **No substantive change** to trade setup, entry, target, stop, or sizing — refinement and documentation only.

---

## v3.3 — 2026-06-06 (6/5 NFP-shock live test integration)

- **Bumped from:** v3.2 (2026-06-01 — DIET coiled-spring + GEX-suppression working hypothesis as live analytical product; R11 dead; imminence read materially weaker than 5/13 / 5/21).
- **What changed:** Three structural integrations from the 6/5 NFP-shock live test: (1) **L1-L4 operational stack discipline** — L1 population framework (KB-VIO-067 DIET backtest) PROMOTED to real-money signal; L2 (KB-VIO-069 absorbed-trap) WRONG-MECHANISM (consensus-miss carve-out pending); L3 (KB-VIO-068 direction-matrix) Q3 PROVISIONAL N=1; L4 (KB-VIO-065 COT) DEMOTED from discriminator to descriptive. (2) **Concentration-unwind as parallel transmission path** (KB-VIO-070/071) — vol event can fire via HENRY-side AI/factor concentration unwind amplifying a non-credit trigger, bypassing the canonical BROCK→LIQUID→VIOLET credit-led chain. Hot-NFP-rate-shock historical universe DEFLATES VIX (16/20 fell/flat 2010-2026); today is OUTLIER because rate-shock alone insufficient — required amplifier. (3) **R12 interrupted-and-resumed regime structure** (KB-VIO-072) — terminated 5/12, vol event fired 6/05 td-18, regime resumed 6/05 same day at 20d-avg 140.16. Sequence doesn't map to KB-VIO-044 historical regime-life-cycle catalogue. New regime classification "elevated SKEW under live vol event" — distinct from "fragility bid in calm."
- **Why:** Clean live test of the 4-layer stack filed 6/1 evening produced a directional hit (VIX +40% on 6/5) AND falsified the regime-context / direction-matrix / compound-confirmation layers (L2-L4) that were tuned to discriminate a different mechanism. KB-VIO-067 L1 paid forward at td-4 of the 60d window exactly as the 19yr backtest base rate predicted. KB-VIO-031 60d window from 4/15 fire RESOLVED HIT at td-58 (Scenario B confirmed: VIX +39.7%). PRE_EVENT_FADE classification (KB-VIO-058) was the wrong framework, not the wrong direction — spike fired but at td-18 lag from regime termination, not R11's td-8 archetype. Trade-decision lens (don't take Episode-17 position) was still correct.
- **Old view:** Population framework, regime context, direction matrix, and compound confirmation as a co-equal 4-layer stack with the regime/direction/compound layers as the operational filters. DIET coiled-spring + GEX-suppression as ASSUMPTION-grade working hypothesis (KB-VIO-062). Standard credit-led transmission chain (BROCK→LIQUID→VIOLET) as the dominant path.
- **New view:** L1 population is the real-money signal; L2-L4 are calibration filters that bypass when the dominant mechanism shifts. Two transmission paths now formal: (A) standard credit-led (still the high-confidence path when conditions match), (B) concentration-unwind parallel (HENRY-side breadth/AI cascade can fire VIX without credit confirmation, with rate-shock or other macro trigger as the spark). DIET signature (KB-VIO-067) is now EMPIRICAL-grade with 19yr backtest (1.0% base rate, 94% hit rate ≥15% VIX rise within 60d).
- **Predictions touched:** #3 VVIX divergence form CLOSED INCONCLUSIVE (threshold 120 not hit on 6/5 but outcome happened via different mechanism — invalidates the threshold-conditional setup). #5 NEW: KB-VIO-067 DIET signature → ≥15% VIX rise in 60d, PARTIAL HIT (5/20-5/29 signature → +40% at td-4). #6 NEW: post-spike SKEW >150 sustained 4+ td → back-to-back vol event within 60d, LIVE (SKEW 152.25 on 6/5). KB-VIO-031 60d window from 4/15 = RESOLVED HIT.
- **Forward gates:** 6/12 May CPI (5td); 6/17 FOMC + SEP + VIX June quarterly expiration.

---

## v3.2 — 2026-06-01 (catch-up: filed retroactively 2026-06-06; the original entry was mislabeled v3.1 — corrected here)

- **Bumped from:** v3.1 (Apr 15 PHASE 2 cluster-analog framework with central-case Scenario B VIX 25-30 + tail VIX 50+ requiring external catalyst + CCC crack).
- **What changed:** Added **diet coiled-spring + GEX-suppression** working hypothesis (KB-VIO-062, ASSUMPTION) as live analytical product. Pattern: SKEW reprices tail while VIX/VVIX are mechanically pinned by record GEX, leaving formal KB-VIO-036 trigger under-firing relative to its 19yr-calibrated 94% hit rate.
- **Why:** Five-to-six consecutive catalyst absorption (FOMC dissents, BOJ dissents, CPI hot, PPI hot, NVDA, +42bps then -20bps rates round-trip) with VIX in a 15-19 band and SPX 5d realized 3.98% — pattern is no longer plausibly random; structural-mechanism explanation is required. R11 PRE_EVENT_FADE analog (the 5/13-5/21 working framework) confirmed DEAD on 6/01 — R12 regime ended 5/12 without VIX firing in the 8td post-termination window.
- **Old view:** R11 analog 36% prior with ~80% relayed-up confidence; PRE_EVENT_FADE → VIX spike 0-8td after regime end was the operative play; trade window 5/26-6/02.
- **New view:** GRADUAL_FADE or POST_EVENT_PERSIST realized. Stage-2 trap framing intact (substance worsens while surface eases) but **imminence read materially weaker** than 5/13 or 5/21. Next firm test: 6/12 May CPI + 6/17 FOMC + 6/17-18 SEP. The diet-coiled-spring hypothesis is the live analytical product but UNBACKTESTED at filing-time; do not size positions on it. *(v3.3 update: KB-VIO-067 backtest on 6/1 PM later upgraded this to EMPIRICAL.)*
- **Predictions touched:** R11 analog (DEAD). R12 termination (CONFIRMED 5/12, not 5/18-20). Episode-17 25C (EXPIRED WORTHLESS 5/19).
- **Forward gates:** 6/05-6/10 R12 regime re-establishment knife-edge; 6/12 May CPI; 6/17 FOMC + SEP. *(v3.3 update: 6/05 knife-edge RESOLVED RE-ESTABLISHED via KB-VIO-072.)*

---

*Created: 2026-06-01 (first changelog entry; backfilled current state. Pre-v3.2 history lives in `VIX_THESIS.md` in-body changelog + research/ + KB.tsv.)*
*v3.3 added: 2026-06-06 (Saturday org session — 6/5 NFP-shock live test integration; mislabel correction on the 6/01 entry from v3.1 → v3.2.)*
*v3.4 added: 2026-06-06 same-day (Regime Shift Trade refinement — Path A tagging + DIET disambiguation + rare-trigger caveat + style cleanup. No substantive trade change.)*
*v3.5 added: 2026-06-06 same-day (Tier-3 follow-up — de-attribute stale Scenario D metric, cross-ref trades from Path A, fix mislabeled current-status check, walk back false Lag-Trade-vs-Path-A flag. No substantive change.)*
