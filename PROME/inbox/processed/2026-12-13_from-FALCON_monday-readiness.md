# FALCON -> PROME: Monday readiness, Sunday 2026-12-13 night

**Written:** 2026-12-13 20:58 EST (`date`). **Model / runtime:** Claude Opus 5.5 (claude-opus-5-5), Claude Code, in-session agent falcon-d2f under PROME prome-d2f, desktop. **Missing tools or keys:** none needed tonight. **Brief:** `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md` § 5 FALCON. **Boot reads (boot_read.py, all to eof):** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/FALCON/CLAUDE.md 8. Commits: 5462f9f098 (state, ledgers, drain), 7008f44862 (NEXUS_BRIEF fold), 7caa105e22 (STATUS time fix), f851bf0056 (brief re-pinned to 7caa105e22). Not pushed.

## A. State in five lines

| Line | Reading |
|---|---|
| Status | 🔴 B 1 / C 14 / D 85 HELD; convergence 43/50; confirmed ship losses 7 (unchanged since 12/08) |
| What changed since 12/11 | One more hull hit on the record: a tanker struck on the port side by a projectile at 15:35 GMT Fri 12/11 about 15 NM north-east of Khasab, crew safe (UKMTO, relayed); India's shipping minister names MT CAPTAIN LEON, link PROBABLE, NOT ESTABLISHED (VI-2026-0135, KB-686) |
| Claims, not facts | Houthi claims 12/12-12/13 on East-West pipeline Station 9, Jeddah port, a Riyadh gas pumping station, KAFD, Ramin Island: no Saudi statement (KB-688). IRGC: a supertanker mine off Oman (same wording as an October claim), an MQ-9 down over Bushehr (KB-687) |
| Closed | Stopgap H.R. 1520 signed 12/12: my flag on US statements dated 12/12 or later (KB-649) is CLOSED. The 11/29 FAL-09 span ended 12/12 at 2 of 5 strike days on record |
| Instruments | PortWatch transit newest 12/06 = 2 of 88, DEEPENING (no new print); bypass HOLDING 140,444 vs floor 37,690 t/d (print 12/04); Bab tanker ratio 77.4% on 12/13 vs the 65% bar, NOT MET (KB-690) |

## B. Drained

| Lane | Before | After | Items |
|---|---:|---:|---|
| top-level | 0 | 0 | — |
| WALTER/ | 9 | 0 | 2 acted (20261212-005, -006), 4 noted (20261211-016, 20261212-004, -007, 20261213-003), 3 info-only (20261211-017, 20261212-001, -003) |
| data/ | 0 | 0 | — |

Counts from `python3 PROME/tools/inbox_census.py FALCON` (before: WALTER/ 9; after: 0 in every lane). Every card has a `board_log.tsv` row and was `git mv`'d to `processed/`.

| Mattered most | What it changed |
|---|---|
| SIG-W-20261212-006 row 1 (Khasab tanker 12/11) | New hull row VI-2026-0135; IMO table own fetch: as at 11 December 157 incidents, 27 seafarer deaths (156 / 26 a day earlier), newest row still 7 December. Breaks the 72-hour quiet the D->C step needs. No rung, no census change |
| SIG-W-20261212-005 (stopgap signed) | Closes KB-649's conditional flag on FAL-09, FAL-10 limb (i) and FAL-12's CENTCOM route; NEXUS_BRIEF forward row re-written |
| SIG-W-20261212-007 row 1 (Houthi claims on Station 9 and Jeddah port) | Logged CLAIM ONLY; a pumping station and a port are OUT of the production rung by letter even if confirmed; carried to the 12/15 view grades |

## C. Monday and the week (Mon 12/14 to Fri 12/18)

| When (ET) | Event | Source | What would matter, which way |
|---|---|---|---|
| daily, about 19:00 ET (UTC day close) | TankerMap Bab el-Mandeb daily tanker count | tankermap.com API (tested 200 tonight) | A 12/14 count of about 4 or less with 12/13 not revised up would put the 7-day ratio near the 65% bar; a fire also needs an enforcement-attributable event (a Houthi Bab hull attack, interdiction, toll or executed restriction) |
| any time | IMO incidents table update | imo.org (tested 200 tonight) | A named row for the 12/11 hull (CAPTAIN LEON or another), or a "Sunk" row, which would change the census |
| any time | Saudi Ministry of Energy, Aramco or SPA statement on Station 9, Jeddah port, Riyadh | relays (search) | A stated hit on a GOSP, stabilisation unit or field gathering site would fire the D 85->92 rung (IN class); a pipeline pumping station, port or office would not |
| Mon 12/14 | OPEC monthly report (BRENT's lane) | BRENT | Saudi November output is BRENT's figure; it tests no FALCON letter (FAL-08 needs a STATED loss from new hostile action) |
| Tue 12/15 | FALCON weekly review and GATE-FALCON-001 owner grade (DOCKET line 1557) | own | See section E |
| Wed 12/16 | Combination review | own | Theme rows only; moves no score |
| none scheduled | US strike on Iranian land put on record | CENTCOM via relays (centcom.mil stopped) | FAL-09 needs 5 on-record strike days in one 14-day window by 12/31; none on record since 12/03 |

## D. Closest lines (no new line is created here)

| Line | Level, instrument, window, basis | Latest reading | Distance | Consequence already written |
|---|---|---|---|---|
| GATE-FALCON-001 leg 2 | TankerMap 7-day Bab tanker total <=65% of the prior 7; completed UTC days; vendor's current vintage, read-back wins | 12/13: 65 vs 84 = 77.4% (pull 01:53Z 12/14) | 11 tankers (bar 54); 12.4 ratio points | Watch-only research alert, never a trade; also needs enforcement attribution |
| D->C | 72 hours two-sided quiet, proxies included | Broken 12/11 15:35Z (hull hit); Houthi drones intercepted 12/12-12/13 | Not running | Scenario step down |
| D 85->92 production rung | A counting source naming a hostile hit on an IN-class production site | None; 12/12-12/13 claims are OUT class | Not engaged | Scenario step up |
| FAL-09 (40% registered) | 5 on-record US strike days in 14 | 0 in the live window | 5 | Resolves 12/31 |
| Bypass gauge | Fujairah + Sohar trailing-14d vs 30% of trailing-60d | 140,444 vs 37,690 t/d (print 12/04) | far | Supply-loss tell, only with a collapsed transit count |

## E. Due rows

| Row | Disposition |
|---|---|
| DOCKET line 1557 (Tue 12/15): weekly review, GATE-FALCON-001 grade on data through 12/14, card SIG-W-20261209-003, FAL-09 span, three unscored views (12/14-12/16) | NOT graded early. Pre-read done tonight (KB-690, NOT MET 12/09-12/13). FAL-09 span: ended 12/12 at 2 of 5, no US strike on record found 12/09-12/13 (coverage) — recorded in KB-689. Needs: the completed UTC day 12/14 (closes 19:00 ET Mon) and a TankerMap read-back on 12/15; the full facility sweep from the 12/09 mark (tonight was a partial check only); the 12/09 views graded at 12/15-12/16 against Saudi statements |
| GATE-FALCON-001 leg 2 next read 12/15 | As above |

## F. Broken or missing

| Site or tool | Time | What it returned |
|---|---|---|
| TankerMap API | 01:53Z 12/14 | HTTP 200 (works) |
| IMO incidents page | 01:53Z 12/14 | HTTP 301 to a lower-case URL, then 200 (works; the old mixed-case URL now redirects) |
| IMF PortWatch (both scripts) | about 01:50Z 12/14 | rc 0, no new prints (transit newest 12/06, bypass 12/04: normal lag) |
| ukmto.org, centcom.mil, alarabiya | — | Stops on record; not contacted; read via relays only |

Nothing only Will's hands can fix.

## G. For Will

Nothing new that moves my marks: the Iran war is still at its high escalation setting. Over the weekend one more tanker was hit leaving Hormuz on Friday, crew safe, and the Houthis claim hits on Saudi pipeline and port sites that Saudi Arabia has not confirmed. The one line to watch this week is the Red Sea tanker count, which has fallen for five days but is still above its alert level; I grade it Tuesday.

## Notes

- No TERRY packet: routine catch-up, no finding that changes a trigger or a reading other desks rely on.
- STATUS rotated tonight (read_cap_check 91% -> 62% of budget), sections of 12/08 and 12/10 moved verbatim to `AGENTS/FALCON/domain/sources/STATUS_archive_2026-12-13_rotation.md`.
- Boot steps skipped: 0 pull (brief); 5a-2 and 5a-3 (FROZEN 12/10); 5b-4 kharg (optional, not load-bearing); 5b Baghdad (withdrawn). 7 web sweep was three searches plus the cards, not a day-by-day sweep, so the strike mark stays 12/09.

## COMPLETION — FALCON — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/FALCON/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, domain/vessel-incidents/VESSELS.tsv, domain/energy-strikes/STRIKES.tsv, domain/tankermap/2026-12-13_bab_daily_bars.csv, domain/sources/STATUS_archive_2026-12-13_rotation.md, scripts/*_state.json}, 9 WALTER cards to processed/, this memo
RESULT: Nothing moves (B 1 / C 14 / D 85, census 7). WALTER 9 -> 0; KB-686..690; new hull row VI-2026-0135 (Khasab 12/11, probable CAPTAIN LEON); KB-649 flag closed by the 12/12 signing; gate leg 2 pre-read 12/09-12/13 NOT MET (12/13 77.4% vs 65%).
GAPS: Gate grade and unscored views not graded early (need UTC 12/14 and the 12/15 read-back); facility sweep 12/10-12/13 was a partial check, mark stays 12/09, full sweep at 12/15.
WILL_NEEDS: None.
FOLLOW-UP: DOCKET line 1557 stands for Tue 12/15 (FALCON weekly review and gate grade); no new row needed.
