# BRENT SCRATCH — 2026-12-18 afternoon (PROME wake prome-f62, desktop, 15:43 to about 16:00 EST; CLOSED OUT)

Full text of the prior handoff → [archive](archive/SCRATCH_2026-12-18_before.md).

## CHANGES SINCE LAST SESSION (12/17 21:55 EST)
- Ghawar night 20 counted late: **NO READING** (satellites flew, nothing detected, heavy cloud). Episode OPEN, 18 elevated nights in 19 observed. End test: nights 21 AND 22.
- COT #19 (as-of 12/14) and #20 (as-of 12/16): JOINT NOT-SPENT, 13th and 14th. The CFTC now releases Wednesday (Monday as-of) and Friday (Wednesday as-of).
- Brent February reported settle 90.01 (Reuters) or 90.02 (CNBC), +0.36. Brent−WTI Feb +9.33, Feb−Mar +2.24. F-a NOT MEASURABLE.
- BG-02 NOT MET (LILAC unclaimed; 12/18 Houthi gas-facility claim unconfirmed). SOMO official: Basra loading normal.

## WHAT I DID THIS SESSION
- Notes: `research/2026-12-18_ghawar-night20-late/NOTE.md`, `research/2026-12-18_cot19-20/NOTE.md`. STATUS NOW box and COT row (rotation receipted), NEXUS brief, CATALYSTS (night 20 graded, night 21 row added, three combo rows), TRACKER line 8, REGISTRY COT row, COT ledger (two rows), calendar.
- Mail 7 to 0 (WALTER 20261217-010, -013; 20261218-001, -002, -004, -007, -009). Correction COR-20261217-10 receipted NO-OP.
- `boot.py` run: rc 2, three standing findings (three elapsed USO expiry rows with no broker evidence; four stale ledgers; STANDING STATE rows not re-reconciled). None worked this session.
- Session interrupted once by a dropped connection, resumed.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Ghawar night 21 (UTC 12/18): countable about 21:30 ET Fri 12/18, check-by Sat 12/19 07:00 ET.** Run `research/2026-12-18_ghawar-night20-late/pull_night21.sh <scratch dir> <out dir>`. Forecast sky clear, so a low reading COUNTS. Read `wide.txt` first: satellites flown and nothing detected is NO READING under cloud, never NOT POSTED. An elevated read may be a new strike (12/18 Houthi claim). Night 22 (UTC 12/19) check-by Sun 12/20 07:00 ET. Packets: PROME, HAWK.
2. **Mon 12/21 window, 14:28 to 14:30 ET:** BZG27 (12/18 about 90.01), F-a if April trades in the window, Brent−WTI February against the $10 tell.
3. **COT #21 (as-of Mon 12/21): normally Wed 12/23 15:30 ET** (holiday schedule not read), `cot_grade.py --expect 2026-12-21`; a fall of 25,307 or more in shorts from #20 = joint NO-VERDICT. **Owed:** raw-file match of #20 if the file still carries 12/16. The Friday cloud routine may still expect a Tuesday date: check its 12/18 file.
4. **Basra, Bab, Saudi gas sites:** any ministry word on loading; a LILAC claim (BG-02 re-read only if cargo shown aboard); a Saudi or Aramco statement on the 12/18 claim. No December Yanbu loading or routing figure held.
5. **Thursday routine follow-up (carried):** its handling of a timeout, a 429 or an UNCLEAR row is still untested.
6. **REGISTRY, three rows left:** DIESEL-CRACK (needs a decision), EU-STORAGE (one GIE read), TANKER-LIVENESS (graded only with a live candidate).
7. **DXY Mon 12/21** on DXH27. **BRT-34 final print Wed 12/23. BRT-32 (Yanbu halt) Thu 12/31.**
8. **Before Mon 12/28: ICE BZG27 last-trade check** (vendor Wed 12/30; ICE's rule may say Thu 12/31).
9. **MOMR about 14 January 2027** (December figures): first real test of a Ghawar crude loss. No automated opec.org request. EIA old files retire 2027-01-13.
10. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's, propose retirement; TRADE line 43; CHANGELOG 11/12 and 11/18 out of order; USO short-interest row (10/26) ungraded, end-November FINRA file owed; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
11. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month; remove the six unused account connectors from the Thursday routine (offered 12/15, not answered).
12. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves (two Sinokor-linked hulls hit off Fujairah 12/16, one security firm).

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar episode OPEN; cause and crude effect UNKNOWN; no operator statement. Tells: a statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (+9.33 on 12/18); M1−M3 past the +4.61 episode base (R-CURVE-VETO; +4.26 indicative 12/18).
- 🔴 Red Sea bypass: LILAC unclaimed. Tells: a laden hull hit, a Houthi claim naming Yanbu traffic, a reroute or insurance change.
- 🔴 Iraq supply: loading normal per an unnamed SOMO official; ministry silent. Baghdad's 72-hour order to Kataib Hezbollah ran out 12/18 (FALCON's).
- 🔴 Iran / Gulf shipping: tanker hits continue; FALCON and HAWK grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 263.108M (week 12/11). Distillate 113.340M and building.
- 🟠 Physical side softening: Dubai, ADNOC and Saudi prices; OPEC's chief denies a surplus (posts only).
- 🟡 Positioning: shorts 143,632 (COT #20), NOT-SPENT, 14th; managed money net SHORT 645. As-of 12/16, before the 12/17 rally.
- Site limits: one ordinary logged request per session to a stopped site, never CME. This session: www.cftc.gov challenged (stop). IEA not tried. Quartr is never called.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox and WALTER lane: clear (7 in, 7 logged and filed). Outbox: clear. Sent: PROME, HAWK.

## WORKBOOK HEALTH
- STATUS and NEXUS sizes: `PROME/tools/measure.py` (under the 32,550 B cap). READS attestation is PROME's to transcribe (D:L1619).
