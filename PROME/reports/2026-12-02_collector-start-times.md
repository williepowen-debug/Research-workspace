# News collector: actual start times against the schedule (D:L1164 item 4)

**Written:** 2026-12-02 09:59 ET by PROME prome-99 (context f3a3f5cb, desktop). **Source:** GitHub's run list for the collection repository's `collect.yml` (`gh run list --workflow collect.yml --json event,createdAt,conclusion`, read 2026-12-02), the `createdAt` of every run from 2026-11-17 to 2026-12-02 13:06 UTC. Schedule read at the file: `17 4 * * *` and `17 15 * * *` UTC (two runs a day since 2026-11-16, WQ-694 A).

## Result

| Measure | 04:17 UTC slot (meant for 23:17 ET the evening before) | 15:17 UTC slot (meant for 10:17 ET) |
|---|---|---|
| Slots in the window | 16 | 15 |
| Scheduled runs matched | 15 | 15 |
| Median delay | 9.1 hours | 7.4 hours |
| Shortest and longest delay | 1.5 and 10.7 hours | 0.3 and 10.9 hours |
| Usual actual start, Eastern | 07:40 to 09:56 ET | 15:54 to 18:53 ET (once 21:12 ET) |

- **Implemented:** the two-run schedule is in the workflow file (Research-Intake 395da82, 2026-11-16).
- **Operated:** 30 scheduled runs in 31 slots, every one a success, none failed; one slot has no run (2026-11-30, see the limit below). Six further runs were started by hand at a WALTER session start (WQ-681 A), all successful.
- **Improved, demonstrably:** two batches a day exist where one did. **Not as designed:** the batch meant to be ready the evening before starts at about 08:00 to 10:00 ET, after Will's usual 06:00 ET start and around or after the 08:30 ET releases; the batch meant for mid-morning starts at about 16:00 to 19:00 ET, after the close.

## Limits

- The delay is between the scheduled minute and GitHub creating the run. Its cause is NOT established (GitHub documents that scheduled workflows can be delayed under load; a delay this long and this regular was not explained by anything read here).
- Matching a run to its slot is PROME's inference (each scheduled run is assigned to the latest unmatched slot before it). On 2026-11-30 one scheduled run exists (15:37 UTC): it is either the 15:17 slot on time with the 04:17 slot dropped, or the 04:17 slot 11.3 hours late with the 15:17 slot dropped. The two near-on-time runs (11-30 15:37 and 12-01 05:47 UTC) each followed a hand-started run within three hours; whether that is cause or coincidence is UNKNOWN.
- Rate limits of the feeds (row item 2) and the per-search comparison for WQ-706 A and WQ-707 A (new items per run and their ages against the week before) are NOT in this file.

## Per-run table (UTC slot, actual start UTC, actual start ET, delay in hours)

```
11-17 04:17 | 11-17 13:33 | 11-17 08:33 | 9.3
11-17 15:17 | 11-17 22:52 | 11-17 17:52 | 7.6
11-18 04:17 | 11-18 13:09 | 11-18 08:09 | 8.9
11-18 15:17 | 11-18 22:36 | 11-18 17:36 | 7.3
11-19 04:17 | 11-19 13:22 | 11-19 08:22 | 9.1
11-19 15:17 | 11-19 22:40 | 11-19 17:40 | 7.4
11-20 04:17 | 11-20 13:02 | 11-20 08:02 | 8.8
11-20 15:17 | 11-20 22:14 | 11-20 17:14 | 7.0
11-21 04:17 | 11-21 12:44 | 11-21 07:44 | 8.5
11-21 15:17 | 11-21 20:54 | 11-21 15:54 | 5.6
11-22 04:17 | 11-22 12:40 | 11-22 07:40 | 8.4
11-22 15:17 | 11-22 21:03 | 11-22 16:03 | 5.8
11-23 04:17 | 11-23 14:48 | 11-23 09:48 | 10.5
11-23 15:17 | 11-24 02:12 | 11-23 21:12 | 10.9
11-24 04:17 | 11-24 14:56 | 11-24 09:56 | 10.7
11-24 15:17 | 11-24 23:53 | 11-24 18:53 | 8.6
11-25 04:17 | 11-25 14:30 | 11-25 09:30 | 10.2
11-25 15:17 | 11-25 23:36 | 11-25 18:36 | 8.3
11-26 04:17 | 11-26 13:58 | 11-26 08:58 | 9.7
11-26 15:17 | 11-26 23:51 | 11-26 18:51 | 8.6
11-27 04:17 | 11-27 13:56 | 11-27 08:56 | 9.7
11-27 15:17 | 11-27 23:27 | 11-27 18:27 | 8.2
11-28 04:17 | 11-28 13:09 | 11-28 08:09 | 8.9
11-28 15:17 | 11-28 22:08 | 11-28 17:08 | 6.9
11-29 04:17 | 11-29 13:29 | 11-29 08:29 | 9.2
11-29 15:17 | 11-29 22:09 | 11-29 17:09 | 6.9
11-30 04:17 | no run matched
11-30 15:17 | 11-30 15:37 | 11-30 10:37 | 0.3
12-01 04:17 | 12-01 05:47 | 12-01 00:47 | 1.5
12-01 15:17 | 12-01 22:45 | 12-01 17:45 | 7.5
12-02 04:17 | 12-02 13:06 | 12-02 08:06 | 8.8
```

## What PROME changed

Nothing. Moving a schedule time in the news-collection lane is a done-without-asking class (C7), but which times would land the batches where they were meant to land depends on a delay whose cause is unknown, so no time was moved on this evidence.
