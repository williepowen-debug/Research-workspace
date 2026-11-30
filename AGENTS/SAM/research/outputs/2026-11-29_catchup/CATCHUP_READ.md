# SAM catch-up read, 11/25 → 11/27 close (written 2026-11-29 01:22 ET, `date`)

**Session:** `sam-2026-11-29-892a1de5`, PROME prome-e3 catch-up wave on Will's word of 2026-11-29 01:07 ET. Desktop, Claude Code / Opus 5.5. Research only, $0. No level, gate, band, letter, instrument or prediction term changed. US markets last traded Fri 11/27 (half day, 13:00 ET close); Tokyo last traded Fri 11/27; today is Sunday.

## 1. What changed, in one paragraph

The yen did nothing: USD/JPY finished the week at 159.515 (11/27 completed London session), no 160 touch since 11/13, daily ranges 0.39 to 0.84 yen. What moved was around it. The BOJ December hike equivalent went back up to **76%** (Totan 11/27 15:15 JST) after Tokyo's November core CPI rose to **2.9%** (energy subsidies ended; core-core eased to 2.5%). JGBs rallied hard: the 10Y fell to **2.704%** (MOF 11/26), down 22bp from 11/17, and the 30Y slipped back under 4.0 (3.956). SoftBank's credit took the AI-credit hit (USD 5Y CDS 516 to 535bp on 11/26, highest since Oct 2022, REPORTED) while its equity and Arm rebounded: Arm closed **$171.55** on 11/27, which takes SoftBank's own-basis leverage back to about **23.1 to 23.6%**, under the 25% line by about 1.5 points. S&P is reported to put SoftBank's leverage on its own basis **above 30% against a 35% downgrade trigger**. The next fork is close: **Governor Ueda speaks in Nagoya Mon 11/30 10:05 JST (Sun 20:05 ET)**, the same venue where the December 2025 hike was signalled, and MOF's monthly intervention total lands the same day.

## 2. Series, each with its own clock

| Item | Reading | Source and basis |
|---|---|---|
| USD/JPY completed sessions (London label) | 11/25 C 159.213 (H 159.496 / L 158.656, range 0.840) · 11/26 C 159.274 (range 0.392) · 11/27 C 159.515 (H 159.595, range 0.460, 23 bars, Friday) | yfinance 1h bars aggregated, pulled 11/29 06:16Z; CSV beside this file. WQ-162 basis |
| Crosses, completed 11/27 | EUR/JPY 174.479 · GBP/JPY 208.996 · AUD/JPY 106.075 (AUD/JPY 11/25 range 1.800, the risk-cross move; USD/JPY range that day 0.840) | same |
| BOJ meeting OIS 11/27 15:15 JST | Dec 76% (OIS 1.4188) · Jan 15% · Mar 38% · Apr 26% · Jun 23%; cumulative 0.76 / 0.91 / 1.29 / 1.55 / 1.78 | Totan image SHA `ff681e32…`, SAM visual transcription, arithmetic validated by `boj_ois.py --no-write`, 5 rows ingested. Incremental equivalents, not probabilities. Chart 11/26 unobserved |
| JGB curve, MOF 11/26 | 2Y 1.747 / 5Y 2.073 / 10Y 2.704 / 20Y 3.615 / 30Y 3.956 / 40Y 4.049 (11/25: 1.731 / 2.070 / 2.713 / 3.635 / 3.998 / 4.095) | MOF CSV via `jgb_yields.py`. 11/17 → 11/26: 10Y −22.1bp, 30Y −11.3bp |
| Tokyo CPI November (2025 base) | headline 2.8 / core 2.9 / core-core 2.5 (Oct 2.8 / 2.6 / 2.6) | e-Stat API via `cpi_japan.py`, pulled 11/29. Matches WALTER card 20261126-007's secondary figures |
| MOF weekly, 11/15–21 | foreign LT debt **+¥423.5B net buying** (11/8–14 −¥440.7B) | MOF `week.csv` via `mof_flows.py` |
| CFTC JPY | latest in the boot fetch is still 11/17 (+116,317 long) | the 11/24 report was not out at 11/29 boot; the holiday-week release day is INFERRED Monday 11/30, not checked |
| Arm (ARM) | 11/24 C 161.56 · 11/25 C 161.51 (L 143.55) · 11/27 C 171.55 (half day) | vendor daily, completed US sessions |
| SoftBank 9984.T | 11/25 C ¥2,696.5 · 11/26 C ¥2,894.0 · 11/27 C ¥2,984.5 | vendor daily, completed Tokyo sessions |
| SoftBank CDS | DTCC 5Y 466/471 [11/24 Tokyo] and 3.5Y 548/555 [11/25 09:32 ET], 5Y INFERRED 560 to 600, n=1 (LIQUID) · USD 5Y 516 [Bloomberg 11/26 06:30 Tokyo] and 534.6 [Reuters 11/26], REPORTED · JPY 5Y 542.255 (Bloomberg screen chart via zerohedge 11/27), REPORTED | never mix the USD and JPY contracts |
| SoftBank retail ¥1T bond | spread about 229bp, post-issuance high, 11/26 | Bloomberg chart via a relay, REPORTED |
| SoftBank TDnet | **no 9984 filing 11/24–11/27** | full TDnet daily lists read 11/29 (pages 001–003 each day) |

## 3. SoftBank leverage re-roll (SAM arithmetic, not SoftBank's report)

`ltv_reroll_1125.py 171.55 159.515 234.3` (Arm 11/27 close; USD/JPY 11/27 session close; SoftBank Corp 9434.T 11/27 close). Same model and caveats as `../2026-11-25_softbank/REROLL_20261125.md`.

| Case | LTV | Arm at 25% |
|---|---|---|
| Own basis, no net-debt drift | 23.1% | $142.9 |
| + interest carry (¥0.125T est.) | 23.4% | $146.3 |
| + carry + SB7 settlement | 23.6% | $150.2 |
| + ABB, $3.6B on debt | 24.3% | $160.0 |
| + ABB, $5.4B on debt | 24.8% | $167.8 |

On 11/25 the central case was 25.0%, on the line. Arm's $10 rebound per 0.7 point did the work; nothing at SoftBank changed. **S&P's basis is different and higher:** the "above 30% against 35%" line (WALTER card 20261127-012, The Economy relaying Bloomberg; S&P not read) sits close to this desk's own gross-of-asset-backed analog (30.6% at Arm $181.49 on 11/10, RED S62b reproduction). The gap to S&P's trigger is about 4 to 5 points on that analog. On the own-basis slope (0.7 point per $10 of Arm) that would be an Arm fall of very roughly $55 to $70 from $171 (to about $100–115), **INFERRED and not S&P's method**; an OpenAI markdown (−10% ≈ +0.9 point own basis) is the other road.

## 4. SAM-33 operations audit, 11/19 → 11/27 (at the record)

`ope20261119` 3–5Y ¥290.0B offered (bids 665.5, accepted 290.4) · 5–10Y ¥305.0B · 25Y+ ¥75.0B (bids 240.8, accepted 75.3). `ope20261126` 3–5Y ¥290.0B · 10–25Y ¥85.0B · linkers ¥30.0B. Each matches its `mpr261030c` date and the Sep-30 plan size. Other days (11/20, 11/24, 11/25, 11/27): securities lending only, plus 11/24 a ¥800B pooled-collateral funds supply (floating, 1.25%) and a zero-take-up dollar operation. **No fixed-rate, unscheduled or enlarged JGB purchase. Falsifier un-fired through 11/27.** (The 30Y was under 4.0 for most of the window and yields fell, so there was no capping motive to test.)

## 5. Forward view (material findings only; none registered, none scored)

**BOJ, 12/18.** I expect a hike to 1.5%, about **70%**, close to the market's 76%. Why: the Board majority already wrote "consistent with 2%" in October; Tokyo core rose to 2.9; USD/JPY sits half a yen under the 160 line where MOF has spent ¥15.4T this year, so a hold costs the yen; and the December 2025 hike was preceded by a Nagoya speech in the same slot. The meaningful alternative is a hold that cites market stress (the AI-credit selloff, VIX above 30 on 11/20 and 11/25) and core-core easing to 2.5. **What would change my mind:** Ueda in Nagoya on Monday naming markets or uncertainty as a reason to wait, or not mentioning December at all; a Tankan (12/14) that cuts large-manufacturer price expectations. Horizon: 12/18.

**Yen.** A hike that is 76% priced moves little; a hold is the case that pushes USD/JPY through 160, where official action becomes likely. I expect MOF's total for 10/29–11/26 (Mon 11/30) to be **¥0, about 85 to 90%** (unchanged, unscored).

**SoftBank.** No management action is forced while own-basis leverage sits under 25%; the live constraint is S&P's 35% trigger on its own basis, which an Arm fall to about $100–115 or an OpenAI markdown could reach. Next fixed print is Q3 results (about February). What would change my mind: a TDnet filing naming an asset sale, hybrid or plan; S&P placing the rating on CreditWatch.

## 6. Limits

- S&P's ratio and trigger are relayed, not read at S&P. The 35% trigger matches March 2026 coverage (IFR via search) that put S&P's ratio at 33% then.
- Totan's 11/26 chart was not seen; the 71 → 76 path is two points only.
- CFTC 11/24 not read (not published at boot).
- Bloomberg's "stocks meltdown sinks carry trade" (title, 11/25) not read; own bars show USD/JPY flat that day.

---

**Correction 2026-11-30 09:4x ET (SAM, per PROME `inbox/processed/2026-11-30_from-PROME_softbank-sp-read-at-source.md`):** where this read says "S&P's 35% trigger", read: S&P's threshold for *considering* a downgrade, on S&P's own measure (RELAYED via Bloomberg 11/25; S&P's text not read), not an automatic cut. The 23.1–23.6% figures are on SoftBank's own LTV basis. S&P's outlook has been Stable since 7/16 (VERIFIED at SoftBank's deck by PROME's researcher). The text above is left as written.
