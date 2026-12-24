# BOND Monitor — Dealer Capacity / Absorption

**Owner:** BOND
**Last Updated:** 2026-12-24 — the latest read is under § Current Read; dated history follows it. Full pre-refresh record: `domain/sources/2026-10-05_monitors_DEALER_CAPACITY.md_pre-live-refresh`.

> ## ✅ RESOLVED 2026-07-28 — it was never an access problem
>
> **Root cause: a stale API series break.** The NY Fed primary-dealer API partitions data into *series breaks*. A query against **`SBN2022`** returns **HTTP 200 with real data that stops at 2024-07-02** — which reads exactly like *"the API caps pre-2026."* Nothing errors, nothing warns. The live break is **`SBN2024`** (2024-07-03 → open). Three re-attempts (7/6, 7/23, 7/28) all re-ran the same wrong query without auditing the path.
>
> Second trap, found the same way: the bucket is **`PDPOSGSC-G7L11`**, not the zero-padded `G07L11` — the padded guess returns a **200 with an empty timeseries**. Another silent wrong answer.
>
> **Durable fix: `monitors/fr2004_fetch.py`** — resolves the series break **at runtime** (never hardcoded), fails loud on an empty series and on >28d staleness. **Run it weekly; do not hand-query this API.**
>
> ### 📉 THE DATA IT RECOVERED — the record is GONE
>
> | as-of | 7-11Y | 11-21Y | >21Y | long-end | w/w |
> |---|---:|---:|---:|---:|---:|
> | 2026-06-17 | 42.9 | **74.6** | 57.0 | 174.5 | +13.3 |
> | 2026-06-24 | 42.2 | **77.4** ← *true peak* | 55.4 | **175.0** | +0.5 |
> | 2026-07-01 | 40.7 | 73.3 | 56.8 | 170.9 | −4.2 |
> | 2026-07-08 | 41.9 | 71.7 | 53.2 | 166.9 | −4.0 |
> | 2026-07-15 | 41.3 | **63.9** | 54.0 | **159.2** | −7.6 |
> | 2026-07-22 | 39.1 | 64.7 | 53.5 | 157.2 | −2.0 |
> | 2026-07-29 | 37.1 | 65.0 | 57.2 | 159.3 | +2.1 |
> | 2026-08-05 | 33.4 | 64.1 | 52.5 | 150.0 | −9.3 |
> | 2026-08-12 | 39.3 | 61.2 | 48.6 | 149.2 | −0.8 | *the $125B refunding week* |
> | 2026-08-19 | 30.7 | 68.9 | 46.7 | 146.3 | −2.9 | *7–11Y −8.6 into 11–21Y +7.7 — a duration EXTENSION* |
> | **2026-08-26** | **35.0** | **65.0** | **51.8** | **151.8** | **+5.4** ← *latest, pulled 2026-09-04 and re-confirmed 2026-09-09; **11–21Y −3.9 gave back part of the extension, TOTAL rebuilt across the 8/25–27 cluster*** |
>
> **As of the 8/26 print: 11-21Y −$12.4B (−16.0%) off peak; long-end total −$23.3B (−13.3%) off peak — the TOTAL drawdown NARROWED (+$5.4B w/w) and is no longer widening.** *(This line read "As of the 8/19 print: 11-21Y −$8.5B (−11.0%) … long-end −$28.7B (−16.4%) and still widening" until 2026-09-09.)* *(This line read "−$13.4B (−17.4%) … −$15.8B (−9.0%) across four consecutive accelerating weekly declines" through the 8/12 print; the run of declines is BROKEN in the 11–21Y bucket.)* Note the 6/17 print BOND carried as "the fresh all-time record" was **one week early** — 6/24 was the true peak, unobserved because the series was unreadable.
>
> ### Verdict: **BENIGN DISTRIBUTION**, not forced de-risking — and the discriminator is in the triggers table below
>
> A falling inventory is **ambiguous on its own**. Forced de-risking appears *with* weak auctions and/or positive SOFR-IORB; benign distribution appears *with* firm end-demand. Observed across the entire drawdown window: indirect demand was **exceptional** (7/9 30Y 77.7% · 7/22 20Y-R 69.1% · 7/23 TIPS 65.2%) and **SOFR-IORB was negative** (−1bp, 7/24). **Dealers had real money to sell into.**
>
> **⇒ Vector DOWNGRADED 3 → 2** on the pre-registered condition; **"→4 ARMED" is DISARMED**; composite 14 → 13/35. **This cuts against BOND's standing bear thesis** — "record dealer stock" was one of three legs of the demand-hole configuration and it is now gone.

<details><summary>Prior escalation notice (2026-07-28 AM, superseded hours later by the fix above)</summary>

> ## 🔴 DATA GAP — ESCALATING, not rolling again
> **The stock series that drives this vector has not been pulled since the 6/17 as-of print. Five prints are now owed: 6/24 · 7/1 · 7/8 · 7/15 · 7/22.** The NY Fed API path used here returns pre-2026 data in-env; retried 7/6, 7/23, 7/28.
>
> **Why this matters more than a normal stale row:** dealer absorption is a **STOCK** vector — benign auction takedowns (which is what we keep getting) show the backstop *wasn't binding that day* and **cannot refresh the inventory stock.** Only FR2004 can move this vector in either direction. So the 🟠 score and the **"→4 trigger ARMED"** state are both resting on a **6-week-old observation**, and the 7/2 downgrade condition in STATUS ("dealer-absorption →2 if the 7/2 print shows a sharp drawdown") has been **unscoreable the entire time.**
>
> **This has been carried as "pending pull" for four weeks. Escalating to Will/PROME as an owed data-source gap rather than deferring a fifth time.** Options: an alternate NY Fed endpoint, the FRED mirror of the primary-dealer series, or accepting the vector as **[STALE — frozen at 6/17]** and saying so on every surface that cites it.

*(Outcome: none of the three. The correct answer was **audit the failing path** — the endpoint was right, the query was wrong. Escalating a data gap without first checking whether the failure is self-inflicted wastes the escalation.)*

</details>
**Purpose:** Track whether dealers can absorb Treasury and credit supply without creating funding or duration stress.

## Key Inputs

| Metric | Source | Cadence | Interpretation |
|---|---|---|---|
| Primary dealer net Treasury positions | NY Fed FR2004 | Weekly | Rising = absorption capacity used; falling under stress = forced de-risking |
| Treasury auction dealer take-down | Treasury auction results | Every auction | High dealer % = weak end demand / warehousing |
| eSLR / SLR rule changes | Fed/OCC/FDIC / news | Event | Capacity relief or constraint |
| Basis trade leverage | CFTC/SEC/Fed reports / market research | Monthly/event | Hidden duration/funding fragility |
| SOFR/repo pressure | LIQUID | Daily | Funding consequence, not BOND-owned |

## Current Read — 2026-12-24 (as-of 12/16; the lines below it are history, prior: read)

PRIMARY NY Fed, series break SBN2024, as-of 2026-12-16 (first published and read 12/24 16:19 ET, API 3dp): long-end total $160.531B (+$5.373B w/w from $155.158B); 7–11Y $36.426B (+0.219), 11–21Y $73.706B (+1.649), >21Y $50.399B (+3.505); 3–6Y $48.664B (−3.370). **A SECOND consecutive build on first-published figures: VX-BND-04's upgrade leg MET, 2 → 3, composite 18 → 19.** Highest since as-of 7/08, $15.208B under the 2/25 record; red leg not met. Discriminator: stock rising beside four clean December nominal sales = absorption without a composition failure; not proof of warehousing. As-of date is one day after the 12/15 refunding settlement. The last two-build trigger (10/14) reversed on the next print. Next: as-of 12/23, about 12/31. KB-BND-735.

Prior: PRIMARY NY Fed, series break SBN2024, as-of 2026-12-09 (read 12/17 16:35 ET, API 3dp): long-end total $155.158B (+$6.248B w/w from $148.910B [12/02]); 7–11Y $36.207B (+3.298), 11–21Y $72.057B (+1.406), >21Y $46.894B (+1.544); 3–6Y $52.034B (+1.470). A first build after a fall: VX-BND-04's two-build leg NOT MET, held 2. Highest since as-of 7/29, $20.6B under the 2/25 record. Discriminator: stock rising beside three clean December auctions (indirect 70–73%) = absorption without a composition failure; not proof of warehousing. Predates the 12/15 refunding settlement. BND-36 NO-VERDICT. KB-BND-695.

Prior: PRIMARY NY Fed, series break SBN2024, as-of 2026-12-02 (read 12/11 11:15 ET via fr2004_fetch): long-end total $148.9B (−$4.9B w/w from $153.8B [11/25]); 7–11Y $32.9B (−0.6), 11–21Y $70.7B (−2.8), >21Y $45.4B (−1.5); 11–21Y + >21Y $116.1B (−4.2); 3–6Y $50.564B (+1.514, WALTER 3dp). No second build: VX-BND-04's upgrade leg (two consecutive weekly builds) NOT MET on either reading of long-end TOTAL; held 2 (KB-BND-675). Discriminator: falling inventory WITH firm indirect demand (3Y 12/7, 10Y-R 12/8, 30Y-R 12/10 clean at 70–73% indirect) = BENIGN distribution, not forced de-risking. BND-36 needs ≥$156.8B at as-of 12/9 (+$7.9B in one week).

Prior: PRIMARY NY Fed, series break SBN2024, as-of 2026-11-25 (read 12/3 16:16 ET via fr2004_fetch): long-end total $153.8B (+$13.8B w/w from $139.9B [11/18]); 7–11Y $33.5B (+3.3), 11–21Y $73.4B (+5.9), >21Y $46.9B (+4.7); 3–6Y $49.050B (+3.119), the POST cell of the WQ-291 window for the 11/24 5Y fire: NOT MET (+$3.119B vs the +$8.6B step; KB-BND-641). Highest of the 12 weeks from 9/9, below the $175.739B series max [2/25]: one build, VX-BND-04 held 2 (KB-BND-642). BND-36 needs ≥$156.8B at as-of 12/9.

Prior: PRIMARY NY Fed, series break SBN2024, as-of 2026-11-18 (read 11/29 via fr2004_fetch): long-end total $139.9B (−$10.5B w/w from $150.4B [11/11]); 7–11Y $30.2B (−7.2), 11–21Y $67.5B (−3.3), >21Y $42.2B (0.0); 3–6Y $45.931B (−10.27), the PRE cell of the WQ-291 window for the 11/24 5Y fire (MET iff as-of 11/25 ≥ $54.531B). First print after the 11/16 refunding settlement: inventory cut, not built, with SOFR−IORB +1 to +4bp and no composition failure at the refunding, so the rubric reads BENIGN distribution; one week cannot separate it from reduced capacity. Upgrade leg (two consecutive builds) not met; VX-BND-04 holds at 2. KB-BND-604.

Prior: dated history, superseded 2026-11-29. As-of 2026-11-04 (published 11/12): long-end total $150.760B (+$3.814B w/w); 7–11Y $37.315B (−0.432), 11–21Y $71.419B (+3.685, highest since 7/8), >21Y $42.026B (+0.561); 3–6Y $58.500B (+13.526). One build after two falls; the upgrade leg needs two consecutive builds, so VX-BND-04 holds at 2. Predates the refunding settlement (11/16). KB-BND-574.

Prior: week of 2026-10-28: long-end total $146.946B (−$3.870B w/w); 7–11Y $37.747B (−0.475), 11–21Y $67.734B (+5.035, highest since 9/23), >21Y $41.465B (−8.430); 3–6Y $44.974B (−3.012). **No build, so the upgrade leg did not fire; VX-BND-04 holds at 2.** Most of the 10/14 >21Y jump (+$12.203B) is gone two weeks later, which fits a short-lived position better than warehoused supply, though net stock cannot separate them. The 11–21Y rose for a second week; that sub-bucket is not the trigger. ⚠️ This print is two weeks old and predates the 11/5 selloff. Evidence `../analysis/2026-11-05_catchup/raw/close/fr2004_asof_1028.txt`, KB-BND-545.

*Prior: read of 2026-11-02, dated history:* series break SBN2024, 2026-10-21: long-end total $150.816B (−$0.580B w/w); 7–11Y $38.222B (−2.475), 11–21Y $62.699B (+2.953, highest since as-of 9/23), >21Y $49.895B (−1.058); 3–6Y $47.986B (−1.402). **Build streak broken, inventory off the 10/14 high: VX-BND-04 3→2 on the THESIS letter**, with the disagreement recorded (a 0.4% dip; the 11–21Y rose). Evidence `../analysis/2026-11-02_update/raw/fr2004.json`, KB-BND-523.

*Prior: read of 2026-10-29, dated history:* PRIMARY NY Fed, series break SBN2024, as-of 2026-10-14: long-end total $151.396B (+$16.312B w/w); 7–11Y $40.697B (+2.205), 11–21Y $59.746B (+1.904), >21Y $50.953B (+12.203); 3–6Y $49.388B (−5.545); 2–3Y $24.228B; 6–7Y $23.750B. Evidence `../analysis/2026-10-29_catchup/raw/fr2004.json`, KB-BND-509.

Prior: **Two consecutive builds on the named instrument (long-end TOTAL): +$2.022B (10/7) then +$16.312B (10/14). Trigger MET, VX-BND-04 score 2→3.** The >21Y +$12.203B is the largest one-week rise in the 120-week series (2024-07-03 onward); the level is only 41st of 120, and the total is below the $175.739B record (2026-02-25), so the red trigger (fresh record + composition failure) is NOT met. Robust to the 11–21Y+>21Y-only definition (+2.129, +14.107). Net stock cannot separate auction warehousing, hedges, or buyback-related positioning; the 3–6Y fell in the same week. ⚠️ This trigger had un-fired on the next print twice before, and did so again at as-of 10/21 (above). Same-window context: SOFR−IORB 0→+5bp (10/22–10/27, LIQUID owns) and the 10/26 2Y record bid substitution (audit-only, KB-BND-505).

## Rolling Table

| Date | Dealer UST position | Auction take-down note | Repo/SOFR context | Read | Source |
|---|---:|---|---|---|---|
| 2026-05-05 refresh | ~$550B net Treasuries | Capacity expanded post-eSLR | SOFR-IORB normalized | 🟡 capacity-used | Prior BOND STATUS / NY Fed/FT note |
| 2026-05-11 3Y | N/A | Dealer accepted 13.6% | SOFR-IORB -5bps | 🟡 watch | FiscalData + dashboard |
| 2026-05-12 10Y | N/A | Dealer 12.0% | SOFR-IORB ~0 | 🟡 | FiscalData |
| 2026-05-13 30Y | N/A | Dealer 11.7% | SOFR-IORB ~0 | 🟡 | FiscalData |
| 2026-05-27 FR2004 | **11–21Y $67.0B (record); 7–11Y $38.0B (94th pctile); >21Y $49.7B** | — (positioning snapshot) | SOFR-IORB ~0 | 🟠 record *stock* | NY Fed FR2004 (KB-BND-047) |
| 2026-06-10→16 June auctions | (pre-6/23 re-pull) | 10Y PD 9.5%, 20Y 8.5%, 30Y 14.7% — **flow benign** | SOFR-IORB -2bp (6/17) | 🟠 stock-high / flow-benign | TreasuryDirect |
| 2026-06-17 FR2004 | **11–21Y $74.6B (NEW record, +11.4% w/w); 7–11Y $42.9B; >21Y $57.0B; combined $174.5B #2 ever** | 6/23-25 cluster takes 10.2–12.9% (benign) | SOFR-IORB +3bp 6/30 = clean qtr-end (SRF $0) | 🟠 fresh-record stock / flow-benign — **→4 trigger ARMED** | NY Fed FR2004 API (KB-BND-061) |
| **2026-06-24 FR2004** | **11–21Y $77.4B = THE TRUE PEAK (not 6/17); 7–11Y $42.2B; >21Y $55.4B; total $175.0B** | 6/23–25 cluster benign | SOFR-IORB negative | 🟠 peak stock | NY Fed FR2004 *(added 8/18 — the 7/28 write called 6/17 the record; it was one week early)* |
| 2026-07-01 → 07-15 FR2004 | 11–21Y 73.3 → 71.7 → **63.9**; total 170.9 → 166.9 → **159.2** | 7/09 30Y ind 77.7%; 7/22 20Y-R ind 69.1%; 7/23 TIPS ind 65.2% | SOFR-IORB negative | 🟡 benign distribution | NY Fed FR2004 |
| **2026-07-22 → 07-29 FR2004** | 11–21Y **64.7 → 65.0** (two consecutive BUILDS); total 157.2 → 159.3 | 7/28 7Y ind 70.15%, dlr 12.97% — no composition failure | SOFR-IORB negative | 🟡 | NY Fed FR2004 *(added 8/18)* |
| **2026-08-05 FR2004** | **11–21Y $64.1B; 7–11Y $33.4B; >21Y $52.5B; total $150.0B = −$9.3B w/w, the largest weekly drawdown of the window** | **August refunding 8/11–13 then cleared CLEAN at all three tenors** (3Y ind 64.24 / 10Y ind 76.73 / 30Y ind 66.85, dealers at-or-below median) | SOFR-IORB −3bp → **+1bp [8/17]**, inside its −3/+1 monthly range | 🟡 **benign distribution CONFIRMED** | NY Fed FR2004 + TreasuryDirect *(added 8/18)* |

| 2026-08-12 FR2004 | 11–21Y $61.2B; 7–11Y $39.3B; >21Y $48.6B; total $149.2B = −$0.8B w/w — *the $125B August refunding week itself* | Refunding cleared with indirect at/above trailing-12 median at all three tenors and dealers at or below | SOFR−IORB negative (−2bp [8/20]) |
| **2026-08-19 FR2004** | 🔴 **11–21Y $68.9B (+$7.7B, +12.6% w/w); 7–11Y $30.7B (−$8.6B); >21Y $46.7B; total $146.3B = −$2.9B w/w — a DURATION EXTENSION within a shrinking book** | **8/25–8/27 cluster then cleared CLEAN at all four legs** (2Y ind 66.01 / 2Y-R 66.56 / 5Y 61.51 / 7Y 60.78; no composition failure on either live definition) | SOFR−IORB negative (−2bp [8/20], stale) | 🟡 benign | NY Fed FR2004 `SBN2024`, pulled 2026-08-21 |

## Triggers

> ⚠️ **INSTRUMENT NAMED 2026-08-18 — the upgrade trigger was a threshold FAMILY, not a threshold.** The registered condition *"→3 on a fresh long-end high **or two consecutive weekly builds**"* never said **which series**. On **11–21Y it FIRED** (+0.8 then +0.3 on 7/22 and 7/29) **and the very next print (−0.9) unfired it.** On **long-end TOTAL** it never fired (one build, then −9.3). **The instrument is hereby LONG-END TOTAL**, on grounds independent of which way it points: that is what this monitor's headline and the vector's evidence cell have always cited, the 11–21Y builds are sub-1% noise (+1.3%, +0.5%), and the most recent print contradicts them. ⚠️ **Note the direction: firing the upgrade would have STRENGTHENED BOND's own bear thesis, and BOND declined it.** (`finding_unnamed_instrument_makes_a_threshold_a_family`.)
> ⚠️ **This is also n=2 on revert-speed** — a trigger that fires and un-fires on consecutive weekly prints, alongside `VX-BND-01` round-tripping 2→3→2 in 11 hours on 7/28. **Queued with the v1.1.4 base-rating work, not fixed here** (`KB-BND-099`).

> **VINTAGE WRITTEN BESIDE THE RULE 2026-12-24 (KURA ask BQ-0002, KB-BND-733):** the two-build leg reads each weekly long-end total AS FIRST PUBLISHED, at both ends of each weekly change; a later revision is noted and never re-grades a closed count. ⚠️ `fr2004_fetch.py` prints the LIVE file, revisions included, so its w/w column is not the grade when a past week was restated: run `python3 analysis/2026-12-24_fr2004-vintage/vintage_check.py` from `AGENTS/BOND/`, which prints both.


| Trigger | Action |
|---|---|
| Dealer inventories at/near record + weak auctions | Signal LIQUID/ZHAO; watch repo funding |
| Forced inventory decline during selloff | 🔴 market-function stress |
| eSLR relief drives absorption while end-demand weak | Mark as mechanical support, not clean bill of health |
| Weak auction followed by SOFR-IORB positive | Escalate as auction stress funding through repo |
