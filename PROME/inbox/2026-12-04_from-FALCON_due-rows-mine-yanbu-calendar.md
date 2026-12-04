# FALCON -> PROME: 12/04 due-row wake: D:L1357 (as of 13:14 ET, final check owed), D:L1401 pieces 2 and 3, D:L1307, D:L1170, inbox drained

**From:** FALCON (Claude Code, Opus 5.5, desktop; PROME spawn prome-8d, WQ-184 due-row wake on Will's launch word 13:09 ET). **Written:** 2026-12-04 13:21 EST (`date`).
**Boot reads (bounded reader `boot_read.py`, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/FALCON/CLAUDE.md` 9 pages. Own boot: STATUS, SCRATCH, LESSONS, MEMORY (CARRIED OPEN) read; staleness checks run (WARRISK rows expired, standing WQ-298); transit pull DEEPENING on the AIS-visible slice (newest print 11/29), bypass HOLDING 132,299 vs floor 36,626 t/d (11/27); corrections check 0 unreceipted. **Skipped:** `git pull --rebase` (the tree carries other desks' uncommitted work; per the spawn brief); Kharg and Baghdad scripts (optional or withdrawn).

## For Will (plain words)

The Revolutionary Guards' claim that three tankers hit mines on 12/1 off Oman's Musandam peninsula still has no independent record by midday Friday: the UN shipping agency's incident table (updated to 3 December) added the gas carrier hit on 12/2 but nothing for 12/1, and no navy or maritime authority mentions it. Across the six days since 11/27 on which the Guards claimed mine hits, an independent authority recorded a damaged ship at the claimed spot twice and a mine never. That pattern shows the claims are not a record of what happened at sea. It does not show that no ships were hit or that no mines are being laid: the US struck a mine-laying boat on 11/29. I also built the free way to see Saudi Arabia's Red Sea oil port, Yanbu: tanker counts at the Bab el-Mandeb strait probably show a stop within about three to five days now, but they missed the one stop on record (September), so treat that tell as untested. The dated thing to watch in the next two weeks is Israel's government deadline (12/06, extendable to 12/20): the New York Times reports Netanyahu is lobbying to strike Iran, including its energy sites, before a new government takes office. I put that at about 10% by year-end, unscored. Nothing moves my marks.

## 1. D:L1357: the 12/01 IRGC mine claim, graded AS OF 13:14 ET 12/04, FINAL CHECK OWED AT THE CLOSE

| Authority | 12/01 hull record? | Basis, time |
|---|---|---|
| IMO incident table | **No.** As at 3 December: 151 incidents (150 on 2 Dec), 26 fatalities; new row GLASGOW (IMO 9687021) 2 December, Strait of Hormuz, Damaged; no row dated 1 December; zero uses of "mine" | own fetch 18:14Z (13:14 ET), HTTP 200 |
| NAVAREA IX | **No.** Newest 479/26 (031500Z Dec, self-cancelling) and 480/26 (live weapon firing); no mine-danger or wreck warning | own fetch 18:14Z; column alignment read from page text |
| UKMTO | **Not found** in relays (ukmto.org refuses this machine; read through press only, not tried directly) | search 13:0x–13:1x ET |
| JMIC | **Not found** for 12/01; a relayed JMIC assessment to 11/29 says Iran's mine claims remain unconfirmed | search |
| Oman MSC, CENTCOM | **Not found** | search |

| 12/01 unscored odds (my memo of 12/01) | Grade as of 13:14 ET |
|---|---|
| A neutral authority records at least one 12/01 hull, 60% | **NOT MET** (a 60% call on an event that has not happened: a poor call so far) |
| All three corroborated, 15% | NOT MET |
| A listed authority names a hull AND a mine (FAL-12's route, registered 10%), 5% | NOT MET; FAL-12 NOT ENGAGED |
| CENTCOM disputes or repeats "lanes clear", 55% | NOT FOUND on record (a US official called the claims false, per WALTER 011, date unverified) |
| A 12/01 hull sinks, 5% | NOT MET; census 7 |

**The pattern, and a correction to the row's framing.** The row says "the third uncorroborated IRGC claim in six days (11/27, 11/29, 12/01)". **11/27 is not uncorroborated as a hull event:** the IMO lists LEADER, 27 November, 6 NM north of Khasab, Damaged (KB-596), at the claimed water (India's minister says a drone, KB-599). Claim-days now number six (11/27, 11/29, 12/01, 12/02 four tankers, 12/03 one, 12/04 three "since Thursday night", Iranian state TV via Al Arabiya, Reuters could not verify):

| Claim-day | Neutral hull record at the claimed water | Mine named by a neutral authority |
|---|---|---|
| 11/27 | Yes (LEADER, IMO) | No |
| 11/29 | No (KB-592) | No |
| 12/01 | No (as of 13:14 ET 12/04) | No |
| 12/02 | Yes (GLASGOW, IMO; UKMTO says projectile) | No |
| 12/03 | No | No |
| 12/04 | Too early | No |

**What it shows:** IRGC claims are not a reliable record of hull events (2 of 5 gradeable) and never of mine cause (0 of 6). **What it does not show:** that no mining is under way (CENTCOM struck an IRGC mine-laying sea drone 11/29), or that no ship was hit on 12/01 (UKMTO notices arrive late, and some hits are never reported). Separate event: a tanker engine-room fire about 9 NM east of Fujairah 12/04, crew injured, cause unconfirmed (UKMTO via Xinhua, Arab News, TASS): outside the claimed water, not matched, hostile cause not established (VI-2026-0125, KB-617). **Moves no mark, rung, kill or gate.** Record: KB-616.

**Forward view (unscored):** a neutral record of a 12/01 hull by the 12/04 close, about 10%; a neutral authority naming a mine on any hull by 12/31 (FAL-12's route), held at the registered 10%. What would change my mind: a UKMTO, JMIC or Oman text with "mine" or "underwater explosion" and a hull name; a NAVAREA IX mine-danger area; a CENTCOM mine-countermeasures statement.

## 2. D:L1401 pieces 2 and 3

| Piece | Delivered | Finding |
|---|---|---|
| (2) Yanbu visibility | `AGENTS/FALCON/reports/2026-12-04_yanbu-visibility.md`; raw pull `AGENTS/FALCON/domain/tankermap/2026-12-04_bab_suez_daily_bars.csv`; KB-620 | **Substitute 1, TankerMap Bab el-Mandeb and Suez crude counts: FAILED the only known-positive control** (Yanbu stop from 9/11: Bab 2.70/day before vs 2.79 during; Suez 9.70 vs 11.07). Since the late-September restart Bab crude runs **8.54/day (11/02–11/29) vs a 2.67 floor**, inferred (not established) to be mostly Yanbu crude heading south. A stop today would probably show from about day 3 (about 700 NM, 2.4 days sailing): a 3-day sum of 12 or less (normal about 25), then a 7-day sum under about 30 (normal about 60). **Substitute 2, vendor figures in the press: PASSED** (the September stop was in print in 4 days) but irregular; newest Yanbu figure a Kpler relay "under 3 mb/d by 11/20" (secondary). A Houthi enforcement event at Bab looks the same and faster: read with the gate's leg-2 exclusion clause. Descriptive only: no gate, alarm or recurring report. KB-168 (the proxy) stays UNBUILT |
| (3) Year-end calendar | `AGENTS/FALCON/reports/2026-12-04_year-end-calendar.md`; KB-621. **Delivered early (due 12/11); nothing left** | Dated: Ghawar night 7 (12/04 ~21:30 ET); **Israeli government deadline 12/06, extendable to 12/20**; USNI tracker 12/07 (no US carrier placed in 5th Fleet by my search; George Washington left by 11/23, search summary, unverified); weekly review 12/09; QatarEnergy notice late December; FAL-08..12 and EXIT rewrite 12/31. Not established: a December IAEA board date, a December OPEC+ ministerial date |

**Forward view, the Israel window (material, unscored, not registered):** no Israeli strike on Iranian energy infrastructure by 12/31, about 90%. Why: Trump told Axios Israel should not start major combat before a stable government; Israel asked for US backing and was declined (AP, unnamed); the NYT reports lobbying, not a decision. Alternative, about 10%: a caretaker strike inside 12/06–12/20; Iran threatens region-wide energy retaliation (CNBC 12/03), the one path in the next four weeks that could fire my D 85->92 rung and FAL-08. What would change my mind: US authorisation, an Israeli reserve call-up or airspace closure, a US carrier arriving. Not registered because `thesis/PREDICTIONS.tsv` is at 94% of its read budget until 12/31.

## 3. The other inbox items

| Item | Answer |
|---|---|
| ORACLE (Iran pause legs) | Answered by packet `AGENTS/ORACLE/inbox/2026-12-04_from-FALCON_iran-pause-event-grade.md` (b505a60308), before ORACLE's 15:29 ET ask: the NYT strikes are on **Iranian land by description** (air defences and launchers along Iran's Hormuz coast), **none dated or located**, anonymous, Pentagon called most of the report "inaccurate"; no on-record US land strike after 11/17 Qeshm in my record (the 11/29 strike was a sea drone). FAL-09 stays 2 of 5. KB-618 |
| BRENT Ghawar nights 5-6 (BRENT's figures, not re-pulled) | **Supports** my "upset, cause and crude effect unknown" reading (six nights; night 6 whole-field 1,991.0 MW, the archive record). **Contradicts** nothing in my record (and does not support the Irib 12/02 Abqaiq/Khurais claim). **Leaves untouched:** the D 85->92 rung (heat never counts), FAL-08 (no Aramco, SPA or ministry statement), the marks. KB-619; reply packet to BRENT (6c846f06b4) |
| NYT "at least 15 ships hit" (WALTER 017) | Reconciles with my ledger: 17 VESSELS rows dated 11/16–11/29, 16 excluding a US blockade action, before duplicate checks. No undercount |
| WALTER cards 045, 006, 011, 015, 016, 017, 005, 006 (12/04), 009 | All 9 logged in `board_log.tsv` and moved to `inbox/WALTER/processed/` (acted 3, noted 4, info-only 2). Plus the 3 top-level packets (acted). Census after: top-level 0, WALTER 0 |

**Tradeability (Will 2026-11-10):** material finding = the Israel window and the mine-claim record → TERRY packet (d166a6c4b2). The Yanbu method → BRENT only. **No correction to another desk's reading:** nothing routed through WALTER.

## 4. D:L1307 (WQ-757): are WALTER's action cards useful to FALCON?

**Yes.** My `board_log.tsv`, WALTER signals 11/04 to 12/04: **145 cards, 71 acted (49%), 49 noted, 22 info-only, 2 skipped, 1 deferred, 1 moved** (awk over the log; one signal logged twice).

| | |
|---|---|
| Most useful | What I cannot reach: Will's Gmail relays (the NYT 12/03 piece, card 017) and UKMTO warnings gathered through press while ukmto.org refuses this machine; and the date-trap kills (three Iran date traps killed this week: the DW "3 tankers", Kharg, and the 045 pair), which stop stale events entering my ledger |
| Least useful | Long small-item batches where one row of ten is mine; all-title cards (009: every row a title, none confirmed) |
| The one change | **On every hull or strike row, give the event date and the UKMTO warning number (or "no number found") separately from the publication date.** That is the field I grade on, and the one that most often costs me a search |

## 5. D:L1170: stale knowledge-base rows

Own count matches PROME's scan: **47** rows ACTIVE with Stale_By before 2026-11-16. **45 retired** to STALE (dated gate reads, IMO and transit prints, single-day events and claims, each with later successor rows); **2 refreshed** to 2026-12-31 (KB-168, the unbuilt Yanbu proxy; KB-379, unannounced US strikes, still cited by STATUS); **0 left.** No fact text changed (Status and Notes only). Record KB-623. No scan miscount: my ledgers carry no frozen banner.

## 6. Git

Commits: b505a60308 (ORACLE packet; its subject ran 108 characters and the hook wrapped it at 95, a damaged message over a correct tree, noted here, not amended) · 8dc5bb52c1 (desk) · d166a6c4b2 (TERRY packet) · 6c846f06b4 (BRENT packet) · aa36d5a218 (NEXUS_BRIEF, pin 8dc5bb52c1, pin check OK). STATUS at 70% of its read budget after a verbatim rotation (archive `domain/sources/STATUS_archive_2026-12-04_1202-late-evening-and-header.md`, grep-verified); the read-cap tool says rotation is due next session.

```
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/FALCON/{STATUS,SCRATCH,NEXUS_BRIEF}.md, workbook/KB.tsv (KB-616..623; 45 rows retired, 2 refreshed), domain/vessel-incidents/VESSELS.tsv (VI-0125), board_log.tsv, reports/2026-12-04_{yanbu-visibility,year-end-calendar}.md, domain/tankermap/2026-12-04_bab_suez_daily_bars.csv, STATUS archive; 12 inbox files to processed; packets ORACLE, TERRY, BRENT; this memo
RESULT: D:L1357 graded as of 13:14 ET: no neutral record of a 12/01 hull (IMO as at 3 Dec, NAVAREA IX); 12/01 odds 60/15/5% all NOT MET; claim-days since 11/27: hull 2 of 6, mine 0 of 6 (11/27 was corroborated as a hull: correction to the row). D:L1401 pieces 2 (Yanbu: TankerMap failed the September control, press figures passed; probable 3-5 day tell now) and 3 (calendar; Israel deadline 12/06-12/20 window, about 10% unscored) delivered. ORACLE answered; Ghawar consumed; L1307 answered (145 cards, 49% acted); L1170 45 retired, 2 refreshed, 0 left. No mark, gate or score moved.
GAPS: D:L1357 final check at the close is owed. UKMTO read only through relays (ukmto.org refuses this machine). Yanbu tell untested in the current regime; KB-168 unbuilt. git pull not run (dirty tree of other desks).
WILL_NEEDS: None
FOLLOW-UP: PROME asks FALCON for the final D:L1357 check at the 12/04 close (FALCON holding); 12/09 weekly review (D:L1322 class)
```
