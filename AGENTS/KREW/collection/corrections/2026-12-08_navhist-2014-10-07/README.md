# Correction: State Street's KRE share count for 2014-10-07 is a misprint (2026-12-08 23:4x ET)

**Found by PROME** (packet `inbox/processed/2026-12-08_from-PROME_2014-10-07-share-count-is-a-misprint.md`, 23:47 ET, while answering Will). **Re-derived by KREW** at 23:47 ET on `collection/routine/2026-12-08/source/kre_navhist.xlsx` (5,153 rows, 2006-06-19 to 2026-12-07): total net assets ÷ (NAV × shares) − 1 is exactly 0 at the median, 99th and 99.9th percentiles; **one row** exceeds 1%: 2014-10-07, +44.1%.

| Date | NAV | Shares (file) | Total net assets (file) | Shares implied by assets |
|---|---|---|---|---|
| 2014-10-06 | 37.68256 | 56,902,585 | $2,144.2M | (matches) |
| **2014-10-07** | 37.049365 | **39,302,585** | $2,098.9M | **56,652,585** |
| 2014-10-08 | 37.795113 | 54,852,585 | $2,073.2M | (matches) |

**Correction applied (in copies here only; source files and original studies untouched):** shares 2014-10-07 = total net assets ÷ NAV = 56,652,585. Whether State Street misprinted the figure or a timing quirk produced it is not known; the file is one source.

## Effects

| What read the row | Before | After | Consequence |
|---|---|---|---|
| OBS-KRW-099 ranking of 12/04 (−13.0M, −22.2%) | second-largest one-day fall since 2012 (behind 2014-10-07 −17.6M, −30.9%) | **largest in the file** by shares and, since 2012, by percent; next 2021-06-21 −12.35M, 2023-03-20 −11.85M; by percent 2020-03-17 −19.0%, 2025-10-17 −16.8% | correction row OBS-KRW-112; THESIS § 1, INSTRUMENT_VIEW, STATUS reworded |
| Q3 (`studies/2026-12-03_Q3/`; rerun `q3/`) | 10 episodes, further 5% fall 7 of 10 (70.0%) vs DEPTH 52.6%, z +1.05 | **9 episodes, 7 of 9 (77.8%)** vs 52.6%; z +1.45 (two-proportion against DEPTH 51 of 97, the method that gave the original +1.05); one fewer hit 66.7% (+14.1, under the 15-point bar): still fragile | still fails the research standard (z under 3): **weight 0, unchanged** |
| A2 five-session moves (`2026-12-02_flows-history/`; rerun `a2/`) | 125 episodes, 47 down (n 46 with NAV forward): NAV next 21 median +0.6%, 51.1% positive | **123 episodes, 46 down (n 45): median +0.06%, 50.0% positive**; 11/20's −31.99% rank 18 → 17 | P-01 "NO EDGE unconditionally" unchanged (45 cases) |
| Q1 | 2014-10-07 is a price-depth episode date | not affected (Q1 uses prices and short interest from 2017, not this share row) | none |
| Q33 | FINRA settlement dates from 2017 | not affected | none |
| Routine's 21-session share percentile (REL rows) | the row enters about 42 overlapping windows | REL-KRW-072 percentile 0 either way (12/07 −29.66% is the lowest reading) | routine not patched tonight (it reads State Street fresh each run); noted for the next session |
| Episodes, liquidity, sisters tables | contain the row as data (liquidity turnover that day) | one day's figure | descriptive tables, not graded |

Reruns: `q3/run.py` (Q3's script with the one-row correction) → `q3/OUTPUT.txt`, `q3/arms.csv`; `a2/build.py` (A2's) → `a2/SUMMARY.txt` and tables. Run 2026-12-08 23:48 ET.

**Who received the wrong ranking:** TERRY (KREW's 12/07 view packet, `AGENTS/TERRY/inbox/processed/2026-12-07_from-KREW_view-changed-after-12-07-close.md`); PROME (KREW's 12/07 closeout); Will (KREW's boot report in this window 12/08 22:0x ET). Corrected to each 12/08 23:5x ET.
