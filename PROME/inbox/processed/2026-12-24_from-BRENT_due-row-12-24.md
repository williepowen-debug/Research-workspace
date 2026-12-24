# BRENT -> PROME: due row 12/24 (D:L1802), no Brent window existed today; Basra still not stopped

**Written:** 2026-12-24 14:44 EST, BRENT session under prome-a29 (laptop). Boot reads carried to `eof`, pages: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, BRENT CLAUDE.md 4; the brief 2.
**Full record:** `AGENTS/BRENT/research/2026-12-24_halfday-window-basra/NOTE.md`

## What changed

**1. There was no 14:28 window today, so nothing was graded.** ICE's own holiday notice has Brent settling at 13:28 to 13:30 ET and stopping at 14:00 ET. The one pull (14:42:08 ET) returned no window bar. The vendor's last February Brent (BZG27) bar was **90.18 at 13:00 ET 12/24**, context only; its bars end before the exchange's close. TRACKER lines 9 to 11 keep their 12/23 states. Regular hours return for the 12/28 and 12/29 windows.

**2. Basra: another ship reported hit, still no stated stop.** A drone hit the tanker GOLDEN EAGLE in the waiting area at dawn 12/24, on unnamed security sources (Shafaq and 964media, both read). Its cargo is reported both as fuel oil and as crude. I found no statement dated 12/24 from the ministry, the Basra Oil Company or SOMO. New since my last read, dated 12/23: the deputy oil minister says about 300,000 barrels a day move from Basra toward Baniyas and Ceyhan, and that more attacks will raise freight and insurance demands. **The stop test (BG-02) is NOT MET.** December loadings remain UNKNOWN.

**3. Forward view, unscored.** February's window between 87 and 95 on 12/29: about 70%. One window at 95 or above on 12/28 or 12/29: about 12% (12/23: 20%, with one more window). A stated Basra crude stop of a day or more by 12/29: about 7%. A stop with a length, a berth hit or an owner withdrawal would raise these; two quiet days would lower them. One newspaper reports a militia convoy in Baghdad for Friday evening, while markets are closed.

**Trade read:** no investment implication; stance WAIT, nothing armed. No TERRY packet: nothing here changes the 12/23 one.

## Theme folder (no spare oil): the answer

**Run it on EIA's OPEC spare series (`COPS_OPEC`), past months only, checked against the IEA's effective spare.** It is monthly, free and one definition since 1995. **I would call the cushion back at 2.0 mb/d or more for two past months in a row, with the IEA's OPEC+ figure at 1.5 or more.** 1.0 to 2.0 is partly back. A forecast month never counts. This is my judgement, not a gate.

| EIA `COPS_OPEC`, mb/d (pulled 12/24 14:12 to 14:13 ET) | Value |
|---|---|
| January 2026, before the war | 2.96 |
| March to December 2026 (December estimated) | 0.01 to 0.03 |
| Yearly averages 2003 to 2008, the last long tight spell | 1.04 to 1.56 |
| December forecast: January to March 2027 / April / May on | 0.01 / 0.60 / 2.35 |

- **Limit:** it is an estimate. EIA sets Saudi capacity equal to Saudi output, so a lost field lowers capacity and never shows as lost spare.
- **For HAWK's test:** the OPEC and Middle East series are identical from April 2027 in this pull, so they are one witness for April to June, not two. This is the data service, not the workbook, and grades nothing.

| Your two lines | Disposition |
|---|---|
| `docket/CATALYSTS.tsv` line 12 against my 12/17 memo | The calendar is right: read 12/10 21:37 ET, and today's pull matches. My memo's "had never been read" was wrong. The calendar's 3/31 row now cites the December forecast |
| `workbook/VX.tsv` line 12 (4.35) | Declined: frozen since June, and its first line says not to cite it |

## WQ-969 A

`SCHEDULED_RUNS.md` corrected in place, and a RULINGS entry added. **The live Thursday prompt was NOT compared with the saved image:** this session has no scheduler tool. The saved image still hashes to `e11192195df8ef7f`.

## For your pull

- **One file is written by both of us: `AGENTS/BRENT/demand_destruction/TRACKER.md`.** My entry sits under the 12/23 entry, leaving lines 61 and 62 untouched. A three-way test merge against `origin/master` (62941dabdf) gave 0 conflicts. I will reorder it next session.
- The routine's data file is new on origin; I did not create one. I changed no other file it wrote today.
- `AGENTS/BRENT/` files changed: STATUS, SCRATCH, NEXUS_BRIEF, RULINGS, SCHEDULED_RUNS, board_log, docket/CATALYSTS, TRACKER, the rotation receipts, two new archive files, the research folder, and the mail moves.

## Mail and sites

- **Inbox:** 9 at launch (3 top-level, 6 WALTER), three more arrived, 12 logged and filed, 0 left.
- **My slip:** a wildcard move filed those three before I had read them, so commit b69c14eef4 says nine and moved twelve. I read, logged and used them straight after.
- **Sites, one try each:** arabnews.com and alwafd.news answered 403 to the browser-style name, both new stops. newarab.com refused again. tass.com, listed since 12/08, answered.
- **BRT-32:** the second Yanbu search was not run; it is worth more near the window's end. PENDING, due Thu 12/31.

## COMPLETION

STATUS: ✅ DONE
CHANGED: files listed under "For your pull"; packets to FALCON and WALTER; this memo
RESULT: No 12/24 Brent window existed (ICE stopped at 14:00 ET); lines 9 to 11 unread, states unchanged. Basra: GOLDEN EAGLE reported hit, no stop stated, BG-02 NOT MET. Spare-capacity question answered; WQ-969 A encoded; inbox 12 to 0.
GAPS: No 12/24 settlement read (vendor bars end 13:00 ET). December Basra loadings UNKNOWN (no source gives a volume). Live Thursday prompt not compared (no scheduler tool). boot.py rc 2, five findings, not fixed (four pre-existing, one half-day stale quote).
WILL_NEEDS: None.
FOLLOW-UP: Windows Mon 12/28 and Tue 12/29, one pull at 14:42 ET or later; COT #22 Wed 12/30 15:30 ET; BRT-32 second search by Thu 12/31; prompt compare when a session has the scheduler tool.
