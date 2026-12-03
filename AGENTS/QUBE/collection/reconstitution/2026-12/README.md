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
