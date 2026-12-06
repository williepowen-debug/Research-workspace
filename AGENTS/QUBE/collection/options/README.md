# QUBE options record: volume and open interest (SET 2B, started 2026-12-02)

**Scope:** plain volume and open interest for QQQ listed options, free sources only. ⛔ **Not flow.** Free data does not say who started a trade, whether it opened or closed a position, or whether it was a sweep or a block; those are sold data. No buyer or seller is inferred from volume. Implied volatility is VIOLET's. QUBE's dealer-positioning read is separate: `collection/positioning/`.

| Piece | Script | Output | Source | Basis |
|---|---|---|---|---|
| Daily chain snapshot: volume beside OI by expiry and strike; OI change vs the prior snapshot; large OI lines near chart markings | `scripts/options_daily.py` | `<date>_<HHMM>/` | Yahoo chain | REPORTED-ONLY, one vendor |
| Daily volume and put/call VOLUME ratio history | `scripts/occ_volume_history.py` | `occ_history_<date>_<HHMM>/` | OCC public volume query (2 years only) | REPORTED-ONLY, primary |

Run from the repository root with `.venv/bin/python -I <script>`. Every run writes a new dated folder; nothing is overwritten. Hand runs: snapshot 1 = `2026-12-02_2243`; snapshot 2 = `2026-12-03_0913`. `routine.py` takes the daily pull only after a second hand run (PROME SET 2 packet, item 5); its charter line is Will's.

## First read, 2026-12-02 (runs 22:43 and 22:45 ET)

**Volume, 12/02 session (OCC, primary):** 16,705,158 contracts in OCC's side count, calls 8,575,056 and puts 8,130,102. **Put/call volume 0.95**, 11th percentile of 502 days (Dec 2024 to Dec 2026); 55 days at or under 0.95 in the window, the last on 10/30. The 20-day average is 1.10, and the 2-year median is 1.13.
**Volume level:** 88th percentile of the 2-year window, but that is mostly trend. QQQ option volume roughly doubled over the window (monthly average 8.2M in Dec 2024 to 18.7M in Nov 2026). Against its own trailing 63-day median, 12/02 was ordinary: 0.97 times, 30th percentile (n=440).
**Open interest (Yahoo, likely 12/01 OCC end of day):** calls 6,685,355, puts 7,749,957, put/call 1.16. The largest lines are puts 650, 600, 550, 670 and calls 700, 715, 680, 800 (first 21 expiries). The heaviest single expiry is Dec 18, with 4.00M contracts.
**OI change:** none yet. Tonight's chain carries the same OCC vintage as the 12/02 21:29 snapshot (A6), so 0 of 8,331 lines changed. The first real change is readable after OCC's 12/03 pre-open post.
**Large lines near the chart markings (within 1%, descriptive):** 650 put by the 651–653 gap (CM-QUB-010); 670 put and call inside the 661.73–670.01 zone where price sits (CM-QUB-004); 680 call at the 200-day (684.64, CM-QUB-013); 700 call at the 50-day and in the 698.63–711.62 gap (CM-QUB-012, -007); 600 put at the November low zone (CM-QUB-006). None near the 608.45 low or the 759.66 high as single levels.

## Hand run 2, 2026-12-03 09:13 ET (`2026-12-03_0913/`, Yahoo chain only; OCC on hold)

**Open interest (Yahoo, most likely OCC's 12/02 end of day, posted before the 12/03 open):** calls 6,825,536 (+140,181), puts 7,931,394 (+181,437), put/call 1.16 unchanged. 4,328 of 8,331 lines changed, net +321,618: the first real OI change in this record.
**Largest single change:** the Dec 31 715 call, 118,643 to 152,899 (+34,256), about three times the next. Next: Dec 18 620 put +11,051, Mar 19 605 put +8,785, Dec 9 600 put +7,620, Dec 7 649 put +7,474, Jan 15 630 put +7,264. Largest falls: Dec 18 700 call −8,220, Dec 18 600 put −7,551, Mar 19 550 put −7,181.
**Largest lines (first 21 expiries):** puts 650, 600, 550, 670, 620; calls 700, 715, 680, 800, 720. Unchanged order at the top except 715 calls now second.
**⚠️ This snapshot's VOLUME is not usable:** Yahoo shows 524,958 contracts for the 12/02 session at 09:13 ET against 2,183,333 for the same session at 22:43 ET the night before (put/call 1.53 against 1.18). The vendor's per-contract volume field appears to reset before the open. Pre-open snapshots are for open interest only; volume comes from OCC (on hold) or a snapshot taken after the close.
**Reading:** descriptive. A rise in open interest says contracts were opened on 12/02, not by whom or in which direction.

## Snapshot 3, 2026-12-03 16:16 ET (`2026-12-03_1616/`, Yahoo chain, after the close)

**Volume (12/03 session, Yahoo chain, last trade 16:01 ET):** calls 4,231,972, puts 3,708,446, put/call 0.88. 5,626,652 of 7,940,418 (71%) were in the 12/03 expiry; the largest strike volumes (first 21 expiries) sat at 660–676. ⚠️ Yahoo's chain volume is not total volume (caveat 1): quote the shape, not the level. OCC's 12/03 figure was not pulled tonight (the weekly refresh ran 12/02; OCC's daily file for 12/03 is the next one).
**Open interest:** unchanged from the 09:13 snapshot, 0 of 8,331 lines changed: the same OCC vintage (12/02 end of day). OCC's 12/03 figure posts before the 12/04 open.
**Large lines within 1% of a marking:** CM-QUB-004 (661.73–670.01) put 670; CM-QUB-010 gap (651.34–653.39) put 650; CM-QUB-013 200-day (684.64 as drawn) calls 680 and 690; the rest in `2026-12-03_1616/summary.txt`. Descriptive only.

## Snapshots 4 and 5: 2026-12-04 16:58 ET and Saturday 2026-12-05 19:50 ET

Snapshot 4 (`2026-12-04_1658/`) is read in `workbook/OBSERVATIONS.tsv` OBS-QUB-056 (12/03 OI vintage, the first OI change since 12/02). **Snapshot 5 (`2026-12-05_1950/`, the Saturday session's run) adds nothing new:** open interest is the same 12/03 vintage (8 of 6,996 live lines changed, net +28); its net −716,484 is the 12/04 expiry dropping out (−844,553) plus newly listed lines (+128,041), not positioning; its volume (2,854,049, put/call 1.29) is the 12/04 session WITHOUT the expired 12/04 contracts, so it is not comparable with snapshot 4's 9,467,070. OCC's 12/04 open interest posts before Monday 12/07's open.

**Gap, Sunday 2026-12-06 session (QUBE boot 18:30 ET):** no snapshot taken. No regular session has closed since snapshot 5 and OCC's 12/04 open interest is not posted yet, so a run would repeat snapshot 5. Next run: after OCC's pre-open post on Mon 12/07, or after Monday's close.

## ⚠️ Source caveats
1. **Yahoo's chain volume is not total volume.** Yahoo summed 2,183,333 contracts for 12/02 against OCC's 16,705,158 side count (about 8.35M contracts if OCC counts both sides, UNVERIFIED). The two sources also disagree on the ratio: Yahoo put/call 1.18, OCC 0.95. Quote volume from OCC; use Yahoo only for strike and expiry SHAPE, and say so.
2. **OCC's sum over account types likely counts each side of a trade** (customer, firm, market maker). Levels are labelled "OCC side count"; the ratio and the percentiles are unaffected by a constant factor.
3. **OCC serves two years only** ("Report date cannot be prior to 2 years"). Cboe's longer history is blocked: Cboe has refused this machine since 11/20.
4. **OCC: hold LIFTED 2026-12-03 09:32 ET** (Will ruled WILL_QUEUE row 820 A, record `PROME/WILL_QUEUE.md` § RECENTLY DONE row 820, commit 7584ddd0f3): for KREW and QUBE, a plain curl request under curl's own name is allowed on an open public data file with no login after a script client is refused. Any challenge page, CAPTCHA or refusal of curl is a full stop, named in the delivery; no identity string changed, no address rotated, no proxy; a terms page forbidding automated access is a stop too. The hold (PROME, 2026-12-02 22:59 ET) covered hand run 2, which used the Yahoo chain only. Prior text of this item: `git log -p -- AGENTS/QUBE/collection/options/README.md`.
5. The account-type split (12/02: customer 46.3%, market maker 51.9%, firm 1.8%) is kept in the CSV for the record. It is not direction.
