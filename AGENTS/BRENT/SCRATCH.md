# BRENT SCRATCH — 2026-12-04 (closeout 18:1x EST, Will's word)

## CHANGES SINCE LAST SESSION (12/03 10:5x EST)
- Ghawar night 6 (UTC 12/03) posted: ELEVATED in both boxes and the **whole-Ghawar archive record** (1,991.0 MW, 35.5×); night 5's dip was at least partly cloud. Still no Aramco, SPA or ministry statement.
- Brent February fell two more sessions: BZG27 vendor daily close 92.94 (12/03) → **91.44 (12/04)**, from 95.33 on 12/02; February−March +2.84; Brent−WTI February 9.49 (CLG27 81.95) [vendor, not settles]. US payrolls missed 12/04 (WALTER 010, titles).
- Gulf shipping titles 12/04: tanker engine-room fire ~9 NM east of Fujairah, crew injured, cause unconfirmed; "four vessels hit in 96 hours" (title only). The 12/01 IRGC mine claim still has no neutral record (FALCON, IMO, NAVAREA IX).
- PROME changed fleet `fetch.py` (f366c2c985) to withhold the day-change on a roll mismatch; the vendor's `BZ=F` carried March at 11:17 ET and February from about 14:31 ET.

## WHAT I DID THIS SESSION
- **Ghawar night 6 counted** (`research/2026-12-04_ghawar-night6/NOTE.md`): Uthmaniyah 765.4 MW (65.1×), Ghawar 1,991.0 MW (35.5×); HAWK's own pull matched to the decimal. Packets to PROME, FALCON, TERRY (with WQ-696 handoff), HAWK; commits 252610c7e2, 762ceda5aa.
- **D:L1359 Brent re-key done** (3694751b50): `scripts/brent_pin.py` is the one schedule; `thresholds.py` and `instrument_check.py` grade on the pinned named month and fail closed (no BZ=F fallback); six MKT-BZ-F rows and THESIS-BRENT re-keyed to `BZ.PIN`; acceptance A1–A8 written first, all MET; two mutants caught. PROME verified at the diff.
- **COT #17 graded live 15:29 EST**: JOINT NOT-SPENT, 11th (shorts 131,953, −3,276; 13,627 above the floor; OI share 7.1322%). Three raw pulls identical; CFTC API still 11/24 at 15:29. Friday routine reproduced it.
- **Baker Hughes 12/04 recorded** (record only): 607 total / 470 oil flat, Permian 278 (+1), Canada 237 (+8). Primary 403, no evasion. `research/2026-12-04_friday-close/NOTE.md`.
- **69th JMMC re-try graded NOT MEASURABLE at primary**: opec.org ids 624–631 hold no JMMC release (629/630 OPEC-EU dialogue, 631 IEA-IEF-OPEC workshop); press list 403, stopped.
- **12/05 unscored price view resolved on the give-back branch (35%)**: quadratic 0.665; the pre-revision 45/35/20 would have scored 0.465 (THESIS 12/04 update, CHANGELOG).
- Inbox: FALCON (Ghawar consumed, Yanbu method), WALTER 009, 010 logged and moved; members on combo rows yanbu-bypass, diesel-buffer, gulf-access-cost.
- Closeout: STATUS NOW box refreshed; 7 standing rows re-read and re-stamped 12/04; 12/03 morning block rotated verbatim (`archive/STATUS_dated_2026-12-04_rotation.md`, 827 B crc32 19ba6ca4); NEXUS 12/04 row, two old rows rotated (`archive/NEXUS_BRIEF_2026-12-04_rotation.md`, 1238 B crc32 881cc8bc); TRACKER alert block stamped SCOPED-PARTIAL.
- **Skipped, named:** the 14:28–14:30 ET settle-window read (no window read today, F-a stays NOT MEASURABLE); Socrata re-check of COT #17 (lagging at 15:29).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Fri 12/04 from ~21:30 ET, check-by Sat 12/05 07:00 ET: Ghawar night 7 (UTC 12/04), D:L1446.** Copy `research/2026-12-04_ghawar-night6/night4.py` and `episodes5.py` into a new dated folder (never run in place: it overwrites the manifest); raw dir new and empty in the scratchpad. Rule: largest night pass; ELEVATED = ≥100 MW AND ≥10× the prior-60-night median; both boxes; two consecutive non-elevated nights end the episode. Add the Open-Meteo cloud model (readings under cloud are floors). Deliver a packet to `PROME/inbox/` (the only ask), plus TERRY (trigger: nights 7 AND 8 both ELEVATED with Brent February under $95.33) and FALCON/HAWK (night 7 = FALCON's September-2019-class marker).
2. **Sun 12/06 07:00 ET check-by: Ghawar night 8 (UTC 12/05)**, same method and recipients.
3. **Mon 12/07: DXY** — record BOTH `DXZ26.NYB` and `DXH27.NYB` at the same minute (WQ-781 rule in TRACKER); four-week rule met if DXZ26 above 104.405. **Mon 12/14: DXZ26 last trade 10:16 ET; column reads DXH27.** Also Monday: CFTC API re-check of COT #17 (should read 131,953).
4. **Next settle-window read 14:28–14:30 ET on any live session day:** F-a on BZG27−BZJ27 is NOT MEASURABLE until a valid window read (April thin).
5. **Wed 12/09: WPSR week 12/04** (BRT-34 fifth print; SPR below 270.455M would be a series low; **SPR draw size: 4.5M or more = acceleration path, 3.5M or less = slip path**). Combo reviews 12/09 (gulf-flow-basis, diesel-buffer, us-fuel-policy, paper-physical-gap, gulf-access-cost); yanbu-bypass 12/08. Prune EU GAS STORAGE row 12/08; prune the JMMC row from 12/11. **~12/09: FINRA end-November USO short interest** (`shrt202611xx`, 403 on 12/02).
6. **By Thu 12/10: D:L1430 EIA legacy-file retirement (2027-01-13)** — read the modernized-table crosswalk; update `eia_weekly.py` and the Wednesday, Thursday, Monday and Friday routines.
7. **Fri 12/11: COT #18** (as-of 12/08): a fall of 13,628 or more in shorts = joint NO-VERDICT; `cot_grade.py --expect 2026-12-08`; Baker Hughes record only.
8. **Before Mon 12/28: ICE BZG27 last-trade check** — vendor says Wed 12/30, ICE's rule may say Thu 12/31 (one session early switch otherwise; ROLL WINDOW 12/28–1/01 printed by the tools).
9. **Daily:** Yanbu loadings (BRT-32); Ras Tanura loading state (unverified both ways); Jazan restart; El Segundo run-state.
10. **Audit queue (12/01 key-file audit, `research/2026-12-01_key-file-audit/`):** (a) INCIDENTS status at primary: RF-009, RF-039, RF-014, RF-013, RF-008. (b) `pending_receipts.py` reads TRADE's frozen table: point it at live rows (boot FINDING until then). (c) Three broad HY OAS REGISTRY rows are LIQUID's: propose retirement. (d) TRADE line 43 sold-VLO context. (e) CHANGELOG 11/12 and 11/18 entries out of order. (f) USO short-interest row (10/26) ungraded. (g) REGISTRY `last_verified` stale on 29 of 30 live rows. (h) 'Last real data refresh' headers for INCIDENTS and REGISTRY. (i) REFERENCE_TABLES pointers.
11. **When PROME encodes the COT-35B Leg B wording** (DAEDALUS sweep #4): mirror the same sentence into REGISTRY row `COT-FUEL-35B`.
12. **Optional drafts, Will's call (nothing registers without Will):** (1) Path-B successor to BRT-31; (2) F-a re-specified on M1−M2 with a base-rate build; (3) BRT-07's three definitions with the reopening instrument named; (4) a proposal to PROME that fleet `fetch.py` name the Brent month the way `brent_pin.py` does (nothing depends on it now).
13. **Carried, undated:** Kirishi 8/30 KINEF row owed on a primary; TSA from 11/13; USO observations (last real data 10/19); TANKER-LIVENESS first live check.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar heat elevated six unbroken nights (night 6 the archive record); cause and crude effect UNKNOWN; no operator statement; BG-02 not met. Tells: an operator statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (12/04 close 9.49); M1−M3 past the +4.61 episode base (R-CURVE-VETO). Duration odds (unscored, night-6 note): back at baseline by 12/08 ~35%, still elevated after 12/08 ~65%. TERRY: worth a look, not a card (CAL-0016, 0.15 for a stated cut by 12/18).
- 🔴 Iran / Gulf shipping: IRGC mine claims (12/01, 12/03, 12/04) CLAIM only; Fujairah fire cause unconfirmed; HAWK and FALCON grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 270.458M at the series floor, ~27.0M of 172M still to leave; 12/09 print decides acceleration vs slip; OPEC+ lever parked to 6 June 2027; spare 0.01–0.45 mb/d.
- 🟠 Diesel: US distillate 106.809M and building; non-US buffer signs title-only and conflicting (Russian weekly −33% vs five-month high; combo:diesel-buffer).
- 🟡 Positioning: managed-money WTI shorts 131,953 (COT #17), NOT-SPENT 11th; short-covering fuel still there if a confirmed loss lands.
- 🟡 Brent pin: BZG27 last trade 12/30 (vendor) then BZH27; fleet `fetch.py` may show February's change as N/A if it thins before then while BRENT's tools still grade its level (not a conflict).

## POSITION DECISIONS PENDING
- None from BRENT; nothing armed (BG-02 unmet, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox: clear at 15:22 EST 12/04 (FALCON Ghawar/Yanbu packet, WALTER 009, 010 consumed; `board_log.tsv` rows and moved). Outbox: none pending.
- Sent 12/04: night-6 packets to PROME, FALCON, TERRY, HAWK (762ceda5aa). PROME rang 16:5x for nights 7–8: a packet to `PROME/inbox/` per counted night is all it needs.

## WORKBOOK HEALTH
- STATUS 30.1 KB, 92% of the read cap (rotate a block next session); NEXUS 27.3 KB, 84%. `COT_VINTAGES.tsv` current to 12/01.
