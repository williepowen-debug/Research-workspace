# SAM STATUS

**Last written: 2026-11-30 00:4x ET (clock, `date` 00:44)** — desktop, Will-launched session, Claude Code / Opus 5.5; research only, $0. Each table row keeps its own source clock. Superseded header and view blocks → `STATUS_ARCHIVE.md`; reference detail (SoftBank Q2 record, older intervention evidence, SAM-33 October audit) → `STATUS_REFERENCE.md`.

## VIEW (current)

| | |
|---|---|
| **View** | **No Japan-led carry unwind** (re-tested 11/6, 11/10, 11/18, 11/25, 11/29: unchanged). The live risk sits at **USD/JPY 160 and a Japan-funded MOF operation**, not an unwind. Speculators are net LONG yen (CFTC 11/17 +116,317), so the short-yen fuel of August 2024 is absent. Thesis v1.7: the carry-convexity tail was retired to LOW on 8/7; no successor frame; **book FLAT** (last Will confirmation June 29; not a broker reconciliation). |
| **What changed (11/29–11/30)** | Ueda's Nagoya text (BOJ primary, 11/30 10:05 JST) volunteers "each MPM, including the next meeting" and turns the risk balance to the upside; **the press conference (13:30 JST) walked the date signal back: the comments "aren't intended to signal anything on December" (investingLive 14:26 JST, REPORTED, single English source; not yet in Japanese wires)**, while repeating "including the next meeting" and the upside-risk focus. **Totan December 76% → 87%** (11/30 11:15 JST). USD/JPY did not react (159.37–159.66, vendor 5m bars). 2Y auction BTC 3.478×, under its 7-auction average 4.04×. |
| **Waiting on** | Japanese-wire or BOJ-transcript confirmation of the press-conference line; Totan 15:15 JST chart (first post-conference pricing); BOJ December purchase dates 17:00 JST (SAM-33); **MOF monthly intervention total ~19:00 JST** (SAM expects ¥0, about 85–90%, unscored); CFTC 11/24; then 10Y 12/3, 30Y 12/8, Tankan 12/14, **BOJ decision and National CPI 12/18**. |
| **What would change the view** | A completed USD/JPY close above 160 or a non-zero MOF total (intervention leg live); a 2%+ yen gap in a session (unwind check); a press-conference or Tankan signal against December; the 30Y back above 4.0% with a SOFT 12/8 auction. |
| **BOJ December** | **SAM about 75% hike to 1.5%** (unscored; band **H2, hawkish, no date**, graded on the press conference; was ~85% on the text) vs Totan 87% (11:15 JST, before the press conference): **SAM now ~12 points below pricing**, the gap flipped sign since 11/29. ⚠️ Rests on one English paraphrase. → `research/outputs/2026-11-29_evening/UEDA_SPEECH_GRADE.md` §9. |
| **SoftBank** | Rolled LTV 23.1–23.6% at Arm $171.55 (11/27); 25% at Arm ~$143–150; S&P's own basis is higher (reported above 30% vs a 35% trigger). Detail below; Q2 record → `STATUS_REFERENCE.md` § SOFTBANK Q2. |

🆕 **11/29 re-roll (supersedes the 11/25 figures for current use; the 11/10 grade stands):** at Arm $171.55 (11/27 close) / USD/JPY 159.515 / SBKK ¥234.3, all else at 9/30: **23.1% / 23.4% / 23.6%** (no drift / + carry / + SB7); ABB brackets 24.3% / 24.8%; 25% at Arm $142.9 / $146.3 / $150.2 (ABB $160.0–167.8). S&P's own basis is higher (reported above 30%; desk analog gross-of-ABF 30.6% at Arm $181.49 on 11/10); its 35% trigger is about 4–5 points away on that analog, roughly Arm $100–115 (INFERRED, not S&P's method). → `research/outputs/2026-11-29_catchup/CATCHUP_READ.md` §3. The 11/25 re-roll block → `STATUS_ARCHIVE.md`.

**SoftBank Q2 FY2026 (graded ✅ ESTIMATE CONFIRMED 11/10):** reported LTV 15.9% at 9/30; full record, loss investigation, ratings and FX sensitivity → `STATUS_REFERENCE.md` § SOFTBANK Q2. ⛔ Never "SoftBank reported 22%".

## LIVE MARKET DATA

| Instrument / release | Level and observation date | Assessment / limit |
|---|---|---|
| USD/JPY, completed London-label sessions | 🆕 **11/25 159.213 (H 159.496 / L 158.656, range 0.840) · 11/26 159.274 (range 0.392) · 11/27 159.515 (H 159.595, range 0.460, 23 bars, Friday)** · 11/18 159.399 · 11/19 159.738 (H 159.970) · 11/20 158.512 (range 1.433) · 11/23 158.999 · 11/24 159.290 · 11/12 159.858 (H 160.044) · 11/13 159.686 (H 160.188) | Own hourly aggregation (pulled 11/29 06:16Z), bar count checked; CSV `research/outputs/2026-11-29_catchup/`. ⚠️ `fetch.py` daily is unreliable for sessions. |
| Crosses, completed 11/27 sessions | 🆕 EURJPY 174.479 / GBPJPY 208.996 / **AUDJPY 106.075** (11/25 AUDJPY range 1.800 vs USD/JPY 0.840: the risk-cross carried the selloff) | Own hourly aggregation; not a synchronized attribution study. |
| BOJ meeting OIS **11/30 11:15 JST** (Totan, SAM visual review 11/30 00:0x ET, SHA `89ec113b…`; after the speech text 10:05 JST, BEFORE the 13:30 JST press conference) | 🆕 **Dec 87% / OIS 1.4450%; Jan 15%; Mar 44%; Apr 25%; Jun 24%; cumulative Jan 1.02, Apr 1.71, Jun 1.95 hikes** (11/27: Dec 76%, Jun 1.78; 11/25: Dec 71%; 11/18: Dec 84%) | Arithmetic chain checked (each difference = OIS step; base 1.2277 matches 11/27), live hash validated, 5 rows ingested. Incremental 25bp equivalents ≠ probabilities; counts ≠ probabilities. Indicative OTC medians, JST assumed. ⚠️ 11/26 chart unobserved. Valid to the 12/18 decision, four-day age limit (next review by ~12/1). |
| JGB curve, **MOF 11/26** | 🆕 **2Y 1.747 / 5Y 2.073 / 10Y 2.704 / 20Y 3.615 / 30Y 3.956 / 40Y 4.049%** · 11/25 1.731 / 2.070 / 2.713 / 3.635 / 3.998 / 4.095 · 11/24 1.783 / 2.141 / 2.781 / 3.668 / 3.990 / 4.047 · 11/17 1.878 / 2.274 / 2.925 / 3.787 / 4.069 / 4.101; 11/17 → 11/26: 2Y −13.1bp, 10Y −22.1, 30Y −11.3 (bull move while December pricing held 71–84%) | MOF basis. Peak 30Y 4.082 on 11/18. Vendor on-the-run prints are a separate basis, never differenced against MOF. |
| Long-end auctions (frozen 9/11 bars) | 🆕 **2Y 11/30 (#491, 12:35 JST, after the speech): BTC 3.478×, lowest 1.831% / average 1.820%, tail 1.1bp, orderly** (descriptive; auction yield is not the MOF-curve basis, no bp difference quoted vs 2Y 1.747 on 11/26) · **40Y 11/25: BTC 2.625× (¥786.5B / ¥299.6B), highest yield 4.090%** (descriptive, no grade; lowest of four 2026 40Y BTCs: May 2.702 / Jul 2.824 / Sep 3.096) · **20Y 11/18 (#198): BTC 3.640× (¥1,914.0B / ¥525.8B); lowest 3.782 / average 3.756%; tail 2.6bp → SOFT on the tail leg** (margin 0.6bp, not precision-limited; BTC leg passes). **30Y 11/10: BTC 3.356×, tail 2.4bp → SOFT on both legs.** 20Y series: 10/20 FIRM · 11/18 SOFT. 10Y linker 11/16 BTC 2.696× (descriptive). 5Y 11/12 BTC 3.671×, tail 0.40bp | MOF. Two SOFT long-end prints in eight days with the 30Y above 4.0: thinner demand at these yields, not a failure (BTC ≫ 2.0). Script label 'Orderly' ≠ the registered grade. |
| CFTC legacy JPY, **11/17** | **Net +116,317 LONG**, Δ −6,796 (inside deadband); L 258,756 / S 142,439; OI 390,361 · 11/10 +123,113 · ⚠️ 11/24 report not published at the 11/29 boot (holiday week; release day INFERRED Mon 11/30) | Speculators long yen into the 160 approach: no short-yen fuel. Old short-side gates void. |
| MOF weekly foreign LT debt | 11/1–7 −¥537.6B · 11/8–14 −¥440.7B · 🆕 **11/15–21 +¥423.5B net buying** (live CSV, boot 11/29) | Inside the ¥1.5T one-week bar. Designated reporting investors, not insurer/UST-only. Week 11/22–28 about 12/3. |
| MOF **October** investor-type, updated **Nov-10** (PRIMARY, `monthb3.csv`) | Life insurers **+¥62.3B net BUYING** (acq 702.9 / disp 640.7; Sep −288.6 · Aug −137.3 · Jul −10.6 · Jun −41.3 · May +17.9); banks (banking acct) −¥833.5B; banks+trust (trust accts) +¥777.4B; all sectors +¥457.2B | First lifer net acquisition since May; September's selling not extended. Sector aggregate: no named institution, not UST-specific. Channel 1 test untouched (stays RETIRED). Sep values reproduced exactly, so the column map holds. |
| US–JP differential, **11/24** | 🆕 **5Y 2.549pp / 10Y 2.129pp** · 11/17 2.626 / 2.175 (peak 11/12 2.741 / 2.259) | `rate_differential.py` (US par fetch failed at boot, succeeded on retry). SAM-41 resolved; descriptive. HENRY/BOND own the US leg. |
| Brent (vendor) | BZ=F **$90.84** (11/27 19:44 UTC, vendor, not a settle; February contract after the 11/18 vendor roll; BRENT reports January settled $96.57 on 11/26) | ⚠️ Roll inside the lookback: no percentage across it. Oil-benchmark repair still owed. BRENT owns marks. |
| October trade balance, Customs sokuho (11/18) → **kakusoku ingested 11/29 boot: −¥480.7B; crude and ME volumes unchanged (11,273 / 8,972 thousand kL), so the 79.6% ME share is CONFIRMED at the kakusoku** | sokuho −¥476.5B; crude VOLUME 11,273 thousand kL **−0.7% y/y**, value +60.5%; LNG 4,273 kt −26.1%; **ME crude volume 8,972 thousand kL = 79.6% of crude volume** (Sep 62.0%, Aug 62.6%; own arithmetic) | Value rise is price, not volume. ⚠️ The script's "Phase 1 back online" branch and "$114/bbl vs $95 (+20%)" sit on the Brent proxy whose repair is owed: not a cost finding. Sept −¥556.5B. |
| CPI, 2025 base (e-Stat) | 🆕 **Tokyo Nov 2.8 / 2.9 / 2.5** (headline / core / core-core; boot ingest 11/29; core up on the end of energy subsidies, core-core −0.1) · National Oct 2.3 / 2.2 / 2.2 · Tokyo Oct 2.8 / 2.6 / 2.6 | Tokyo core-core still 0.3 above National Oct. Next: National Nov 12/18 (decision day), Tokyo Dec 12/25. |
| FXY / VIX | FXY **57.44** (11/27 18:00 UTC, vendor). FXY options snapshot **11/29**: 12/18 ATM IV **13.16%** (11/18 12.34%; boot labels it event premium). VIX closes 11/25 28.29 · 11/26 26.80 · 11/27 23.81 (vendor) | Read sign, not level (KB-183). HENRY owns US vol. |
| Funding / credit, FRED first-published | 🆕 SOFR **3.95% (11/25)** vs IORB **3.90%** = **+5bp** (11/18 +0, 11/24 +4); HY OAS **377bp (11/26)**, 11/17 343 · 11/19 352 · 11/20 376 · 11/23 363 · 11/25 377 (FRED pull 11/29 19:01 ET) | SOFR 11/26–27 not yet published. HY widened 34bp in the AI-credit week (11/17→11/26). LIQUID owns the read. None measures offshore yen FX swaps. |

## CHANNELS · BOJ · FED

BOJ policy rate **1.25%** (hiked 9/18; held 10/30, 8–1, Takata for 1.5%). **Ueda, Nagoya 11/30 (text, primary):** "will continue to raise"; underlying inflation "generally consistent" with 2%; upside risk now the focus; decisions "at each MPM, including the next meeting" (the 12/2025 text named the date and "pros and cons of raising"; this one does not); monthly CPI may top 3% toward fiscal year-end. **Tamura 11/26 (primary):** base pace 0.25% "once every few months" toward a ~2% neutral. Pre-December record (October quiet period, Diet, Bangkok, pre-meeting reporting) → `STATUS_ARCHIVE.md` (11/30 rotation). **SAM-33:** outright purchases audited at the record through 11/27, all on plan dates and sizes, falsifier un-fired; October audit detail → `STATUS_REFERENCE.md`.

**Channel 1 RETIRED.** Reactivation requires direct net foreign-credit SALES across ≥2 windows at ≥2 of the registered Big-3/Norinchukin set. **H2 FY2026 insurer plans (REPORTED interviews Oct 15–26, PLANS not executed flows):** in Reuters' 10-major roundup (10/27), yen-bond balances fall at 4 (Nippon, Dai-ichi), rise at 3 (Taiyo, Fukoku) and are flat at 3 (Meiji Yasuda, Japan Post Insurance). Super-long buying is mostly low-to-high-coupon **swaps**, not net new money; Meiji Yasuda calls 30Y at 4% attractive. Open foreign bonds are **cut** at Dai-ichi, Meiji Yasuda, Sumitomo, Fukoku and Taiju; flat at Asahi (reversing a planned cut); **flat to up at Nippon Life**. Hedged books are tilting to floating/private credit. **No insurer stated a UST-sale plan.** Year-end USD/JPY 155–162 (Nippon 160), so no repatriation-forcing yen view. Channel 1 reactivation test **not met**. These are the counter-signal's context, not its refutation: September's executed sector dispositions (−¥288.6B) stand. Profiles → `insurers/TRACKER.md`; detail → sweep §5.

**Fiscal:** food-tax/support bill (8→1% from Apr-2027 for two years) in Lower House deliberation since October 20; the ruling bloc aims to enact by session end Dec-12, funding (~¥10T over two years) unspecified, minority in the Upper House. **A bill, not enacted policy.** A second FY2026 supplementary is reported as "small-scale"; no JGB issuance-plan change or rating action found Oct 20–29.

## US TRANSMISSION — working interpretation, October 20 (unchanged)

**Orderly allocation adjustment is consistent with the evidence; the funding link is not established.** Slower reinvestment removes buying support; active sales add pressure; other buyers and US fundamentals set the net. US asset identity, maturity, hedges and yen conversion remain unknown. A separate fast yen/funding shock could force leveraged equity sales, and Treasuries can rally in that stress while credit weakens. Common JGB/UST moves alone do not establish Japan-led transmission. Mechanisms → `thesis/THESIS.md` § US TRANSMISSION.

## INTERVENTION STATUS

🆕 **11/29:** no rate check or intervention REPORTED 11/18–11/28 (WALTER lane 11/25–11/27, no item; own press search 11/29 found nothing dated after 11/13). USD/JPY closed the week 159.515. MOF's monthly total (10/29–11/26) is due Mon 11/30; SAM still expects **¥0, about 85–90%** (unscored). Not yet published (checked 20:55 ET 11/29: index newest `20261030e`; `20261130e` 404); expected ~19:00 JST 11/30 = 05:00 ET.

## KEY THRESHOLDS

| Condition | Current observation / consequence |
|---|---|
| USD/JPY 160 / <155 / <147 | 🆕 **No touch since 11/13 (H 160.188 / C 159.686).** Completed sessions 11/16–11/27 closes 158.512–159.738, highest H 159.970 (11/19); **11/27 close 159.515, 0.485 yen under**. Last close above 160: 9/1. Grade record for 11/12 → `research/outputs/2026-11-12_usdjpy160/GRADE_160_20261112.md`. Investigation levels; no automatic entry. |
| Fast yen move ≥1.5–2%/day or ~2–3 yen in 1–2 sessions | 🆕 11/12–11/27: largest range **1.433 yen (11/20, toward yen strength)**; 11/25–11/27 ranges 0.840 / 0.392 / 0.460. Not fired. |
| JGB 10Y 2.40 / 30Y 4.0% | 🆕 10Y **2.704** above; **30Y 3.956, under 4.0** (MOF 11/26; above 4.0 11/13–11/20, peak 4.082 on 11/18; 3.998 on 11/25). Next long-end tests: 30Y auction 12/8, 20Y 12/17. SAM-33's activation (August) is historical and stays lifted. |
| JGB 30Y 4.5% | **54.4bp away** (MOF 11/26); disorderly-impairment mechanism contested. |
| One-week foreign LT-debt selling >¥1.5T | 11/15–21 **+¥423.5B** net buying: inside. |
| VECTOR-5 | **NONE**; oil benchmark repair owed. |
| Retired CFTC −108K / −140K / −153K | Moot at net +116,317 LONG (11/17). |

USD/JPY basis: WQ-162 own hourly bars, completed London-labelled sessions → `STATUS_REFERENCE.md` § USD/JPY MEASUREMENT BASIS.

## CARRY UNWIND PROBABILITY

August 7 **7d~3 / 30d~8 / 60d~13** is a **historical decomposed assessment**, not a current forecast; no fresh probability system declared. Two live stress tests passed without a Japan-led unwind signature: the 10/22 Asia selloff (yen modestly stronger, orderly) and the 10/26 Brazil shock (yen weaker; BRL/JPY −6.5% vs MXN/JPY +1.4% per WALTER's intraday snapshot). Offshore yen basis still missing.

## WHAT TO WATCH

| Date / clock | Next observation |
|---|---|
| Mon Nov-30 | ✅ Ueda speech text READ 11/29 20:5x ET (H1 on the text) (`UEDA_SPEECH_GRADE.md`). ✅ **Press conference 13:30 JST READ (REPORTED): band H2, about 75%** (`UEDA_SPEECH_GRADE.md` §9.5). CFTC 11/24 (release day INFERRED). |
| Dec-1 / Dec-3 | Totan chart review by ~12/1 (age limit). MOF weekly 11/22–28; 10Y auction 12/3. SoftBank: Arm, any TDnet filing naming a sale or hybrid, ABB close, any S&P action. |
| Nov-30 | **MOF monthly intervention total (10/29–11/26), the only official confirmation of any operation around the 160 touches**; BOJ December purchase dates 17:00 JST (SAM-33); 2Y auction. |
| Dec-8 / Dec-14 / Dec-17–18 | 30Y auction and Q3 GDP 2nd prelim (12/8) · Tankan (12/14) · 20Y auction (12/17) · **BOJ MPM decision and National Nov CPI (12/18)**. Then Tokyo Dec CPI 12/25, SoO 12/28, MOF monthly total ~12/30. |

Full forward feed → `docket/CALENDAR.md` / `docket/CATALYSTS.tsv`. Still owed: oil-benchmark repair, direct offshore basis, matched intraday Sep attribution.

## POSITION — FLAT (last Will confirmation June 29)

No FXY position was opened under the retired convexity-tail episode; $0 was at risk in that frame. No new broker reconciliation, entry, roll or execution. Re-entry requires a separately argued thesis, review and Will approval; trade construction belongs to TERRY.

## PREDICTIONS

**16 CONFIRMED / 16 FAILED / 1 special / 1 qualified / 1 OPEN [SAM-33]**, 35 validated rows; canonical `thesis/PREDICTIONS.tsv`. No change 11/29 (SAM-33 ops audited through 11/27, recorded here; the BOJ December view in the catch-up read is unscored). No change 11/25 or 11/18; 11/10: no prediction moved, no mark or terms changed.

- **SAM-33:** 72%, no emergency/unscheduled cap of a GRADUAL super-long rise through Dec-31. October audited complete at the record, falsifier un-fired. A disorderly-spike response and scheduled taper adjustments are excluded. 🆕 **November audited at the record 11/18** (`ope20261104`–`ope20261118`): outright purchases only 11/4 and 11/11, each on its `mpr261030c` date at the Sep-30 plan size; no fixed-rate or unscheduled purchase while the 30Y rose through 4.0 (largest day +6.4bp, gradual). **Falsifier un-fired through 11/18.** 🆕 **11/19–11/27 audited at the record 11/29** (`ope20261119`–`ope20261127`): outright purchases only 11/19 (3–5Y ¥290.0B, 5–10Y ¥305.0B, 25Y+ ¥75.0B) and 11/26 (3–5Y ¥290.0B, 10–25Y ¥85.0B, linkers ¥30.0B), each on its `mpr261030c` date at plan size; other days securities lending, a ¥800B pooled-collateral supply 11/24, zero-take-up dollar op. **Falsifier un-fired through 11/27.** December dates due 11/30 17:00 JST.
- **SAM-42:** 🔴 **RESOLVED FALSE → FAILED** (graded after 2026-10-31 23:59 JST): BOJ statement `k261030a.pdf` (Oct 30, 12:02 JST) set the target at **around 1.25%**, 8–1; the only MPM in the window. As-made **25%** P(hike): SAM's lean against October was right; Brier **0.0625** (frozen Totan 9/29 reference 36% would score 0.1296). Neither re-mark trigger ever fired. The decisive information (market to 2% by 10/29) arrived after registration — the score credits the as-made call, nothing more. → `research/outputs/2026-10-31_boj/BOJ_1030_READ.md`.
- **SAM-28:** RESOLVED QUALIFIED / NO-VERDICT. **SAM-39:** TRUE-IN-LETTER / FALSE-IN-SPIRIT; successor owes a SHAPE leg.
- **SAM-31:** yen-haven re-couples by Sep-18, 35%, 🔴 **RESOLVED FALSE — always cite WITH its qualification**: interpretive owner judgement on same-clock evidence (n=24 risk-off, yen stronger 7 = 29.2%). ① strict single-episode reading = **QUALIFIED** (9/8–9/9 attribution OPEN); ② a window mean cannot exclude a LATE return; ③ 7/13 unresolved. **Matched intraday cross-pair data settles ①–③ and is owed; if obtained the row is re-openable.** → `STATUS_ARCHIVE.md`; [ruling](docket/2026-09-19_CATO-R4-RULING.md).
- RED VX-026: **RESOLVED-CONFIRM-DEAD** effective 2026-08-07 (RED S53 conceded SAM's reading, 10/15). CH-012 open through the Dec-30 MOF close.

Thesis **v1.7** · peer synthesis → `NEXUS_BRIEF.md`.
