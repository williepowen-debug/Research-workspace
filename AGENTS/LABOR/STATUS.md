# LABOR STATUS
**Last Updated:** 2026-12-23 10:41 ET *(PROME wake prome-ebe, D:L1837: **claims w/e Dec 19 came out a day early, Wed 12/23 08:30 ET: 181,000. READ, NOT GRADED**; the grade and the Kill B install are line 1723. Kansas count not usable; Texas, Mississippi and Georgia about 6,300 to 7,600 SA short; no score move (24/80); inbox drained; KB-LAB-323 to 329)* · *Prior header verbatim → DETAIL § `status-rotated-20261223`.*
**Status:** 🟡 **LOW-HIRE IS BACK ON THE REVISED DATA; the freeze thesis stays stood down on its letter (v2 fired 11/6; no un-fire letter).** NFP Nov **−6K**, Sep rev **+3K**, Oct rev **+144K** (3-mo avg `141 / 3 = 47.0K`, BLS 12/4) · U-3 4.0% on LFPR 61.8% (89% of the unemployment drop is labor-force exit) · EPOP 59.3% · Claims **181K** (w/e Dec 12, band A; Texas filings down by half in the week) / MA 187,000 · CC 1,683K (w/e Dec 5) · JOLTS Oct hires 5,365K / 3.4%, layoffs 1.0%, NET +163K · ISM Emp Mfg 54.2 / Svs 48.9. ⚠️ CES (hiring stalled) and CPS (EPOP flat, U-6 7.5%) disagree; recorded, not resolved.

> 🔒 **HOT/COLD SPLIT** (2026-09-02): this file is **canonical for every live figure, band, score and open grade**; `STATUS_DETAIL.md` is the cold half — **on demand, NOT a boot read**. Trim/rotation history → DETAIL § `hotcold-split-inventory`, § `status-rotated-20261029`.
> 📅 **READ_CAP rule 7:** re-measure at every closeout append (`python3 scripts/read_cap_check.py --agent LABOR`; this line carries no size figure). Budget **32,550 B**; rotate at ≥24,412 B; stop <22,785 B.

> 🔒 CORE TENSION → `STATUS_DETAIL.md` § `core-tension`. Supply-side context (MARCO) → § `cross-domain`. Bearish-core shape (8/7) → § `matrix-bearish-shape`.

---

## CONVERGENCE MATRIX (16 live vectors · v17 added 2026-10-28 · re-grade basis → DETAIL § `matrix-regrade-notes`)

| # | Vector | Score | Δ | Live state · If-falsified → ACTION |
|---|--------|-------|---|------------------------|
| 1 | WARN pipeline | **3** 🟠 | ↓5 | T-07 on LayoffAlert monthly [2ND] (revived 10/28, Will): **Nov '26 35,142** (page 12/7, revised from 34,241), Oct 23,094; bar >50K. **Letter (WQ-764 A, Will 11/29):** drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08), the initial-claims 4-week MA stays <225K through the sixth week after that week; a smaller cohort is state-level only. Dormant: no qualifying cohort since July (Oracle `800 / 197,000 = 0.4%`). Score 3. Full row → DETAIL § `status-rotated-20261203` L16b |
| 2 | Sector cuts | **1** ⚪ | flat | Challenger **Nov 75,321** (Oct 43,994; highest November since 2022; `80,000 − 75,321 = 4,679` under) — counter 0 of 2. Re-spike >80K/mo ×2 → restore 4 |
| 3 | ISM/survey employment | **1** ⚪ | ↓1 | Graded 10/28 2 → 1 (Sep Mfg Emp 52.7 ∧ Svs Emp 50.1, both >50). **Return letter R3-B (Will 10/28):** both Emp indexes <50 two consecutive months ⇒ 1 → 2 (POST-HOC, weak). **Nov Mfg Emp 54.2 ∧ Svs Emp 48.9 [ISM 12/1, 12/3]: 0 of 2;** earliest fire Jan prints, early Feb 2027. Full row verbatim → DETAIL § `status-rotated-20261213b` L18 |
| 4 | JOLTS hire-rate freeze | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (v2 fired; was 2).** Last read **12/1 (card §3b row 1, no change):** Sep rev NET +69K ∧ Oct P +163K, hires rate 3.4%, layoffs 1.0%, quits 2.1%. Own letters print as record only (NET ≤0 in a month; NET ≤0 ×2 AND hires rate ≤3.2%; hires >5.5M ×2 = thawed: Sep rev 5,469K, Oct 5,365K, `31K` and `135K` short). No re-arm letter exists; re-arming needs Will |
| 5 | AI displacement | **4** 🔴 | flat | ✅ **Graded 12/3 (card cell 4): HOLDS.** Challenger Nov AI `20,992 / 75,321 = 0.27870` ⇒ share leg **resets 0 of 2** (Sep 0.0915, Oct 0.0288 had met it); tech leg **MET for the first time**: `178,450 / 153,536 − 1 = +16.2%`. The legs met in different months, never in one read. Demote needs share <20% ×2 AND tech YTD <+20% in the same read: **cannot happen on the Dec report** (share leg can reach 1 of 2 at most). AI YTD 142,393 ≈ 21% |
| 6 | Long-term unemployed | **1** ⚪ | ↓2 | 🛑 **STOOD DOWN 11/6 (was 3).** ⚠️ Its own data did not improve: LT share **28.0%** [Nov, `1,921 / 6,868`, BLS 12/4] (Oct 27.6%), over the >27% bar; drop letter <24% ×2 not met. The kill overrides this vector, it does not refute it |
| 7 | UI exhaustion / CC grind | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (was 2).** CC **1,683K** (w/e Dec 5, +30K SA; w/e Nov 28 rev 1,653K) ⇒ <1,750K run **4**, record-only (12/17). Return letter: NONE, decided 10/21 (KB-LAB-218) |
| 8 | BLS data degradation | **2** 🟡 | flat | ✅ Graded 12/4 (card §3e): net Sep+Oct rev `(3 − 60) + (144 − 165) = −78K < 0` ⇒ restore counter **RESETS 1 → 0 of 2**, no score move. No downward band exists; none improvised. Sep first→third `3 − 29 = −26K`, inside the bias watch lines |
| 10 | Healthcare | **1** ⚪ | flat | Nov **+17K** [BLS 12/4; 12-mo avg +30K, slowing] (Oct +42K). Net-negative aggregate → T-08, restore 4 |
| 11 | ICE worksite → layoffs | **1** ⚪ | ↓1 | Floor. → 2 only on a **raid-linked WARN/layoff filing — any state, any sector** (letter since 8/21; scope NOT widened, decided 10/21). The TX/FL construction proxy leg graded NOT MET and expired, not re-armed without a base rate (L-15; KB-LAB-219). Full row → DETAIL § `status-rotated-20261203` |
| 12 | Public-sector employment | **1** ⚪ | flat | Federal Nov **−7K** vs ≤−25K T-13 bar: no fire; state −2K, local −3K [B-1, 12/4]; BD-17: payroll line alone never moves it |
| 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **12/17: 181,000, band A (Kill B leg), no score move** — `<200,000` run **4**, record-only. **Return letter R13-c (adopted 10/21):** published 4-wk MA ≥ `1.15 ×` its prior-52-week min ⇒ 1 → 2 — **graded 12/17: `187,000 / 192,250 = 0.9727`, no action**; next min 187,000 ⇒ 215,050, `X ≥ 304,000` (12/24 card §5d). 230–250K single ⇒ → 3 (band C; higher assignment governs). >250K sustained → T-01 |
| 14 | Staffing canaries | **1** ⚪ | ↓1 | Floor. Re-arm on a guide-down from RHI/KFRC/MAN + TEMPHELPS −20K ×2 → 3, T-12 to PROME. Q3 read 11/8 (8-K Ex 99.1): NOT MET (KB-LAB-262 to 264). Full row → DETAIL § `status-rotated-20261203` |
| 15 | Hormuz hiring freeze | **1** ⚪ | flat | Re-arms only on BRENT demand-destruction Path B |
| 16 | Temp employment | **1** ⚪ | flat | −6% YoY revives a LAB-01-class call (Oct +3.0%, FRED) |
| 17 | Payroll momentum | **3** 🟠 | ↑2 | ✅ **Graded 12/4 (card §5): `M = (3 + 144 − 6) / 3 = 47.0K < 50K` ⇒ 1 → 3.** Back to 2 at `50K ≤ M < 100K`, to 1 at `M ≥ 100K`; Jan 8 bars re-solve on that release's revisions: `N ≥ 300 − (S + O)` ⇒ 1, `N < 150 − (S + O)` ⇒ 3. ⚠️ POST-HOC; <50K-equiv led a recession within 12 mo `12/36 = 33%` vs base 18% since 1950, false in 2025-03/06, 2026-02. A threshold read on revised data, not a recession call |

**Total 24/80** (`24/80 = 30.0%`; 22/80 on 12/3, +2 on v17 12/4) · 🔴 1 (v5) · 🟠 2 (v1, v17) · 🟡 1 (v8) · ⚪ 12. ✅ **WQ-634 A (Will, 11/6, `PROME/proposals/2026-11-06_wq627-628-629-634-RULED.md`): v4/v6/v7 at the floor of 1.** The v2 letter names no score; the floor was my reading (card §8.4) and is now his ruling. ⚠️ Long-term unemployment worsened to 28.0%: the rule overrides that line, it does not refute it. No re-arm rule exists; adding one needs Will's word. v9 merged into v6.

---

## KEY THRESHOLDS (durable home; T-numbers = `TRADE.md` §1) · 🔒 retired/no-fire rows + basis → DETAIL § `thresholds-retired-basis` · § `thresholds-nofire`

| Metric | Current | Bands / Trigger | State |
|---|---|---|---|
| Initial claims (MA basis) | **181K / MA 187,000** [w/e Dec 12 · obs 2026-12-12 · DOL 2026-12-17] · window 191/181/195/181 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | **Band A 12/17** (w/e Dec 5 rev 193 → 195K; ΔMA `(181,000 − 202,000)/4 = −5,250` = DOL, mechanical). ⚠️ **State filing outages:** Texas fell 15,047 → 7,309 in the week (−51.4% vs −17.7% a year ago), about 4,400 SA of shortfall against a 4,000 margin; all nine AP-named states 5,463 SA ⇒ about 186,500 without it; of my four confirmed states only Wisconsin reported a hole (about 1,070), the other three are estimates; six states are estimates (CT, MD, NJ, KS, ME, MS). Consistent with an outage, **not attributed**; the ordinary giveback (11–16K in 4 of 4 years) also covers −14K. T-01 `250,000 − 187,000 = 63,000` away · T-02 119,000 away. **Next (Thu 12/24 on FRED's calendar, w/e Dec 19) `R` = 191,000 ⇒ `(X − 191,000)/4`; T-01 bound `X > 443,000`; backlog filings can push it UP by up to about 8,750 and that is not a layoff signal.** 🔴 **OUT 12/23, UNGRADED: 181,000, DOL MA 184,500; Mississippi entered as 0 with no mark** → caveat file §5. RAW SA only |
| Initial claims (bull) | `185,000 − 181,000 = 4,000` below | ≤185K ×5 = Kill B | **2 of 5 with no reset · 1 of 5 with a reset** (12/3: 181,000; 12/10: 193,000; 12/17: 181,000). 🔴 **Not unwritten:** the March letter said "5+ **consecutive clean** sessions + WARN <200 active notices"; a 3/26 auto-commit dropped those words. **RULED 12/19 (WQ-945 B with edits): consecutive.** NOT YET INSTALLED, line 1723 → `inbox/2026-12-19_from-PROME_wq945-RULED-B-with-edits.md` · LAB-22 ✅ TRUE at draw 4 |
| Continuing claims | **1,683K** [w/e Dec 5 · obs 2026-12-05 · DOL 2026-12-17]; 4-wk MA 1,683,500; IUR 1.1%; w/e Nov 28 rev 1,661 → 1,653K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run 4, record-only** (`1,750,000 − 1,683,000 = 67,000` inside). ⚠️ **Corrected 12/18: w/e Dec 5 IS already inside the Texas outage** (weeks claimed reflect the prior week, DOL Handbook 401, ETA 539 chapter; so they were filed Dec 6–12, when Texas was offline). Texas 136,040 → 109,902 (−19.2% vs −11.0% a year ago, FRED 12/18), about 11,100 NSA short; not attributed (KB-LAB-319). A cost/duration gauge, not early warning |
| EPOP (trigger gauge) | **59.3%** [Nov, BLS 12/4]; 3m `59.3 − 59.1 = +0.2` · 6m `59.3 − 59.2 = +0.1` | **T-03 🟠** fell ≥0.3pp/3m · **T-04 🔴** ≥0.5pp/6m AND ≥0.3pp/3m | **Nov NOT fired (bar ≤58.8)**; LAB-18 ❌ FALSE · next T-03 bar Dec ≤58.9 (Sep 59.2); the Jan 8 release carries annual household seasonal revisions |
| U-3 (reported gauge, NO trigger since 8/7) | **4.0%** [Nov, BLS 12/4] on LFPR **61.8%**; LF **−178K** to 170,505K, employed +22K, unemployed −200K, not in LF +295K ⇒ `178 / 200 = 89%` of the drop is exit | T-03/T-04 U-3 bars RETIRED | Card §3b cell ≤4.1 × down = **NO-SIGNAL**. U-6 7.5% (Oct 7.9); involuntary part-time 4,456K (−384K) |
| NFP (revised, L-02) | **−6K** [Nov first print, BLS 12/4]; Sep rev **+3K** (third estimate, was +60K) · Oct rev **+144K** (was +165K) · net −78K; run Aug–Nov 186/3/144/−6; 3-mo avg `141/3 = 47.0K`; prior 12-mo avg +67K (BLS text) | ≥200K ×3 = Kill A · **T-06 = <100K AND (U-3 +0.2pp OR EPOP −0.3pp over 3 mo)** (TRADE.md §1) | Kill A 0 of 3; **T-06 NOT fired 12/4** (payroll leg met; U-3 4.0 < 4.3, EPOP 59.3 > 58.8). Next Fri 2027-01-08. ⚠️ BLS 90% band on one month ±122K (Technical Note): −6K cannot be told from 0 or +100K; the 3-mo average and the revision direction carry the read (KB-LAB-303) |
| ECI | Civ comp **3.4%** / private wages **3.1%** [Q3 · Sep 2026 obs · BLS USDL-26-1620, 10/30] | ≥3.6% pressure real · ≤3.4% with AHE up = composition · 3.5% indeterminate | ✅ Graded 10/30: E1-c, composition branch NOT fired, wedge closed from the AHE side (DETAIL § `eci-q3-grade-20261030`). Next ECI Q4 Fri 2027-01-29: first print on new fixed weights, workers' comp removed (a basis break). Full row → DETAIL § `status-rotated-20261203` L47 |
| AHE (NO band by design) | **$38.10, +3.0% YoY** [Nov, BLS 12/4]; +0.2% MoM; workweek 34.4; Oct rev $38.02 (was $38.00) · REAL AHE −0.7% y/y [Sep, USDL-26-1575, 10/14] | any published change ⇒ 1c packet CARL + HENRY | **3.1 → 3.0 packets sent 12/4.** The real-income read is CARL's · 12/5 check of CARL: same-month real AHE Sep −0.5 / Oct −0.7 on CPI-U (Oct 2025 CPI interpolated), −0.65 / −0.9 on CPI-W; negative on both (KB-LAB-304) |
| JOLTS hires (gross — never without NET) | **5,365K / 3.4%** [Oct P · obs 2026-10-01 · BLS USDL-26-1744, 12/1]; Sep rev 5,469K (was 5,402K) | <5.0M ×2 = T-10 | Not fired: `365K` away on Oct, `469K` on Sep |
| **JOLTS NET** | **+163K** [Oct P] · Sep rev **+69K** (was +83K) · Aug +96K · Jul +18K | >0 both recent months = **v2 LEG C** | ✅ **MET on the rolled pair, graded 12/1** (`5,469 − 5,400`, `5,365 − 5,202`; card `docket/graded/GRADING_CARD_20261201_JOLTS.md` §8.1, record only). The 11/6 fire's LEG C basis survived the September revision |
| JOLTS openings (LEVEL — no band) | **7,739K / 4.6%** [Oct P], **+214K** (Sep rev 7,525K); 3-mo `7,739 / 7,335 − 1 = +5.5%`; finance and insurance `162 / 214 = 75.7%` of the rise | **NO BAND — decided 10/21** (REGINALD 9/29 (b) answered, `0122dd67b`) | Since 2001 a 3-mo fall ≤ −5% led two negative NET months `4/17 = 23.5%` vs base `74/272 = 27.2%` (lift 0.86) (KB-LAB-218). Reported beside NET only; no demand narrative (card rule 3) |
| JOLTS layoffs rate | **1.0%** (1,567K) [Oct P]; Sep rev 1.0% (1,657K, +16K on revision); Oct 2025 1,891K | **≥1.2% ⇒ CARL + REGINALD same-day** 🔴 | `0.2pp` away. Quits Oct 3,300K / 2.1% (Sep rev 3,434K / 2.2%; Jul–Aug 1.9%): the October drop is a giveback from an up-revised September, still above summer (KB-LAB-284) |
| WARN monthly (T-07) | **35,142** affected [Nov '26, effective-date basis, 44 jurisdictions; LayoffAlert chart data, page updated 2026-12-07, read 12/19] `[2ND]`; Oct 23,094; Florida Nov 654 | completed month >50K affected = **T-07** → CARL, REGINALD (graded the following month) | Not fired · `50,000 − 35,142 = 14,858` below · ⚠️ the 12/3 "FINAL" 34,241 was revised: completed months still move · December at the first boot of January · KB-LAB-322 |
| Healthcare NFP | **+17K** [Nov, BLS text; 12-mo avg +30K] | net-negative aggregate = T-08 | Not fired 12/4 |
| Challenger AI share | **27.87%** [Nov, `20,992 / 75,321`; Challenger 12/3]; Oct 2.88% | >40% ×2 = T-09 | 0 of 2. Next report Thu 2027-01-07 |
| FL UR | **4.1%** [Nov(p) · obs 2026-11-01 · BLS USDL-26-1862, 2026-12-18]; 6 straight declines from 4.8% (May), Nov −0.2 significant | >5.0% or 5th rise = T-11 | **Not fired 12/18.** `5.0 − 4.1 = 0.9pp` headroom, 0 rises in a row. Month: unemployed −21,304, employed +21,811, labor force +507 ⇒ jobs, not exit. Since May `23,283 / 75,363 = 31%` is exit. Year: labor force +4,835 on participation 57.6 → 57.3. Payrolls +4,600 (n.s.), +104,100 y/y off a low base. Next: Dec print Tue 2027-01-26. KB-LAB-318 |
| Federal payrolls | **−7K** [Nov; Table B-1 2,677 → 2,670K] | <−25K single OR cumulative >400K = T-13 | MoM leg not fired; cumulative leg long since hit (BD-17: the payroll line alone never moves v12) |

📐 **Payroll revision bias** (ALFRED, 9/7; moves no threshold) → DETAIL § `payroll-revision-bias`.

---

## FED TRAP & THESIS
> No labor-tightness premise under the hike case (7/31, re-read 11/6); rate path → **BOND, HENRY, ORACLE**, never LABOR. Section verbatim → DETAIL § `status-rotated-20261120`.

---

## PREDICTIONS · *`workbook/PREDICTIONS.tsv` = source of truth (vocab `OPEN`/terminal). Per-row basis → DETAIL § `open-prediction-basis`*

| ID | Prediction | Conf | Due | Status |
|---|---|---|---|---|
| LAB-08 | BLS benchmark revision >500K downward | **4%** *(scores as-made 65%)* | Q1 2027 | Preliminary benchmark (8/28) −79,000 [BLS USDL-26-1425] ⇒ band E ⇒ 15% → 4%, mechanical; **resolves on the FINAL benchmark with the Jan-2027 jobs report (Feb 2027)**. Row added 2026-10-21 to match `PREDICTIONS.tsv` |
| LAB-12 | U-3 ≥5.0% Q3–Q4 | **2%** [11/19] *(scores as-made 60%)* | Q3–Q4 | Nov print U-3 **4.0** [BLS 12/4]: needs `5.0 − 4.0 = 1.0pp` on the December print (Fri 2027-01-08). Re-mark owed at that grade, not on a guess today |

✅ Resolved book (LAB-24, LAB-18, LAB-20 to 23, LAB-19; LAB-11 voided): book n=20, mean `5.7988 / 20 = 0.290` · line verbatim → DETAIL § `status-rotated-20261213b`.

---

## EXIT RULES · vintage sweep (C1) re-run 2026-12-23 10:41 ET: 4/4 rails re-read; **claims vintage ROLLED 12/23, ungraded (line 1723)**, others unchanged (graded claims DOL 12/17; Kill A and v2 legs BLS 12/4 and JOLTS 12/1) · prior sweep stamps verbatim → DETAIL § `status-rotated-20261219`, § `status-rotated-20261218`, § `status-rotated-20261217`

- **Kill A:** NFP ≥+200K ×3, revised. 12/4 vintage Sep +3 / Oct +144 / Nov −6 ⇒ 0 of 3. Dormant.
- **Kill B:** claims ≤185K ×5 clean sessions. **2 of 5 with no reset · 1 of 5 with a reset** (181,000 on 12/3 and 12/17, 193,000 between). Cannot fire before 1/7 (no reset) or 1/14 (reset). ⚠️ The March original read "consecutive clean" plus a WARN <200-active-notices leg; both were dropped 3/26 with no ruling found. **Will ruled 12/19 (WQ-945 B with bounded edits). Nothing installed yet:** amend `docket/DRAFT_KILL_B_RULE_20261219.md` and install at line 1723.
- 🔴 **FREEZE-THAW v2 (bull-side kill): FIRED 2026-11-06, card §3d row 1 (LEG A ∧ LEG B ∧ LEG C).** → freeze thesis wrong: v4/v6/v7 stood down, book re-grade requested of TERRY.
  - LEG detail and the 12/4-vintage note (LEG A input gone, Oct +144K; WQ-833 KEPT AS IS 12/4, v2 stays fired, no un-fire letter; re-ask if 2027-01-08 leaves Oct under +150K AND the 3-mo average under 100K) verbatim → DETAIL § `status-rotated-20261213b`.
- **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 12/17: MA 187,000, `63,000` below; LT share 28.0% [Nov, BLS 12/4], `2.0pp` under 30%.
- **KELYA:** no position — $7.5P expired worthless 8/21 (`TRADE.md` §2).

---

## MONITORING CALENDAR · *twin of `docket/CATALYSTS.tsv`*

| Date | Item | Action |
|---|---|---|
| 🔒 Jun 30 – Nov 25 | all graded or decided (claims through 11/25 band B; FL UR 11/20 LAB-23 TRUE; NFP 11/6 v2 FIRED) | rows verbatim → DETAIL § `status-rotated-20261126` (which points on to `-20261108` and `-20261125`) |
| ✅ Dec 1 · Dec 2 · Dec 3 · **Dec 4** | JOLTS Oct: LAB-21 ✅ TRUE · ISM Mfg Nov Emp 54.2 · BLS metro Oct · claims w/e Nov 28 181,000 band A, LAB-22 ✅ · Challenger Nov 75,321, LAB-20 ✅ · ISM Svs Nov Emp 48.9 · T-07 Nov FINAL 34,241 · **NFP Nov −6K, Sep +3K, Oct +144K: LAB-24 ✅, LAB-18 ❌, v17 1 → 3, v8 resets, T-06 not fired** | KB-LAB-284 to 299 |
| ✅ **Dec 10 · Dec 11–12 · Dec 17 · Dec 18** · 🔴 **Wed Dec 23 08:30, RELEASED, UNGRADED** | claims w/e Dec 5 193,000 band B · funded through 2027-03-19 · **claims w/e Dec 12 181,000, band A, Kill B leg, MA 187,000** · **FL UR Nov 4.1%, T-11 not fired** · claims w/e Dec 19 (card frozen 12/17; catch-up caveat on the card, addendum `docket/PREPRINT_CAVEAT_20261224_claims.md`) | KB-LAB-307, 308, 311, 314 to 319; CATALYSTS rows carry the letters |
| 📅 Tue 2027-01-05 · Tue 2027-01-05 · Tue 2027-01-05 · Thu 2027-01-07 · Thu 2027-01-07 · Fri 2027-01-08 · Tue 2027-01-26 10:00 · Fri 2027-03-19 | ISM Mfg Dec · JOLTS Nov · T-07 Dec · ISM Svs Dec (date CONFIRMED in ISM's Nov Services release, 12/3) · Challenger Dec (v5 cannot demote on it) · NFP Dec · state employment Dec (FL UR, T-11) · next funding deadline | R3-B cannot fire on Dec (Nov Mfg 54.2 ≥50); earliest Jan prints, early February; the funding CONDITIONAL on JOLTS and NFP was cleared 12/13 (H.R. 1520 signed 12/12) |

---

## NEXT SESSION PICKUP · *prior slates → DETAIL § `status-rotated-20260924`, § `status-pretrim-20260929`*

0. ⏰ **ARMED FOR NEXT WAKE (2026-12-23 10:41 ET; prior text verbatim → DETAIL § `status-rotated-20261223`):** ① 🔴 **DUE NOW, line 1723: grade claims w/e Dec 19** off `docket/GRADING_CARD_20261224_claims.md`. The release is already out (Wed 12/23); nothing prints Thu 12/24. Read `docket/PREPRINT_CAVEAT_20261224_claims.md` §4 and §5 first. ② **Kill B: amend and INSTALL Will's ruling before that grade** (`inbox/2026-12-19_from-PROME_wq945-RULED-B-with-edits.md`), then memo PROME the wording whole and the count. ③ Build the claims card for w/e Dec 26. ④ **v2: WQ-833 KEPT AS IS 12/4.** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter needs Will's word. ⑤ JOLTS card freeze by 12/29, Challenger and ISM by 12/31, NFP Dec (Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9) by ~1/1. ⑥ Stellantis plant idling from Jan 4: possible temporary-layoff claims in w/e Jan 9 (print about 1/14); no worker count yet. ⑦ Combination watch: update at every card, sweep and grade; scores nothing. ⑧ Client string `research-bot/1.0` only. **www.dol.gov answered HTTP 200 on 12/13 and again 12/17 12:53 ET, so it is open under WQ-897 A**; one request per print is enough. Next funding deadline 2027-03-19.
1. 🔧 Owed, not urgent: BD-32 · BD-42 · L-34 re-check · one `obs` token per live row. Full prior line → DETAIL § `status-rotated-20261203` L107.
2. 🔒 **Reader guard (L-33 / L-24):** grade release-day figures through `scripts/fetch_primary.py URL --expect <fig>` — never from a fetch-tool summary; run it with `.venv/bin/python3` (system python lacks pdfminer ⇒ UNKNOWN). Full text → DETAIL § `status-rotated-20261029`.
3. 📌 PARKED: CA SB 951, fold-by 2027-01-15. WQ-764 answers to PROME 11/29 (LAB-04 token and K55/K58/K59 are not decisions for Will) → DETAIL § `status-rotated-20261203` L109.

## BOTTOM LINE

*Prior bottom lines and their DETAIL sections → DETAIL § `status-rotated-20261213b`.*

**2026-12-18 16:09 ET — Florida's unemployment rate fell to 4.1% in November, the sixth straight drop, and this month's fall came from more people working, not from people giving up looking.** The national picture is unchanged: hiring stalled, layoffs low, score 24 of 80. ⚠️ Three limits on the Florida number: payrolls rose only 4,600 (too small to tell from zero), the one-percent yearly job gain is measured from an unusually low autumn 2025, and the survey week ended before the mid-November floods began. Over the year Florida's labor force barely grew while a smaller share of adults took part, so the yearly improvement flatters the state more than the monthly one does. **What I expect next:** Florida between 4.0% and 4.2% in the December report (January 26); a rise to 4.3% or more would point to the floods or the thin payroll gains. On national claims, another low print on 12/24, about 174,000 to 190,000, still clouded by Texas, whose filing site I have not seen restored; if it jumps instead, check Texas first.

**2026-12-23 10:41 — The new claims number is out a day early and is not graded yet. Kansas's count is an estimate and tells us nothing about Kansas layoffs. It barely matters nationally.** What matters is three states with no warning mark: Texas, Georgia and Mississippi, which went in as zero. Together they leave the national figure about 6,300 to 7,600 too low, so a low number this week is not proof of a strong job market. **What I expect next:** the figure for this week is revised up when Mississippi reports, and catch-up filings lift late-December and January weeks. That lift would not be a layoff signal.

**Next — claims grade w/e Dec 19 (due now, line 1723) · Thu 12/31 claims (FRED calendar, not re-read) · Tue 2027-01-05 JOLTS · Fri 2027-01-08 NFP December · Tue 2027-01-26 Florida December · 2027-03-19 next funding deadline.**
