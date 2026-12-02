# BRENT SCRATCH — December 2 morning (PROME wake D:L1348, prome-99, desktop; session brent-2026-12-02-f3a3f5cb; Claude Code, Opus 5.5; boot 09:52 EST; times from `date`)

## CHANGES SINCE LAST SESSION (12/01 night-4 wake, 21:5x EST)
- IRGC claim grew from three to four tankers mined in 24 hours (CBS 05:46 ET, Reuters 12/02): no hull named, no UKMTO or CENTCOM confirmation (FALCON grades). UKMTO tally 17 tankers struck since 11/1 (via CBS).
- Brent February up again: BZG27 96.19 at 09:45 ET, 96.21 at 10:19 (vendor, not settles), about +1.4 on the 12/01 settle 94.79. Vendor `BZ=F` still prices March (93.4).
- WPSR week 11/27 released 10:30 ET 12/02 (own capture); tape reaction muted (BZG27 95.83–95.98, 10:30–10:32 vendor).

## WHAT I DID THIS SESSION
- Boot rc 2, known classes only (BRT-31 due today, now resolved; USO expiry rows, Will manages expiries; USO ledger stale). Pull refused on other desks' dirty files (PROME, WALTER); origin had nothing newer.
- **WPSR week 11/27 graded** → `research/2026-12-02_eia-wk1127/NOTE.md`: Cushing 25.023M (−0.590M); crude +3.288M to 422.194M; runs 97.8% (line 3 stays crossed); **SPR 270.458M (−3.007M), lowest weekly level since the series began (only 8/20/1982 270.455M lower or equal)**; distillate 106.809M; crude exports 3.722 mb/d. No line crossed or un-crossed. **BRT-31 RESOLVED NO-VERDICT** at window end (week eight +0.9189%, price counter 2 of 3, no contamination). BRT-34 fourth print, 11,809 above the line.
- **SPR end date found:** DOE (energy.gov 9/29) says exchange deliveries are scheduled November and December 2026: the ~0.4 mb/d draw ends about end-December [schedule VERIFIED; award volumes not read]. SCRATCH item 3 of 12/01 closed.
- **Ghawar 12/02 daytime passes:** Uthmaniyah 602.7 MW, Ghawar 1,190.8 MW (09:30Z NOAA-20), among the 2–3 hottest of 9,473 daytime passes since 2012; second pull reproduced. Not part of the night rule. No Aramco, SPA, ministry or SABIC statement (Aramco newsroom and ministry site not reached) → `research/2026-12-02_ghawar-day5/NOTE.md`.
- **WQ-781 A ENCODED** (ahead of 12/04): TRACKER standing rules, DXY contract-and-roll paragraph; DXZ26 last trade Mon 12/14 10:16 ET VERIFIED at ICE; `DXH27.NYB` from 12/14; both read 12/07; matched months only.
- **DAEDALUS sweep #4 answered:** COT-35B Leg B rounding ALREADY-DEFINED in `cot_grade.py` (exact compare), not in the letter; wording proposed to PROME (packet in DAEDALUS inbox). Gate text not edited.
- Five combo rows reviewed (none met; next review 12/09); WALTER 007, 013, 014 logged. TERRY packet (expect NO CARD to hold). STATUS rotated (2,603 B, crc32 936f3032); standing rows re-stamped against the grade; THESIS update line; CHANGELOG; NEXUS rows.
- **Not done, by choice:** the continuous-ticker re-key (registered 12/04, not a clean same-day change); the 14:28–14:30 settle-window read (session closes before it; F-a stays NOT MEASURABLE on the pin).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Wed 12/02 after about 21:30 ET: FIRMS Ghawar night 5** with `research/2026-12-01_ghawar-night4/night4.py` copied to a new dated folder (do not run it in place: it overwrites that folder's manifest): `python3 -I night4.py <RAW_DIR> 2026-12-01 3`. Rule: ≥100 MW and ≥10× the 60-night median (Uthmaniyah about 11 MW). Episode over only on two consecutive clear non-elevated nights. Then Aramco newsroom (timed out twice 12/02), SPA, Energy Ministry, SABIC force majeure.
2. **Fri 12/04: Brent continuous-ticker re-key** (DOCKET D:L1359): print the pinned contract beside every `BZ=F` reading in `thresholds.py` and `instrument_check.py`, grade on the pin, re-key the six `yf:BZ=F` MKT-BZ-F rows and THESIS-BRENT; no level moves; PROME verifies at the diff. 12/02 gap: BZ=F (March) 93.38 vs pin BZG27 96.07, 2.69 apart. **69th JMMC row** retry (opec.org 403 12/01). **After 15:30 ET: COT #17** (as-of 12/01): a fall of 16,904 or more = joint NO-VERDICT; `cot_grade.py --expect 2026-12-01`; cross-check the CFTC API. Baker Hughes prints (record only).
3. **Next settle-window read 14:28–14:30 ET on any live session day:** F-a on BZG27−BZJ27 is NOT MEASURABLE until a valid window read (April thin).
4. **Mon 12/07: DXY** — record BOTH `DXZ26.NYB` and `DXH27.NYB` at the same minute (WQ-781 rule in TRACKER); four-week rule met if DXZ26 above 104.405. **Mon 12/14: DXZ26 last trade 10:16 ET; column reads DXH27.**
5. **Wed 12/09: WPSR week 12/04** (BRT-34 fifth print; SPR below 270.455M would be a series low). Combo reviews 12/09 (gulf-flow-basis, diesel-buffer, us-fuel-policy, paper-physical-gap, gulf-access-cost); yanbu-bypass 12/08. Prune EU GAS STORAGE row 12/08; prune the 11/25 WPSR row from 12/03.
6. **Daily:** Yanbu loadings (BRT-32); Ras Tanura loading state (unverified both ways); Jazan restart; El Segundo run-state.
7. **Audit queue (12/01 key-file audit, evidence in `research/2026-12-01_key-file-audit/`):** (a) INCIDENTS status at primary: RF-009, RF-039, RF-014, RF-013, RF-008. (b) `pending_receipts.py` reads TRADE's frozen table: point it at live rows. (c) Three broad HY OAS REGISTRY rows are LIQUID's: propose retirement. (d) TRADE line 43 sold-VLO context. (e) CHANGELOG 11/12 and 11/18 entries out of order. (f) USO short-interest row (10/26) ungraded. (g) REGISTRY `last_verified` stale on 29 of 30 live rows. (h) 'Last real data refresh' headers for INCIDENTS and REGISTRY. (i) REFERENCE_TABLES pointers.
8. **When PROME encodes the COT-35B Leg B wording** (DAEDALUS sweep #4): mirror the same sentence into REGISTRY row `COT-FUEL-35B`.
9. **Optional drafts, Will's call (nothing registers without Will):** (1) Path-B successor to BRT-31 (now closed NO-VERDICT; read the base weeks' path first — the lesson of BRT-31); (2) F-a re-specified on M1−M2 with a base-rate build; (3) BRT-07's three definitions with the reopening instrument named.
10. **Carried, undated:** Kirishi 8/30 KINEF row owed on a primary; TSA from 11/13; USO observations (last real data 10/19); TANKER-LIVENESS first live check.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar heat elevated nights 1–4 and extreme on the 12/02 daytime passes; cause and crude effect UNKNOWN; no operator statement. Tells: an operator statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (vendor 10:22 ET 96.07 − 86.61 = 9.46); M1−M3 past the +4.61 event base on a daily-close comparison.
- 🔴 Iran: IRGC four-tanker mine claim CLAIM only; HAWK and FALCON grade; BRENT reads price and flow.
- 🟠 Buffers: SPR 270.458M, at the series floor, drawing ~3M a week until about end-December; OPEC+ lever parked to 6 June 2027; spare 0.01–0.45 mb/d.
- 🟠 Diesel: US distillate 106.809M and building; non-US buffer signs title-only (combo:diesel-buffer).
- 🟡 Unscored forward views unchanged: 12/01 price view 45/35/20 (THESIS); Ghawar duration 20/55/25 (night-4 note).

## POSITION DECISIONS PENDING
- None from BRENT; nothing armed (BG-02 unmet, WQ-192 stands). TERRY packet 12/02 sent; TERRY's 12/01 answer was NO CARD (4c0762a77a). Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox: clear (6 consumed this session: PROME WQ-781 ruling, DAEDALUS sweep #4, WALTER 007, 013, 014, 017; all logged in `board_log.tsv` and moved).
- Outbox: none. Sent direct: DAEDALUS reply packet; TERRY packet; PROME memo.
