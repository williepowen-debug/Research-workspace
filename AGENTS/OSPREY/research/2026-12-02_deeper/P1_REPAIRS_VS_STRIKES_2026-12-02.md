# Priority 1 — the race between refinery repairs and strikes (OSPREY, 2026-12-02)

**Assignment:** PROME prome-99 packet af6b182c2a (Will's word 17:42 ET), item 1 (a)(b)(c). **Written:** 2026-12-02 evening, osprey-1202. Model: `race_model.py` in this folder (reproducible, 40 lines). Nothing here moves a score, band, rule or prediction.

## 1. What the data allows (and does not)

- **My ledger cannot give per-refinery repair times.** Of 96 refinery-class rows (`STRIKES.tsv`, June to 11/29), almost every ReturnToService cell reads `unk` / `not reported`. The few hard ones: Orsk ~6 months (governor, 8/11); Kirishi not restarted 3+ weeks after 8/30; Ryazan "up to several weeks" (9/10); Syzran "at least one month" (9/16); NORSI ~one-quarter running 3 weeks after 8/26. Since the 9/28 data decree restarts are rarely reported at all.
- **External sources give no per-plant table either** (searched 12/02): Platts via Reuters, 7/21: full fuel output "could take at least two months" with no new attacks; plants with 40 Mt/y resumed vs 45 Mt/y idle (as of mid-July). Reuters industry sources (via Kyiv Post, late October; date not pinned): distillation units "generally" back "within weeks". Novoshakhtinsk had "only recently resumed" when re-struck 11/28, five days after the 11/23 hit (search summary of two outlets; page not read).
- **So the race is modelled at national level:** strikes per week (my ledger) against national runs (third-party series), with one free parameter each for damage per strike and repair speed.

**National runs series used (M bpd, basis, source):**

| Period | Runs | Basis / source |
|---|---|---|
| Pre-campaign | 5.5–6.0 | charter baseline (model uses 5.6) |
| July / August | 3.6 / 3.8 | EA Analytics (KB-029) |
| September | under 4 | Kpler/EA (OSP-10 notes) |
| October average | 4.2–4.3 | Kpler (10/28 projection; 12/01 via Bloomberg) |
| Late October | ~5.0 | Kpler 10/28 (read); "+25% since attacks stopped mid-October" (Newsquawk headline, not read) |
| 11/10, 11/18 | ~3.7, ~2.9 | Reuters industry tonnes, my conversion (KB-277, KB-300) |
| 11/23 | 2.6–2.7 | Rystad (KB-318) |
| November average / end | 3.2 / ~2.7 | Kpler via Bloomberg 12/01; Moscow Times 12/02 (KB-342) |

**Strike counts (refinery-class rows, my ledger, per half-month):** Aug 11 + 8 · Sep 9 + 8 · Oct 5 + 2 (none 10/16–10/29) · Nov 9 + 11 (20, incl. 2 identity-unestablished).

## 2. The finding: November broke the August–September relationship

| Calibration | Value | How |
|---|---|---|
| Repair speed in a lull | ~39% of offline capacity back per week (half-life ~1.4 weeks) | Mid-October: zero strikes for two weeks, runs ~4.0 → ~5.0 |
| Damage per strike, Aug–Sep | ~0.17 M bpd | Steady state: ~4.2 strikes/week held runs near 3.8 |
| November at Aug–Sep settings | model says runs settle at **3.7** | 4.5 strikes/week |
| November actual | **~2.7** at month end | Kpler/Bloomberg |
| To fit November | damage per strike **~0.25** (+50%) **or** repairs **~0.26/week** (a third slower) | |

**Same strike count, about 1 M bpd lower output.** Candidate causes, none established: more primary units hit per strike (the General Staff names AVT units far more often in November), repeated hits on the same plants (Afipsky, Ilsky, Novoshakhtinsk twice each), and repair capacity strained (parts, crews, winter). **Direction:** the floor under a sustained wave is lower than the summer experience suggests, and lower than Kpler's 10/28 "attacks resume" scenario (4.0–4.5, against 3.2 actual).

## 3. Backtest on October (PROME item b): would this have called the bounce to ~5?

**No.** With what was published by early October, the only repair-speed figure was Platts' "at least two months" (July). At that speed the model projects ~**4.2** by end-October after a two-week lull, against the ~**5.0** that happened. At the speed the lull itself revealed, it gives ~**4.8**. The bounce was knowable only after it started. The same holds the other way: Kpler's own scenario missed November's fall by ~1 M bpd. **Both legs of the race moved faster than the published estimates.** So this is a tool for ranges that depend on the strike path, with parameters that update after each episode. It is not a forecaster, and it cannot forecast the strike path itself.

## 4. December range (PROME items a and c)

Start: runs ~2.7 at end-November (offline ~2.9 against 5.6). December averages, M bpd:

| Strike pace (refinery rows/week) | Way B: unreported plants restart on the observed lag | November fit (slower repair) | Way A: unreported = still down |
|---|---|---|---|
| November pace (4.5) | 2.7 | 2.7 | ~2.3–2.6 (floor-limited*) |
| Half (2.2) | 3.5 | 3.3 | ~2.6 |
| Lull (0.5) | 4.0–4.1 | 3.75 | ~3.0 |

\*Unfloored, Way A runs to zero at November pace, which is not credible: a strike on a plant already down removes nothing. The floor is set by Kpler's "realistic low" 2.6–2.7 (Pavlov, 12/01) and Rystad 2.6–2.7 (11/23), less a margin for a deeper wave.

**Forward view (unscored; no December output row exists):**
- **Centre: ~3.1 M bpd December average; 80% range ~2.5–3.8.** Weights: strike pace continues 40%, halves 40%, lull 20%; restarts follow the observed lag 70% vs stay down 30% (the October bounce and the five-day Novoshakhtinsk restart point to fast restarts).
- **Kpler's 3.5–3.6 sits in my upper half.** It is roughly "restarts on the usual lag and strikes at half pace".
- **What pushes it high:** a week or more with no refinery strike (12/01–12/02 already has none, despite Russia's 852-drone claim); restart reports at Kirishi, Ryazan or YANOS; a moratorium.
- **What pushes it low:** 4+ refinery strikes a week again; strikes naming primary units at plants already restarted; reports of parts or crew shortages.
- **What would change my mind on the centre:** two independent restart reports for big plants (≥300 kb/d) in the first week of December (raises it toward 3.5), or a ten-strike week (lowers it toward 2.5).

**Tie to open predictions (not re-graded):** OSP-10 and OSP-13 are November-only and grade on EA's figure; this projection does not touch them. OSP-09 (a 14-day refinery-strike gap by 12/31, 30%) is in effect the "lull" column, which I weight at 20% for December pace; that sits slightly below the row's 30%, which also counts gaps that start late in the month. No re-mark tonight. A December output row could be registered on the same instrument rules if Will or PROME wants it scored.

## 5. What this means for fuel (for TERRY and BRENT)

At a ~3.1 average, Russia refines ~2.3–2.5 M bpd less than normal in December. Domestic demand comes first (Novak 12/02), so fuel exports are squeezed further on top of the bans already in force, and imports rise (Vortexa: ~106 kb/d in November). The market question, whether Western diesel and gasoline margins price any of this, is BRENT's. I have no figure for Russia's December product exports.

## 6. Not done / limits

- No per-refinery restart table: the sources do not exist publicly since the decree. This is stated as a gap, not filled with guesses.
- Two-parameter model, three episodes; the August–September steady state assumes runs held flat, which is approximate (Sept "under 4").
- Conversions from Reuters tonnes are mine (7.33 bbl/t).
- Satellite heat data (FIRMS) not used: no tool.
- Bloomberg refuses this machine; its runs figures are read only through relays.
