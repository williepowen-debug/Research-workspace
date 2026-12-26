# BRENT SCRATCH — 2026-12-24 (PROME wake prome-a29, laptop, 14:10 EST on; written 2026-12-24 14:43 EST)

Full text of the prior handoff → [archive](archive/SCRATCH_2026-12-24_before.md).

## CHANGES SINCE LAST SESSION (12/23 15:31 EST)
- No 12/24 window: ICE Brent settled 13:28 to 13:30 ET and stopped at 14:00 ET. Lines 9 to 11 keep their 12/23 states.
- Basra: GOLDEN EAGLE reported hit 12/24 (unnamed security sources); no stop stated. BG-02 NOT MET.
- The Thursday routine ran and pushed (62941dabdf, on origin, not in this checkout): no new EIA observation.

## WHAT I DID THIS SESSION
- Note `research/2026-12-24_halfday-window-basra/NOTE.md`: hours, the one pull, Basra, spare-capacity answer, forward view.
- WQ-969 A encoded (SCHEDULED_RUNS, RULINGS). Five COMBO WATCH rows and the 3/31 row updated.
- Packets: FALCON, WALTER, PROME memo. None to TERRY (nothing changes the 12/23 one). Mail 12 to 0 (three arrived mid-session).
- `boot.py` 14:10 EST rc 2, five FINDINGS: pre-existing, except the pinned Brent quote was stale on the half day. Not fixed.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Daily windows on BZG27, Mon 12/28 and Tue 12/29 (regular hours, ICE notice read 12/24): one pull at 14:42 ET or later** (`research/2026-12-01_settle-window/window_vwap.py`, bars 14:28 and 14:29). Only line 10 and line 11's contango flag can change state.
2. **COT #22: next listed CFTC release Wed 12/30, 15:30 ET** (none listed for Fri 12/25; as-of date not read, so take `--expect` from the in-row date): `cot_grade.py`. Shorts down 22,195 or more = joint NO-VERDICT. The Friday 12/25 routine should find no new observation.
3. **WPSR week 12/25, Wed 12/30 10:30 ET (schedule page read by the 12/24 Thursday routine, no exception):** read `ir.eia.gov/wpsr/psw01.2.csv`, `psw02.2.csv` and `summary.txt` (follow the redirect; never the retired `table*.csv`), with the v2 API as the cross-check. No BRENT prediction hangs on it.
4. **Basra:** a Basra Oil Company or SOMO statement, any December volume, the ship-to-ship restart, the result of al-Amiri's Tehran visit (his office denies the reported terms), an official word on GOLDEN EAGLE (12/24), and whether Friday 12/25's reported Baghdad convoy led to fighting at Basra or the ports. A stated crude stop of 24 hours or more is tested against BG-02 first. Shafaq (shafaq.com, Arabic and English) answered and carried the ministry; the four official sites are stops.
5. **Red Sea and Saudi sites:** BRT-32 (Yanbu halt) window ends Thu 12/31: **a second dated search on or near 12/31**, logged in `thesis/prediction_notes/BRT-32.md` (WQ-952 A); a Saudi statement on pumping station No. 5; LILAC only if cargo shown aboard.
6. **12/30: February's last trade (ICE page, read 12/23). The pin switches to BZH27 after it** (PROME re-pins the dashboard, DOCKET 1461); line 11 becomes BZH27−BZK27.
7. **Gulf of Oman:** a stated loading halt at Khor Fakkan or Fujairah would change the view.
8. **Ghawar, after the end:** only an operator statement with a volume, a force majeure, or a new strike report. OPEC report about 14 January 2027 (December figures).
9. **Routine follow-up (carried):** Thursday's handling of a timeout, a 429 or an UNCLEAR row is untested. The Wednesday 12/23 run stopped at its first step (`git fetch --unshallow` timed out); the Thursday 12/24 run unshallowed cleanly, so the timeout is one case, not shown to be the clone's size. **TRACKER order:** my 12/24 entry sits under the 12/23 one so it merges beside the routine's; move it above at the next session. **Compare the live Thursday prompt with `audits/2026-12-15_WQ919-eia-sources/after_thursday.txt`** when a session has the scheduler tool (WQ-969, not done 12/24).
10. **REGISTRY, three rows left:** DIESEL-CRACK (needs a decision), EU-STORAGE (one GIE read), TANKER-LIVENESS (graded only with a live candidate).
11. **boot.py findings (pre-existing):** STANDING STATE rows to re-read and re-stamp (not a bare stamp); ledger staleness on TRADE, USO observations, INCIDENTS, LESSONS_INDEX; the pending-receipts USO expiry rows (no expiry nagging; audit queue).
12. **Audit queue** (`research/2026-12-01_key-file-audit/`): INCIDENTS at primary RF-009, -039, -014, -013, -008; `pending_receipts.py` reads TRADE's frozen table; three HY OAS REGISTRY rows are LIQUID's; TRADE line 43; CHANGELOG order; USO short-interest row (10/26) ungraded; 'Last real data refresh' headers; `eia_weekly.py --local` parser gap.
13. **Optional, Will's call:** Path-B successor to BRT-31; F-a on M1−M2 with a base rate; BRT-07's three definitions; fleet `fetch.py` naming the Brent month.
14. **Carried, undated:** Kirishi 8/30 KINEF row on a primary; TSA from 11/13; USO observations (last 10/19); TANKER-LIVENESS first live check; VLCC freight if Sinokor tonnage leaves.

## OPEN THREADS / WATCHES
- 🔴 Iraq supply: hits 12/15, 16, 20, 21, 22, 23, 24 off Basra; exports officially continuing; December volume UNKNOWN; ship-to-ship restart not found.
- 🔴 Iran / Gulf shipping: Hormuz hits continue; Sohar 12/21 and Khor Fakkan 12/22 are outside the Strait. FALCON and HAWK grade.
- 🔴 Red Sea / Saudi: confirmed Saudi hits are power, gas, LPG and a berth, none on crude loading.
- 🟡 Curve: Feb−Apr +4.24 on the 12/23 window; F-a CROSSED 12/11 stands. The +4.61 veto base is a daily close, a different basis.
- 🟡 Saudi supply: Ghawar episode ENDED; cause and crude effect UNKNOWN.
- 🟠 Buffers: SPR 259.447M; distillate 115.001M (building), week 12/18.
- 🟡 Positioning: COT #21 JOINT NOT-SPENT; managed money net long 9,680, from net short 645.
- Site limits: one ordinary logged request per session to a stopped site, never CME. 12/23 14:34 ET, one try each: oil.gov.iq, boc.oil.gov.iq (security check), somooil.gov.iq, ina.iq, seatrade-maritime.com, sabq.org, www.eia.gov (403), alhurra.com (429). ir.eia.gov answers. Quartr is never called. 12/24, one try each: newarab.com refused; arabnews.com and alwafd.news new 403 stops; tass.com and ice.com answered. No mail read.

## POSITION DECISIONS PENDING
- None. Nothing armed (BG-02 NOT MET, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox and WALTER lane: clear (12 in: 4 top-level, 8 WALTER; 12 logged, 12 filed). Outbox: clear. Sent 12/24: FALCON, WALTER, PROME memo.

## WORKBOOK HEALTH
- STATUS and NEXUS sizes: `PROME/tools/measure.py` (under the 32,550 B cap).
