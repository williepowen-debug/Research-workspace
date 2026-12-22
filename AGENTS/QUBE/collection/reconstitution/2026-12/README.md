# 4A — Nasdaq-100 December 2026 reconstitution preview (SET 4, PROME packet 2026-12-03)

**Status:** RULES ONLY. This section was written and committed before any ranking, weight or past-reconstitution table was built; the commit is the timing receipt. Results are added below it in later commits.

## The index's own rules (Nasdaq-100 methodology, PDF created 2026-04-30, held at `../../2026-12-02_A3_index-mechanics/sources/methodology_NDX.pdf`, commit bf2dca8012)

| Item | Rule (methodology wording, in substance) | December 2026 |
|---|---|---|
| Universe | Nasdaq-listed (primary listing on a U.S. Nasdaq exchange), not ICB Financials (ICB Real Estate is eligible); common stock, tracking stock, ADRs | — |
| Ranking measure | **Full** market capitalization, all classes combined, listed and unlisted shares (Non-Primary ADRs: listed ADR shares only) | — |
| Reconstitution reference date | last trading day of November | **Mon 2026-11-30** |
| Selection | (1) top 75; (2) members ranked 76–100 kept; (3) members ranked 101–125 kept, in rank order, if they were top-100 at the previous reconstitution or were added since; (4) non-members ranked within the top 100 added in rank order until the index holds 100 companies | — |
| Liquidity | three-month average daily value traded at least $5 million | — |
| Seasoning | listed on a seasoning exchange no later than the last trading day of August, with seasoning over September, October and November | listed by **Mon 2026-08-31** |
| Weights | **Modified** market cap (eligible listed classes only; shares = lesser of total shares outstanding or 3x free float) at the reference date | — |
| Company caps | only if a company's initial weight exceeds 24%: no company over 20%; companies over 4.5% summing to 48% or more cut to 40% | — |
| Security caps (annual) | any security over 15% cut to 14%; if the five largest securities sum to 40% or more, cut to 38.5%, every other security capped at the lesser of 4.4% or the fifth-largest | — |
| Announcement | after the close, sixth trading day before the effective date | **Fri 2026-12-11** |
| Effective | at the open, first trading day after the third Friday of December | **Mon 2026-12-21** (third Friday 12/18) |

## QUBE's method (fixed before building)

1. **Universe and market values.** Nasdaq's public stock screener (api.nasdaq.com, the same host A2 used on 12/02), every Nasdaq-listed common stock and ADR. Shares are backed out as the screener's market value divided by its last price at pull time; full market value at the reference date = those shares x the 11/30 regular-session close (Yahoo daily bar, unadjusted). Classes of one company are combined once. ⚠️ Proxy: whether the screener's market value counts unlisted shares, and how it treats each ADR type, is not documented; Nasdaq's own reference-date figures are not public. Names within 15% of a line are checked one by one against a second figure (Yahoo market value backed to 11/30) and flagged where the two disagree by more than 5%.
2. **Exclusions.** Financials: the screener's sector "Finance" is the first cut; ⚠️ that is Nasdaq's screener taxonomy, not ICB. Every name within 15% of a line has its sector checked by hand and the reason is written beside it. Seasoning: names first traded after 2026-08-31 are removed (Yahoo first-trade date, checked by hand near the line). Names with an announced deal that would end eligibility are flagged, not removed, unless the deal is definitive.
3. **Current members.** Nasdaq's constituent list as pulled on the day of the build, checked against A2's 12/02 pull.
4. **The previous-reconstitution leg (step 3).** For a member ranked 101–125, whether it was in the top 100 in December 2025 is decided only from a dated source (Nasdaq's 2025 release or the Dec 2025 holdings) and named; where no source settles it, both outcomes are shown.
5. **Output, per candidate:** rank, full market value at 11/30, margin from the line in % of market value (for additions, against the 100th-ranked selected company; for members at risk, against rank 100 and rank 125), and the prediction: ADD, REMOVE, or ON THE LINE (within 5% of the line it must cross).
6. **Entry and exit weight:** the candidate's market value over the sum of the predicted 100 (modified market value is not computed for any company: ⚠️ full market value stands in, so dual-class and low-float companies are overstated). The capping test is run on these proxy weights, and the result states that basis.
7. **Index-fund flow:** weight x the net assets of QQQ plus QQQM (Yahoo `totalAssets`, dated), stated as a floor because other trackers exist; set against the name's 20-session average dollar volume to 11/30.
8. **Past reconstitutions:** the announced December additions and removals 2018–2025 from Nasdaq's own releases (collected to `sources/` with URLs). For each name: return from the announcement-day close to the close before the effective open, and from that close to the 10th session after the effective date; each beside QQQ over the same days (name minus QQQ). Per year and pooled: count, median, share positive. Names Yahoo no longer carries are counted as missing, never dropped silently. QQQ itself: its return over each announcement-to-effective window against all windows of the same length since 2018.
9. **Pre-stated reading for the past record:** a group (additions or removals, each window) is TESTED, INFORMATIVE only if it has at least 20 names AND the share of names beating QQQ is at least 65% or at most 35% (a two-sided sign test p < 0.05 at n = 20 needs 15 of 20); otherwise TESTED, NO EDGE, or TOO FEW TO SAY under 20. Four groups are tested (2 groups x 2 windows); the count is stated. Overlapping names across years are independent events but share each year's market; that limit is stated.

## Freezing and grading (fixed now)

- **Freeze:** the predicted list is committed before 2026-12-11 16:00 ET; the commit is the receipt.
- **Grade 1, Fri 2026-12-11 after the close:** against Nasdaq's announcement. Count: additions predicted and announced, predicted and not announced, announced and not predicted; the same for removals. ON THE LINE names are graded separately and not counted as hits or misses.
- **Grade 2, Tue 2026-12-22:** against the post-effective holdings (Invesco's QQQ holdings file dated 12/21 or 12/22) and Nasdaq's constituent list, to catch any change between announcement and effective date.

---

## RESULTS (built 2026-12-03 09:19–09:26 ET; rules above committed first in 430c342928)

**Runs:** `scripts/pull.py` 09:17 ET (Nasdaq screener 4,279 securities; Nasdaq-100 list, 101 securities / 100 companies, dated Dec 2, 2026) · `scripts/build.py` 09:22 ET → `out/ranking_all.csv`, `out/build_run.txt` · `scripts/select.py` 09:23 ET → `out/ranking_selected.csv`, `out/predicted_additions.csv`, `out/predicted_removals.csv`, `out/select_run.txt` · `scripts/past.py` → `out/past_reconstitutions.csv`, `out/past_run.txt`. Hand decisions: `sources/HAND_CHECKS.tsv` (15 rows, each with its reason and source). Past lists: `sources/ndx_recon_history_2018-2025.tsv` (Nasdaq's own releases on nasdaq.com, collected by a QUBE-spawned helper; ir.nasdaq.com and globenewswire.com both returned 403 to it and were not retried).

### 🧊 FROZEN PREDICTION (frozen at this commit, before the Fri 2026-12-11 announcement)

| Prediction | Company | Rank at 11/30 | Full value 11/30 | Margin from its line | Why |
|---|---|---|---|---|---|
| **ADD** | Anthropic (ANT) | 10 | $1,407B | far inside the top 75 | IPO 11/19; 7th trading day = 11/30, the reference date: the IPO rule adds it at the reconstitution |
| **ADD** | Hilton (HLT) | 59 | $82.1B | +47% over rank 75 | moved to Nasdaq 11/05 (secondary report) |
| **ADD** | General Motors (GM) | 66 | $71.2B | +27% over rank 75 | moved to Nasdaq 11/17 (GM 8-K) |
| **ADD** ⚠️ | Kimberly-Clark (KMB) | 69 | $66.2B | +18% over rank 75 | listed on Nasdaq now; transfer date NOT found: if after 11/30, not eligible this year |
| **REMOVE** | Alnylam (ALNY) | 149 | $21.8B | −22% under rank 125 | outside the 125 retention band |
| **REMOVE** | CoreWeave (CRWV) | 129 | $26.7B | −4.1% under rank 125 | outside the band, and two members rank ahead of it for any freed slot |
| **REMOVE** | Nebius (NBIS) | 124 | $27.9B | inside rank 125 by 0.4%, but no slot left | the eight retained members 101–125 fill the index first |
| **REMOVE**, ON THE LINE | Copart (CPRT) | 120 | $29.6B | 0.8% behind Axon for the last slot | rank order inside the 101–125 band |
| STAY, ON THE LINE | Axon (AXON) | 119 | $29.8B | 0.8% ahead of Copart | the 100th company selected |
| ON THE LINE (not graded) | argenx (ARGX) | 73 on full value | $61.9B full | listed-ADS value unknown | Non-Primary ADR: if Nasdaq's ADS count puts it in the top 75 it is added and Axon goes |
| ON THE LINE (not graded) | Medline (MDLN) | 76 | $52.9B | 5.4% under rank 75 | enters if any company above it drops out (KMB ineligible, for one) |

⚠️ **The Anthropic row rests on two readings that a one-day difference would flip** (note added 2026-12-03 09:27 ET, after the freeze, at PROME's request; the prediction is unchanged). (1) **Timing, not membership:** QUBE counts Anthropic's 7th trading day as exactly 11/30, the reference date (11/19, 11/20, 11/23, 11/24, 11/25, 11/27 half-day, 11/30; Thanksgiving 11/26 closed). If Nasdaq's count lands one day later, the IPO rule adds Anthropic no sooner than five trading days after the 12/21 effective date instead of at it. Anthropic would then be missing from the 12/11 list, everyone below it would move up one rank, and **Medline would take the last top-75 seat**. (2) **Weight, not membership:** the about 1.46% entry weight and the $8.3B of buying use a proxy share count, 3x the 980M IPO shares, because Nasdaq's free-float figure is not public. A larger float raises both.

**What would move the list:** (1) KMB ineligible → MDLN in at rank 75; (2) argenx counted in the top 75 → AXON out; (3) any of the eight members retained in the 101–125 band (GEHC, TER, ODFL, RKLB, MCHP, MSTR, DXCM, AXON) failing the "top 100 last time or added since" leg, which QUBE could not check → CPRT, then NBIS, keep their seats first. Cross-check (secondary, not independent of the rules): IBD's 11/30 projection also had CoreWeave leaving (OBS-QUB-022).

**Not added, by hand:** SK hynix ADS (SKHY) ranks on listed ADS only: 177.9M ADSs planned (2.5% of the company) at the 11/30 close is about $23B, well under the line (planned count; the final count was not found). Sanofi, NetEase, JD, BeOne: Non-Primary ADR value not measured, judged under the line (NetEase and JD were removed in 2022 and 2023 at full values far above those years' lines). Financials excluded on Nasdaq's screener sector (CME, Robinhood, Nasdaq Inc., Interactive Brokers and others; ICB not checked one by one); Equinix and other REITs excluded.

### Weights and index-fund flow (⚠️ proxies)

Weight per $1B of value: 0.0047 percentage points (median of 88 uncapped full-float members' drift-estimated weights over their value; quartiles 0.0045–0.0047). Index money counted: QQQ $463.8B + QQQM $106.0B = $569.9B (Yahoo `totalAssets`, read 2026-12-03 09:23 ET): a floor, other trackers exist.

| Company | Value used for weight | Entry / exit weight | Index buying (+) / selling (−) | 20-session average dollar volume to 11/30 | Days of volume |
|---|---|---|---|---|---|
| Anthropic | $313B (3x the 980M IPO shares; greenshoe excluded) | about 1.46% | +$8.3B | $35.0B (9 sessions since the IPO) | 0.24 |
| Hilton | $82.1B | about 0.38% | +$2.2B | $0.65B | 3.4 |
| General Motors | $71.2B | about 0.33% | +$1.9B | $0.54B | 3.5 |
| Kimberly-Clark | $66.2B | about 0.31% | +$1.8B | $0.85B | 2.1 |
| Copart | — | 0.13% now | −$0.75B | $0.34B | 2.2 |
| Alnylam | — | 0.10% now | −$0.59B | $0.46B | 1.3 |
| Nebius | — | 0.12% now | −$0.66B | $3.85B | 0.17 |
| CoreWeave | — | 0.11% now | −$0.62B | $3.60B | 0.17 |

⚠️ Anthropic's index share count depends on the float Nasdaq uses: with the 147M greenshoe it is about 1.68%; a larger free float raises it. Its "days of volume" uses only nine post-IPO sessions of very heavy trading.

**Does the capping rule bind this year? YES, on the proxy.** Apple, Nvidia, Microsoft and Amazon alone are 38.10% of the selected 100's full value ($39.99T), 39.17% with Anthropic at 3x float; any fifth security (an Alphabet class or SpaceX, each about 4–5%) takes the five largest past 40%, so the five largest are cut to 38.5% and every other security is capped at the lesser of 4.4% or the fifth-largest. The modified total is smaller than the full total (SpaceX and Anthropic low float, Alphabet's unlisted class B), which makes the cap bind harder, not less. The company-level 24% trigger is far away (Apple about 13% of full value).

### Past December reconstitutions, 2018–2025 (Nasdaq's announced lists; Yahoo adjusted closes; one vendor)

93 names announced (46 additions, 47 removals, including the 2023 Take-Two/Seagen update); **18 not on Yahoo** (mostly acquired since: Shire, Express Scripts, Seagen, Splunk x3, Cerner, Citrix, Ansys and others) and left out, so the sample leans toward survivors. Window A: announcement close to the close before the effective open (5 sessions). Window B: that close to the 10th session from the effective date.

| Group | Window | n | Median return | Up | Median vs QQQ (pp) | Beat QQQ | Sign test p | Label (pre-stated rule) |
|---|---|---|---|---|---|---|---|---|
| Additions | A | 40 | +0.80% | 57.5% | +1.30 | 67.5% | 0.04 | TESTED, INFORMATIVE ⚠️ |
| Additions | B | 40 | −0.04% | 50.0% | −0.95 | 40.0% | 0.27 | TESTED, NO EDGE |
| Removals | A | 35 | +0.85% | 57.1% | +0.27 | 51.4% | 1.00 | TESTED, NO EDGE |
| Removals | B | 35 | +2.76% | 77.1% | +2.76 | 62.9% | 0.18 | TESTED, NO EDGE |

⚠️ **Four readings were tested; the one INFORMATIVE label does not survive a correction for four** (p 0.04 x 4 = 0.16). It is also old: the additions' median beat over window A was +1.24, +1.92, +4.53, +2.99 pp in 2018–2021 and −0.61, −0.55, +0.19, −0.49 pp in 2022–2025. The rules make most additions predictable weeks ahead, so any premium can be paid before the announcement. Removals bounced after the effective date in 2022–2025 (+4.07, +2.58, +9.34, +4.40 pp), n = 35 overall, NO EDGE by the rule.

**QQQ itself:** from announcement to the eve of the effective date (5 sessions) QQQ's median was −0.84%, up in 4 of 8 years, against a median of +0.62% (59% up) for all 5-session windows since 2018. With 8 readings: **TOO FEW TO SAY.** Ten sessions after: median +0.96%, up 5 of 8.

### Grading (registered in the delivery to PROME)
- **Grade 1, Fri 2026-12-11 after the close:** the frozen table against Nasdaq's announcement (4 ADD, 4 REMOVE graded; ON THE LINE rows reported, not counted; Axon/Copart graded as a pair).
- **Grade 2, Tue 2026-12-22:** against Nasdaq's constituent list and Invesco's QQQ holdings after the 12/21 open.

---

## GRADE 1 (written 2026-12-13 20:46 EST; DOCKET line 1420): the frozen table against Nasdaq's announcement

**Source:** Nasdaq's release of Fri 2026-12-11 (GlobeNewswire, after the close), read at a faithful reprint, not at primary: `sources/2026-12-13_announcement_reprint_stocktitan.md` (verbatim lines, URL, read time, why primary was not contacted). The frozen table above is not edited.

**Announced:** ADD Anthropic (ANT), General Motors (GM), Hilton (HLT), Kimberly-Clark (KMB), Medline (MDLN); REMOVE Alnylam (ALNY), CoreWeave (CRWV), DexCom (DXCM), Microchip (MCHP), Old Dominion (ODFL). Effective before the open Mon 2026-12-21.

| Frozen prediction | Company | Announced | Grade |
|---|---|---|---|
| ADD | Anthropic | added | **HIT** ⚠️ by Fast Entry, "as announced on December 3"; the frozen row named the IPO rule; whether Nasdaq's 12/3 release came before the 09:25 ET 12/03 freeze commit (57624ee999) is NOT ESTABLISHED, so this hit may not have been a forecast |
| ADD | Hilton | added | **HIT** |
| ADD | General Motors | added | **HIT** |
| ADD ⚠️ | Kimberly-Clark | added | **HIT** (the transfer-date doubt resolved eligible) |
| REMOVE | Alnylam | removed | **HIT** |
| REMOVE | CoreWeave | removed | **HIT** |
| REMOVE | Nebius | stays | **MISS** |
| REMOVE, ON THE LINE / STAY, ON THE LINE | Copart / Axon (graded as a pair) | both stay | **HALF**: Axon right, Copart wrong; not counted |
| ON THE LINE (not graded) | Medline | added | reported: in |
| ON THE LINE (not graded) | argenx | not added | reported: out |
| (not predicted) | DexCom, Microchip, Old Dominion | removed | **announced, not predicted** (3) |

**Counts, by the frozen grading rule:** additions 4 predicted and announced, 0 predicted and not announced, 1 announced and not predicted (Medline, an ON THE LINE name); removals 2 predicted and announced (Alnylam, CoreWeave), 1 predicted and not announced (Nebius), 3 announced and not predicted (DexCom, Microchip, Old Dominion). Firm calls: 6 of 7 right; but 3 of the 5 announced removals were not predicted.

**Why the removal side missed (INFERRED, after the result):** DexCom, Microchip and Old Dominion are three of the eight members ranked 101-125 that the frozen file kept without checking the "top 100 at the previous reconstitution, or added since" leg, the leg it said it could not check (above, "What would move the list" item 3: if any of them fail it, "CPRT, then NBIS, keep their seats first"). Three failing frees three seats: Copart and Nebius keep theirs and the third goes to Medline (rank 76). The announced list is consistent with that conditional, but it was written as a risk, not as the prediction. Nasdaq's release gives no reason for any removal; that the three failed that leg is not verified. Lesson for December 2027: settle leg 3 from Nasdaq's December 2026 list (now in hand) before freezing.

**Index-fund flow, the names the frozen table did not size** (⚠️ the frozen proxy: full value at 11/30 x 0.0047 points per $1B, against $569.9B in QQQ plus QQQM at 12/03; a floor, other trackers exist): Medline about +0.25%, about +$1.4B of buying; Old Dominion about -0.17%, -$1.0B; Microchip about -0.16%, -$0.9B; DexCom about -0.14%, -$0.8B. The frozen table's CoreWeave figure stands: about -0.11%, -$0.62B, 0.17 days of its 20-session dollar volume. Index funds trade these at or near the Fri 12/18 close (also the December expiry). QQQ's own past record over announcement-to-effective windows is TOO FEW TO SAY (8 years, above).

**Grade 2:** Tue 2026-12-22 (DOCKET line 1421), against Nasdaq's constituent list and Invesco's QQQ holdings after the 12/21 open: names, entry weights (Anthropic about 1.46% on the proxy) and whether the 38.5% cap on the five largest was applied as predicted.

---

## GRADE 2 (written 2026-12-22 16:06 EST; DOCKET line 1421): the frozen table against the post-effective index

**Sources, both primary:** Nasdaq's constituent list, dated Dec 22, 2026, and Invesco's own QQQ holdings file, **effective 2026-12-21** (106 rows: 101 stocks, cash and futures lines). One successful request each, 16:04 ET; status and sha256 in `out/grade2_pull.txt`. Invesco's file price matches Yahoo's 12/21 close within 0.2% on every stock. The frozen table and its rules are not edited. Scripts: `grade2.py`, `grade2_reference.py`, `grade2_cap_sim.py`.

### Names: nothing changed between the announcement and the effective date

In: ANT, GM, HLT, KMB, MDLN. Out: ALNY, CRWV, DXCM, MCHP, ODFL. The list and the fund hold the same 101 stocks. **Grade 1's counts stand:** firm calls 6 of 7 right; Nebius wrong (it stays); three of the five removals and Medline not predicted.

### Entry weights

Invesco's units, priced at the reference date (11/30, the frozen proxy's own basis) and at the last close before the change (12/18).

| Company | Frozen proxy | At 11/30 prices | At 12/18 closes | On 12/21 | Read |
|---|---|---|---|---|---|
| Anthropic | 1.46% | **2.09%** | **2.93%** | 2.80% | **MISS, half the real size.** Two causes: the index counts about 4.3B shares, not 2.94B (DERIVED), and the stock rose 46% from 11/30 (106.45) to 12/18 (155.07) |
| Hilton | 0.38% | 0.37% | 0.34% | 0.34% | right |
| General Motors | 0.33% | 0.32% | 0.31% | 0.34% | right |
| Kimberly-Clark | 0.31% | 0.30% | 0.28% | 0.27% | right |
| Medline (sized 12/13) | 0.25% | 0.16% | 0.16% | 0.16% | too high; the index counts fewer shares than its full value |

QQQ alone holds 89.9M Anthropic shares, $13.9B at the 12/18 close, against $8.3B predicted for QQQ and QQQM together. The proxy of 0.0047 points per $1B was good: the 67 uncapped full-float names sit at 0.0045.

### The cap: WRONG. A cap bound, but not the one predicted

- **Predicted:** the five largest securities cut to 38.5%, every other security capped at the lesser of 4.4% or the fifth-largest.
- **Actual:** the five largest are **27.8%** at 11/30 prices and **26.2%** at the 12/18 close (Apple 7.42, Nvidia 5.15, Microsoft 5.08, Amazon 4.32, Broadcom 4.22). That is 10.7 points under 38.5% on the reference basis.
- **What bound (INFERRED, after the result):** the company-level rule, "companies over 4.5% summing to 48% or more are cut to 40%", applied twice. Apple, Nvidia, Microsoft and Amazon carry one common scale factor (35% of an uncapped name's weight), and Tesla and Broadcom a second (52%). Applying that rule repeatedly gives Apple 8.04, Nvidia 5.74, Microsoft 5.65, Amazon 4.37 against 8.08, 5.78, 5.69, 4.40 observed (guessed share counts for Walmart and SpaceX; other guesses fit less well). The four-way tie at 3.294% (Walmart, SpaceX, Micron, Meta) is not reproduced; the methodology's rank-order clause may explain it.
- **The reading error:** the frozen rules treated the 48% test as live only if one company passed 24%. The weights say it runs without that. The methodology served today is byte-identical to the April copy (sha256 30949663...), so the rules did not change; QUBE misread them.
- **Lesson for December 2027:** run the company-level 48% test first, whatever the largest company's weight, and use a wider share-count range for a recent IPO.

### What it means for QQQ

The fund is less top-heavy: Apple, Nvidia, Microsoft, Amazon and Alphabet together lost about 2.9 points, and Anthropic (2.9) and Broadcom (about +1.1) gained most. Chips are about flat, 28.6% to 28.1%. ⚠️ "Before" is an estimate: 9/30 filed shares at 12/18 prices. A special rebalance (one company over 24%, or the over-4.5% group at 48%) is far away: the largest company is 7.5% and the group about 23%.
