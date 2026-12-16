# Disney weekly watch: spec and read 0 (baseline)

**Owner:** MARCO · **Ordered:** by Will 2026-12-15 21:41 ET, verbatim "register the hotel tax prediction and set up the weekly watch" (record `PROME/proposals/2026-12-15_wq925-and-disney-watch-RULED.md`) · **Written:** 2026-12-15, s54 · **Feeds:** `PROME/themes/disney/theses/2026-12-15_price-outruns-the-consumer.md` (PROME's) · **Will's purpose (21:19 ET, verbatim):** "I am trying to \"skate to where the puck is going\".  Trying to anticipate the risk/movement before it is obvious."

⛔ **The watch REPORTS readings.** It sets no threshold, band, gate, trigger or consequence, and it is not a prediction. A change to what is watched goes back to Will through PROME. The one scored call on this subject is `MAR-32` (Orange County tourist tax, Nov+Dec 2026 vs 2025), graded on its own letter in `thesis/PREDICTIONS.tsv`, not by this watch.

## 1. Signals, sources and access (tested 2026-12-15 21:45–21:51 ET, one ordinary request each)

| Signal | Source | State 12/15 | What it measures | History depth | Same week last year? |
|---|---|---|---|---|---|
| (a) Wait times, Walt Disney World | queue-times.com month crowd calendar, `/parks/6/calendar/YYYY/MM` (Magic Kingdom; EPCOT/Studios/Animal Kingdom ids to resolve at read 1) | **UNAVAILABLE tonight, STOPPED this session.** The month page answered (WebFetch); a day page then gave a bare 403 and the one logged browser-style try (21:46:46) got a Cloudflare challenge | Daily crowd level as a **percentile of that park's own days since 2014** ("4,249 open days"), derived from its wait-time records; past days observed, future days labelled Forecast | 2014 to now (per the page) | Yes in principle: the 2025 month page `/parks/6/calendar/2025/12` is linked; **not read tonight** |
| (a) Wait times, Disneyland | queue-times.com, Disneyland Park and California Adventure (ids unverified; resolve from `queue-times.com/parks.json` at read 1) | UNAVAILABLE tonight (same site stop) | as above | as above | as above |
| (a) alternates | thrill-data.com | **STOPPED**: WebFetch bare 403, one logged browser-style try 21:46:16 → Cloudflare "Just a moment" challenge | daily/historic waits | n/a | n/a |
| | TouringPlans crowd calendar | answered; **past observed data is members-only (paid)** | forecasts free for three days only | paid | no (paid) |
| | ThemeParks.wiki API (`api.themeparks.wiki/v1`) | answered (HTTP 200, 21:49:17) | **live waits only, no history** | none | not until a year of our own sampling, and a once-a-week snapshot is too noisy to be worth it |
| (b) Promotions, Walt Disney World | `disneyworld.disney.go.com/special-offers/` | **AVAILABLE** (WebFetch renders it; a plain script gets only the JavaScript shell) | the public offer list: discount, eligibility, booking and stay dates. Offers for Florida residents and some affiliations appear only after sign-in: **not seen** | **none from Disney**: the Wayback Machine has 12/2025 snapshots but they hold only the JavaScript shell (checked 21:48). Last-year terms come from dated press (BlogMickey, Disney Parks Blog, WDWNT) | Yes, offer by offer, from dated announcements |
| (b) Promotions, Disneyland | `disneyland.disney.go.com/special-offers/` | **AVAILABLE** (same caveats; Southern California resident offers need sign-in) | as above | as above | as above |
| (b) fan logs | MouseSavers (URL tried 404, not a stop); Disney Tourist Blog discount page is dated 2022 | not used | | | |
| (c) Orlando room rate against rooms sold | Visit Orlando corporate blog, "Data & Trends / Weekly Metrics" paragraph; `tools/visit_orlando_weekly.py` | **AVAILABLE** (index and posts answered; script run 21:49–21:50) | metro Orlando hotel **occupancy %, room night demand % YoY, ADR $ and % YoY**, sometimes forward pacing; data vendor not named (probably CoStar) | posts back to at least January 2026 (week ending 2026-01-31 read); index has 27 pages | **Yes: Visit Orlando prints the YoY itself** (its own same-week matching, method not stated) |

**Stop list (this session, WQ-847/897; each gets ONE ordinary try in a later session):** queue-times.com (challenge 21:46:46) · thrill-data.com (challenge 21:46:16) · carried from s53: occompt.com, costar.com, Google Trends, BTS TranStats · AllEars (refused another reader 12/15). Never: CME. Not used: Quartr, paid data, sign-ins.

## 2. The weekly read (Mondays; first 2026-12-21)

| Step | Requests | Output |
|---|---|---|
| (c) `python3 AGENTS/MARCO/tools/visit_orlando_weekly.py --append` | at most 2 to visitorlando.org (index, newest post); each URL once; rc 3 = STOP | new row in `baselines/visit_orlando_weekly.tsv` |
| (a) queue-times month pages: Magic Kingdom and Disneyland, this month and the same month last year | at most 4 to queue-times.com; the first refusal or challenge stops the rest | daily crowd percentiles for the last full week and the matched week a year earlier |
| (b) the two Disney offer pages | 2 (one each) | offer list, compared with the matching offer a year earlier |
| Memo to `PROME/inbox/` | n/a | the table below; PROME files it in `PROME/themes/disney/` and registers next Monday's DOCKET row |

**Weekly output table (one row per signal):**

| Signal | This week (dates) | Same week last year (dates) | Change | Distortions this week | Source and read time |
|---|---|---|---|---|---|

### Exact metrics and comparisons
- **(a)** Week = the last full Sunday–Saturday. Matched week = 364 days earlier (same weekdays). Report per park: the median daily crowd percentile of the week, and separately the median over days with the **same party/event status** in both years (Magic Kingdom's ticketed Christmas-party nights close the park to day guests at 18:00 and read "very quiet", 9–20% on 12/2026 party days against 52–65% on full days). Same parks every week. If either year's page is unreadable, the signal is UNAVAILABLE that week; no substitute site is tried.
- **(b)** Compare **like for like** (CATO's method point, PROME message 12/15): the same offer type, the same hotel tier, the same date window, ticket requirements and the effective price per night where shown. Record per offer: maximum saving, eligible guests, booking window, stay window, refundable or not, and whether the stay window **reaches peak weeks** (Christmas–New Year, Presidents' Day week, spring break and Easter; Easter 2026-04-05, 2027-03-28). Report what CHANGED: a bigger saving on a matching room, a broader eligibility (general public where last year was passholders or residents only), a refundable deal where last year's was prepaid, or a window reaching dates excluded last year. An offer simply appearing is not a change.
- **(c)** As printed by Visit Orlando: occupancy, its YoY; room night demand YoY; ADR, its YoY; pacing note. The pattern Will's thesis names (rate up while rooms sold fall across consecutive peak weeks) is **reported as observed, week by week**; the watch does not declare it.

### Known distortions
| Distortion | Affects | Handling |
|---|---|---|
| Holidays move between weeks (Christmas weekday; Thanksgiving 11/26/2026 vs 11/27/2025; Easter 4/5/2026 vs 3/28/2027; Presidents' Day) | all three | name the shift on the row; matched-weekday comparison for (a) and (c) |
| Posted waits move with capacity (ride closures, refurbishments, new rides), paid line-skipping (Lightning Lane) and queue management, not only attendance | (a) | same parks, same weeks, medians; **cannot control** for Lightning Lane sales or ride capacity: say so every week. 2026 example: summer waits fell 6–13% while Disney reported attendance about +3% (PROME thesis §9 q.2) |
| queue-times' crowd level is a percentile against all of that park's days since 2014 | (a) | a structural change in queue practice shifts the whole scale: compare YoY only, never levels across years far apart |
| Ticketed events (Christmas parties, Halloween parties) | (a) | match event status |
| 2025 federal shutdown (2025-10-01 to 11-12); conventions moving weeks (e.g. the veterinary show moved a week in Jan 2026, per Visit Orlando) | (c) | name on the row |
| Visit Orlando's week is metro Orlando, all hotels, not Disney's own | (c) | stated every week |
| Offers seen only after sign-in (Florida and Southern California residents, Disney Vacation Club) | (b) | reported as not seen; no sign-up |
| Spirit Airlines liquidation (2026-05-02) and airfares +23% vs two years earlier | context | not a watch metric |

## 3. Read 0: baseline, 2026-12-15

**(c) Orlando hotels (Visit Orlando blog, read 21:50 ET; `baselines/visit_orlando_weekly.tsv`):**

| Week ending | Occupancy | Occ YoY | Room night demand YoY | ADR | ADR YoY | Note |
|---|---:|---:|---:|---:|---:|---|
| 2026-11-28 (Thanksgiving) | 63.6% | +0.9% | **+0.4%** | $191.05 | **+7.2%** | rate-led week |
| **2026-12-05 (latest full week)** | 69.2% | −3.4% | **−3.9%** | $213.82 | **flat** | "Advance bookings for next week's reporting period are pacing ahead of last year" |

One weak week, on flat rate: not yet the rate-up, rooms-down pattern. Earlier 2026 weeks (s53 note): demand −2.5% to −7.6% in most spring and summer weeks found.

**(a) Wait times:** 2026 side only, Magic Kingdom (queue-times month page, observed days, read 21:45 ET). Week Sun 12/06–Sat 12/12: 18, 60, 13, 52, 10, 20, 56 (percent); median **20%**; full-day (non-party) days Mon 12/07 60, Wed 12/09 52, Sat 12/12 56, median **56%**; party days median **15.5%** (18, 13, 10, 20). Forecast Mon 12/21 49%, Christmas 57%, 12/28 64%. **Last year's matched week (12/07–12/13/2025): NOT READ (site stopped).** Read 1 needs it. Disneyland: not read.

**(b) Promotions, Walt Disney World, public page read 21:47 ET, against the same offer a year earlier (2026 terms from BlogMickey 2025-09-30 and CATO's table, Disney Parks Blog 2026-09-10):**

| Offer | Live 2026-12-15 (for 2027) | Same offer a year earlier (for 2026) | Change |
|---|---|---|---|
| Public room-only, spring | up to 25%, select nights 2027-01-03 to 04-29 | up to 25% most nights 2026-02-22 to 04-30; 20% Sun–Thu 01-04 to 02-19 | same maximum; window still covers spring break and Easter; no change found |
| Room-and-ticket package, 4 nights | up to $250/night, select nights 2027-01-03 to 07-28 | up to $250/night 2026-02-22 to 07-25 ($150 Sun–Thu 01-04 to 02-19) | released 20 days earlier; lowest tier late-window $60 vs $75 (smaller), per CATO |
| Annual passholder room-only, spring | up to 35%, 2027-01-03 to 04-29 | up to 35%, 2026-02-22 to 04-30 (30% Jan–Feb Sun–Thu) | same maximum |
| Florida resident room-only, spring | **not visible** (sign-in) | up to 30%, 2026-02-22 to 04-30 | unknown |
| Holiday room-only, public | up to 20%, select nights 2026-10-04 to 12-24 | not read tonight | unknown |
| Holiday, passholders | up to 30%, 2026-10-04 to 12-24 | not read tonight | unknown |
| Nonrefundable prepaid rates | select nights 2026-12-13 to 12-24 and 2027-01-03 to 02-25 ("from $99", CATO) | not read tonight | unknown; **prepaid, not refundable**, and reaches the week before Christmas |
| Free dining plan for children 3–9 | "for travel dates in 2026" (package with adult dining) | not read tonight | no 2027 version shown yet |
| Disney+ members 3-day, 3-park ticket | from $109/day, start dates 2027-01-11 to 05-21 (not Magic Kingdom) | not read tonight | spans spring break; unknown vs last year |

**Disneyland, public page read 21:47 ET:** Winter 2027 public rooms up to 20%, Sunday-to-Thursday nights only, stays 2027-01-04 to 02-25 (book by 02-17); Fall 2026 public up to 20%, 2026-10-11 to 12-18; Magic Key holders up to 25% winter 2027, 15% fall 2026; Southern California resident ticket offers need sign-in (not seen). Last-year equivalents: not read tonight.

**Read 0 in one line:** Orlando's latest week shows room nights −3.9% on a flat rate after a +0.4%/+7.2% Thanksgiving; Disney World's public spring 2027 offers match 2026's on maximum savings and dates; the one new-looking item is prepaid nonrefundable rates reaching 12/13–12/24; wait-time comparison not yet possible (site stopped tonight).

## 4. Cost and cadence
- **Time:** about 20–30 minutes of a MARCO session a week (8 requests across three sites, one script run, one comparison table, one memo). Tokens: one desk session's worth, small.
- **Riding existing wakes:** MARCO has no standing Monday wake. The read rides any MARCO wake that falls Monday to Wednesday; otherwise PROME's Monday DOCKET row is the wake. It does not need a separate session when another MARCO row is due the same day.
- **Who reads Disney's cruise offers:** CRUISE, Monday 2026-12-21, one read; not duplicated here.
