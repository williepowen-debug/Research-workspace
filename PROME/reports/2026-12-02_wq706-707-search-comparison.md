# The news collector's changed searches, before and after (WQ-706 A, WQ-707 A)

**By:** PROME prome-99 (context c0973191, desktop) · **Written:** 2026-12-02 12:22 ET · **Closes:** DOCKET line 1164's per-search comparison (Will 2026-11-17 10:20 ET, rows 706 and 707, both RULED A).

**Method.** From the saved runs only, as the row asked: every collector commit that wrote a `news.json` in `/home/willi/Research-Intake` (read with `git show`, nothing pulled or written there; local HEAD 32e8f2f), items counted once at the run that first saved them (by link), age = the run's commit time minus the item's published time. The change is collector commit 10d2dda, 2026-11-17 15:26 UTC. Three windows: the 7 days before it (13 runs), the 7 days after (15 runs), and from then to 2026-12-02 13:09 UTC (20 runs). Data: `PROME/reports/2026-12-02_wq706-707-search-comparison.json`. Script: not kept (session scratchpad).

## The three states

| State | Finding |
|---|---|
| **Implemented** | Yes. The Gulf and China searches were each split in three and a 7-day limit was put on 24 searches (10d2dda). |
| **Operated** | Yes. Across the 26 changed searches, items older than 7 days at the time they were saved: 126 of 230 in the week before (109 of them over 30 days), **0 of 796** in the week after, **0 of 738** since. |
| **Improved** | Freshness and volume, yes: items under 48 hours old when saved went from 92 to 518 and 553. The unchanged searches, as a control, stayed flat (842, 856, 960 under 48 hours), so this is the change and not a busier news fortnight. **Relevance and outcome: NOT measured here.** A fresh item can still be noise, and this count cannot say that a desk caught something it would have missed. |

The two largest moves: the Gulf searches saved 2 items in the week before and 151 in the week after (119 under 48 hours); the China searches 4 and 157.

## Each changed search (saved | under 48 h | over 7 days)

| Search | 7 days before | 7 days after | Since, to 12/02 |
|---|---|---|---|
| Gulf (gulf-theater, then -1/-2/-3; -4 from 12/02) | 2 | 1 | 0 | 151 | 119 | 0 | 106 | 65 | 0 |
| China (china-asia, then -1/-2/-3) | 4 | 1 | 3 | 157 | 92 | 0 | 107 | 92 | 0 |
| aramco-osp | 2 | 0 | 2 | 2 | 1 | 0 | 1 | 1 | 0 |
| pgm-producers | 19 | 5 | 14 | 46 | 26 | 0 | 43 | 33 | 0 |
| flg-rent-freeze-litigation | 8 | 0 | 8 | 6 | 5 | 0 | 36 | 31 | 0 |
| pe-insurance | 2 | 2 | 0 | 14 | 4 | 0 | 15 | 10 | 0 |
| shade-D1 | 3 | 2 | 1 | 23 | 20 | 0 | 14 | 12 | 0 |
| shade-D2 | 5 | 0 | 5 | 1 | 1 | 0 | 0 | 0 | 0 |
| shade-D3 | 2 | 0 | 2 | 6 | 6 | 0 | 16 | 12 | 0 |
| shade-D4 | 11 | 1 | 10 | 16 | 11 | 0 | 22 | 16 | 0 |
| shade-D6 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 1 | 0 |
| shade-E1 | 3 | 0 | 3 | 1 | 1 | 0 | 10 | 10 | 0 |
| shade-E2 | 12 | 6 | 6 | 7 | 5 | 0 | 8 | 6 | 0 |
| labor-nfp | 20 | 10 | 7 | 34 | 17 | 0 | 36 | 32 | 0 |
| credit-spreads | 6 | 3 | 3 | 44 | 30 | 0 | 35 | 24 | 0 |
| funding-stress | 7 | 6 | 1 | 46 | 29 | 0 | 39 | 32 | 0 |
| bank-stress | 27 | 4 | 17 | 20 | 11 | 0 | 59 | 49 | 0 |
| consumer-stress | 13 | 5 | 8 | 19 | 9 | 0 | 11 | 8 | 0 |
| gpu-obsolescence-1 | 5 | 2 | 3 | 21 | 11 | 0 | 9 | 5 | 0 |
| gpu-obsolescence-2 | 7 | 0 | 7 | 14 | 7 | 0 | 15 | 15 | 0 |
| gpu-obsolescence-3 | 3 | 0 | 3 | 9 | 5 | 0 | 16 | 14 | 0 |
| gpu-obsolescence-4 | 4 | 0 | 4 | 21 | 13 | 0 | 14 | 12 | 0 |
| vol-regime | 13 | 9 | 3 | 39 | 24 | 0 | 28 | 20 | 0 |
| russia-ukraine-energy | 13 | 10 | 3 | 37 | 26 | 0 | 42 | 21 | 0 |
| florida | 21 | 13 | 7 | 37 | 26 | 0 | 30 | 18 | 0 |
| memory-pricing | 18 | 12 | 6 | 22 | 16 | 0 | 25 | 14 | 0 |
| **All 26 changed** | 230 | 92 | 126 | 796 | 518 | 0 | 738 | 553 | 0 |
| Control: the 19 searches left alone | 897 | 842 | 32 | 907 | 856 | 20 | 1014 | 960 | 19 |

## Limits

- **The 'before' counts understate what those searches returned.** The collector skips anything it has saved before, and an old story was usually saved weeks earlier. The before column is what was newly saved, which is the comparison the row asked for.
- **Run count rose over the period** (two scheduled runs a day from 11/17), so totals per window are the fair figure; per-run figures fall as runs rise.
- **Three searches got quieter after the limit** (aramco-osp, shade-D2, shade-E2): each had been saving old stories, and has little new in most weeks. Quiet is the truthful reading; none is broken on this evidence.
- One labelling point: after the split the first part of each family kept the old label (`gulf-theater`, `china-asia`), so the family is summed by prefix. The Gulf family includes `gulf-theater-4` from 12/02 (8 items).

## The two questions left beside it

**1. The housing search (14 terms).** Still broken, as the 11/17 test said it would be: since the change it saved 24 items in 35 runs, 20 of them older than 7 days and 3 under 48 hours. It is the same fault the Gulf and China searches had (too long for Google to serve properly; a ten-term search was shown on 12/02 to honour its limit). Repair under class C7 and inside WQ-706 A ('replace it with short searches, and check the others'): split into two searches that keep all 14 terms, with a 7-day limit. Tested once each at 12:22 ET 2026-12-02, read-only (`PROME/reports/2026-12-02_housing-search-probe.json`): first 15 items, part A 8 under 48 hours and 0 over 7 days (100 retrieved); part B 9 under 48 hours and 0 over 7 days (73 retrieved). **Noted for HOMER, not changed: 13 of part A's first 15 titles were consumer mortgage-rate pieces.** The terms are HOMER's; whether 'mortgage rates' earns its place is HOMER's call. **Executed 12:23 ET 2026-12-02:** collection repository commit f2421d5 on origin main (labels `housing`, 6 terms, and `housing-2`, 8 terms; all 14 terms kept, checked by script; the collector's four runnable tests pass, `test_cruise_delivery.py` needs arguments and was not run). WALTER confirmed by message at 12:22 ET that no scan was open and that the new label breaks nothing. IMPLEMENTED and TESTED by PROME; NOT yet seen operating: the first collector run with it is expected this evening. Packets: HOMER and WALTER inboxes, 2026-12-02.

**2. Do busy searches want a 2-day window?** No change, on this evidence. The collector keeps 15 items per search per run. In the 35 runs since the change no search filled that allowance more than 4 times, and the changed ones did so once or twice each (their first runs, the backlog). So the 7-day window is not crowding fresh items out of the 15 places. A 2-day window would only drop the items aged 2 to 7 days (for the third Gulf search, 52 of 85), which are stories Google surfaced late; the collector's own duplicate check already stops repeats. Not tested: whether a 2-day window would return different, better items in those places (that needs live probes, which the row did not ask for).

**3. The fourth Gulf search (`gulf-theater-4`, added 2026-12-02).** One day of data: 8 items saved, all under 48 hours. WALTER's read of the first batch (its message of 09:57 ET 12/02): 0 new hull events, about 6 of 11 noise. Too early to judge; the one-week judgment is dated 2026-12-09.
