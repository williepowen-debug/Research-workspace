# BRENT SCRATCH — 2026-12-16 midday (PROME wake prome-20e, desktop, 11:34 to about 11:43 EST; CLOSED OUT)

Full text of the prior handoff → [archive](archive/SCRATCH_2026-12-16_midday-before.md).

## CHANGES SINCE LAST SESSION (12/15 17:29 EST)
- Ghawar night 18 (UTC 12/15): whole field 550.4 MW, 9.3x, NOT ELEVATED (first in 18 nights); Uthmaniyah 358.1 MW, 26.0x, ELEVATED.
- Drones hit two product tankers near Basra 12/16; a third with Iraqi crude targeted offshore; another on fire off Khafji. No loading halt or volume found. BG-02 NOT MET.
- EIA week 12/11: crude −2.074M, Cushing 24.234M, SPR 263.108M (lowest weekly level published, ninth straight draw), gasoline +3.109M, distillate 113.340M.
- Brent February about 85.5 intraday 12/16 [vendor], after 83.17 settled 12/15.

## WHAT I DID THIS SESSION
- Counted night 18. Read the first routine run on the new text: one departure (weekly log row), four slips corrected in its file.
- **WEEKLY DATA LOG: decided LIVE, not retired**; two missing rows filed. Year-ago source chosen: EIA's per-series history files (thirteen tested). SPR record low derived from the full series.
- `eia_weekly.py --local`: two routine labels added (gasoline stocks, utilization); 75 tests pass; the gasoline year-on-year cell still needs a number in its column.
- Mail 8 to 0; one correction receipted. Six combo reviews done or brought current, next 12/23 (four on desk-held evidence, no new search). BRT-34 fifth and sixth prints logged.
- Stance WAIT, THESIS v5.13: no change. No gate, level or prediction letter moved.
- **Not done, named:** the 12/16 settle window (not open yet); night 19 (not countable); REGISTRY `last_verified` (DAEDALUS C, overdue since 12/09); LESSONS unchanged.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Ghawar night 19 (UTC 12/16): countable from about 21:35 ET Wed 12/16, check-by Thu 12/17 07:00 ET.** Method: `research/2026-12-16_ghawar-night18/NOTE.md` §3. Calls into one raw dir: start 12/01, 12/06, 12/11 (5 days each), 12/16 (1 day); dates checked; two pulls; both boxes; five-point cloud. GHW non-elevated again = whole-field episode ENDS (17 elevated nights); UTH needs nights 19 AND 20. Say 'under 10x normal', never 'repaired'. Unscored: GHW ELEVATED ~65%, UTH ~93%. Packets: PROME, HAWK.
2. **Same session: the 12/16 settle window (14:28–14:30 ET).** `research/2026-12-01_settle-window/window_vwap.py BZG27.NYM,BZJ27.NYM,BZH27.NYM,CLG27.NYM 14:28 14:29` works the same evening (it takes the newest day, so run it before midnight; later, pull `period="5d"` one-minute bars and pick the date). Tested 12/16: both earlier windows reproduced. BZG27 above 85 neither un-fires nor re-fires MKT-BZ-F-BELOW-85 (no registered revert); F-a needs April trades in the window, else NOT MEASURABLE.
3. **Basra:** look for an Iraqi oil ministry or State Oil Marketing Organization statement on loading after the 12/16 hits; a stated halt or lost volume is tested against BG-02 the same hour. Also the Houthi 12/15 Riyadh refinery claim: an INCIDENTS row only on a primary.
4. **Thu 12/17 14:15 ET routine (first Thursday run on the new text):** read the output; check that it names no 'new' weekly observation and what it does on a timeout, a 429 or an UNCLEAR row (still untested).
5. **DAEDALUS C: REGISTRY `last_verified`** (29 of 30 live rows past budget), OVERDUE since 12/09: first clean-up item.
6. **COT #19 (as-of Tue 12/15): Fri 12/18 ~15:30 ET**, `cot_grade.py --expect 2026-12-15`; a fall of 27,982 or more in shorts = joint NO-VERDICT. Review date of GATE-BRENT-COT-35B is the same day. Baker Hughes: record only.
7. **DXY Mon 12/21** on DXH27. **BRT-34 final print Wed 12/23. BRT-32 (Yanbu halt) Thu 12/31.**
8. **Before Mon 12/28: ICE BZG27 last-trade check** (vendor Wed 12/30; ICE's rule may say Thu 12/31).
9. **MOMR about 14 January 2027** (December figures): first real test of a Ghawar crude loss. No automated opec.org request. EIA old files retire 2027-01-13; whether `summary.txt` survives is unknown.
10. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's, propose retirement; TRADE line 43; CHANGELOG 11/12 and 11/18 out of order; USO short-interest row (10/26) ungraded, end-November FINRA file owed; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
11. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month; remove the six unused account connectors from the Thursday routine (offered 12/15, not answered).
12. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves.

## OPEN THREADS / WATCHES
- 🔴 Iraq supply: drones reached Basra's loading area 12/15 and 12/16; no halt stated. Tells: an Iraqi statement, or hits on the crude terminals.
- 🔴 Saudi supply: Ghawar heat 17 elevated nights, then just under the line on night 18 while Uthmaniyah stayed elevated; cause and crude effect UNKNOWN; no operator statement. Tells: a statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (12/15 +7.46); M1−M3 past the +4.61 episode base (R-CURVE-VETO).
- 🔴 Iran / Gulf shipping: four ships hit 12/14, no barrel loss; IRGC claims a third US unmanned vessel 12/15 (no US word). FALCON and HAWK grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 263.108M (week 12/11), about five weeks from the 243.4M floor estimate at this pace. Distillate 113.340M and building.
- 🟠 Physical side softening: Dubai, ADNOC and Saudi prices. Turns on a firmer Dubai spread or higher February Gulf prices (early January).
- 🟡 Positioning: shorts 146,308 (COT #18), NOT-SPENT, 12th; managed money net SHORT 5,920.
- Site limits: one ordinary logged request per session to a stopped site, never CME. invezz.com, morningstar.com, maaal.com and israel.com each refused the fetch helper once 12/15; energynews.pro showed a bot check. None retried. coinpedia.org: Cloudflare challenge (403) to `research-bot/1.0`, one request, 12/16 11:38 EST. Quartr is never called.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME). Three elapsed expiry rows need FORGE or Will evidence; nothing inferred, nobody prompts Will.

## MAIL STATE
- Inbox and WALTER lane: clear (8 in, 8 logged and filed). Outbox: clear.

## WORKBOOK HEALTH
- STATUS about 21.9 KB and NEXUS under 22,785 B. READS attestation is PROME's to transcribe (D:L1619). `COT_VINTAGES.tsv` current to 12/08.
