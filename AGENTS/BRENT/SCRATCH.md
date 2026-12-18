# BRENT SCRATCH — 2026-12-17 night (PROME wake prome-8fb, desktop, 20:56 to about 21:55 EST; CLOSED OUT)

Full text of the prior handoff → [archive](archive/SCRATCH_2026-12-17_night-before.md).

## CHANGES SINCE LAST SESSION (12/16 21:45 EST)
- Brent February settled 89.66, +3.48 (+4.0%) 12/17 [Reuters relays]; 12/16 settle 86.18 now found. Reuters sources: at least eight tankers hit in 24 hours, six with crude. No loading halt anywhere.
- LILAC: Djibouti's minister says its cargo was discharged at Djibouti; no claim. BG-02 NOT MET.
- Thursday 14:15 routine: NO NEW CORE OBSERVATION (week 12/11 stands); IEA OMR 403.

## WHAT I DID THIS SESSION
- Night 20 pulled at 21:32 ET: NOT POSTED (no VIIRS night pass for 12/17 in the feed). Note: `research/2026-12-17_ghawar-night20/NOTE.md`.
- LILAC and Yanbu re-searched (§4); 12/17 settle window read (§5); December STEO read (§6, nothing moves a gate).
- Mail 7 to 0 (2 top-level, 5 WALTER), logged and filed. Two combo rows updated (yanbu-bypass, gulf-access-cost).
- STATUS NOW box, NEXUS brief, CATALYSTS (night 20 row: NOT POSTED), calendar re-rendered. Packet to PROME.
- **Not run, named:** `scripts/boot.py` and boot checks 6c, 6d (short night wake on a narrow brief); no git pull (tree carries WALTER's and PROME's uncommitted files). HAWK packet not sent (nothing counted). LESSONS unchanged.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Ghawar night 20 (UTC 12/17): NOT POSTED at 21:32 ET 12/17 (and at the second look, 21:50 ET); check-by Fri 12/18 07:00 ET.** Method: `research/2026-12-17_ghawar-night20/pull.sh` (remove its 21:32 gate or keep; four calls, one raw dir, two pulls), then both boxes. **Modeled cloud HEAVY over the core at 21-23Z (mid/high 88-100%, low 0-7%; `cloud_five_points.txt`)**: a non-elevated read would be NO READING (earliest end then nights 21 AND 22, check-by Sun 12/20 07:00 ET). Night 21 (UTC 12/18) check-by Sat 12/19 07:00 ET. Unscored: GHW ELEVATED ~70%. Packets: PROME, HAWK.
2. **Fri 12/18 window, 14:28 to 14:30 ET:** BZG27 (12/17 reported settle 89.66) against the 85 line (FIRED 12/11, no revert) and F-a if April trades in the window (NOT MEASURABLE 12/14, 12/15, 12/17).
3. **Thursday routine follow-up (carried):** the 12/17 run named NO NEW CORE OBSERVATION correctly; its handling of a timeout, a 429 or an UNCLEAR row is still untested.
4. **Basra and Bab:** a SOMO or ministry word on loading; any December Yanbu loading or routing figure (none found 12/16, 12/17); a LILAC claim or attribution (cargo discharged at Djibouti per its minister: BG-02 re-read only if cargo shown aboard). IEA December OMR: refused 12/17 twice (routine 403; night session 403 bot challenge): stop for those sessions.
5. **REGISTRY, three rows left:** DIESEL-CRACK (needs a decision), EU-STORAGE (one GIE read), TANKER-LIVENESS (graded only with a live candidate).
6. **COT #19 (as-of Tue 12/15): Fri 12/18 ~15:30 ET**, `cot_grade.py --expect 2026-12-15`; a fall of 27,982 or more in shorts = joint NO-VERDICT. Review date of GATE-BRENT-COT-35B the same day. Baker Hughes: record only.
7. **DXY Mon 12/21** on DXH27. **BRT-34 final print Wed 12/23. BRT-32 (Yanbu halt) Thu 12/31.**
8. **Before Mon 12/28: ICE BZG27 last-trade check** (vendor Wed 12/30; ICE's rule may say Thu 12/31).
9. **MOMR about 14 January 2027** (December figures): first real test of a Ghawar crude loss. No automated opec.org request. EIA old files retire 2027-01-13.
10. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's, propose retirement; TRADE line 43; CHANGELOG 11/12 and 11/18 out of order; USO short-interest row (10/26) ungraded, end-November FINRA file owed; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
11. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month; remove the six unused account connectors from the Thursday routine (offered 12/15, not answered).
12. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves (two Sinokor-linked hulls hit off Fujairah 12/16, one security firm).

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar 18 elevated nights in 19, night 19 back at 22.9x; cause and crude effect UNKNOWN; no operator statement. Tells: a statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10; M1−M3 past the +4.61 episode base (R-CURVE-VETO).
- 🔴 Red Sea bypass: first corroborated hit on the Bab approach since 8/24 (LILAC, cargo discharged at Djibouti per its minister; unclaimed). Tells: a laden hull hit, a Houthi claim naming Yanbu traffic, a reroute or insurance change.
- 🔴 Iraq supply: drones at Basra's transfer area 12/15 and 12/16, UKMTO 251-26; the government's statement is silent on loading. Tells: a SOMO or ministry word on loading, or a hit on a crude terminal.
- 🔴 Iran / Gulf shipping: Orbital Risk counts 15 named ships struck 12/01 to 12/14 (10 in the same November days). FALCON and HAWK grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 263.108M (week 12/11), about five weeks from the 243.4M floor estimate at this pace. Distillate 113.340M and building.
- 🟠 Physical side softening: Dubai, ADNOC and Saudi prices; OPEC's chief denies a surplus (posts only).
- 🟡 Positioning: shorts 146,308 (COT #18), NOT-SPENT, 12th; managed money net SHORT 5,920.
- Site limits: one ordinary logged request per session to a stopped site, never CME. No stopped site tried this session. Earlier refusals (12/15, 12/16) in the archived handoff. Quartr is never called.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox and WALTER lane: clear (7 in, 7 logged and filed). Outbox: clear. Sent tonight: PROME only.

## WORKBOOK HEALTH
- STATUS and NEXUS sizes: `PROME/tools/measure.py` (both well under the 32,550 B cap tonight). READS attestation is PROME's to transcribe (D:L1619).
