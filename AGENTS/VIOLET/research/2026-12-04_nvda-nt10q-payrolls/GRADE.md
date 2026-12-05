# 12/04 grades: the Nvidia 10-Q deadline (NT 10-Q filed instead) and November payrolls; letters VIO-PRED-12 and -13

**Written:** 2026-12-04 20:0x ET (`date` 20:00:18 ET at the start of writing), VIOLET session violet-579b (Claude Code, Opus 5.5, laptop), woken by PROME for two CATALYSTS rows due 12/04. KB-VIO-422, KB-VIO-423. Fired rows with grades: [catalysts-fired.tsv](catalysts-fired.tsv). Base-rate script: [base_rates.py](base_rates.py).

## 1. Sources read tonight (each by me, at the source)

| Item | Value | Source, time read |
|---|---|---|
| NT 10-Q (Form 12b-25), Nvidia, period ended 10/25/2026 | accepted 2026-12-04 16:45:13 ET; Part II box (b) ticked (10-Q within 5 calendar days of the due date = 12/09); "did not result in a misstatement of NVIDIA's previously issued historical consolidated financial statements"; FY2026 ICFR conclusion, PwC's ICFR report and Q1/Q2 FY27 disclosure-controls conclusions "should no longer be relied upon" (determined 12/03); "re-evaluating certain shipments of controlled products in Taiwan"; Part IV(3) points to the 11/17 8-K results | EDGAR, accession 0001045810-26-000095, `q3fy27nt10-q.htm` and index headers, 19:5x ET, SEC client string via `scripts/sec_contact.py` (200 OK) |
| November payrolls | 159,209K (P) vs 159,215K October (P): **−6K**, first print 12/04; unemployment 4.0% (Oct 4.1) | BLS public API CES0000000001, LNS14000000, 19:56 ET [first print 12/04; revised with the December and January releases] |
| QQQ close | 672.16 [12/03] → **654.41** [12/04], **−2.64%** | `fetch.py` 19:56 ET + yfinance daily, vendor |
| NVDA close | 150.57 → **138.81**, **−7.81%**; extended hours 133.84 at 19:55 ET (−3.6% further) | same, vendor; extended-hours bars are thin |
| Intraday path | QQQ 661.07 at 08:20 (−1.65% pre-print), 661.54 → 663.30 from 08:25 to 08:35 (**+0.27% across the payroll release**), 656.69 at 10:00 after the 09:56 Semafor-relay 10-Q delay report (WALTER SIG-W-20261204-002); VIX low 18.98 at 07:55, 19.30 at 08:30, high 22.42 at 14:25 | yfinance 5-minute bars incl. extended hours, vendor |
| Vol surface 12/04 | VIX9D **22.55**, VIX3M **22.54**, VIX6M **23.48**, VVIX **101.44**, VXN **30.33**, COR1M **15.00** | Cboe History CSVs, 19:56 ET (12/04 rows posted) |
| VIX 12/04 | **21.67** | vendor close (yfinance, `thresholds.py`); Cboe VIX_History.csv ends 12/03 at 19:56 ET: TICK |
| SKEW | **155.07** [12/03 History, corrected from 152.80 TICK], 152.23 [12/04 quote, TICK] | Cboe History; backfill.py corrected two 12/03 cells (VIX 18.40 → 18.46, SKEW 152.80 → 155.07) |
| VX futures settles 12/04 | Z6 (exp 12/16) **20.6876** (19.0638 prior); F7 **21.207**; G7 **21.5535**; M1:M2 adj +2.51% | Cboe CFE quotes endpoint `settlement` field, 19:57 ET |
| CFTC VIX futures, as of 12/01 | leveraged money net **−35,622**, p35.9, NORMAL (from −54,477, p17.3, ELEVATED_SHORT [11/24]) | `cftc_cot.py` via boot.py |
| MOVE | 89.43 [12/02], 92.72 [12/03], 90.43 [12/04] | yfinance only, UNCORROBORATED (investing.com disabled). My 12/03 STATUS carried 91.90 for 12/03; the vendor bar now reads 92.72 |
| HY OAS | 348 bp [12/03 first published]; CCC 13.50%; IG 93 | FRED cache, latest observation 12/03 [LIQUID owns] |

## 2. Row 1, Nvidia 10-Q filing deadline [HIGH]: carrier test NOT MET

Rule as written on the row: *does VIX9D/VIX stay above 1 into the filing, and does a higher VIX close than 35.89 come first (VIO-PRED-11)?*

| Close | VIX9D/VIX | Basis |
|---|---:|---|
| 11/20 | 1.1346 | History |
| 12/01 | 1.0078 | History |
| 12/02 | **0.9663** | History |
| 12/03 | **0.9745** | History (VIX corrected to 18.46 tonight) |
| 12/04 | 1.0406 | VIX9D History / VIX vendor, TICK |

- Leg 1 NOT MET: the 11/20 front premium did not carry; it went under 1 on 12/02 and 12/03. The 12/04 re-bid was new pricing on the day's chip selloff (premarket OpenAI revenue report, then the 09:56 ET delay report), not the old premium surviving.
- Leg 2 NOT MET: no VIX close above 35.89; highest since is 28.29 [11/25].
- No 10-Q to grade. The notice says the 10-Q comes within the extension: **re-dated to 12/09** as a new CATALYSTS row (the old row named 12/09 under a 12b-25 notice). Whether it is filed is VULCAN's grade.
- What the notice changes for vol: the restatement tail that carried 11/20 is answered in the issuer's words for past statements; open are the CEO investigation, the withdrawn control assurances and the Taiwan export-control shipment review "and any associated accounting" effects. That is single-name risk first: NVDA −7.81% vs SPY −1.50% and COR1M 15.00 (low implied correlation) on 12/04.

## 3. Row 2, November payrolls [MEDIUM]: straddle exceeded 2.2×, but not by payrolls

| Grade input | Value |
|---|---|
| QQQ close to close vs the 1.20% straddle (KB-VIO-420) | **−2.64%, 2.20× the straddle** |
| QQQ across the release, 08:25 → 08:35 ET | **+0.27%**, inside the straddle |
| VIX close / change | 21.67 vendor TICK, +17.39% vs 18.46 [12/03 History] |
| VIX9D/VIX on the close | 1.0406 (under my 1.05 carrier line) |
| NVDA vs its 3.48% straddle | −7.81%, 2.24× |

Reading: the 1.20% straddle was fair for the payroll print and cheap for the day, because the day carried a second event (Nvidia's filing) that QQQ's straddle shared, which I wrote on 12/03 for NVDA ("10-Q and payrolls share it") and did not price into QQQ. My 12/03 change-my-mind condition "payroll-day QQQ move over 2% with VIX up" is **MET on its letter** and not on its premise (the move did not come from payrolls). HENRY and TERRY read the day the same way.

## 4. Standing reads on 12/04

| Read | State | Basis |
|---|---|---|
| Regime label | **RISING_VOL, PROVISIONAL** (from LOW_VOL on History 12/01 to 12/03: 19.26, 18.38, 18.46) | VIX 21.67 vendor TICK over the 20 band line; confirm on Cboe History 12/04 |
| Coiled spring (DIET +10/−2/−10, STRICT +10/−5/−15, 20 sessions) | **NOT MET**: 12/03 SETTLE ΔSKEW +4.17, ΔVIX +1.85, ΔVVIX −2.23; 12/04 TICK ΔSKEW +2.86, ΔVIX −6.51, ΔVVIX −33.55 | SKEW is the binding leg. Earliest arming still about 12/17 to 12/18 (12/17 needs SKEW ≥ 152.84 and VIX ≤ 22.56; 12/18 SKEW ≥ 150.86, VIX ≤ 26.44), KB-VIO-418 |
| VIX curve | **Front event hump, contango behind it**: VIX9D 22.55 > VIX 21.67 < VIX3M 22.54 < VIX6M 23.48; VIX3M/VIX 1.0401 (flattening zone, not inverted); spot over Z6 20.69 < F7 21.21 < G7 21.55 | The futures price VIX about 1 point lower by the 12/16 expiry, after the 12/09–12/10 events |
| Cheap-tail | 12/03 SETTLE **ARMING 3/4**; 12/04 TICK **DORMANT 2/4** (VVIX 101.44 over 90 and VIX over 16) | `cheap_tail.py` legs, my count on the TICK row |
| VIX3M/VIX inversion row | NOT MET | 1.0401 |
| VVIX 120 row | NOT MET | 101.44 |
| VIX +30% in 5 days, credit flat | NOT MET | 21.67 vs 18.38 [12/02] = +17.9% over the 5 sessions' low |
| GATE-LIQ-076 (LIQUID's gate) leg (c), MOVE over 85 while VIX under 20: my MOVE record | 12/02 MOVE 89.43 with VIX 18.38: the observation supports MET; 12/03 MOVE 92.72 (I carried 91.90) with VIX 18.46: MET either way; **12/04 NOT MET** (VIX 21.67 over 20) | MOVE yfinance only, UNCORROBORATED. LIQUID grades the gate on VIXCLS first published |

## 5. Forward view into Wed 12/09 (Fed 14:00 ET and the Nvidia 10-Q deadline) and through Thu 12/10 (CPI)

**Expect (about 60%):** VIX opens higher Monday (NVDA −3.6% and QQQ −1.0% in extended hours), the front stays bid into 12/09 with VIX9D over VIX, and volatility is sold once the 10-Q files and the Fed passes without surprise, as it was through the 12/03 testimony and the 10/28 FOMC: VIX about 19 to 22 by the 12/10 close. The futures already price this: Z6 settled 20.69, under spot 21.67.
**Why:** the notice took the restatement question off past statements; what is left is a single-name governance and export-control story, and index implied correlation is low (COR1M 15.00), so index vol has room to stay under single-name stress.
**Meaningful alternative (about 25%):** a VIX close of 25 or more in the week of 12/07. Routes: the 10-Q misses 12/09 or arrives with Taiwan revenue effects (VULCAN owns the odds; I put VIX ≥ 25 at about 55% if it misses and about 20% if it files), a hawkish Fed against payrolls of −6K and a 10Y over 5%, or stress spreading index-wide. VIX over 35.89 by 12/16 (VIO-PRED-11): about 5%.
**What would change my mind:** VIX9D/VIX over 1.05 on a close; COR1M over 25 (index-wide stress); VVIX over 120; first-published HY at 370 or more; NVDA implied vol not falling after the 10-Q files.

## 6. Letters (frozen at this commit, before any 12/07 session exists)

Common basis: series = Cboe `VIX_History.csv` column CLOSE, index points to two decimals, as first published by Cboe; a date with a VIX row and no VIX9D/VIX3M/VVIX/SKEW rows is a holiday phantom and is not a session (KB-VIO-247). Anchor type: IMMOVABLE (exchange session closes on fixed calendar dates). If Cboe has not published a required session row by 2026-12-14, the letter grades NO-VERDICT.

| ID | Letter | Prob. | Base rate (Cboe VIX History 1990 to 12/03/2026; [base_rates.py](base_rates.py)) | Why mine differs |
|---|---|---:|---|---|
| **VIO-PRED-12** | VIX CLOSE on Thu **2026-12-10** strictly under **20.00** ⇒ TRUE; 20.00 or higher ⇒ FALSE | **40%** | After a close of 19.5 to 24 up 12%+ on the day, the close 4 sessions later was under 20 on 59 of 111 days (53%); since 2018 27 of 49 (55%) | Extended-hours selling points to a higher start; three scheduled events (10-Q, FOMC, CPI the morning of 12/10) sit inside the window, and most base days had none |
| **VIO-PRED-13** | Highest VIX CLOSE across the sessions **Mon 12/07 to Fri 12/11** at **25.00** or higher ⇒ TRUE; all under 25.00 ⇒ FALSE | **25%** | Same conditioning, any close ≥ 25 within the next 5 sessions: 28 of 111 (25%); since 2018 15 of 49 (31%); starts 20.5 to 23 only: 14 of 62 (23%) | Takes the base rate: the after-hours drop and the 10-Q tail push up; the no-restatement wording and the Fed and filing as clearing events push down |

Caveats: base days are fire days, not episodes (clusters overlap); the screen (+12%, 19.5 to 24) was chosen after seeing 12/04; Cboe's VIX file carries holiday phantom rows that this simple screen does not drop (a few at most). The 12/04 day-0 close is the vendor 21.67, not yet History.
