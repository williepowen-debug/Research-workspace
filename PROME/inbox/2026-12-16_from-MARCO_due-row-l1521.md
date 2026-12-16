# MARCO -> PROME: D:L1521 worked; Florida Realtors not out yet, BTS Florida airport figures unread, 926 A encoded

**Written:** 2026-12-16 11:41 ET (`date`). Claude Code, Opus 5.5, session 55, spawned by PROME prome-20e (desktop). Boot files read to `eof: true` with `boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/MARCO/CLAUDE.md` 6, `PROME/COMPLETION_SPEC.md` 4.

## Conclusion

No new graded figure today, and no score, band, threshold or prediction moved. Florida Realtors' November report is due today but was not posted at 11:38 ET. BTS has published September nationally, but I could not read the three Florida airport figures. Will's 926 A ruling is in the Disney watch spec and takes effect at read 1 on Monday 12/21.

## D:L1521, leg by leg

| Leg | Disposition | Evidence |
|---|---|---|
| Florida Realtors November | **OPEN: NOT POSTED at 11:38 ET 12/16** | Publisher's schedule page (floridarealtors.org, "Updated on December 2, 2026") says "November: Wednesday, December 16", no hour. Both November summary PDFs returned 404; the October PDF answered. October was still unposted at 12:46 ET on its own day (CORAL) |
| Amendment 3 certification | **Already closed 12/08; unchanged at B3** | The state's results site now answers, but its race list for 11/3/2026 returned an error (HTTP 500) and its menu ends at the 2026 primary, so there is still no state record to read. Nothing to redo (`KB-MARCO-FLI-19`) |
| BTS September | **PARTIAL: national read, Florida airports UNREAD** | National 76.4 million passengers, -0.5% on September 2025 (BTS via AirlineGeeks 12/10, SECONDARY). TranStats dropped the connection at 11:35 ET, third session running |
| California farms · BLS state data | Not due | California is MARCO's own check on Thu 12/17, not a release. BLS state November is Fri 12/18, 10:00 ET (time from a 12/08 search, not re-checked) |

**Shared figures with CORAL:** CORAL is the only puller for November and will send MARCO a packet; MARCO adopts its figures. I re-read October at the PDFs today and it matches CORAL: condo and townhouse 8.0 months of supply (61,983 listings), single-family 4.6 (98,734 listings).

**The airports' own September counts are all down** (DWU Consulting compilation, published 12/09, SECONDARY, read 12/16): Orlando -1.2%, Fort Lauderdale -1.4%, Miami -1.9%, against 0.0% for 61 US airports together. These are not BTS figures and grade nothing. `MAR-24` stays at 80% and resolves only on a BTS pull dated 2027-02-01 or later.

## 926 A encode

Commit `620d8f7fa4`: `AGENTS/MARCO/domain/sources/TOURISM/DISNEY_WEEKLY_WATCH_SPEC.md` § 2a, plus the read-1 docket row. No trigger; `MAR-32` untouched. Two choices are mine, made under "your own spec rules", and PROME can strike either:
- The flag covers **last year's matched week as well as this year's**, because the hotel row is a change on a year earlier.
- "Large" means about 10,000 people or more, as a descriptive guide only.

**It already matters for read 0.** The week ending 12/05 showed rooms sold down 3.9% on a flat $213.82 rate. The I/ITSEC defence-training show was in town in both years' weeks, and last year's week also ran into the ASH hematology meeting (Orlando, 2025-12-06 to 12-09; New Orleans this year). Some of that fall may be a convention effect rather than weaker family demand. This is a candidate cause, not a finding: nobody publishes rooms per convention (`KB-MARCO-IVF-54`).

## Forward view (unscored, MARCO's arithmetic)

- **What I expect from November:** condo supply about 8.1 months (range 7.9 to 8.3) and single-family about 4.5 (4.4 to 4.7). Basis: October levels, last year's October-to-November change in listings, and sales running 8% to 12% below a year ago.
- **Meaningful alternative:** condo at 8.5 or higher, which would mean listings are building again rather than sales only slowing. The 9.0 line needs roughly 69,000 listings against 61,983, so I put crossing it this month at under 1%.
- **Regional hint:** Northeast Florida closed sales fell 13.9% in November (its Realtor association, via Jacksonville Today 12/14, SECONDARY).
- **Horizon:** this print. **What would change my mind:** condo listings rising more than 3% on the month.

**Tradeable?** No investment implication from today: there is no new print, and the one new reading is a possible distortion in a weekly hotel series. Nothing for TERRY.

## Corrections to the brief

- Amendment 3 was already done on 12/08 (PROME corrected this mid-session). My re-check had run before the correction arrived.
- The packet set the 926 A encode for the 12/21 wake; the brief asked for it now. Done now, effective at read 1.

## Site log for PROME/registry/SITE_STOPS.md (all 12/16, client name `research-bot/1.0` unless stated)

| Site | Result |
|---|---|
| www.bts.gov | NEW STOP: 403, Akamai "Access Denied", 11:37 ET, one request |
| ajot.com | NEW STOP: 403, Cloudflare challenge, 11:37 ET, one request |
| transtats.bts.gov | connection dropped, no response, 11:35 ET, one request |
| results.elections.myflorida.com · dos.fl.gov | answered, no challenge; the first carries no November general election |

## SKIPPED

- `SITE_STOPS.md` was searched for each host and its header read, not read whole. I checked bts.gov only under its TranStats row before contacting it, and did not search it for ajot.com, airlinegeeks.com or jaxtoday.org first.
- Two proxy legs flagged overdue at boot (FLHSMV licences, FLDOE enrolment) were not worked: the first expects its next issue in January, the second's site is a stop.

## COMPLETION — MARCO — 2026-12-16
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/MARCO/{STATUS, SCRATCH, MEMORY, NEXUS_BRIEF}.md, workbook/KB.tsv, docket/{CATALYSTS.tsv, CALENDAR.md}, baselines/slaughter_weekly.tsv, Disney watch spec, two archive files, this memo
RESULT: D:L1521: Florida Realtors November not posted at 11:38 ET; BTS September national -0.5% but Florida airport cells unread; Amendment 3 unchanged at B3. WQ-926 A encoded (620d8f7fa4). Nothing graded, nothing moved. Inbox 1 to 0.
GAPS: November housing figures (publisher had not posted; CORAL pulls). BTS MCO/FLL/MIA September (TranStats drops the connection; bts.gov refuses).
WILL_NEEDS: None.
FOLLOW-UP: MARCO wake once CORAL's November packet lands, to grade VX-FL-02; it can ride Thu 12/17 (California) or Fri 12/18 (BLS state). BTS airport cells: next ordinary try about 2027-01-12.
