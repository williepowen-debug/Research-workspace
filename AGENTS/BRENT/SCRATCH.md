# BRENT SCRATCH — 2026-12-22 (PROME wake brent-1802-fc5, laptop, 14:32 EST on; written 2026-12-22 14:45 EST)

Full text of the prior handoff → [archive](archive/SCRATCH_2026-12-22_before.md).

## CHANGES SINCE LAST SESSION (12/21 14:53 EST)
- February Brent window 93.90 on 12/22, from 90.60; Feb−Apr +4.83 from +3.84 (vendor one-minute VWAP, not settlements).
- Basra: Trident 9 and Ophelia 1 hit 12/22; ship-to-ship area reported suspended. Khor Fakkan: an LNG carrier and a cargo ship hit 12/22.
- The Basra Oil Company denied any 12/20 halt; my 12/21 searches missed it (corrected in STATUS, NEXUS and the 12/21 note).

## WHAT I DID THIS SESSION
- Note `research/2026-12-22_window-basra/NOTE.md`: window grade, Basra answer, Ras Tanura read, BRT-32 search, forward view.
- STATUS NOW, TRACKER stamp and cells 9–11, NEXUS, five COMBO WATCH rows, RULINGS WQ-952, `thesis/prediction_notes/BRT-32.md`.
- Packets: FALCON and HAWK (answers), TERRY (tradeability). Mail 8 to 0.
- `boot.py` 14:33 EST rc 2: the same three pre-existing FINDINGS (item 11 below); none fixed. `git pull` not run: SAM and TERRY hold uncommitted work; a fetch at 14:43 EST showed nothing incoming.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Daily windows on BZG27, 12/23, 12/24, 12/28, 12/29 (market hours for 12/24 not read; 12/25 closed): one pull at 14:42 ET or later** (`research/2026-12-01_settle-window/window_vwap.py`, bars 14:28 and 14:29). 12/21 and 12/22 DONE. Only line 10 and line 11's contango flag can change state; line 9 and F-a are latched with no revert.
2. **COT #21 (as-of Mon 12/21): normally Wed 12/23 15:30 ET** (holiday schedule not read), `cot_grade.py --expect 2026-12-21`; a fall of 25,307 or more in shorts from #20 = joint NO-VERDICT.
3. **WPSR week 12/18, Wed 12/23 10:30 ET:** BRT-34's last print (distillate vs 95,000 kb). Combo rows review 12/23.
4. **Basra:** any company, SOMO or ministry word on terminal crude loading AFTER the 12/22 hits, and on the ship-to-ship suspension (length, reopening). A stated crude stop of 24 hours or more is tested against BG-02 first. Search relays of the Iraqi News Agency and the company's Facebook statement (hathalyoum.net, iraq.shafaqna.com, shafaq.com): that is where the 12/20 denial was, and the 12/21 searches missed it.
5. **Red Sea and Saudi sites:** BRT-32 (Yanbu halt) window ends Thu 12/31: **a second dated search on or near 12/31**, logged in `thesis/prediction_notes/BRT-32.md` (WQ-952 A; first search 12/22); a Saudi statement on pumping station No. 5; LILAC (afloat) only if cargo shown aboard.
6. **Before Mon 12/28: ICE BZG27 last-trade check** at ICE's page (vendor 12/30; the before-New-Year's rule also gives 12/30, from memory). **12/30: pin switches to BZH27** (PROME re-pins the dashboard, DOCKET 1461); line 11 becomes BZH27−BZK27.
7. **Gulf of Oman:** Khor Fakkan was hit 12/22 (two ships, no halt found); a stated loading halt there or at Fujairah would change the view (12/22 note §5).
8. **Ghawar, after the end:** watch only for an operator statement with a volume, a force majeure, or a new strike report. MOMR about 14 January 2027 (December figures).
9. **Thursday routine follow-up (carried):** its handling of a timeout, a 429 or an UNCLEAR row is still untested. The Monday routine's rate-limit stop on BZG27 (12/21) is one more case.
10. **REGISTRY, three rows left:** DIESEL-CRACK (needs a decision), EU-STORAGE (one GIE read), TANKER-LIVENESS (graded only with a live candidate).
11. **boot.py findings (pre-existing):** STANDING STATE rows to re-read and re-stamp (not a bare stamp); ledger staleness on TRADE, USO observations, INCIDENTS, LESSONS_INDEX; the pending-receipts USO expiry rows (no expiry nagging; audit queue).
12. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's; TRADE line 43; CHANGELOG order; USO short-interest row (10/26) ungraded; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
13. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month (it printed "contract: UNKNOWN" for BZ months 12/21); remove the six unused account connectors from the Thursday routine (offered 12/15, not answered).
14. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves.

## OPEN THREADS / WATCHES
- 🔴 Iraq supply: Trident 9 and Ophelia 1 hit 12/22; ship-to-ship area reported suspended (unnamed sources); terminal crude loading 12/22 UNKNOWN; the company denied a 12/20 halt.
- 🔴 Iran / Gulf shipping: Hormuz hits continue; Sohar 12/21 and Khor Fakkan 12/22 are outside the Strait. Hormuz 7-day transits 9.6 a day (floor). FALCON and HAWK grade.
- 🔴 Red Sea / Saudi: confirmed Saudi hits are power, gas, LPG and a berth, none on crude loading. LILAC afloat, unattributed.
- 🟡 Curve: Feb−Apr +4.83 on the 12/22 window (+3.84 on 12/21); F-a CROSSED 12/11 stands. The +4.61 veto base is a daily close, a different basis.
- 🟡 Saudi supply: Ghawar episode ENDED 12/19 (last elevated 12/16); cause and crude effect UNKNOWN.
- 🟠 Buffers: SPR 263.108M (week 12/11). Distillate 113.340M.
- 🟡 Positioning: shorts 143,632 (COT #20), NOT-SPENT, 14th.
- Site limits: one ordinary logged request per session to a stopped site, never CME. 12/22 14:34 ET, one try each: oil.gov.iq and boc.oil.gov.iq (security-check page), somooil.gov.iq (403), ina.iq (403, challenge); WebFetch 403 at brecorder.com. Quartr is never called.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox and WALTER lane: clear (8 in: 3 top-level, 5 WALTER; 8 logged, 8 filed). Outbox: clear. Sent 12/22: FALCON, HAWK, TERRY, PROME memo.

## WORKBOOK HEALTH
- STATUS and NEXUS sizes: `PROME/tools/measure.py` (under the 32,550 B cap).
