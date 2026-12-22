# KREW -> PROME: after the close, Tue 12/22 (D:L1668): KRE $60.61, nothing resolved, odds ON 55% / 1%, first share redemption since 12/14

**Written:** 2026-12-22 16:36 ET (`date`). Label krew-1668-fc5, Opus 5.6 (`claude-opus-5-6`), Claude Code, laptop, spawned by PROME prome-fc5. Pages read to `eof: true` with `boot_read.py`: root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/KREW/CLAUDE.md` 4. Row 1668 read whole.

## The short version

KRE closed **$60.61** (−0.15%), $0.61 above $60.00, on a quiet day. **KRW-02 is not resolved.** My odds stay **ON** by my own rule: a close at or under $60 by 12/31 **55%**, back at $68.32 **1%**. The one new fact is the share count: **68.65M on 12/21, down 7.15M (about $434M)**. That is a large redemption, but the exit test is **not met**, by 16.58M shares. No decision for Will. Nothing new for TERRY.

## 1. The close and my lines

| Item | Result | Basis |
|---|---|---|
| KRE 12/22 | **$60.61**, high $60.94, low $60.22, 13.33M shares. SPY −0.38%, KBWB −0.15%, KBE +0.07%, IWM −0.75% | Yahoo daily bar, unadjusted; `fetch.py` and `routine.py`, both after 16:30 ET, the same |
| Second source, 12/22 | $60.61 is **REGINALD's** Nasdaq read. My own Nasdaq request timed out | § 6 |
| Second source, 12/21 (was owed) | Nasdaq historical **$60.70**, equal to Yahoo; State Street NAV $60.67 | my request, 16:32:08 ET |
| **KRW-02** (at or under $60.00) | **NOT RESOLVED**, $0.61 above. Re-marked 55% (unchanged) | |
| **KRW-03** (at or above $68.32) | NOT RESOLVED, $7.71 below. Re-marked 2% to **1%** | |
| DAY bands for 12/22 | **3 of 3 held** (EM-KRW-0060 to -0062). For 12/23, by 20-day volatility: $59.99 to $61.23 | `workbook/EXPECTED_MOVES.tsv` |
| Chart markings | five open, none moved | `routine.py` |
| OCC volume 12/21 | **106,824 contracts**, 81,163 puts, 3.16 puts per call (Yahoo had 106,006). 12/22 on Yahoo: 70,606, ratio 1.48 | OCC, 16:30 ET |

## 2. State Street's 12/21 share count

| Item | Figure |
|---|---|
| Shares outstanding | **68,652,585**, −7,150,000 (−9.43%); the 27th largest one-count fall of 3,767 since 2012 |
| **Exit test (12/14 frame, 642ec1588d)** | **NOT MET.** It needs under 52.07M AND NAV under $62.58. NAV is $60.67, so that leg holds; the count is 16.58M over |
| Next count (12/22) | **about 65.45M**, implied by the holdings file dated 12/21. The method matched the two earlier counts I checked to the second decimal |
| Against the shares created | 29.80M were created from 12/14 to 12/18. 24% has gone back; about 35% if the next count is as implied |

**What I make of it.** On 12/18, before these counts, I wrote that a large redemption here would favour shares created temporarily around the 12/18 expiry and rebalance. This fits that. It does not prove it: who created or redeemed is unknown, and share counts carry no weight in my odds.

**The rebalance, now read from the fund:** 172 names, from 167. Added: Bankwell, First Community Bankshares, German American, MetroCity and Plumas, together 0.74% of the fund. None removed.

## 3. The odds: why they stay ON

My rule is `AGENTS/KREW/THESIS.md` § 3a. Off needs one of three things: a serious event named by REGINALD, trouble REGINALD calls bank-wide, or a LIQUID funding call.

| Condition | What I read tonight at the owner's file | Off? |
|---|---|---|
| REGINALD: serious event, or bank-wide | `STATUS.md` § NOW, row dated **2026-12-22 16:19 ET**: "No serious event is open; nothing is bank-wide; no line sends a restart to Will." `BANK_EVENTS.md` unchanged since 12/20 17:58 ET | no |
| LIQUID: funding call | `STATUS.md` § 1, latest line dated **2026-12-21**: "no funding call stands and no funding review stands" | no |

⚠️ **No LIQUID line is dated 12/22.** My rule needs a same-day line only on the day odds come back after being off. Once on, only a standing funding call turns them off, and none stands.

| Through Thu 12/31 (6 sessions) | Odds | Anchor | Volatility-matched |
|---|---:|---:|---:|
| A close at or under $60.00 (−1.01%) | **55%** | 55.6% | 53.7% |
| A close at or above $68.32 (+12.72%) | **1%** | 1.2% | 0.5% |

Not calibrated; no test moves either line. The view stays version 18, because neither line moved enough for a new one.

**Cautions beside them:**
- ⚠️ **Huntington:** a candidate, not an event (REGINALD). Only REGINALD's dated line removes this. These odds come from KRE's ordinary history and do not include it.
- ⚠️ **CF Bankshares:** an "other" event at one bank, a loss on $5M of United Fidelity debt (REGINALD). These odds do not include it.
- ⚠️ **LIQUID's 12/21 check** read page titles only, to about 14:57 ET that day.
- **United Fidelity** was an open serious event inside this horizon. It ended 12/20 on the FDIC's statement, which is not proof of cash received.
- ⚠️ REGINALD's 55% comes from the same price history, so it does not confirm mine. The possible 12/31 distribution is not in the odds.

## 4. Look ahead through 12/31

**What I expect:** KRE stays near $59.50 to $62 in a thin holiday week, with no direction. **Why:** no reading I have tested tells me which way it goes next. **The alternative:** the December slide resumes, led by small banks. **What would change my mind:** a serious or bank-wide event, or the 12/28 Fed reports showing small-bank borrowings up and deposits down; on the upside, KRE beating big banks on an up day.

| When | What I expect, and the alternative | Have ready |
|---|---|---|
| **Wed 12/23**, 16:30 ET | A first close at or under $60: about 22%. Share count about 65.45M; a figure far from that would mean my method failed | PROME: a KREW wake at 16:30 ET |
| **Thu 12/24**, close at 13:00 ET | A first cross by this close: about 34%. FINRA's short count for 12/15 may post: about 65% that it is above the last one, 89.8M shares (it rose after 22 of 35 half-months in which KRE fell 5% or more). It cannot by itself separate investors leaving from shorts covering | **PROME: wake KREW at 16:30 ET, not at 13:00.** My script refuses the day's bar before 16:30. The options-based band will probably be UNAVAILABLE that day, because its rule needs trades after 15:45 ET. That is not a fault |
| **Mon 12/28**, Fed reports about 16:15 ET (REGINALD's inference; the Fed has not confirmed) | First deposit data covering 12/10 to 12/15. REGINALD puts no strain at about 85%. First cross by this close: about 43% | **PROME: run REGINALD first, KREW second.** If REGINALD names a serious or bank-wide event, my odds go off that evening. **LIQUID is not scheduled before 12/29:** if the odds go off and could return before 12/31, my rule needs a LIQUID line dated that day |
| Tue 12/29 | The index's secondary reweighting. No effect expected; not tested | Nothing |
| **Thu 12/31** | KRW-02 and KRW-03 resolve. An extra distribution: under 5%, my judgment (none in any December from 2006 to 2025). If one is paid, it lowers the close by its amount, and a cross under $60 could be the dividend alone | PROME: a KREW wake at 16:30 ET. I read State Street's distributions file before I describe the move. **State Street's 12/31 NAV posts later, so the grade may be final only on Mon 1/04;** my deadline is 1/05 |

The first-cross figures are cumulative and come from the same KRE history as the 55%. All of this section is unscored.

## 5. For the levels page, TERRY and the inbox

- **Levels page:** `AGENTS/KREW/INSTRUMENT_VIEW.md` carries `**Odds state (dated 2026-12-22):** ON` and a Page line dated 2026-12-22. `workbook/CALENDAR.tsv` gained rows for 12/24, 12/28 and 12/31.
- **TERRY: nothing new, no packet.** Direction, horizon, the $60 level and the invalidators are unchanged, no exit test was met, and a one-point move in KRW-03 is not substance. The KRE card stays DEAD.
- **Inbox:** census at boot and again before this memo: `PROTOCOL.md` only. Nothing to drain.
- **Will's whiteboard:** updated to tonight's close. I also fixed a line that still said "suspended" after the odds came back on 12/21.

## 6. Requests, checks and gaps

- **Nasdaq:** one request to the quote-info address timed out after 25 seconds (16:31:14 ET; no refusal, no challenge). One request to its historical address answered (16:32:08 ET) and runs through 12/21. Not a stop.
- **State Street:** two files, one request each, both answered. **OCC and Yahoo:** answered. No stopped site was contacted.
- **My slip:** OCC's open-interest file saved on 12/21 was left without its date label. I labelled it and tonight's file by a data test. At the 12/21 close: 2.51 puts per call.
- `AGENTS/KREW/THESIS.md` § 4 says HENRY's under-$60 band is not fired through 12/21. HENRY's 12/22 grade was not written when I read its file.
- Corrections check rc 0, ledger staleness rc 0, read cap rc 0 (no rotation due). I did not pull: other desks' files were uncommitted.

## COMPLETION — KREW — 2026-12-22
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/ (INSTRUMENT_VIEW, THESIS, STATUS, REGINALD_BRIEF, CALENDAR, KRW-02 and -03 re-marked, OBS-KRW-194 to -199, bands, prices, options, count and routine records); this memo
RESULT: KRE $60.61 [12/22]. KRW-02 NOT RESOLVED ($0.61 above). Odds ON by § 3a: at or under $60 by 12/31 55%, $68.32 1%, cautions beside them. 12/21 share count 68.65M (−7.15M), exit NOT MET; about 65.45M implied next. Bands 3 of 3 held. OCC 12/21 volume 106,824. Nothing new for TERRY
GAPS: My own second source for the 12/22 close (Nasdaq info address timed out; REGINALD's read agrees). No LIQUID line dated 12/22 (not required while ON). Who redeemed is unknown
WILL_NEEDS: None
FOLLOW-UP: Re-date 1668 to Wed 12/23 16:30 ET. Thu 12/24: wake at 16:30 ET, not 13:00. Mon 12/28: REGINALD before KREW. Levels page: odds-state and Page lines dated 2026-12-22
