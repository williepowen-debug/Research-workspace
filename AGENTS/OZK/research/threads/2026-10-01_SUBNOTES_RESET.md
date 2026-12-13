# $350M sub-notes reset — 2026-10-01 (DOCKET L126 · read L463 Fri 10/2)

**Written:** 2026-10-01 Thu ~12:30 ET · OZK (PROME L0 spawn `prome-0c`) · $0 · no grade, threshold, weight or conviction moved.

## 1. What happened today — SCHEDULED-UNCONTRADICTED (never "confirmed")

| Check | Result | Basis |
|---|---|---|
| FDIC FLNG cert 110 (`scripts/flng_watch.py`) | **rc 0 QUIET** — 182 filings, schema + coverage OK, none after id 11981 (the 8/5 Q2'26 10-Q) | run 2026-10-01 12:14 ET |
| Web search, "Bank OZK" sub-notes redemption/refinancing 2026 | nothing on these notes (the hits were OZK's 2021 redemption of its old 5.50% notes due 2026 and other banks' calls) | search 2026-10-01 |
| Mgmt guidance | "Given the favorable terms … we currently have no plans to replace them" | Q2'26 MC p.32-33 (8-K FLNG 11969) |

⚠️ **Why rc 0 is not proof:** the note's redemption notice goes to holders through the agent/DTC (Fiscal Agency Agreement §8: **at least 10, no more than 60 days** before the redemption date) and needs any required regulatory approval. Neither has to appear as an FDIC filing. So a 10/1 call would have needed a holder notice by **2026-09-21** — nothing at FLNG or in the press says one was given, and none is required to be filed. **Record: reset SCHEDULED-UNCONTRADICTED.**

## 2. The indenture — read at primary (VERIFIED)

Source: FDIC FLNG **5869** (8-K, "Sub Debt Closing", 2021-09-16) — Fiscal Agency Agreement + Form of Global Note (CUSIP 06417N A94); offering circular FLNG 5866.

| Term | Text / value |
|---|---|
| Floating rate from 2026-10-01 | "the Benchmark rate (which is expected to be Three-Month Term SOFR) plus 209 basis points", floor 0 |
| "Three-Month Term SOFR" | "Term SOFR for a tenor of three months that is published by the Term SOFR Administrator [CME] at the Reference Time" |
| **Reference Time (the fixing date)** | **Not fixed in the document.** It is "the time determined by the calculation agent after giving effect to the Three-Month Term SOFR Conventions" (market practice). **The initial calculation agent is the Bank or an affiliate** |
| Day count, floating | **Actual/360** ("360-day year and the actual number of days elapsed") — the 9/24 estimate used 30/360 arithmetic |
| Payment dates | quarterly Jan 1 / Apr 1 / Jul 1 / Oct 1, first floating payment **2027-01-01** |
| Optional call | at par on 2026-10-01 or any later interest payment date, "subject to any required regulatory approval" |

So the 9/24 "indenture SOFR convention unverified" question is answered: **the benchmark is CME 3M Term SOFR (not overnight SOFR), Actual/360, fixing time = calculation-agent market practice.** The usual market practice is two U.S. Government Securities business days before the period starts — **Tue 2026-09-29** for a 10/1 start. That date is **INFERRED** (market practice, not stated in the note).

## 3. Reset coupon

| 3M CME Term SOFR print | Coupon (+2.09%) | Annual interest (Act/360 × 365d) | Q4 period (92d) |
|---|---|---|---|
| 2026-09-24 4.07433% | 6.16433% | $21.875M | $5.514M |
| 2026-09-28 4.07457% | 6.16457% | — | — |
| **2026-09-29 4.09580% (T−2, INFERRED fixing)** | **6.18580%** | **$21.951M** | **$5.533M** |
| 2026-09-30 4.08330% | 6.17330% | $21.907M | $5.522M |

Source of the Term SOFR prints: global-rates.com "3-month CME Term SOFR" page, read 2026-10-01 — **SINGLE-SOURCE secondary** (CME Term SOFR is licensed; sofrrate.com says it is not freely redistributable and shows none). Cross-check on level: overnight SOFR 3.88% (9/29), 3.90% (9/30) [FRED via FORGE fetch.py], after the 9/16 hike to 3.75–4.00%; a 3M term ~20bp over overnight is consistent with the curve pricing some further tightening. Whatever the fixing day in 9/24–9/30, the coupon sits in **6.164–6.186%**.

**Cost versus the old fixed coupon** (2.75% × $350M = $9.625M/yr):
- **≈+$12.3M/yr pre-tax** at 6.18580% (Act/360, 365-day year); **≈+$3.13M** in the first floating quarter alone (92 days).
- **≈$0.09/yr diluted EPS** after tax (22.5% = midpoint of mgmt's 22–23% FY26 guide; 109.6M diluted shares = Q2 NI to common $163.3M ÷ $1.49).
- **Supersedes the 9/24 figure ≈+$11.2M / 5.96% / ≈$0.08**, which used overnight SOFR (3.87%) as a proxy for 3M term and 30/360 arithmetic. The original "+$12.8M / $0.09" (April) was closer than the 9/24 correction — by luck of the SOFR level, not method.
- Tier 2: unchanged — 80% eligible from 10/1 (≈$280M, principal-only simplification) [10-Q p.59; KB-OZK-234].

**When this becomes VERIFIED rather than INFERRED:** the calculation agent is OZK itself, so the bank's own disclosure is the primary — the **Q3'26 10-Q** (FDIC, ~early Nov) should state the floating rate on the notes, or the Q3 MC's sub-notes paragraph. Until then the coupon is DERIVED from an INFERRED fixing date and a single-source print; the range is narrow enough (2.2bp) that no conclusion depends on which.

## 4. What the 10/2 read (DOCKET L463) must check

1. `.venv/bin/python3 AGENTS/OZK/scripts/flng_watch.py` — rc 0 ⇒ log rc + row count + time; record the reset as **SCHEDULED-UNCONTRADICTED** (unchanged rule). rc 1 ⇒ read every new filing: a redemption/refi = 🟠 REGINALD + PROME, and **recalculate** (THESIS §Invalidation 4 — redeem removes the $12.3M cost AND ~$280M of Tier 2); a Q3 earnings-date 8-K ⇒ set CALENDAR's Q3 row. rc 2 ⇒ UNKNOWN, re-run, never quiet.
2. One web search for "Bank OZK" + "subordinated" / "redemption" dated 9/1–10/2 (a press release is the other place a call would show).
3. Nothing else is needed for L126/L463 to close: the coupon question is answered here to the precision available before the Q3 10-Q.

**Forward, not owed on 10/2:** the next par-call date is **2027-01-01**; a call then needs holder notice between **2026-11-02 and 2026-12-22**. `flng_watch.py` stays in boot.py. Recommendation to PROME (its call): a DOCKET row for the Q3 10-Q's floating-rate disclosure (VERIFY the coupon) can ride the existing L520 Q3 row rather than a new one.

## 5. The 10/2 read (DOCKET L463) — DONE 2026-10-02 08:31 ET · OZK (PROME WQ-184 spawn `prome-70`)

| Check | Result | Basis |
|---|---|---|
| `flng_watch.py` (FDIC FLNG cert 110 vs 11981) | **rc 0 QUIET** — **182 filings returned, 182 unique ids**, newest id **11981** (8/5 Q2'26 10-Q; then 11969 the 7/21 8-K), schema + coverage OK; `--selftest` **11/11 PASS** | run 2026-10-02 08:31 ET; list re-read by hand the same minute |
| One press search — "Bank OZK" subordinated notes redemption / refinancing / notice of redemption, 2.75% due 2031 | **nothing on these notes** — hits were the 2021 pricing release and the Q2'26 MC ("no plans to replace") | web search 2026-10-02 |
| OZK's own releases since 9/30 | **Q3-date release (dateline 9/30)** — release Tue 10/20 after close, call Wed 10/21 8:30 ET · **dividend release (10/1)** — common $0.49 (+$0.01, 65th consecutive increase), preferred $0.28906; **neither mentions the notes** | GlobeNewswire / Manila Times syndication, read 2026-10-02 |

**Record: the reset HAPPENED — contractual and uncontradicted, not filing-confirmed.** The notes float from 10/1 unless called; a 10/1 call needed holder notice by 9/21; no notice appears at FLNG or in the press, and OZK's own two releases since then are silent on the notes. ⚠️ A quiet FLNG list proves nothing by itself — a notice goes to holders via DTC and need not be filed — **and 10/2 demonstrated the gap directly: OZK's 9/30 and 10/1 press releases are both absent from FLNG.** The rate (≈6.19%, ≈+$12.3M/yr pre-tax, §3) becomes VERIFIED at the Q3 10-Q (~early Nov). Nothing about the notes changes a grade, threshold, weight or conviction.

**Correction to 10/1:** CALENDAR and STATUS said the Q3 date was "not announced as of 10/1 12:15 ET — FLNG quiet." It had been announced on 9/30; FLNG does not carry press releases. Fixed in both files 10/2.

## 6. Jan-1-2027 call-notice window — opening check DONE 2026-11-02

| Check | Result | Basis |
|---|---|---|
| FDIC FLNG cert 110 (`scripts/flng_watch.py` via `boot.py`) | **rc 0 QUIET** — **184 filings returned**, schema + coverage OK, none after id **12022**; no newer filing returned | run 2026-11-02 11:10 ET |
| Targeted press check — Bank OZK subordinated-notes redemption / call / refinancing | **Nothing on these notes**; results were OZK Q3 earnings materials, transcripts and unrelated issuers' note redemptions | two search queries, 2026-11-02 |

**Record: SWEPT AND EMPTY as of 2026-11-02.** No redemption or refinancing notice was found at the opening of the 11/2–12/22 holder-notice window. This is a dated negative, not proof that no notice will arrive: notice goes through the agent/DTC and need not appear at FDIC FLNG. No threshold fired; no grade, weight or conviction moved. `flng_watch.py` remains in every boot; next scheduled press check is mid-December.

### 6b. Window sweep 2026-12-05 (Saturday catch-up, PROME prome-ba, Will 21:36 ET)

| Check | Result | Basis |
|---|---|---|
| FDIC FLNG cert 110 | **rc 0 QUIET**, 185 returned, none after id 12040 | `boot.py` → `flng_watch.py`, 2026-12-05 22:03 ET |
| SEC EDGAR | CIK 1569650 (Bank OZK, the 13F arm): newest 13F-HR 11/16; CIK 1038205 (Bank of the Ozarks Inc): newest 2022. Nothing since 11/29. An empty EDGAR is expected: OZK files with the FDIC | data.sec.gov submissions JSON, 12/05 |
| FDIC EFR insider forms | 473 filings, newest 11/25 (Kenny), none new since 11/29 | `instdiscl/cert/110`, 12/05 |
| Press | **No OZK redemption notice, refinancing or new sub-debt issuance found** | three web searches 12/05 (two on the notes, one on OZK December news) |
| Market context (search summaries, MIRROR) | Western New England Bancorp notice 12/3 to redeem $20M sub notes on 2/1/27; 2026 regional deals near 6.25% fixed (Renasant May, Atlantic Union July, Beacon Sept); a late-2026 Butterfield deal carries +370bp floating | search result summaries, filings not opened |

**Record: SWEPT AND EMPTY as of 2026-12-05.** Window closes Tue 12/22 (a notice for a 1/1/27 call needs at least 10 days). The notes already passed their first call date (10/1/26) without a call. At +209bp they are cheaper than the 2026 new-issue market, management said in Q2 it had "no plans to replace them", and a call without replacement would cut total capital by about 0.6pp (KB-234: $280M of Tier 2 on RWA ~$44.92B). **Desk odds, unscored: about 8% that a call notice for 1/1/27 appears by 12/22; about 92% none.** No notice by 12/22 means no call on 1/1/27: the notes stay outstanding, the Q1-27 coupon resets off 3M Term SOFR near year-end (each 25bp in SOFR adds about $0.9M a year), and the next opportunity is the 4/1/27 date (notice window about 1/31 to 3/22). Absence is the base case, not a stress signal; a notice would read as capital confidence plus FDIC approval, and a replacement priced wide of +300bp as a funding-cost tell. KB-OZK-283.

### 6c. Window sweep 2026-12-12 (banking-signals read, PROME prome-e5b, Will 21:57 ET)

| Check | Result | Basis |
|---|---|---|
| FDIC FLNG cert 110 | **rc 0 QUIET**, 185 returned, none after id 12040 | `boot.py` → `flng_watch.py`, 2026-12-12 21:59 ET |
| FDIC EFR insider forms | 473 filings, newest 11/25 (Kenny), none new | `instdiscl/cert/110`, client `research-bot/1.0`, HTTP 200, 12/12 ~22:00 ET |
| Press | **No OZK redemption notice, refinancing or new sub-debt issue found**; results were the 2021 pricing release, the 10/29 KBRA affirmation and Q3 earnings items | two web searches 12/12 (notes redemption 2027; OZK news December 2026) |
| Market context (search summaries, HEADLINE ONLY, not opened) | First Citizens $500M sub tranche at 7.177% (reported 11/19/26); Butterfield $600M sub at 8.363% (closing ~11/25/26); Hyperion $11.75M private sub (closed 11/30/26); no regional-bank public sub pricing found dated December | one web search 12/12 |

**Record: SWEPT AND EMPTY as of 2026-12-12.** Ten days remain (closes Tue 12/22). If the late-November levels hold, new sub debt prices above OZK's 6.14% floater, which argues against a call-and-replace; a call without replacement gives up ~$280M of Tier 2 to save ~$12.0M/yr. Desk outlook, unscored: **~94% no notice by 12/22** (was ~92% on 12/05). A holder notice need not be public. Last check at or after 12/22 closes D:L588. [KB-OZK-288; theme `combo:subnotes-call-economics`]
