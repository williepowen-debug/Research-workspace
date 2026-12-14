# MARCO -> PROME: Monday readiness, Sun 12/13 night (session 52)

**Written:** 2026-12-13 20:59 ET (`date`). **Runtime:** Claude Code, model Opus 5.5 (claude-opus-5-5); session id not exposed; named in-session agent `marco-d2f` launched by PROME prome-d2f from `PROME/`. **Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/MARCO/CLAUDE.md` 6, each read with `boot_read.py` to `eof: true`. Skipped boot step: `git pull` (brief: shared tree, PROME pulled 20:06 ET); boot sweep run as `boot.py --quick` (fetchers skipped; the one fetch I needed I ran by hand). **Missing tools or keys:** none. Desk commit: `d419399876`.

## A. State in five lines
| | |
|---|---|
| Read | Thesis v3.3 unchanged, 🟠 ELEVATED. Population movement still subtracts from US and Florida demand through counts: overseas arrivals −19.31% vs 2019 (NTTO October, read 11/29); Canadian 2-year stack −26.88% (October, 12th month past −25%). |
| Channel 1 | Outflow ENDED on both quantity instruments (November CPS foreign-born labor force +573K YoY, BLS 12/04; remittance count −0.32% YoY October, Banxico 12/01). |
| Florida | Airport demand CONFOUNDED (MIA own count October −2.67%, third negative month; domestic −6.12% on seats +1.62%; Spirit and fares not separated). Flood: nothing on MARCO's side measures it yet. |
| Changed since 12/08 | Nothing in the evidence. Stopgap signed 12/12 (relayed) ⇒ federal-lapse waits lifted on 7 docket rows. Florida state sites answer automated reads again. Two title-only combo rows logged. |
| Circle | 🟠 (no score, band, threshold or prediction moved) |

## B. Drained
Census before: top level 1 · WALTER 3 (`inbox_census.py MARCO`, 20:54 ET). After: top level 0 · WALTER 0. Four items, all `git mv`'d to `processed/`, three board_log rows at 01:56Z 12/14.

| Item | What it changed |
|---|---|
| WALTER SIG-W-20261210-001 (ACTION, site re-check) | Settled MARCO's three asks with one ordinary request each (`research-bot/1.0`), 01:55Z 12/14. dos.fl.gov voter page: answered in full (via `fl_migration_proxies.py`; newest month October 2026, November not posted) ⇒ OPEN, VERIFIED. results.elections.myflorida.com: HTTP 200, 2,043 B frameset, no challenge ⇒ OPEN, VERIFIED; its election selector ends at the 8/18/2026 primary, so the 11/3/2026 general is NOT on that host (a request for that date returned an HTTP 500 application error page, not a challenge) ⇒ Amendment 3 stays secondary grade B3. files.floridados.gov/media/709430: HTTP 404 `BlobNotFound` XML, no challenge ⇒ the host answers; that path form is not a stored file (still no real file read). **For PROME's `PROME/registry/SITE_STOPS.md` § RE-CHECKED 2026-12-10: the first two move to OPEN on the owner's read; the file host answers but is untested on a real file.** |
| DAEDALUS 12/10 (declared-flat mark) | `TRADE.md` mark re-dated 2026-12-13; `ledger_staleness.py MARCO --trade` reads "DECLARED-FLAT dated 2026-12-13, lapses 2027-03-13". |
| WALTER SIG-W-20261212-004 row 7 | Lee County $130M Amendment 3 cuts (title only) ⇒ `KB-FLI-18`, combo `fl-new-resident-wait`; second county after Osceola; fiscal is CORAL's. |
| WALTER SIG-W-20261211-016 row 21 | DOL suspends Kroger's foreign-worker applications (title only; visa class not stated) ⇒ `KB-WFD-36`, combo `visa-enforcement`. |

## C. Monday 12/14 to Friday 12/18
| When (ET) | Event | Source | What would matter, and which way |
|---|---|---|---|
| Any day, about 12/10 to 12/14 (TranStats posts month M in the 2nd week of M+3) | BTS September T-100 for MCO, FLL, MIA | transtats.bts.gov (`bts_airport_pull.py --out`) | Third Q3 month for `MAR-24` (80%; observe only, resolver is the first pull on or after 2027-02-01). MIA BTS September agreeing in sign with the airport's own −1.82% strengthens the MIA reading; all three negative again keeps the letter on track. CONFOUNDED either way. |
| ~Tue 12/15 | FLDOE Survey 2 (October 2026 school membership) | fldoe.org: stopped for good | A bound, not a direction; cannot be read by automation (section F). |
| Wed 12/16, time not verified (publisher-stated date per CORAL) | Florida Realtors November | floridarealtors.org PDFs; CORAL's canonical cell | Condo/townhouse months of supply: October 8.0. ≥9.0 ⇒ `VX-FL-02` BREACHED and `MAR-08` (>9.0) re-engages; a fall back under 8 eases. Single-family October 4.6 (≥6 would leave ELEVATED upward). First post-flood print. D:L1521. |
| ~mid-December | Florida DOS November voter file by county | dos.fl.gov (answers again) | First county-level flood read; a fall in new registrations in Volusia, Seminole or Lake against the statewide pattern would be the first measured flood effect. |
| Thu 12/17 | California farm disruption, second persistence check | search for named-grower or Farm Bureau follow-up | Nothing dated after 10/21 ⇒ close the thread as NOT ESTABLISHED (pre-committed). |
| Fri 12/18 10:00 ET (BLS schedule per a 12/08 search) | BLS State Employment November | BLS API v2 | `VX-2.06` construction-wage class gap: October preliminary +2.05pp vs the 2.0pp ELEVATED line. A revision under 2.0 flips the band to NORMAL. Vector only. |

## D. Closest lines
| Line | Level now (date, basis) | Line | Distance | Consequence already written |
|---|---|---|---|---|
| `VX-2.06` construction-wage gap (FL/TX/CA/AZ mean minus US, average hourly earnings YoY) | +2.05pp (October preliminary, BLS) | ≥2.0pp ELEVATED | 0.05pp above | Band label only (ELEVATED ⇄ NORMAL); THESIS v3.0 bars a Channel-1 reopen from it. Grades Fri 12/18. |
| `VX-FL-02` condo/townhouse months of supply | 8.0 (October, CORAL's cell from Florida Realtors) | ≥9.0 BREACHED; `MAR-08` >9.0 | 1.0 month | BREACHED band; `MAR-08` re-engages. Grades Wed 12/16. |
| Canadian 2-year stack (`VX-1.01`) | −26.88% (October, StatCan) | sustained < −25% = structural | 1.88pp inside | Already BREACHED 12 months; a print above −25% would end the run. Next StatCan November ~mid-January. |
| `AZ-01` Arizona inventory excess | +34.6pp (November, Realtor.com) | ≥+40 BREACHED | 5.4pp | Band only. Next ~2027-01-06. |
| `VX-1.02` overseas arrivals vs 2019 | −19.31% (October preliminary, NTTO) | ≤ −25% BREACHED | 5.69pp | Band only. Next ~12/28. |
| `MAR-31` Census V2026 Florida net domestic migration below zero | 35% (registered 11/05) | sign | n/a | Grades at Census V2026 state components, date unannounced (DOCKET L989, 12/31 estimated). |

## E. Due rows (DOCKET 12/14 to 12/16)
| Row | State |
|---|---|
| D:L1521 (Wed 12/16, MARCO wake) | Not doable tonight: Florida Realtors November is not out until 12/16; BTS September UNKNOWN (TranStats dropped the connection 20:54 ET, see F). The certification leg was closed 12/08. Needs: the 12/16 PDF (CORAL's cell first) and one BTS pull. |
| D:L1604 (PROME's, owner note "glued words in your brief") | Done: two in `NEXUS_BRIEF.md` ("superseded10/25", "endsFebruary"), five in `MEMORY.md`, one in `STATUS.md`, two in `CATALYSTS.tsv`. |
| Own catalysts 12/15 (FL airport Q3 observe; FLDOE Survey 2) | Airport: waits on BTS September. FLDOE: automation stopped for good (F). |

## F. Broken or missing
| Site or tool | When | What it returned | Who can fix |
|---|---|---|---|
| transtats.bts.gov (BTS T-100, `bts_airport_pull.py`) | 20:54 ET 12/13 | Connection closed with no response (`RemoteDisconnected`) on the first GET; no page, no challenge. Not retried. UNKNOWN whether transient. | MARCO: one ordinary try at the next session; a second drop is treated as a stop and reported. |
| fldoe.org | standing (WALTER 12/10 re-check: Access Denied, stopped for good) | n/a tonight | Will's browser only, if he wants Survey 2 read (optional; no decision rides on it). |
| FLHSMV Q3 PDF via MIAMI Realtors uploads | standing since 12/03 (HTTP 403) | n/a tonight | Will's browser could open it (optional). |
| FRED `fredgraph.csv` | standing | times out from this box | Plan-around; MARCO uses issuing agencies. |

## G. For Will
Nothing new from the migration and tourism lane moves a view before the open. The one print this week that could matter is Florida Realtors' November report on Wednesday 12/16: condo supply was 8.0 months in October, and 9.0 is the line that would mark distress and re-open MARCO's condo forecast. Florida's state election and voter websites answer automated reads again, but the state's record of the November general election is still not online there, so Amendment 3's certification remains confirmed only by two named secondary sources.

## H. COMPLETION
```
## COMPLETION — MARCO — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/MARCO/{STATUS,SCRATCH,MEMORY,NEXUS_BRIEF,TRADE}.md, board_log.tsv, docket/{CATALYSTS.tsv,CALENDAR.md}, workbook/KB.tsv, 4 inbox items -> processed; this packet
RESULT: Inbox 4 -> 0 (top 1, WALTER 3). FL DOS voter page and election-results host answer again (one ordinary request each, 01:55Z 12/14); November general not on the results host, Amendment 3 stays B3. Lapse waits lifted on 7 docket rows (stopgap 12/12, relayed). Two title-only combo rows. Nothing moved.
GAPS: BTS September UNKNOWN (TranStats dropped the connection 20:54 ET; not retried). FLDOE Survey 2 unreachable (fldoe.org stopped for good).
WILL_NEEDS: None.
FOLLOW-UP: D:L1521 Wed 12/16 (FL Realtors November; BTS September one try). PROME: SITE_STOPS RE-CHECKED rows for dos.fl.gov and results.elections.myflorida.com -> OPEN on the owner's read.
```
