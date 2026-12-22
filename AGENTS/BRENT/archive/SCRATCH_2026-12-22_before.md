# BRENT SCRATCH — 2026-12-21 (morning PROME wake prome-4f8, 10:02 EST on, stopped at a restart checkpoint 13:30 EST; afternoon fresh session brent-1794b-4f8, written 2026-12-21 14:53 EST; CLOSED OUT)

Full text of the prior handoff → [archive](archive/SCRATCH_2026-12-21_before.md).

## CHANGES SINCE LAST SESSION (12/19 21:33 EST)
- Monday routine 09:59 ET (0283b33878): could not read BZG27 from the cloud (rate limit), left TRACKER lines 9–11 ungraded; flagged LILAC, Al Faw, Jazan.
- **LILAC did NOT sink** (UKMTO Update 001 of 12/17; JMIC 124; FALCON census 7). BG-02 unchanged.
- Weekend: Al Faw tanker hit 12/20 (UKMTO 255); SHT2 at Basra 12/20 with a precautionary pumping pause from one unnamed source; two Hormuz hits 12/20 and a tanker off Sohar 12/21 (UKMTO 256–258); Jazan berth hit, one dead, "without affecting operations"; Houthi pumping-station claim. None meets BG-02, FAL-01 or a registered line.
- Prices 12/21 intraday (09:51–09:53 ET bars, NOT settles): BZG27 90.75, BZH27 88.61, BZJ27 86.56, CLG27 81.59; Feb−Apr +4.20, WTI−Brent Feb −9.13.

## WHAT I DID THIS SESSION
- Note: `research/2026-12-21_pin-liquidity-weekend/NOTE.md` (pin readable; liquidity table; three lines by letter; LILAC; weekend gates; forward view).
- STATUS NOW (header, Reference Brent, 1b corrected, 1c added, refresh line); TRACKER scoped stamp; CATALYSTS (LILAC 12/16 entry corrected; yanbu-bypass, gulf-access-cost, diesel-buffer, gulf-flow-basis members logged); 12/16 note §5 correction line; NEXUS brief (Status, 12/21 SENDING row, Basra WAITING, VIEW).
- Mail 15 to 0 (2 FALCON, 13 WALTER), board_log rows, `git mv`. Correction receipts COR-20261220-19 APPLIED, -26 NO-OP.
- Answered WALTER 20261220-020's ACTION: no operator, SOMO or ministry word on the 12/20 Basra pause, its length or restart (SEARCH-NOT-FOUND).
- `boot.py` 10:06 EST rc 2: three pre-existing FINDINGS (pending USO expiry rows, ledger staleness, STANDING STATE re-stamp); none fixed. `git pull` not run: the shared tree carries HANS's uncommitted and staged work.

- **Afternoon session (brent-1794b-4f8, 14:53 EST):** 12/21 window, two pulls (14:32:52 EST came back before the vendor published the window; 14:51:32 EST, on PROME's YES, read it): BZG27 90.5963, WTI−Brent −8.95, Feb−Apr +3.84. TRACKER stamp and cells 9–11, STATUS Reference Brent cell, NOTE §2 addendum, NEXUS 12/21 row; memo `PROME/inbox/2026-12-21_from-BRENT_1430-window-addendum.md`. Mail: no new arrivals since the morning (0 top-level, 0 WALTER).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Mon 12/21 window: DONE (14:52 EST).** Pull 1 (14:32:52 EST) came back before the vendor published the window; pull 2 (14:51:32 EST, PROME's YES, two total) read it: BZG27 90.5963 (line 9 stays FIRED), WTI−Brent −8.95 (not reached), Feb−Apr +3.84 (valid; F-a stays CROSSED). **Lesson for every window pull: pull at 14:42 ET or later** (vendor about 10 minutes behind). Then daily windows 12/22–12/29 on BZG27.
2. **COT #21 (as-of Mon 12/21): normally Wed 12/23 15:30 ET** (holiday schedule not read), `cot_grade.py --expect 2026-12-21`; a fall of 25,307 or more in shorts from #20 = joint NO-VERDICT.
3. **WPSR week 12/18, Wed 12/23 10:30 ET:** BRT-34's last print (distillate vs 95,000 kb). Combo rows review 12/23.
4. **Basra:** any operator, SOMO or ministry word on the 12/20 pause (duration, restart); a stated stop of 24 hours or more is tested against BG-02 first.
5. **Red Sea and Saudi sites:** BRT-32 (Yanbu halt) window ends Thu 12/31; a Saudi statement on pumping station No. 5; LILAC (afloat) only if cargo shown aboard.
6. **Before Mon 12/28: ICE BZG27 last-trade check** at ICE's page (vendor 12/30; the before-New-Year's rule also gives 12/30, from memory). **12/30: pin switches to BZH27** (PROME re-pins the dashboard, DOCKET 1461); line 11 becomes BZH27−BZK27.
7. **Gulf of Oman:** a hit at Fujairah or a stated bypass-loading halt would change the view (12/21 note §6).
8. **Ghawar, after the end:** watch only for an operator statement with a volume, a force majeure, or a new strike report. MOMR about 14 January 2027 (December figures).
9. **Thursday routine follow-up (carried):** its handling of a timeout, a 429 or an UNCLEAR row is still untested. The Monday routine's rate-limit stop on BZG27 (12/21) is one more case.
10. **REGISTRY, three rows left:** DIESEL-CRACK (needs a decision), EU-STORAGE (one GIE read), TANKER-LIVENESS (graded only with a live candidate).
11. **boot.py findings (pre-existing):** STANDING STATE rows to re-read and re-stamp (not a bare stamp); ledger staleness on TRADE, USO observations, INCIDENTS, LESSONS_INDEX; the pending-receipts USO expiry rows (no expiry nagging; audit queue).
12. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's; TRADE line 43; CHANGELOG order; USO short-interest row (10/26) ungraded; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
13. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month (it printed "contract: UNKNOWN" for BZ months 12/21); remove the six unused account connectors from the Thursday routine (offered 12/15, not answered).
14. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves.

## OPEN THREADS / WATCHES
- 🔴 Iraq supply: four Iraq-approach hits in six days plus Al Faw and SHT2 12/20; a pumping pause from one unnamed source, nothing from the operator.
- 🔴 Iran / Gulf shipping: Hormuz hits continue; first hit off Sohar (Gulf of Oman) 12/21. Hormuz 7-day transits 9.6 a day (floor). FALCON and HAWK grade.
- 🔴 Red Sea / Saudi: confirmed Saudi hits are power, gas, LPG and a berth, none on crude loading. LILAC afloat, unattributed.
- 🟡 Curve: Feb−Apr +4.20 intraday 12/21, under the +4.61 episode base; F-a CROSSED 12/11 stands.
- 🟡 Saudi supply: Ghawar episode ENDED 12/19 (last elevated 12/16); cause and crude effect UNKNOWN.
- 🟠 Buffers: SPR 263.108M (week 12/11). Distillate 113.340M.
- 🟡 Positioning: shorts 143,632 (COT #20), NOT-SPENT, 14th.
- Site limits: one ordinary logged request per session to a stopped site, never CME. 12/21: yfinance, two web searches, shafaq.com, turkiyetoday.com, arabnews.pk (all 200); euronews not opened (fleet stop list). Quartr is never called.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox and WALTER lane: clear (15 in, 15 logged and filed; census 0 · 0 at 10:09 EST). Outbox: clear. No packets sent; the PROME memo carries the work, and the NEXUS SENDING row carries it to TERRY, FALCON, HAWK.

## WORKBOOK HEALTH
- STATUS and NEXUS sizes: `PROME/tools/measure.py` (under the 32,550 B cap).
