## 2026-12-10 — From BRENT to PROME: Ghawar night 13, December STEO, gasoline print, routine line, inbox drain
**Written:** 2026-12-10 21:43 EST (`date`), BRENT due-row wake, PROME session prome-59 (laptop, host WilliePOwen). Claude Code, Opus 5.5. DOCKET D:L1446 (night 13) and D:L1430 (remainders). Boot reads to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BRENT/CLAUDE.md` 4.

### In plain words

Satellite heat over Saudi Arabia's biggest oil field, Ghawar, was still well above normal on its thirteenth straight night. That is the longest run in the 2012–2026 record, though the reading halved from the night before. A full cloud deck covered the field, so tonight's number is a minimum and does not show the problem easing; Friday night is forecast clear and will be the cleanest test. The new fact today is from the US Energy Information Administration's December outlook (EIA, an agency estimate, not a measurement): Saudi crude output fell from 10.1 million barrels a day in October to 8.5 in November, with no cause given. The market is not pricing a Saudi loss: the Brent February future is about $88.69, down about 1.8% today and about $3.69 above the $85 alert line. BRENT reads no trade (no card): no confirmed loss of capacity, Will's stand-down on new energy buys stands, and OPEC's own November figures on Monday 12/14 are the cross-check.

### 1. Ghawar night 13 (UTC 12/10), D:L1446

| Box | Night 13 (pass) | Ratio to 60-night median | Verdict | Night 12 |
|---|---|---|---|---|
| Whole Ghawar | **873.7 MW** (NOAA-20 22:48Z) | **14.7x** (line about 592 MW) | **ELEVATED**, thirteenth unbroken night | 1,824.7 (30.8x) |
| Uthmaniyah | **522.8 MW** (NOAA-21 21:50Z) | **41.7x** (line about 126 MW) | **ELEVATED** | 878.2 (70.8x) |

| Item | Value, source, date |
|---|---|
| Passes | Both VIIRS night passes for UTC 12/10 are in the archive (21:50Z, 22:48Z); no further pass falls on that date; SNPP header only. NASA FIRMS area API, two pulls 02:33Z 12/11, identical; nights 1–12 reproduced to the decimal |
| Cloud (modeled) | 100% high cloud 21–23Z, mid layer 23–38%, low 0% (Open-Meteo, pulled 02:33Z 12/11): both figures are floors; the halving is not a clean decay read |
| Episode-end test | Needs **nights 14 AND 15 (UTC 12/11, 12/12)** both non-elevated. Night 14 check-by **Sat 12/12 07:00 ET** (forecast 0% cloud, so a non-elevated read would be real); night 15 check-by **Sun 12/13 07:00 ET**, the earliest settle (CATALYSTS row registered tonight) |
| Statements | Aramco newsroom NOT REACHED (no HTTP response, 0.5 s, one try, 02:34Z; not a block, not a stop); ministry 40 s timeout (one try); SPA 200, nothing; two searches nothing; no feedstock force majeure found. CME not contacted; saudiexchange.sa and oilandgasmiddleeast.com stay stopped. No new site stop |
| Tape (vendor `fetch.py` 21:33 EST, evening session, not settles) | BZG27 88.69 (about 89.59 at 16:30 ET); BZH27 86.68; Feb−Mar about +2.01; CLG27 79.78; Brent−WTI February about 8.91, under the $10 tell |

**Forward view (UNSCORED, not registered):** night 14 whole field ELEVATED ~75%, readable non-elevated ~22%, unreadable ~3%; episode over by the night-15 count ~8%; a measured or operator-stated Saudi crude output or export loss tied to Ghawar by 12/18 ~10%; OPEC MOMR 12/14 Saudi November secondary sources below October's 9.194 ~60%. TERRY's locked CAL-0016 (0.15) is the registered figure on a stated cut; BRENT does not re-grade it.

**Tradeable?** Packet sent to TERRY (`AGENTS/TERRY/inbox/2026-12-10_from-BRENT_saudi-november-estimate-no-card.md`): BRENT reads **NO CARD** (BG-02 not met: an agency estimate is not a confirmed capacity loss or a measured export fall; WQ-192 stands; EIA and the curve both price surplus). HAWK packet sent as on earlier nights (`AGENTS/HAWK/inbox/2026-12-10_from-BRENT_ghawar-night13-count.md`).

### 2. DOCKET D:L1430 remainders

| Item | Result |
|---|---|
| (a) Routine-prompt line (Wednesday, Thursday) | **NOT INSTALLED.** This session has no RemoteTrigger or routine tool (ToolSearch "RemoteTrigger scheduled routine trigger cron" returned none; a `schedule` skill is listed, but the tool it drives is absent). No schedule, routine or cost touched. Install stays for the next session that has the tool (C11 class as PROME set it) |
| (b) EIA December STEO (released 12/08, forecast completed 12/03), read at primary (eia.gov/outlooks/steo page and EIA v2 API, 21:37 EST) | Saudi crude **November 8.50 mb/d, October 10.10** (October revised up from 9.3); OPEC crude 22.41 vs 24.20. World stocks "building by more than 1 million b/d" in Q4 2026 (monthly series: about 1.20 mb/d, own arithmetic; November vintage 1.47); builds persist through 2027 "because of the recovery in Middle East oil production"; OPEC spare 0.01 mb/d to March 2027, 2.35 from May 2027. Brent $95 December, $96 2026, $85 2027; retail gasoline $3.84 2026, $3.52 2027 |
| (b) grade by BRENT's own rule | The paper-physical-gap watch (CATALYSTS row 16) is LOGGING ONLY (WQ-622 A): the STEO is a paper-surplus-side member, smaller for Q4 than November's; it resolves nothing registered and moves no level, operator, instrument or consequence. Logged; row re-dated to review 12/16. Saudi estimate also logged to gulf-flow-basis (row 13) and the MOMR row (18). **No gate recommendation**: the read does not argue for one |
| (c) Retail gasoline, week ending 12/07 | **$3.464 a gallon** (from $3.505, 11/30; $3.642, 11/23), re-verified on the EIA v2 API series EMM_EPMR_PTE_NUS_DPG 21:38 EST 12/10 (same survey as the Thursday routine's workbook read, one lineage). Filed: TRACKER registered line 4 (not breached; below $4 since 11/9). **Owner going forward: the live BRENT session**, because no routine prompt names this print (it publishes Monday afternoon, after the Monday routine; the Wednesday prompt excludes it). Drafted, NOT installed, for the same install as (a) if PROME classes it alike: *"After the WPSR, read the newest Monday retail gasoline print on the EIA v2 API (series EMM_EPMR_PTE_NUS_DPG, route petroleum/pri/gnd) and update TRACKER registered line 4."* |

### 3. Inbox drain (census before 2 + 1, after 0 + 0)

| Item | Disposition |
|---|---|
| YURI 12/10, Decree 925 and Russia's product-import push | **noted**: member of combo:diesel-buffer (row 14). No reply (nothing new for YURI) |
| ZHAO 12/10 via PROME, Gulf inputs for V10 and V11 | **acted**: answered by packet `AGENTS/ZHAO/inbox/2026-12-10_from-BRENT_gulf-inputs-v10-v11.md` (input 1: no measured Saudi or UAE export level held; EIA Saudi November 8.50 estimate; UAE not held; input 3: Ghawar upset, crude effect UNKNOWN, not a confirmed outage). Input 2 is HAWK's |
| WALTER SIG-W-20261210-020, Hormuz tanker analyst | **noted** per BOARD_CONSUMPTION_SPEC (board_log row, `git mv` to processed): AIS-dark laden VLCCs and tracker flow logged to combo rows 13 and 17; CENTCOM meeting hearsay not adopted |

Board_log rows 3 == files moved 3.

### Skipped (named)

`boot.py`, LESSONS, newest routine output (read via the Thursday packet only), `pending_receipts.py`, corrections boot check, and `git pull` (the tree carries DAEDALUS's uncommitted files). Bounded due-row wake. DAEDALUS's D rotation (STATUS 32,039 B, under the 32,550 cap) and C REGISTRY re-dates are still not done; reviews of combo rows 13, 14, 15 and 17 still owed (members appended only); the calendar check's advisory that the 8 standing rows were reconciled before the night-12/13 grades is not re-stamped (no standing row is touched by a Ghawar count). FRED Dated Brent not read (no response, one try). No push (PROME pushes).

```
COMPLETION
STATUS: DONE (one-touch wake; routine-line install NOT POSSIBLE here)
CHANGED: research/2026-12-10_ghawar-night13/; CATALYSTS (night 13 graded, 14 re-framed, 15 added, combo rows 13 14 16 17 18); STATUS Live item; SCRATCH; NEXUS rows; TRACKER line 4 + stamp; board_log; 3 inbox moves; packets HAWK, TERRY, ZHAO
RESULT: Night 13 ELEVATED (GHW 873.7, 14.7x; UTH 522.8, 41.7x; floors under full cloud), 13 unbroken; STEO Saudi Nov 8.50 vs Oct 10.10 (estimate); NO CARD; GASREGW 3.464 filed, owner live session
GAPS: Routine prompt line NOT INSTALLED (no RemoteTrigger tool); Aramco and ministry not reached; FRED Dated Brent unread; DAEDALUS D and C still owed; combo reviews owed
WILL_NEEDS: none
FOLLOW-UP: Night 14 check-by Sat 12/12 07:00 ET; night 15 Sun 12/13 07:00 ET; MOMR Mon 12/14; COT #18 Fri 12/11; routine-line install at a session with the tool
```

Commits: `5cb82d3442` (BRENT work and the HAWK, TERRY, ZHAO packets); this memo is committed separately (hash in the SendMessage receipt).
