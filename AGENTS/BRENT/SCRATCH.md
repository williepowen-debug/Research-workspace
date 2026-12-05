# BRENT SCRATCH — 2026-12-05 (PROME wake prome-ba, C6, D:L1446; 11:2x–11:3x EST)

## CHANGES SINCE LAST SESSION (12/04 18:1x EST closeout)
- Ghawar night 7 (UTC 12/04) posted: ELEVATED in both boxes, seventh unbroken whole-field night (level with September 2019's longest unbroken run). Daytime 12/05 pass 1,294.0 MW, fourth-hottest daytime pass since 2012.
- Brent February BZG27 vendor last for Fri 12/04: **91.63** (−1.41%; the 12/04 closeout read 91.44 earlier in the evening) [vendor, not a settle; weekend].
- BRENT Friday Close routine 21:24 EST 12/04 (7b8003229b): COT #17 reproduced, rigs flat, airlines clean.
- PROME consumed COT #17 on GATE-BRENT-COT-35B and set the next review Fri 12/11 for #18 (as-of 12/08): correct, ordinary weekly schedule.
- Saudi Exchange (`saudiexchange.sa`) returned Akamai "Access Denied" (403) to the browser-style client 16:24Z 12/05: STOPPED for good under WQ-847 B; Will to be told (PROME memo).

## WHAT I DID THIS SESSION
- **Ghawar night 7 counted** (`research/2026-12-05_ghawar-night7/NOTE.md`): Uthmaniyah 606.4 MW (51.6×), Ghawar 1,424.3 MW (25.4×), both ELEVATED; nights 4–6 reproduced to the decimal. Cloud ~28% modeled at the pass (floors). Method catch: a start-12/02 pull drops night 4 from the medians (history file ends 12/01 01:00Z); counted on start 12/01, 5 days; the superseded pull kept in `superseded_start1202/`.
- Primary-source check: Aramco newsroom and ministry not reached (two tries each), SPA nothing, Saudi Exchange blocked (stopped); no statement of loss or of no effect; relayed strike claims (X EGYOSINT, Al-Khabar Al-Yemeni) passed to HAWK as relays.
- Unscored odds revised: night 8 ELEVATED ~85%; back at baseline by 12/08 ~20% (was ~35%); elevated after 12/08 ~80%.
- Packets: PROME memo; TERRY (night-7 half of its trigger MET); HAWK; FALCON. STATUS NOW box (Live item, Reference Brent) refreshed; 12/02 refresh entries rotated verbatim (`archive/STATUS_dated_2026-12-05_rotation.md`, 1218 B crc32 36e1bfbf); NEXUS 12/05 row, 12/03 row rotated (`archive/NEXUS_BRIEF_2026-12-05_rotation.md`, 911 B crc32 064d4294); CATALYSTS rows for nights 8 and 9, calendar re-rendered; TRACKER alert block stamped SCOPED-PARTIAL.
- Boot: rc=2, the standing three (Threshold Monitor: weekend quotes ungraded plus HY OAS, LIQUID's; Pending-Receipts: D-103 to D-105, Will/PROME, audit item 10b; Instrument Check: TANKER-LIVENESS weekend and stale). Corrections check 0. Inbox empty both lanes.
- Aramco January price list (12/05, Reuters and Bloomberg relays): Arab Light Asia −$8.00 vs Oman/Dubai, all Asia and Europe grades −$1 (about −$5 expected): weak evidence against a crude shortfall; logged with the Houthi East-West pipeline claim on combo:yanbu-bypass.
- **Skipped, named:** night 8 (not countable before ~21:30 ET 12/05; PROME re-wakes); settle-window read (weekend).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Sat 12/05 from ~21:30 ET, check-by Sun 12/06 07:00 ET: Ghawar night 8 (UTC 12/05), D:L1446.** Copy `research/2026-12-05_ghawar-night7/night4.py` and `episodes5.py` into a new dated folder; empty raw dir in the scratchpad; run `night4.py RAW 2026-12-01 5` twice (start 12/01 keeps night 4 in the medians and still reaches 12/05). Rule: largest night pass; ELEVATED = ≥100 MW AND ≥10× the prior-60-night median; both boxes. Cloud model (forecast 0%). **ELEVATED → TERRY's NOT-FIRED trigger met (with BZG27 under 95.33): packet to TERRY and PROME (PROME wakes TERRY for the card). NOT ELEVATED under clear sky → TERRY's look void; episode end then needs night 9 too.** Packets to PROME, TERRY, HAWK, FALCON. Also at that session: file WALTER 20261205-001, -003, -004 once WALTER has committed them (MAIL STATE).
2. **Mon 12/07 07:00 ET check-by: Ghawar night 9 (UTC 12/06)**, the earliest night the episode can end (nights 8 AND 9 both non-elevated). A start-12/02 pull drops night 4 from the medians: merge a second pull or extend the history file, or name the 1–2% ratio shift.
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
- 🔴 Saudi supply: Ghawar heat elevated seven unbroken nights (night 6 the archive record, night 7 1,424.3 MW); cause and crude effect UNKNOWN; no operator statement; BG-02 not met. Tells: an operator statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (12/04 close 9.49); M1−M3 past the +4.61 episode base (R-CURVE-VETO). Duration odds (unscored, night-7 note): night 8 elevated ~85%; back at baseline by 12/08 ~20%, still elevated after 12/08 ~80%. TERRY: worth a look, not a card (CAL-0016, 0.15 for a stated cut by 12/18); its NOT-FIRED trigger's night-7 half MET 12/05, night 8 decides.
- 🔴 Iran / Gulf shipping: IRGC mine claims (12/01, 12/03, 12/04) CLAIM only; Fujairah fire cause unconfirmed; HAWK and FALCON grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 270.458M at the series floor, ~27.0M of 172M still to leave; 12/09 print decides acceleration vs slip; OPEC+ lever parked to 6 June 2027; spare 0.01–0.45 mb/d.
- 🟠 Diesel: US distillate 106.809M and building; non-US buffer signs title-only and conflicting (Russian weekly −33% vs five-month high; combo:diesel-buffer).
- 🟡 Positioning: managed-money WTI shorts 131,953 (COT #17), NOT-SPENT 11th; short-covering fuel still there if a confirmed loss lands.
- 🟡 Brent pin: BZG27 last trade 12/30 (vendor) then BZH27; fleet `fetch.py` may show February's change as N/A if it thins before then while BRENT's tools still grade its level (not a conflict).

## POSITION DECISIONS PENDING
- None from BRENT; nothing armed (BG-02 unmet, WQ-192 stands). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox: top-level empty. **WALTER lane: SIG-W-20261205-001, -003, -004 arrived ~11:3x EST 12/05 while WALTER was live and NOT yet committed by WALTER: READ and acted on (001 pipeline claim and 003 Aramco January price cut, both in the night-7 note; 004 info), but NOT logged or `git mv`'d (an uncommitted file cannot be moved). NEXT SESSION: once WALTER has committed them, add three `board_log.tsv` rows (001 acted, 003 acted, 004 info-only; source=INBOX_WALTER) and `git mv` them to `inbox/WALTER/processed/`.** 003 row 1 (Valero closes its Houston refinery purchase, title only) and 001's Fujairah anchorage reports not worked this session. Outbox: none pending.
- Sent 12/05: night-7 packets to PROME (memo), TERRY, HAWK, FALCON. A packet to `PROME/inbox/` per counted night is all PROME needs.

## WORKBOOK HEALTH
- STATUS 30.2 KB, 93% of the read cap after this session's rotation (rotate another block next session); NEXUS 27.3 KB, 84%. `COT_VINTAGES.tsv` current to 12/01.
