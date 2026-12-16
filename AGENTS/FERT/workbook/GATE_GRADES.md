# FERT — Registered gate grade history

**LIVE — Last real data refresh: 2026-12-16** (11:40 ET: G5 post-fire state read on the DTN 12/16 print, MAP $1,005, state ABOVE, gate stays **FIRED**; G3 10th re-read NOT FIRED, non-India floor dated to about w/e 03.07). Prior: 2026-12-09 (10:01 ET: G5 post-fire state read on the DTN 12/09 print, MAP $1,003, state ABOVE, gate stays **FIRED**; G3 9th re-read NOT FIRED, floor date INFERRED June). Prior: 2026-12-02 (G5 post-fire hold read on the DTN 12/02 print: MAP $1,004 holds above the line, gate stays **FIRED**; G3 8th re-read NOT FIRED). Prior: 2026-11-25 (G5 November 25 DTN grade: **FIRED**). Prior: 2026-11-11 (G5 November 11 grade). Prior: 2026-11-05 (G5 November 4 grade, G3 7th re-read). **Hygiene: 2026-12-05** (G5 fire-once clause mirrored, WQ-834 A; no grade moved). Prior hygiene: 2026-11-18.
**Split out of `STATUS.md` 2026-09-15** (read-cap remedy, hot/cold split). STATUS carries the **current** grade and the rate; this file carries the **print-by-print history**. GATE letters are never restated here. **Letter homes:** `GATE-FERT-G5` → `workbook/TRIGGERS.tsv` row **T4** (`Why_It_Wakes_You` cell, encoded 2026-10-09 verbatim from the GATES cell — closes the circular pointer DAEDALUS Gate-Basis #2 ② found; PROME re-points the GATES cell); `GATE-FERT-G3` → `PROME/GATES.tsv` (unchanged).

## GATE-FERT-G5 — DTN retail DAP **or** MAP > $1,000/ton ($/ton, DTN Progressive Farmer weekly)

⛔ Never Pink Sheet $/mt, never NOLA $/st — different instruments, hundreds of dollars apart, and the gate does not name them.

**Grading terms — mirrored 2026-10-01 from `PROME/GATES.tsv` GATE-FERT-G5 (WQ-351, PROME-encoded 10/01 under Will's 13:54 ET "safe queue rows" instruction; FERT's own §3 text; level, operator, instrument UNCHANGED).** The letter itself lives at `TRIGGERS.tsv` T4 (since 2026-10-09; before that, the GATES cell) — this block mirrors the clarification only, so a grader here reads the same terms:
- **Geography:** DTN **US national average** retail, as printed in the weekly article.
- **Tie:** strictly **> $1,000/ton** at DTN's whole-dollar precision — **a $1,000 print does NOT fire.**
- **Base rate:** the Pink Sheet DAP $781.3/mt = 93rd-percentile figure is registration **CONTEXT, not this gate's base rate** (different instrument, unit, cadence and operator).
- ⚠️ **Caveat kept (PROME's wording):** "no free DTN base rate exists" is FERT's **inference from one article's subscriber note**, not tested against every archive path.
- **Fire once — mirrored 2026-12-05 from the T4 letter (WQ-834 A, Will 2026-12-05 23:29 ET; FERT's proposed text verbatim):** "The gate fires once. After a fire each later DTN print is reported as the state; a print at or below $1,000 does not un-fire it; a later re-cross is not a new fire and does not re-send the consequence; the gate re-arms only on Will's word. Vintage: the figure as first published. Dating: the data week dates the observation; the publication date is the grade date." This writes down the practice used since the 11/25 fire; the 11/25 FIRED and 12/02 HELD grades stand unchanged.

| Print (article) | Data week | DAP $/ton | MAP $/ton | Binding leg | Gap to $1,000 | Grade |
|---|---|---|---|---|---|---|
| 8/12/26 *(registration baseline)* | Aug 3–7 | $917 | $959 | MAP | $41 · **+4.28%** | — |
| **8/19/26** | Aug 10–14 | $917 | **$960** | MAP | $40 · **+4.17%** | **NOT FIRED** |
| **8/26/26** | Aug 17–21 | $916 | $959 | MAP | $41 · **+4.28%** | **NOT FIRED** |
| **9/2/26** | Aug 24–28 | $918 | $959 | MAP | $41 · **+4.28%** | **NOT FIRED** |
| **9/9/26** | **Aug 31–Sep 4** | **$919** | **$959** | **MAP** | **$41 · +4.28%** | **NOT FIRED** |
| **9/16/26** | **Sep 7–11** | **$923** | **$962** | **MAP** | **$38 · +3.95%** | **NOT FIRED** — graded 9/17 on MIRROR; **confirmed first-party at dtnpf.com 9/22** (`KB-FERT-040`) |
| **9/23/26** | **Sep 14–18** | **$925** | **$967** | **MAP** | **$33 · +3.41%** | **NOT FIRED** — PRIMARY, first-party curl at dtnpf.com 9/23 (`KB-FERT-043`) |
| **9/30/26** | **Sep 21–25** | **$926** | **$970** | **MAP** | **$30 · +3.09%** | **NOT FIRED** (7 of 7 graded) — PRIMARY, first-party curl at dtnpf.com 2026-10-01 11:06 ET (`KB-FERT-045`) |
| **10/7/26** | **Sep 28–Oct 2** | **$934** | **$974** | **MAP** | **$26 · +2.67%** | **NOT FIRED** (8 of 8 graded) — PRIMARY, first-party curl at dtnpf.com 2026-10-07 21:44 ET (`KB-FERT-062`); strictly-greater, whole-dollar, US national average as printed |
| **10/14/26** | **Oct 5–9** | **$934** | **$979** | **MAP** | **$21 · +2.15%** | **NOT FIRED** (9 of 9 graded) — PRIMARY, first-party curl at dtnpf.com 2026-10-14 23:46 ET (`KB-FERT-069`); strictly-greater, whole-dollar, US national average as printed. ⚠️ Same print resolves **FERT-12 MISS** ($979 > $975) |
| **10/21/26** | **Oct 12–16** | **$937** | **$981** | **MAP** | **$19 · +1.94%** | **NOT FIRED** (10 of 10 graded) — PRIMARY, first-party curl at dtnpf.com 2026-10-21 08:56 ET (`KB-FERT-079`); strictly-greater, whole-dollar, US national average as printed. 11-print pace MAP ~+0.99%/mo → ~1.9 months to the line |
| **10/28/26** | **Oct 19–23** | **$939** | **$983** | **MAP** | **$17 · +1.73%** | **NOT FIRED** (11 of 11 graded) — PRIMARY, first-party curl at dtnpf.com 2026-10-28 22:17 ET (JSON-LD datePublished 2026-10-28T09:50Z; `KB-FERT-097`); strictly-greater, whole-dollar, US national average as printed. 12-print pace MAP ~+0.98%/mo → ~1.75 months to the line |
| **11/4/26** | **Oct 26–30** | **$941** | **$987** | **MAP** | **$13 · +1.32%** | **NOT FIRED** (12 of 12 graded) — PRIMARY, first-party curl at dtnpf.com 2026-11-05 (datePublished 2026-11-04T10:50Z; `KB-FERT-113`); graded one day past review_by 11/04; strictly-greater, whole-dollar, US national average as printed. 13-print pace MAP ~+1.04%/mo → first firing print ≈ 12/16 at the mean step ($2.33/wk), 11/25 at the fastest step seen ($5/wk) |
| **11/11/26** | **Nov 2–6** | **$950** | **$991** | **MAP** | **$9 · +0.91%** | **NOT FIRED** (13 of 13 graded) — PRIMARY, first-party curl at dtnpf.com 2026-11-11 09:31 ET (JSON-LD datePublished 2026-11-11T13:44Z, byline 7:44 AM CST, monthly-format article 'Retail Fertilizer Prices Mixed During First Week of November'; `KB-FERT-141`); graded on review_by; strictly-greater, whole-dollar, US national average as printed. MAP +$4 (ninth straight rise), DAP +$9 (largest DAP step in the 14-print series). 14-print pace MAP ~+1.10%/mo (log); a fire needs $1,001 (+$10): first firing print ≈ **12/16** at the mean step (+$2.46/wk), **12/02** at the last two steps (+$4/wk), **11/25** at the fastest step seen (+$5) |
| **11/18/26** | **Nov 9–13** | **$947** | **$995** | **MAP** | **$5 · +0.50%** | **NOT FIRED** (14 of 14 graded) — PRIMARY, first-party curl at dtnpf.com 2026-11-18 10:48 ET (JSON-LD datePublished 2026-11-18T12:38Z, byline 6:38 AM CST, '5 of 8 Major Fertilizer Prices Edge Higher'; table row 'Nov 9-13 2026'; `KB-FERT-144`); graded on review_by; strictly-greater, whole-dollar, US national average as printed. MAP +$4 (tenth straight rise), DAP −$3 (first DAP fall in 13 prints). 15-print pace MAP ~+1.14%/mo (log); a fire needs $1,001 (+$6), larger than any of the 14 steps seen (max +$5), so **11/25 fires only on a record step**; first firing print ≈ **12/02** at the last four steps (+$4/wk) or the fastest step (+$5), **12/09** at the mean step (+$2.57/wk) |
| **11/25/26** | **Nov 16–20** | **$948** | **$1,004** | **MAP** | **$4 OVER · −0.40%** | 🔴 **FIRED** (print 15 of 15 graded; first fire) — PRIMARY, first-party curl at dtnpf.com 2026-11-25 13:40 ET and an earlier pull the same session, both HTTP 200 (JSON-LD datePublished 2026-11-25T16:50Z, byline 10:50 AM CST, 'Fertilizer Prices Remain Mixed, With 5 of 8 Nutrients Up'; dry table row 'Nov 16-20 2026' 948 / 1004 / 508 / 657; `KB-FERT-148`); graded on review_by; strictly-greater test: $1,004 > $1,000 at whole-dollar precision, US national average as printed. MAP **+$9**, the largest weekly MAP step in 16 prints (prior max +$5), eleventh straight rise; DAP +$1, $52 under. DTN: MAP above $1,000 for the first time since the fourth week of September 2022 ($1,005). Same print resolves **FERT-13 HIT** |
| **12/2/26** | **Nov 23–27** | **$948** | **$1,004** | **MAP** | **$4 OVER · −0.40%** | 🔴 **FIRED, HELD** (print 16; post-fire hold read, not a re-grade) — PRIMARY, first-party curl at dtnpf.com 2026-12-02 09:53 ET, HTTP 200 (JSON-LD datePublished 2026-12-02T10:50Z, 'Fertilizer Prices Remain Mixed as 5 of 8 Major Fertilizers Fall'; dry table row 'Nov 23-27 2026' 948 / 1004 / 508 / 656; `KB-FERT-160`); read on review_by. MAP **$0** w/w (eleven straight rises end), DAP $0, still $52 under. The letter has no hold clause: the gate fired once on 11/25 and stays FIRED whatever later prints show |
| **12/9/26** | **Nov 30–Dec 4** | **$946** | **$1,003** | **MAP** | **$3 OVER · −0.30%** | 🔴 **FIRED, state ABOVE** (print 17; post-fire state read under the fire-once clause, WQ-834 A; not a re-grade) — PRIMARY, first-party curl at dtnpf.com 2026-12-09 09:57 ET, HTTP 200 (JSON-LD datePublished 2026-12-09T12:54Z, 'Fertilizer Prices Remain Varied, With 5 of 8 Slightly Higher'; dry table row 'Nov 30-Dec 4 2026' 946 / 1003 / 507 / 655; `KB-FERT-172`); read on review_by. MAP **−$1** w/w, DAP −$2, $54 under. ⚠️ DTN prose calls the data 'the last week of November'; the table row label is recorded |
| **12/16/26** | **Dec 7–11** | **$943** | **$1,005** | **MAP** | **$5 OVER · −0.50%** | 🔴 **FIRED, state ABOVE** (print 18; post-fire state read under the fire-once clause, WQ-834 A; not a re-grade) — PRIMARY, first-party curl at dtnpf.com 2026-12-16 11:36 ET, HTTP 200 (JSON-LD datePublished 2026-12-16T14:09Z, 'Most Fertilizer Prices Slightly Higher During 1st Week of December'; dry table row 'Dec 7-11 2026' 943 / 1005 / 508 / 637; `KB-FERT-191`); read on review_by. MAP **+$2** w/w, DAP −$3, $57 under. ⚠️ DTN prose and headline say 'first week of December'; the table row label is recorded |

**🔴 FIRE ADJUDICATION, 2026-11-25 (FERT, same wake, 2026-11-25 13:40 ET; D:L1268, PROME prome-77 due-row wake).** Letter (T4 home): DTN retail DAP **or** MAP > $1,000/ton, US national average, strictly greater at whole-dollar precision. Print: DTN 11/25, data week Nov 16–20 2026, **MAP $1,004** → **FIRED**. Not a tie, not a different benchmark, not a state average, not a revised figure: one national-average cell, first-party, read twice the same session. Consequence per `PROME/GATES.tsv` `consequence_on_fire`: this adjudication + packet to PROME routing **CARL** (food-CPI transmission read) with **HENRY** cc; FERT also sent CARL and HENRY the fire directly (charter routing table, phosphate through $1,000 → CARL, PROME). **Watch-only: no capital path, no automatic state change; any threshold move stays Will-gated.** What the fire does and does not say: a LAGGING retail series crossed a round line by $4 on its largest weekly step; the international phosphate edge is flat (Pink Sheet Gulf DAP $803.1/mt Oct, +0.3%; rock $170.0/mt flat four editions) and Q4 Tampa sulfur fell $90. It is not evidence of fertilizer-to-food transmission (October food at home +0.4% was beef and snacks led, cereals and bakery 0.0). **Next read 12/02:** whether MAP holds above $1,000 (post-fire hold read; the letter has no hold clause, so a fall back below does not un-fire it). | **Review_by 2026-11-25, checked 00:22 ET (PROME prome-77): NO NEW PRINT.** The dtnpf.com crops index (HTTP 200, plain curl) lists no fertilizer article after 2026/11/18; the 11/25 article was not yet published at that hour (11/18 posted 12:38Z, 11/11 13:44Z). Standing grade: **NOT FIRED, 14 of 14**, on the 11/18 print (MAP $995, DAP $947, re-read first-party 00:22 ET, figures unchanged). Grade the 11/25 print once published; if DTN skips Thanksgiving week, the next print, by 12/02. A fire on 11/25 needs MAP $1,001 (+$6), above the largest weekly MAP step in 15 prints (+$5).

**POST-FIRE HOLD READ, 2026-12-02 10:00 ET (FERT, D:L1287, PROME prome-99 due-row wake).** DTN 12/02 (data week Nov 23–27, Thanksgiving week, published on the usual Wednesday morning): **MAP $1,004**, unchanged, still strictly above $1,000; DAP $948, unchanged. Read by the letter only: no level, operator, instrument or consequence moved; the gate has no hold clause, so this is a state report and nothing re-grades. The consequence was executed 11/25 and is not re-sent. Context, not part of the grade: the wholesale step before US retail turned down this week (NOLA DAP barge −$22–23 to about $755/st FOB; NOLA MAP $800/st offered vs $785 bids; AFC phosphate outlook 'stable to soft', AFC w/e 27.11, `KB-FERT-163`, MIRROR). Retail lags international by weeks, so a fall back to $1,000 or below within four to eight weeks is a live possibility; it would be reported as the state, not an un-fire. ⚠️ DAEDALUS Gate Basis Sweep #4 (12/01) asks whether a re-cross after a fall back is a NEW fire, which DTN vintage resolves, and which date stamps the observation; FERT's practice to date: one fire, state reported weekly; first-published article; data week recorded beside the article date. The proposed wording goes to Will through PROME (memo 2026-12-02); this file restates no letter. **Next owner state read: 2026-12-09 DTN** (T4).

**POST-FIRE STATE READ, 2026-12-09 10:01 ET (FERT, D:L1379, PROME prome-e4 due-row wake).** DTN 12/09 (data week Nov 30–Dec 4, published 6:54 AM CST): **MAP $1,003**, down $1, still strictly above $1,000; DAP $946, down $2. Under the fire-once clause (RULED 12/05) this is the state, ABOVE the line; the gate stays FIRED; the consequence is not re-sent. Context, not part of the grade: AFC w/e 04.12 calls processed phosphates 'softening' with Middle East December sulfur cut $165–190/mt (`KB-FERT-174`, MIRROR); retail lags. A print at or below $1,000 would be reported as the state, never as an un-fire. **Next owner state read: 2026-12-16 DTN** (T4).

**POST-FIRE STATE READ, 2026-12-16 11:40 ET (FERT, D:L1558, PROME prome-20e due-row wake).** DTN 12/16 (data week Dec 7–11): **MAP $1,005**, up $2, strictly above $1,000; DAP $943, down $3. Under the fire-once clause this is the state, ABOVE the line; the gate stays FIRED; the consequence is not re-sent. Context, not part of the grade: MAP has stayed within $2 since the 11/25 fire while wholesale eased (AFC w/e 11.12, `KB-FERT-186`). **Next owner state read: 2026-12-23 DTN** (T4).

🔑 **The APPROACH RATE is the finding, and it is stated here as a rate — a gate row shows distance, never rate.**

| Leg | 8/12 baseline | 9/9 print | Move over 28 days | **Realised approach rate** | **Implied time-to-fire at that rate** |
|---|---|---|---|---|---|
| **MAP (binding)** | $959 | $959 | **$0 · 0.00%** | **0.00 %/mo** | **UNDEFINED — the line is never reached** |
| DAP (second) | $917 | $919 | +$2 · +0.218% | **+0.22 %/mo** | **~40.5 months** (≈ early 2030) |
| *G5 base rate at registration* | — | — | — | *~+0.50 %/mo* | *~8.5 months* |


**Approach rate, 7-print cut (8/12 → 9/23, 6 weeks) — supersedes the 9/9 table above for current use:**

| Leg | 8/12 baseline | 9/23 print | Move over 42 days | Realised approach rate | Implied time-to-fire at that rate |
|---|---|---|---|---|---|
| **MAP (binding)** | $959 | $967 | +$8 · +0.834% | **~+0.60 %/mo** (+0.139 %/wk) | **~5.6 months** (≈ mid-Mar 2027) |
| DAP (second) | $917 | $925 | +$8 · +0.872% | **~+0.63 %/mo** (+0.145 %/wk) | ~12.4 months |

Both legs are now above the ~+0.50 %/mo registration base rate; most of the move came in the last two prints (MAP all of it; DAP +$6 of +$8), after a five-print stall. Two prints is not a trend; not scored.

**Approach rate, 8-print cut (8/12 → 9/30, 7 weeks) — supersedes the 7-print cut for current use** (log basis, 4.35 wk/mo, same method):

| Leg | 8/12 baseline | 9/30 print | Move over 49 days | Realised approach rate | Implied time-to-fire at that rate |
|---|---|---|---|---|---|
| **MAP (binding)** | $959 | $970 | +$11 · +1.147% | **~+0.71 %/mo** (+0.163 %/wk) | **~4.3 months** (≈ early Feb 2027) |
| DAP (second) | $917 | $926 | +$9 · +0.981% | **~+0.61 %/mo** (+0.140 %/wk) | ~12.7 months |

Third consecutive up-print on both legs; the w/w pace slowed (MAP +$5 → +$3, DAP +$2 → +$1). A last-three-prints window (9/9 → 9/30) puts MAP at ~+1.65 %/mo (~1.8 months to the line), but three prints is a window, not a trend, and is not used for the grade or the score.

**Approach rate, 9-print cut (8/12 → 10/7, 8 weeks) — supersedes the 8-print cut for current use** (log basis, 4.35 wk/mo, same method):

| Leg | 8/12 baseline | 10/7 print | Move over 56 days | Realised approach rate | Implied time-to-fire at that rate |
|---|---|---|---|---|---|
| **MAP (binding)** | $959 | $974 | +$15 · +1.564% | **~+0.84 %/mo** (+0.194 %/wk) | **~3.1 months** (≈ mid-Jan 2027) |
| DAP (second) | $917 | $934 | +$17 · +1.854% | **~+1.00 %/mo** (+0.230 %/wk) | ~6.8 months (≈ early May 2027) |

Fourth consecutive up-print on both legs. W/w: MAP +$4 (pace held, +$3 → +$4), DAP **+$8** (pace jumped, +$1 → +$8 — the largest DAP weekly move in the series). Both legs are each the highest of the 14 monthly rows in DTN's own 10/7 table. A last-five-prints window (9/9 → 10/7) puts MAP at ~+1.69 %/mo (~1.6 months to the line) — a window, not a trend, not used for the grade or the score. Root context: Pink Sheet rock **flat** at $170.0/mt for Jul–Sep (FERT-11 HIT) while Gulf DAP rose +0.9% m/m — the retail run is not rock-fed.

**Approach rate, 10-print cut (8/12 → 10/14, 9 weeks) — supersedes the 9-print cut for current use** (log basis, 4.35 wk/mo, same method):

| Leg | 8/12 baseline | 10/14 print | Move over 63 days | Realised approach rate | Implied time-to-fire at that rate |
|---|---|---|---|---|---|
| **MAP (binding)** | $959 | $979 | +$20 · +2.086% | **~+1.00 %/mo** (+0.229 %/wk) | **~2.1 months** (≈ mid-Dec 2026) |
| DAP (second) | $917 | $934 | +$17 · +1.854% | **~+0.89 %/mo** (+0.204 %/wk) | ~7.7 months (≈ early Jun 2027) |

Fifth consecutive MAP up-print (+$5 w/w); DAP flat ($934 = $934) after last week's +$8. MAP is now the highest monthly row in DTN's own 10/14 table. A last-six-prints window (9/9 → 10/14) puts MAP at ~+1.80 %/mo (~1.2 months to the line) — a window, not a trend, not used for the grade or the score. **FERT-12 resolved MISS on this print** — the realised MAP pace is roughly double the ~+0.5 %/mo trajectory its $975 line assumed. Root context: rock flat (Pink Sheet $170.0/mt Jul–Sep; next edition T11 11/03); Q4 Tampa sulfur still unsettled at 10/09; Mosaic idled South Fort Meade (FL) on the sulfur shortage [Lakeland Ledger 10/09 headline] — `KB-FERT-075`.

**Re-verified 2026-10-15 08:05 ET** (crash-recovery spawn, PROME `prome-73`; the 10/14 session died uncommitted): first-party curl of the same dtnpf.com article, HTTP 200, 183,078 B, JSON-LD datePublished 2026-10-14T13:18Z — table row Oct 5-9 2026 reads DAP 934 · MAP 979 · potash 502 · urea 672 · 10-34-0 702 · anhydrous 977 · UAN28 442 · UAN32 485, all eight matching `KB-FERT-069`. Grade unchanged: **NOT FIRED**.

**Approach rate, 12-print cut (8/12 → 10/28, 11 weeks) — supersedes the 10-print cut for current use** (log basis, 4.35 wk/mo, same method):

| Leg | 8/12 baseline | 10/28 print | Move over 77 days | Realised approach rate | Implied time-to-fire at that rate |
|---|---|---|---|---|---|
| **MAP (binding)** | $959 | $983 | +$24 · +2.503% | **~+0.98 %/mo** (+0.225 %/wk) | **~1.75 months** (~1.86 to the first firing print, $1,001) ≈ **late Dec 2026** |
| DAP (second) | $917 | $939 | +$22 · +2.399% | **~+0.94 %/mo** (+0.216 %/wk) | ~6.7 months (≈ mid-May 2027) |

Seventh consecutive MAP up-print (+$2 w/w, second +$2 step running); DAP +$2. International phosphate is NOT rising beside it: AFC w/e 23.10 Brazil MAP "up to $850/mt CFR", "continued to decline over recent months"; India DAP $890–900/mt CFR (prior $890–905). The US retail run remains producer-side (sulfur, curtailment), not an international pull. The pace is flat at ~+1 %/mo across the 10-, 11- and 12-print cuts.

**Step-size sensitivity, added 2026-10-28 22:48 ET (Will-directed deeper pass; dollar-step basis, not the log method above — a window, not a grade input).** First firing print = $1,001, $18 above $983. MAP weekly steps since 8/12: +1, −1, 0, 0, +3, +5, +3, +4, +5, +2, +2 (decelerating).

| If MAP climbs at… | $/wk | Weeks | First firing print |
|---|---|---|---|
| 9/16–10/14 burst rate | +3.00–3.50 | 6 | **2026-12-09** |
| 11-step average / last two steps | +2.00–2.18 | 9 | **2026-12-30** (central) |
| Fade to | +1.00 | 18 | **2027-03-03** |

Offsetting inputs: Q4 Tampa sulfur expected lower (unread; `KB-FERT-109`) pushes later; Mosaic South Fort Meade idle >6 months from 12/08 (`KB-FERT-108`) pushes earlier. ⚠️ Holiday-week DTN publication not verified — a skipped print moves a date, not the rate.

**Next grade: 2026-11-04 DTN weekly** (T4 wake; owner-set `review_by` for `G:GATE-FERT-G5`; find the slug on the dtnpf.com crops index, then curl the article). *(Prior next-date 2026-10-28 was met by the 10/28 grade above.)*

---

## GATE-FERT-G3 — China 2026 urea export quota revised DOWN, OR a guidance floor reimposed ABOVE prevailing intl FOB (EVENT gate)

Letter home = `PROME/GATES.tsv` condition cell (definition surface `KB.tsv`, the KB-FERT-006 lineage). This section is the re-read history; it restates no letter. *(Section added 2026-10-14: before this the G3 history lived only in KB rows, the 9/15 outbox memo and the GATES state cell.)*

| Re-read | Leg 1 (quota DOWN) | Leg 2 (floor reimposed ABOVE prevailing FOB) | Grade | Evidence |
|---|---|---|---|---|
| 1st–4th (8/17 registration → before 9/15; individual dates not reconstructed here) | no revision found | $660/$670 floor lifted early June; replacement lower | NOT FIRED | `KB-FERT-006` (8/17), `KB-FERT-023` (9/2) — rows SUPERSEDED, kept as history |
| **5th — 2026-09-15** (DOCKET L204) | '5–5.5 Mt' = category error (CF EXPORT projection, not a quota) | $500/t fob India 6/9 [Profercy] NOT above prevailing $443/t; floors ratchet DOWN | **NOT FIRED** both legs | `KB-FERT-036`/`037`; `outbox/2026-09-15_from-FERT_G3-china-quota-floor-re-read-DOCKET-L204.md` |
| **6th — 2026-10-14 23:57 ET** (GATES review_by 10/15; T10) | **No downward revision, cancellation or window closure.** Rounds ADDED: 4th round "over 1.5m. tonnes" [Profercy 10/02]; 4th tranche "without a specified shipment expiry date", 3rd-tranche volume still available [AFC w/e 9 Oct, pub 10/12]. MOFCOM price site (reached): regime = quota system + dynamic adjustment, first self-discipline round ~2.0 Mt, Jun–Aug | **No new or reimposed floor found.** India offers $352.10–356.25/mt CFR ⇒ China netback ~$320/mt FOB [AFC]; Chinese prilled ~$372/mt FOB [Global Agriculture 10/12] — under the standing $430/$440 non-India and $500 India floors [MIRROR 9/10] = floors not binding | **NOT FIRED** both legs | `KB-FERT-072`; discard `KB-FERT-077` |

⚠️ **Basis flag raised at the 6th re-read (no grade moves on it):** Fertiaxis (2026-09-24, citing a MOFCOM document this box could not open) identifies **3.3 Mt as China's 2026 urea IMPORT tariff-rate quota**, "not a ceiling for Chinese urea exports". If that holds, the GATES cell's *"State at registration: quota 3.3 Mt"* names an import TRQ — the same category-error class as the 9/15 "5–5.5 Mt" catch. Leg 1 stays gradeable on the **direction of the export rounds** (up). The registration cell is Will-gated letter text: FERT flags, PROME/Will decide. **INFERRED**, not VERIFIED, until the MOFCOM document is read.

⛔ **Dateline trap caught at the 6th re-read:** an indiaseatradenews item "China halts exports … from October 15" is **datePublished 2025-10-21** (the 2025 window). Read as current it would have fired leg 1 (`KB-FERT-077`).

**Fire path to watch (AFC 10/12, a conditional, not an event):** *"Any material increase in domestic urea prices could prompt renewed intervention in export arrangements."*

**Review-date check 2026-10-15 08:05 ET** (crash-recovery spawn; GATES review_by 10/15): Google News RSS sweep ("China urea export", 3 days) carried no quota, floor or halt item, and the Profercy free nitrogen index's newest item is still 10/06; no new evidence on either leg. Grade unchanged: **NOT FIRED** both legs, basis the 6th re-read (2026-10-14 23:57 ET, `KB-FERT-072`). A news check only — the MOFCOM page and AFC weekly were not re-read.

**7th re-read — 2026-11-05 (T10, D:L578, on the consumer date): NOT FIRED both legs.** Leg 1: no downward revision found; CF says export authorizations rose to "almost nine million tons" [call 11/05, MIRROR] and exports run 2–4 Mt above 2025 [8-K 11/04]. Leg 2: no floor reimposition found; China prilled $345–350/mt FOB netback [AFC w/e 30.10]. `KB-FERT-116`, `KB-FERT-118`. Absence rests on free sources; official export notices were not reached.

✅ **3.3 Mt basis flag CLOSED at primary 2026-11-05:** MOFCOM Announcement 2025 No. 66 sets the 2026 fertilizer **import** tariff-rate quota, urea 3.3 Mt (`KB-FERT-117`). No grade moves. Consequence for the letter: leg 1 has no published national referent, so a down-revision can only be read from enterprise-round reporting. The GATES cell text stays Will-gated; PROME slates the WQ.

**8th re-read — 2026-12-02 10:00 ET (T10; GATES review_by 12/03 met one day early because no scheduled source lands on 12/03): NOT FIRED both legs.** Leg 1: no downward revision, cancellation or early window closure found; Jan–Oct exports 4.92 Mt [AFC w/e 20.11]. Leg 2: no floor reimposition found; China prilled $340/mt FOB bid vs $350 seller target, granular $415–420/mt FOB offers [AFC w/e 27.11, MIRROR]. Google News 7-day and a standard web search found no quota, floor or halt item; the Profercy free nitrogen index's newest item is 10/02 (stale). `KB-FERT-164`. Absence rests on free sources. ⚠️ DAEDALUS Gate Basis Sweep #4 (12/01): the letter's definition-surface pointer lands on a SUPERSEDED KB row, leg 2 names no origin, grade or assessor, and leg 1 has no baseline; FERT accepts the findings and brings proposed wording to Will through PROME (memo 2026-12-02). No grade moves on it.

**9th re-read — 2026-12-09 10:01 ET (T10, D:L1379; GATES review_by 12/09): NOT FIRED both legs.** Leg 1: no downward revision, cancellation or early closure found; AFC w/e 04.12 asks only whether China will release an ADDITIONAL quota before the NFL tender (an up move cannot fire leg 1). Leg 2: no floor reimposition found; China prilled $340–350/mt FOB, about $334–335/mt FOB indicated into a separate Indian tender, granular $400–405/mt FOB [AFC w/e 04.12, MIRROR]. Google News RSS (14 and 30 days), two extended web searches and the Profercy free index found no quota, floor or halt notice. `KB-FERT-176`. Absence rests on free sources. **Leg-2 floor-setting date (WQ-834 A hold):** narrowed from UNRESOLVED (6/09 to 9/10) to **INFERRED June 2026**: a Chinese fertilizer company's page dated 2026-07-03 (Keyuan, MIRROR) says the $430/$440 non-India floors were set 'a few days' after the CNFIA removed the $660/$670 floors on the evening of June 6. One source, its own displayed date, no archive copy reachable, and it repeats the 3.3 Mt export-quota mislabel; leg 2 stays HELD for Will (memo 12/09). No grade moves on it.

**10th re-read — 2026-12-16 11:40 ET (T10, D:L1558; GATES review_by 12/16): NOT FIRED both legs.** Leg 1: no dated official notice and no trade report found that China cut, cancelled or closed early an announced 2026 export round; AFC w/e 11.12 carries only speculation about an additional (fifth) quota, unannounced. Leg 2: no floor reimposition found; China prilled just below $335/mt FOB, granular $390–395/mt FOB [AFC w/e 11.12, MIRROR]. `KB-FERT-193`. Absence rests on free sources. **Caveat that travels with the row:** the $660 floor was LIFTED in early June and is kill-on-sight as a live constraint; China offers into India are under $400/mt CFR.

**Leg-2 floor-setting date, second source found 2026-12-16 (WQ-834 A hold; `KB-FERT-194`):** AFC's weekly for the week ending 2026-07-03 (published 7/06) says China 'has effectively established new export floor prices' of about $420 prilled / $430 granular per mt FOB outside India; Keyuan, dated 7/03, gives $430 / $440. Both predate 8/17. This CORRECTS the 9th re-read's 'a few days after June 6': Profercy 6/09 reports no non-India floor then, and AFC w/e 12.06 reports $490 / $480 first. ⚠️ The two early-July sources differ by $10, so a $10 raise between July and 9/10 cannot be excluded. Leg 2 stays HELD. No grade moves on it. **2026-12-16 11:45 ET, on PROME's question: FERT WITHDRAWS the revised leg-2 text in its 12/16 memo and recommends keeping the hold.** Chinese quotes (prilled just below $335, granular $390–395/mt FOB, AFC w/e 11.12) sit about $95 and $45 below the $430/$440 floors relayed 9/10, so any raise would pass the 'above prevailing FOB' test automatically, and whether the floors are still in force or enforced is UNKNOWN. A usable wording needs evidence that the floor restricts shipments.

**Next re-read: 2026-12-23** (T10, with the India tender response), or at the first dated Chinese export notice.
