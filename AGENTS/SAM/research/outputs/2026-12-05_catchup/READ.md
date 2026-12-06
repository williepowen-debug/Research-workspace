# SAM catch-up read through the Friday 12/04 close (written 2026-12-05 21:47 EST, `date`)

**Session:** PROME prome-ba catch-up launch (Will 2026-12-05 21:36 ET, "Okay lets get the system caught up as of Saturday night"). Claude Code, Opus 5.5, desktop. $0. No sub-agents. Market refresh: `boot.py` run 02:43Z 12/06 (raw `reports/boot-runs/20261206T024334Z_f5be0aa4.jsonl`).

## 1. What changed since 12/02, in one paragraph

The yen stayed weaker than 160 per dollar for the whole week: four completed sessions in a row closed above 160 (12/1 160.715, 12/2 160.627, 12/3 160.930, 12/4 160.706), none traded below 160 after the 12/1 break, and the week moved only +0.75% (11/27 close 159.515 → 12/4 close 160.706), the slow-grind shape that preceded both 2026 operations. Tokyo's words did not climb a rung: Katayama, after a 12/3 call with Bessent, spoke of coordinating "with a high sense of urgency" and "bold action" against rapid one-sided moves (her account, headlines only), but the US Treasury's own readout says only that they "discussed Japan's yen outlook and developments in currency markets", "noting the importance of sound economic fundamentals" (PRIMARY, read 12/05). No rate check or operation was reported. Speculators cut their yen longs by about a third in the week to 12/1 (CFTC net +90,615, from +139,718). The 30-year JGB went back above 4.0% (4.039%, MOF 12/3). Money markets still price a December BOJ rise as near-certain (Totan 94%, 12/4 15:15 JST).

## 2. USD/JPY sessions graded (WQ-162 basis: own 1-hour bars, completed London-labelled sessions)

| Session | Bars | Open | High | Low | Close | vs 160 |
|---|---|---|---|---|---|---|
| 12/3 | 24 (00:00–23:00 London) | 160.578 | 161.045 | 160.180 | **160.930** | TOUCH YES, CLOSE YES; never under 160 |
| 12/4 (Fri) | 22 (00:00–21:00 London; the 21:00 bar ends at the 17:00 ET close) | 160.925 | 161.166 | 160.367 | **160.706** | TOUCH YES, CLOSE YES; never under 160 |

Pulled 12/05 by SAM (yfinance `USDJPY=X` 1h, Europe/London); identical to `workbook/USDJPY.tsv` rows written by `usdjpy.py` (60-session hourly cross-check). Ranges 0.865 and 0.799 yen: no fast-move test fired. No new signal: continuation of the 12/1 break already routed through WALTER. The leg stays **LIVE, not FIRED**.

## 3. The intervention leg after the 12/3 call

| Item | Source and basis | Read |
|---|---|---|
| US Treasury readout, 12/3 | **PRIMARY**, home.treasury.gov `sb0703`, read 12/05 | "Noting the importance of sound economic fundamentals, Secretary Bessent and Minister Katayama also discussed Japan's yen outlook and developments in currency markets." No coordination, urgency, intervention or "excessive" wording |
| Katayama's account, 12/3 | Headlines (Newsquawk, FXStreet via WALTER 20261203-004; gsmglobalnews) — **SECONDARY, not read in full** | Agreed to coordinate on FX "with a high sense of urgency"; Japan will take bold action against rapid one-sided moves; shared view that an excessively weak yen is undesirable |
| Rate check / operation 12/3–12/4 | WALTER 004; SAM search 12/05 | None reported |
| Commentary | Titles/relays only | Nomura: US tacitly allows solo action before 165; Bloomberg: Japan's "waning power" raises the bar; McGeever: fundamentals do not warrant it |

**Grade on SAM's ladder:** still the **4/24 rung** ("decisive/bold action"). The 4/30 rung was "the time is approaching" plus Mimura's "last warning"; neither has been said. New: a US contact on the yen named in a Treasury readout. It is a mention, not an endorsement: the playbook's "reported US Treasury statement on the yen" trigger (→ operation before 12/18 ~30%) was written for a statement of support, and this readout does not carry one.

## 4. Other prints

| Release | Level and date | Read |
|---|---|---|
| CFTC legacy JPY futures-only, as of **12/1** (released Fri 12/4; `cftc_jpy.py`, API-first) | **Net +90,615 LONG, Δ −49,103** (deadband ±12,160: outside); longs 230,603 (**−42,021, −15.4%**); shorts 139,988 (+7,082, +5.3%, under the 10% alert); OI 458,509 (−18,766) | Speculators abandoned a third of the record long in the week the yen broke 160. Still net long, so the short-yen fuel of 2024 and of both 2026 operations is still absent, but the long-yen cushion that would be liquidated on a dovish BOJ hold is smaller. Who sold is not split here (TFF not read) |
| Totan BOJ meeting OIS **12/4 15:15 JST** (SAM visual review 12/05, SHA `e9464ee0…`, `--no-write` validated, 5 rows ingested) | Dec **94%** / OIS 1.4638 (diff 0.2361); Jan 11; Mar 56; Apr 21; Jun 28; cumulative Jun 2.10 hikes | Base 1.2277 unchanged; each step = OIS difference within rounding. Incremental 25bp equivalents, not probabilities. 12/2: Dec 95 |
| JGB curve, MOF | **12/3: 10Y 2.810 / 30Y 4.039 / 40Y 4.112%**; 12/2 2.783 / 3.996 / 4.084; 12/1 2.724 / 3.937 / 4.035 | 30Y back above 4.0% (first since 11/20); +10.2bp in two days, gradual, not disorderly |
| 10Y auction 12/3 (#385) | BTC 3.303×, lowest 2.797 / average 2.779%, tail 1.8bp | Orderly |
| MOF weekly 11/22–28 | Foreign long-term debt **−¥37.1B** (net selling, tiny); total foreign assets +¥258.3B | Inside the ¥1.5T bar |
| US–JP differential 12/3 (`rate_differential.py`, FRED/MOF) | 5Y 2.727pp / 10Y 2.270pp (11/24: 2.549 / 2.129) | Wider: the gap the yen fights grew this week |
| FXY options 12/5 snapshot | 12/18 expiry ATM IV 13.97% (11/29 13.16%); RR flagged implausible | Event premium edging up; read sign, not level |
| SAM-33 | Next scheduled ops 12/9, 12/16 (25Y+); no fixed-rate or unscheduled op reported 12/3–12/4 in the press or WALTER cards (not audited at the BOJ record this session) | Falsifier un-fired on what was read |

## 5. Forward view to 12/18 (unscored; re-marked from 12/02 17:52 ET)

| Path | 12/02 | Now | Why |
|---|---|---|---|
| BOJ rises 12/18, no operation before it | ~75% | **~70%** | Pricing unchanged (94%); slightly more room for Tokyo to act first |
| MOF operation before 12/18 | ~10% | **~15%** | Four closes above 160 in a slow grind (the pre-operation shape of both 2026 episodes); a US–Japan call on the yen with Katayama claiming coordination; speculators moving away from the long side. Held down because the words are still on the first rung, the US readout endorses nothing, and specs are still net long |
| BOJ holds 12/18 | ~15% | ~15% | Unchanged; SAM's December view stays ~85% (SAM-43 registered at 85%, frozen) |

After a hold: an operation within two weeks about 65% (unchanged; SAM's unscored conditional estimate, one precedent, April). **Main alternative:** the grind simply continues toward 162–163 with words and no money until the BOJ acts, as in summer (eight weeks above 160 without an operation). **What would change SAM's mind:** "approaching" / "last warning" wording or a reported rate check → operation before 12/18 ~40%; a US statement supporting action → ~30%; a completed close back under 160 → ~5%; CFTC 12/8 (released 12/11) showing longs rebuilt → back to ~10%.

## 6. How Japan would fund an operation (open with SAM, BOND, LIQUID; SAM's read through the 12/4 close)

**SAM's read, dated 12/05:** a first operation of April's size (about ¥11.7T ≈ $73B at 160) can be paid from deposits held outside the Fed ($150.7B at 10/31, MOF; November reserves due early December, about Mon 12/7 JST, INFERRED, not yet read), so it need not sell Treasuries and would show in none of the Fed's weekly lines. A July-sized or repeated operation (¥15.4T ≈ $96B) is where Treasury sales from Fed custody appear: after both 2026 operations custody fell about $70B over three weeks (LIQUID, H.4.1). Nothing was spent 10/29–11/26 (MOF total ¥0) and no operation is reported since, so the question remains hypothetical. **What would settle it:** an operation followed by the MOF monthly reserves securities line and the H.4.1 custody line in weeks two and three. The full reading guide is now one page: `../2026-12-02_evening/DAY_TOKYO_ACTS.md` (LIQUID's half merged 12/05).

## 7. What was not reached

- Katayama's 12/3 remarks in full (MOF transcript or Japanese text): headlines only.
- CFTC TFF split (who cut the yen longs).
- SAM-33 op audit at the record for 12/3–12/4 (the next scheduled purchases are 12/9 and 12/16 for 25Y+, per the 11/30 plan; the daily op files for 12/3–12/4 were not opened).
- Bloomberg 12/1 BOJ-officials body (carried).
- Japan's November reserves (not yet published).
