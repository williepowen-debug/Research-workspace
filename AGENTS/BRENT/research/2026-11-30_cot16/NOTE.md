# COT vintage #16 grade, the weekend Gulf record, prices and the dollar-index re-source (30 November 2026)

Session `brent-2026-11-30-51110cc6`, woken by PROME (prome-62) on the LIVE row `GATE-BRENT-COT-35B` at its review date. Times from `date` (first stamp 15:36:32 EST). No trade, no spend, no threshold, band, leg, letter or consequence changed.

## 1. COT-FUEL-35B, vintage #16 (as-of Tuesday 2026-11-24, posted Monday 11/30 after the Thanksgiving delay)

**Grade: JOINT NOT-SPENT, tenth consecutive** (9/22 through 11/24). The grade rests on the raw CFTC file; the public reporting API agrees to the digit.

| Source | Time (EST) | HTTP | MM gross shorts | MM gross longs | Open interest | OI share |
|---|---|---|---|---|---|---|
| Raw `https://www.cftc.gov/dea/newcot/f_disagg.txt` via `cot_grade.py --expect 2026-11-24` (plain client string `BRENT-cot-grade/1.0`, one request) | 15:37:36 | 200 (rc 0) | **135,229** | 147,143 | 1,823,549 | **7.4157%** |
| CFTC public reporting API, dataset `72hh-3qpy` (disaggregated futures-only), code 067651 | 15:37:26 | 200 | 135,229 | 147,143 | 1,823,549 | 7.4157% |

The API's 11/17 row (137,797 / 153,611 / 1,869,789) matches my ledger row for #15 to the digit, so the two sources are on the same basis (futures-only, not futures-and-options). cftc.gov did not refuse this request; no retry and no header change.

| Leg | Value | Frozen rule (REGISTRY `COT-FUEL-35B`) | Leg verdict |
|---|---|---|---|
| A: MM gross shorts | 135,229 | ≤109,164 SPENT · 109,165–118,325 NO-VERDICT (decisive) · ≥118,326 NOT-SPENT | **NOT-SPENT**, 16,903 above the NOT-SPENT floor |
| B: shorts ÷ OI × 100 (GATING) | 7.4157% | ≤4.909% SPENT | **NOT-SPENT**; at this OI, SPENT needs shorts at or under 89,518 |

**Week on week (from #15):** shorts −2,568 (137,797 → 135,229); longs −6,468; OI −46,240; share +0.0460 points (7.3697% → 7.4157%, because OI fell faster than shorts). Context, not graded: 21,484 above the 113,745 deadband centre (+2.35 median units).

**What it means for sizing (my words):** base case, no entry implication. Speculators trimmed their crude shorts only slightly after last week's jump to a ledger high; the short-covering fuel the band measures is still there. NOT-SPENT keeps sizing at the base case within the cap; only a joint SPENT would make the fuller-size branch arguable on TERRY's card, and that stays Will-gated. Energy is STAND DOWN at the fleet level (WQ-192); this grade changes nothing there.

**For #17 (as-of Tue 12/01, normally published Fri 12/04 15:30 ET):** shorts must fall 16,904 or more (to 118,325 or below) for Leg A to reach the deadband = joint NO-VERDICT; Leg B needs about 89,500 at this OI. Ledger row appended by the grader: `workbook/COT_VINTAGES.tsv` 2026-11-24 (`graded NOT-SPENT`, 2026-11-30T15:37:36-0500). Re-issue watch: no prior row for 11/24, so nothing to compare; the 11/17 row is matched by the API read above.

Non-claims that travel with the row: a positioning descriptor only, no out-of-sample test, no price validation.

## 2. The weekend record (items carried from 11/29), re-checked 15:39–15:45 EST 11/30

HAWK, FALCON and OSPREY own the war theaters; their dated reads are cited, not regraded.

| Item | Status now | Source and time |
|---|---|---|
| **Ghawar-wide emergency flaring (NASA FIRMS)** | **CONFIRMED and still elevated about 41 hours after onset; easing on night passes, not back to baseline.** Uthmaniyah box (24.95–25.45N, 49.05–49.50E) sum of FRP per pass: J1 night 592.9 (23:13Z 11/28) → 214.4 (22:54Z 11/29); MODIS night 820.2 → 636.9 → 268.6 (00:22Z 11/30) → **126.6 (16:34Z 11/30, newest pass)**; day passes 11/30: J1 346.1 (10:08Z), J2 184.4 (09:13Z) against a 2–3 MW day baseline. Normal night 4–24 MW. Heat only: not damage, cause or barrels. | Plain `curl` of the FIRMS public 7-day CSVs (J1, J2 VIIRS; MODIS), fetched 20:39Z 11/30, HTTP 200, files cover 11/23–11/30 |
| **CENTCOM strike on an IRGC mine-laying drone boat, no mines laid** | **CONFIRMED** (CENTCOM's own statement, read via search 11/29; reported again 11/30: tribune.com.pk "US military says it destroyed Iranian drone boat trying to lay mines in Strait of Hormuz"). | Search 15:39 EST 11/30; prior read `research/2026-11-29_ghawar-flaring/NOTE.md` |
| **IRGC claim: third tanker hit a mine about 2 km off Umm al-Ghanam** | **STILL A CLAIM.** No hull, owner, cargo, casualties or imagery; no UKMTO, CENTCOM, Oman or insurer confirmation found; outlets disagree on the date (Mehr datelined 11/27; others Sunday 11/29 or 11/30). | Search 15:39 EST 11/30 (Shafaq, Mehr, apa.az, discoveryalert summaries). FALCON graded the mine claims CLAIM ONLY 11/29 22:47 ET (KB-581..583) |
| **Houthi claims: Uthmaniyah and Shedgum (some say Hawiyah) gas plants, Jeddah port** | **STILL A CLAIM** as stated. Saudi authorities have neither confirmed nor commented (Reuters via search); Aramco silent. The FIRMS heat at the claimed gas plants is physical evidence of a disruption there, cause unconfirmed. Jeddah: no confirmation of any kind found. | Search 15:40 EST 11/30 (thedefensepost 11/30, hamerintel, houseofsaud summaries). HAWK 11/29 22:49 ET: "Aramco and SPA neither confirm"; FALCON 11/29: CLAIM ONLY, no letter met |
| **Ras Tanura loading halt (reported 11/26)** | **STILL ONE REPORT** (an unnamed shipping source to CNN 11/26); no confirmation of the halt and no report of resumption; newest coverage found is 11/26–27. | Search 15:39 EST 11/30. FALCON 11/27 (KB-572..576) and HAWK 11/29: still one report; a terminal halt is a route item, outside FALCON's production rung |
| **Aramco or Saudi Press Agency statement of a crude curtailment** | **NONE FOUND.** Aramco newsroom (plain `curl`, HTTP 200, 15:40 EST): newest item 25 November (Shaheen project with S-OIL), nothing on the gas plants, Ras Tanura or output. SPA English home page answered 200 but renders by script, so its contents were not readable (not a refusal). Search for an Aramco or Energy Ministry statement, force majeure or output cut dated 11/29–11/30: none; the only ministry confirmation in the run is the 11/26 Jazan refinery death. | As stated |

**So what:** nothing here confirms crude lost. The gas-system disruption at Ghawar is real and lasting (two days), which raises the chance of second-order crude effects, but no operator says so. BG-02 is not met. No packet to TERRY is owed (no confirmed curtailment, no SPENT or NO-VERDICT grade).

## 3. Prices, by named contract (vendor `fetch.py` / yfinance one-minute bars, about 10 minutes delayed, not settles; pulled 15:37–15:38 EST)

| Contract | Last | Bar time (ET) | Note |
|---|---|---|---|
| **BZG27** (Feb Brent, the pin from 11/30) | **90.88** | 15:26 | +0.04% on Friday's 90.84; the morning's 91.72 was given back |
| BZH27 (Mar) | 88.33 | 15:23 | |
| BZJ27 (Apr) | 86.05 | 14:24 | last trade 73 min old at fetch: stale leg |
| BZF27 (Jan, last trading day today) | 95.82 | about 14:25 | expiring; not the pin; grades nothing |
| CLG27 (Feb WTI) | 81.74 | 15:28 | |
| CLF27 (Jan WTI) | 82.76 | — | |

- **Cushion to `MKT-BZ-F-BELOW-85`: 5.88** on BZG27 (6.73 Sunday night, 6.72 this morning).
- **Distance to `MKT-BZ-F-ABOVE-100`: 9.12** below on BZG27 (the line's registered state is unchanged: fired 7/23, no registered revert).
- M1−M3 BZG27 − BZJ27: +4.83 (mixed minutes, BZJ27 stale), backwardated, under the +5.76 R-CURVE-VETO base; F-a (+3.50) not crossed.
- CLG27 − BZG27: −9.14 (WTI discount; the registered line 10 fires on a WTI premium above +$5).
- ⚠️ **Roll artefact, not a price move:** the vendor's continuous `BZ=F` now resolves to BZH27 (88.33) and prints −7.45% against BZF27's prior close. Any feed that quotes "Brent down 7%" today is reading that switch. A move across the January-to-February pin switch is a basis change, not a price change.

## 4. Dollar index futures: re-sourced by pointer (same instrument)

The weekly TRACKER column (TRANSITION_MATRIX indicator 10, "DXY rising for 4+ consecutive weeks"; not a REGISTRY line) read the ICE December dollar-index future through 11/9 (Investing.com `DXZ6` page, 101.76 at 09:47:38 ET). That page has 404'd since 11/16 and the routine fell back to the cash index.

- **The same contract is reachable:** yfinance `DXZ26.NYB` (ICE US Dollar Index December 2026 future) returned 862 one-minute bars today. Its 11/9 09:45 ET five-minute bar reads **101.78** (09:40–09:55: 101.74–101.78), reproducing the Investing.com `DXZ6` 101.76 at 09:47:38. Same instrument, same month, same basis. **Fix made: the routine reads the column from yfinance `DXZ26.NYB` from 12/07** (pointer stamped in TRACKER's REGISTERED ALERT LINES block). The cash index stays a cross-check only.
- **One-time reconciliation, futures basis, at each Monday routine's read time (five-minute bars):** 11/9 09:45 **101.78** → 11/16 09:20 **103.44** → 11/23 09:45 **104.07** → 11/30 09:25 **104.405**. Three consecutive weekly rises (+1.66, +0.63, +0.34; +2.63 net). The prior read, 10/26 101.99 (Investing.com, basis not named on the row), is above 11/9, so the run is three weeks, not four: indicator 10 is **not met** on this reconstruction; it would be met if the 12/07 read on `DXZ26.NYB` is above 104.405. Cross-check: yfinance cash `DX-Y.NYB` at the same minutes (103.52, 104.14, 104.45) matches the routine's cash reads (103.49, 104.12, 104.42).
- **Not made (it would change the basis):** the December contract's last trading day is Monday 12/14 (ICE: two business days before the third Wednesday, 12/16 [INFERRED from the exchange rule, not read at ICE today]). No roll rule for this column is written anywhere. Proposal for Will through PROME: from 12/14 read the March future `DXH27.NYB`, and compare across the switch only on matched months (the same convention REGISTRY header ① uses for the Brent pin). Until ruled, the 12/14 read is recorded on both months and no cross-month delta is taken.

## 5. Inbox

- PROME 11/30 01:47 ET, rig-count reader browser name (ACTION): accepted. No Baker Hughes reading since 11/23 used a browser name or the retry: the only probe row using `probe_bhrigs` (`BRT-26-RIGS`) is retired, and `instrument_check.py` skips retired rows (line 120), so boot never calls it; the one attempt since 11/23 was the 11/27 Friday routine, plain `curl` and WebFetch, HTTP 403, no header change (`demand_destruction/data/friday_2026-11-27.md` §2). Without the retry the instrument reads nothing: the honest client is refused (11/23 WQ-735 test; 11/27 403). I will not run that leg; the code still carries the retry (lines 661–668) and the test asserts `Mozilla/5.0`: removing both is a code change I left for the 12/07 disposition so the source's fate and the reader change together.
- WALTER card SIG-W-20261130-028: item 2 (India cuts its windfall tax on diesel and jet exports, diesel to 8 rupees a litre; titles only) logged to combo:diesel-buffer as a possible marginal rise in Indian product exports; the rest is other desks'.
