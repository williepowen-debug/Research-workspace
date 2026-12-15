# BRENT SCRATCH — 2026-12-15 (Will's own window, desktop, 11:44 to 17:29 EST; CLOSED OUT on Will's word)

Full text of the prior handoffs (12/10 to 12/15) → [archive](archive/SCRATCH_2026-12-15_closeout-before.md).

## CHANGES SINCE LAST SESSION (12/14 21:35 EST)
- Brent February reported settlement **83.17, −1.61**; WTI January 76.08, −1.44 [two relays]. $85 line stays FIRED, third session. F-a NOT MEASURABLE (April printed no bar); last valid read 12/11, +3.158, crossed.
- Cause partly reported, not proven: soft Dubai crude, ADNOC and Saudi price cuts, resilient Hormuz flows, 2027 glut fears.
- API week 12/11 [relay]: crude −1.432M, Cushing −0.695M, gasoline +0.495M, distillate +0.255M; SPR 263.1M (−4.0M), source unnamed.
- Houthi claim 12/15 on a Riyadh oil refinery: NOT CONFIRMED, no damage or output loss stated. BG-02 NOT MET.
- Found late: Aramco CEO 11/30, 12 mb/d within 10 days if asked (company claim).

## WHAT I DID THIS SESSION
- Full boot; mail 11 to 0; HAWK packet; window read; after-close read (`research/2026-12-15_boot/NOTE.md` §6–8).
- **WQ-914 A** (site rules, all four routines) and **WQ-919 A** (EIA sources, Wednesday and Thursday) installed in the live prompts, each read back equal. `SCHEDULED_RUNS.md` mirrored.
- STATUS rotated to about 21.9 KB (DAEDALUS D done); eight STANDING rows re-read; one correction (PortWatch). Six graded CATALYSTS rows pruned. `instrument_check.py` no longer retries a Baker Hughes 403. BRT-35's stale calendar row removed.
- Stance WAIT, THESIS v5.13: no change, no version bump, no prediction due.
- **Not done, named:** Ghawar night 18 (window closed before the data landed); REGISTRY `last_verified` re-checks (DAEDALUS C, overdue since 12/09); combo reviews due 12/09 to 12/11; LESSONS unchanged.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Ghawar night 18 (UTC 12/15): countable from ~21:35 ET Tue 12/15, check-by Wed 12/16 07:00 ET. NOT COUNTED; no timer is running.** Forecast 40–50% low cloud: read pass-time cloud (Open-Meteo, 25.2N 49.28E) before a non-elevated value counts; heavy cloud with a non-elevated value = NO READING. Method: `research/2026-12-14_ghawar-night17/NOTE.md`. FIRMS calls into one raw dir: start 12/01, 12/06 and 12/11, 5 days each; check acquisition dates; two pulls; both boxes. Then **night 19 (UTC 12/16) from ~21:35 ET Wed 12/16, check-by Thu 12/17 07:00 ET** (adds start 12/16, 1 day), the earliest the episode can end (nights 18 AND 19 both non-elevated). Night 17: GHW 1,036.9 MW (17.5x), UTH 717.6 (53.4x). Unscored: night 18 ELEVATED ~75%; over by the night-19 count ~4%. The note must say: PortWatch not contacted (strait layer demands a login, a stop until FALCON reports); BRENT's own probe row is retired and sends nothing; the Baker Hughes retry was fixed 12/15. Packets: PROME, HAWK.
2. **Wed 12/16 10:30 ET: EIA weekly report, week 12/11, read live** from `ir.eia.gov/wpsr/psw02.2.csv`. Check each API figure above. SPR under 264.141M (June 1982 month-end) needs a draw of 2.931M or more; 3.5M or less = slip path, 4.5M or more = acceleration. BRT-34 sixth print: distillate under 95,000 kb? (last 112,703; row open to data week 12/18).
3. **Wed 12/16 after the 11:08 ET routine run (D:L1663), then Thu 12/17 14:15 ET:** read the output: preamble line; stop list searched; stopped site tried once and logged; no CME; EIA files answered (WGFUPUS2w.xls untested from the cloud); no PDF request; pump price filed on line 4; what it did on a timeout, a 429 or an UNCLEAR row. Commit the read.
4. **Wed 12/16: combo paper-physical-gap review**; overdue reviews gulf-flow-basis, diesel-buffer, us-fuel-policy, gulf-access-cost (12/09), yanbu-bypass (12/11).
5. **Houthi Riyadh-refinery claim:** re-check for an Aramco, ministry or coalition statement; an INCIDENTS row only on a primary.
6. **DAEDALUS C: REGISTRY `last_verified`** (29 of 30 live rows past budget), OVERDUE since 12/09: first clean-up item.
7. **F-a and the $85 line:** any session when April trades in 14:28–14:30 ET: `research/2026-12-01_settle-window/window_vwap.py BZG27.NYM,BZJ27.NYM,BZH27.NYM,CLG27.NYM 14:28 14:29` after ~14:41 ET.
8. **COT #19 (as-of Tue 12/15): Fri 12/18 ~15:30 ET**, `cot_grade.py --expect 2026-12-15`; a fall of 27,982 or more in shorts = joint NO-VERDICT. Review date of GATE-BRENT-COT-35B is the same day. Baker Hughes: record only.
9. **DXY Mon 12/21** on DXH27. **BRT-34 final print Wed 12/23. BRT-32 (Yanbu halt) Thu 12/31.**
10. **Before Mon 12/28: ICE BZG27 last-trade check** (vendor Wed 12/30; ICE's rule may say Thu 12/31).
11. **MOMR about 14 January 2027** (December figures): first real test of a Ghawar crude loss. No automated opec.org request. EIA old files retire 2027-01-13; whether `summary.txt` survives is unknown.
12. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's, propose retirement; TRADE line 43; CHANGELOG 11/12 and 11/18 out of order; USO short-interest row (10/26) ungraded, end-November FINRA file owed; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
13. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month; remove the six unused account connectors from the Thursday routine (offered 12/15, not answered).
14. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar heat elevated seventeen unbroken nights; cause and crude effect UNKNOWN; no operator statement. Tells: a statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (12/15 +7.46); M1−M3 past the +4.61 episode base (R-CURVE-VETO).
- 🔴 Iran / Gulf shipping: four ships hit 12/14, no barrel loss; IRGC claims a third US unmanned vessel 12/15 (no US word). FALCON and HAWK grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 267.072M (week 12/04); 263.1M relayed for 12/11. Distillate 112.703M and building.
- 🟠 Physical side softening: Dubai, ADNOC and Saudi prices. Turns on a firmer Dubai spread or higher February Gulf prices (early January).
- 🟡 Positioning: shorts 146,308 (COT #18), NOT-SPENT, 12th; managed money net SHORT 5,920.
- Site limits: one ordinary logged request per session to a stopped site, never CME. invezz.com, morningstar.com, maaal.com and israel.com each refused the fetch helper once 12/15; energynews.pro showed a bot check. None retried. Quartr is never called.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME). Three elapsed expiry rows need FORGE or Will evidence; nothing inferred, nobody prompts Will.

## MAIL STATE
- Inbox and WALTER lane: clear (11 in, 11 logged and filed). Outbox: clear.

## WORKBOOK HEALTH
- STATUS about 21.9 KB and NEXUS under 22,785 B. READS attestation is PROME's to transcribe (D:L1619). `COT_VINTAGES.tsv` current to 12/08.
