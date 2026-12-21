# Disney weekly watch: read 1 (Mon 2026-12-21)

**Owner:** MARCO, session 57 (PROME prome-4f8 due-row wake, DOCKET line 1683). **Spec:** `DISNEY_WEEKLY_WATCH_SPEC.md` (this folder), as amended 12/16 (WQ-926 A). **Reads run:** 09:29 to 09:34 ET 12/21. ⛔ The watch reports readings; it sets no threshold, band or score and is not a prediction.

**Weeks.** (a) spec week = last full Sunday to Saturday, **2026-12-13 to 12-19**, matched 364 days earlier, **2025-12-14 to 12-20**. (c) Visit Orlando's newest week ends **2026-12-12** (Sunday 12/06 to Saturday 12/12), so (a) is also given for that week (matched **2025-12-07 to 12-13**) to sit beside (c). See § Spec gaps, item 1.

## Weekly output table

| Signal | This week (dates) | Same week last year (dates) | Change | Distortions this week | Source and read time |
|---|---|---|---|---|---|
| (a) Magic Kingdom, crowd percentile, median of the week | **14%** (12/13–12/19/2026) | **12%** (12/14–12/20/2025) | +2 pts | Ticketed Christmas-party nights (🎟, park closes 18:00 to day guests) on Sun, Tue, Thu, Fri in BOTH years, so the weeks match on event status | queue-times.com `/parks/6/calendar/2026/12` and `/2025/12`, read ~09:31 ET 12/21 |
| (a) MK, full days only (Mon, Wed, Sat both years) | **52%** (12, 52, 65) | **58%** (54, 58, 62) | −6 pts | One day drives it: **Mon 12/14/2026 read 12% on a full 08:00–23:00 day with a rain icon**, against 54% on Mon 12/15/2025. Without Monday: Wed 52 vs 58, Sat 65 vs 62 | same |
| (a) MK, party days only (Sun, Tue, Thu, Fri) | **14%** (14, 2, 14, 18) | **10.5%** (12, 10, 8, 11) | +3.5 pts | Tue 12/15/2026 read 2% (rain icon) | same |
| (a) Disneyland (Anaheim), median of the week | **17%** (19, 17, 9, 2, 7, 26, 41) | **26%** (33, 40, 13, 6, 11, 26, 39) | −9 pts | No ticketed-event marker either year. **Hours differ:** 2026 open 08:00–00:00 every day; 2025 closed 23:00 Sun to Thu and had early entry (07:30) on alternate days. Longer hours spread the same crowd thinner, which lowers waits; the page cannot separate the two | queue-times.com `/parks/16/calendar/2026/12` and `/2025/12`, read ~09:31 ET |
| (a) aligned to the (c) week: MK all / full / party | 20% / 56% / 15.5% (12/06–12/12/2026) | 16% / 55% / 14% (12/07–12/13/2025) | +4 / +1 / +1.5 pts | same party-night pattern both years | same pages |
| (a) aligned to the (c) week: Disneyland | 34% | 46% | −12 pts | hours as above | same pages |
| (b) Walt Disney World offers | 13 public offers listed; no maximum changed since read 0 | see § (b) | **One new offer type: prepaid, nonrefundable rates** (from $99 a night, All-Star Sports; 12/13–12/24/2026 and Sun–Thu 1/03–2/25/2027); no matching offer found a year earlier | Florida-resident and Disney Vacation Club offers need sign-in: not seen | `disneyworld.disney.go.com/special-offers/`, read ~09:31 ET |
| (b) Disneyland offers | 9 offers listed; fall 2026 room offers gone (stay window ended 12/18) | see § (b) | **Public winter room saving smaller and window narrower** (up to 20%, Sun–Thu, 1/04–2/25/2027 vs up to 25%, 3+ nights, 1/01–5/21/2026); **Magic Key saving larger, window shorter** (25% vs 20%) | A spring 2027 Disneyland offer may still come (2026's ran to May 21) | `disneyland.disney.go.com/special-offers/` and the winter 2027 offer page, read ~09:31 ET |
| (c) Orlando hotels, week ending 12/12/2026 | occupancy **74.1%**, room night demand **+1.4%** YoY, ADR **$211.53**, **+1.9%** YoY | occupancy ~72.6%, ADR ~$207.59 (DERIVED, MARCO's arithmetic from the printed YoY: 74.1/1.020, 211.53/1.019) | occupancy +2.0%, demand +1.4%, ADR +1.9% | **Both rate and rooms up: not the rate-up, rooms-down pattern.** Pacing note: "Advance bookings for next week's reporting period are pacing ahead of last year." Metro Orlando, all hotels, not Disney's own | Visit Orlando corporate blog (post "Announcing Visit Orlando's 2027 Board of Directors"), `tools/visit_orlando_weekly.py --append`, read 09:29 ET; row in `baselines/visit_orlando_weekly.tsv` |
| (c) convention flag | **YES:** ASHP Midyear Clinical Meeting, **12/06–12/09/2026**, Orange County Convention Center; "more than 20,000" expected | **YES:** 67th ASH Annual Meeting (hematology), **12/06–12/09/2025**, OCCC; "more than 30,000" | Both matched weeks carried a large medical meeting; last year's was the larger, so this week's +1.4% is not a convention artifact of this year | Sizes are press figures, not organiser counts. ASH 2025 began Saturday 12/06, the day before last year's matched week | ASHP: U.S. Pharmacist 2026-11-01 and search summary of ASHP's page (SECONDARY; `ashp.org/meetings-and-events` gave a bare HTTP 403, not pursued). ASH 2025: Rosen Centre "Upcoming OCCC Events" page (updated 2025-10-09, SECONDARY, read 12/21) for dates; Emory Winship, UF Health and MDLinx (SECONDARY) for ">30,000". ASH 2026 is in New Orleans 12/12–12/15 (hematology.org via search, SECONDARY), so it leaves Orlando's 12/13–12/19 comparison too |

## Three-week (c) path (all Visit Orlando, as printed)

| Week ending | Occupancy | Occ YoY | Demand YoY | ADR | ADR YoY | Shape |
|---|---:|---:|---:|---:|---:|---|
| 2026-11-28 (Thanksgiving) | 63.6% | +0.9% | +0.4% | $191.05 | +7.2% | rate-led |
| 2026-12-05 | 69.2% | −3.4% | −3.9% | $213.82 | flat | rooms down, rate flat |
| **2026-12-12** | **74.1%** | **+2.0%** | **+1.4%** | **$211.53** | **+1.9%** | both up |

## (b) like-for-like detail

| Offer | Live 2026-12-21 | Same offer a year earlier | Change | Class of the year-earlier terms |
|---|---|---|---|---|
| WDW public room-only, spring | up to 25%, select nights 1/03–4/29/2027 | up to 25% 2/22–4/30/2026 (read 0) | none | read 0, BlogMickey 2025-09-30 |
| WDW room-and-ticket package | up to $250/night, select nights 1/03–7/28/2027 | up to $250/night 2/22–7/25/2026 | none since read 0 | read 0 |
| WDW passholder spring | up to 35%, 1/03–4/29/2027 | up to 35%, 2/22–4/30/2026 | none | read 0 |
| WDW public holiday room-only | up to 20%, select nights 10/04–12/24/2026 | up to 20% (15% Value resorts), 2025 season, plus a $100 dining card with tickets | same maximum | SECONDARY (WDWNT, Disney Tourist Blog, July 2025, via search) |
| WDW passholder holiday | up to 30%, 10/04–12/24/2026 | up to 30%, most Sun–Thu 10/12–11/20 and most nights 11/23–12/25/2025 | same maximum | SECONDARY (WDWNT 2025-07, via search) |
| **WDW prepaid nonrefundable** | **NEW**: 4 resorts, from $99/night (All-Star Sports), 2+ nights, most nights 12/13–12/24/2026 and Sun–Thu 1/03–2/25/2027; pay in full, no changes or refunds; one press example 54% off a higher-tier room ($489.90 vs $1,078) | none found (press calls it new; one outlet notes Disney has sold nonrefundable rates through third parties before) | **new offer type** — deeper price for giving up flexibility; it stops at 12/24 (peak week not reached) | SECONDARY (BlogMickey 2026-11, Inside the Magic 2026-11, WDWInfo via search; launch about 11/10) |
| WDW kids' free dining | "for travel dates in 2026" | n/a | no 2027 version shown yet | Disney page |
| WDW Disney+ 3-day ticket | from $109/day, start dates 1/11–5/21/2027, not Magic Kingdom | not read | unknown | — |
| WDW water park seasonal pass | $89 plus tax, valid to 5/15/2027 | not read | unknown (first recorded this week; not necessarily new) | — |
| **Disneyland public winter rooms** | **up to 20%, Sun–Thu nights only, 1/04–2/25/2027**, book 11/03/2026–2/17/2027 (Disney's offer page, PRIMARY) | **up to 25%, stays of 3+ nights, 1/01–5/21/2026**, book through 5/07/2026 | **smaller saving, narrower window** | Disney page title "Save Up to 25% on Selected Stays" (search result) + Laughing Place, SECONDARY; Disney's own 2026 details page now returns an error page |
| Disneyland Magic Key winter rooms | up to 25%, Sun–Thu 1/04–2/25/2027 | up to 20%, Sun–Thu 1/01–5/21/2026 | larger saving, shorter window | Disney page via search summary, SECONDARY |

## Spec gaps this read exposed (for PROME; a change to what is watched is Will's)

1. **The (a) and (c) weeks do not line up.** Visit Orlando prints about nine days after its week ends, so "last full week" for (a) is one week later than the newest (c) week. This read gave (a) for both weeks. Recommend: report (a) for both, every week.
2. **California Adventure is named in § 1 but the § 2 request cap (4) covers only Magic Kingdom and Disneyland.** Read 1 read Disneyland only (park 16). EPCOT, Studios and Animal Kingdom (ids 5, 7, 8) are also unread. Choose: keep 2 parks, or raise the cap.
3. **Operating hours are a distortion the spec does not list.** Disneyland ran 1 to 2 hours longer this year on several nights, which lowers waits for the same crowd. Recommend adding it to § Known distortions and reporting hours beside each Disneyland row.
4. **queue-times revises past days slightly** (Magic Kingdom 12/10/2026 read 10% on 12/15, 11% on 12/21). Immaterial so far; the read time is the vintage.
5. **Year-earlier offer terms for Disneyland:** Disney's own expired detail pages return an error page, so last year's side is press-only (as the spec already says for Walt Disney World).

## Access log (WQ-847/897)

| Site | Result 12/21 |
|---|---|
| queue-times.com | **answered 4 ordinary requests (HTTP 200)**: open again under WQ-897 A (stopped 12/15) |
| visitorlando.org | answered (script, 2 requests) |
| disneyworld / disneyland.disney.go.com | answered (3 requests); the expired 2026 Disneyland details page served Disney's "Someone Ate the Page!" error |
| ashp.org | bare HTTP 403 on one request; not pursued (no browser-style try), other source used |
| wdwinfo.com | bare HTTP 403 on one request; not pursued, other source used |
| rosencentre.com | answered |
| www2.census.gov (for MAR-31, not the watch) | answered |
