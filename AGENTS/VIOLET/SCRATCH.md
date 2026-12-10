# VIOLET — session handoff

**As of:** December 9, 2026 (Wednesday), 16:5x ET (from `date` 16:43 at start of closeout). Desk-launched by Will (desktop, Claude Code, Opus 5.5, explicit reads under WQ-822 A). PROME packet `inbox/processed/2026-12-09_from-PROME_owed-today-and-this-week.md` (items 1-5 done; memo to PROME).
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-429 to 432. Day record `research/2026-12-09_fomc-10q-day/CATCHUP.md`.

## CHANGES SINCE (12/07 10:23 ET → 12/09 12:37 ET)

- Cboe History 12/07 23.26 (9D/VIX 1.0911), 12/08 21.83 (1.0705): RISING_VOL; front over 1.05 on two closes. Cboe revised four earlier VIX closes down 0.05-0.18 (KB-VIO-429).
- HY 363 [12/07], 360 [12/08]. Riyadh Kingdom Tower hit; Qatar LNG carrier Umm Slal hit; OVX/VIX 1.77 CALM. PwC-resignation claim unsupported (X posts only); NYT Megaspeed/MSS report.
- PROME compiled one fleet stop list (`PROME/registry/SITE_STOPS.md`, 12:05 ET 12/09).

## WHAT I DID

- Boot, backfill (12/07, 12/08 SETTLE), inbox 5 drained, COR-20261207-05 APPLIED.
- FOMC: VIX 21.38 → 22.80 high → 21.08 TICK (−3.4%); FOMC premium out late, 10-Q and CPI premium in (KB-VIO-431).
- Skew series (25-delta RR) at 12:58, 13:58, 14:10, close for NVDA/QQQ/SPY; two packets to QUBE. NVDA 12/11 RR 8.3 → 10.8.
- ⛔ investing.com contacted twice (12:38, 12:41) after its 12/08 fleet stop: stop file written. cftc.gov: guard added to cftc_cot.py, stop file written (KB-VIO-432, MAINTENANCE 12/09).
- Cheap-tail 12/04, 12/07, 12/08 regraded `--as-of` (DORMANT 2/4). Charter line 118 fixed on Will's "yes" 15:53 ET. TRADE.md reference line refreshed. MOVE 12/09 88.88 yfinance only.
- 10-Q accepted 16:41:29 ET (8-K 5.02 at 16:39:34). After hours 123.00-135.67, 134.00 at 16:43; **134.76 (+1.35%) at 17:31**. Content (WALTER 20261209-008, KB-VIO-433): material weaknesses, no restatement; VULCAN owns.
- 17:35 ET: both Will-facing pages refreshed post-FOMC and post-10-Q (cheat-sheet seq 23, operating picture seq 24 + fix seq 25); `claude:search` meta added (server now requires it). STATUS and NEXUS synced to the 10-Q content and the 35% view (9f33decb6a, 9c570d779d); memory files e555b8d5c8.

## NEXT SESSION

1. **Before the 12/10 open:** backfill Cboe History 12/09 (TICK 21.08); read each file's last row.
2. **12/10 open (read at 10:20 for 10:00-10:05 trades; quotes lag about 15 min):** NVDA 12/11 and 12/18 straddles and `skew.py` (same script) vs ±7.20% and RR 10.8. CPI 08:30 shares the session. QQQ and SPY same.
3. **12/10 close on History: grade VIO-PRED-12** (under 20.00; made at 40%; my unscored view about 35%) by GRADE.md §6 (D:L1463). Re-read History at grade time (KB-VIO-429).
4. **12/11:** grade VIO-PRED-13 (D:L1464). Funding lapse 00:00 12/12.
5. Second MOVE source and CFTC replacement: name candidates to PROME; check the stop list first.
6. 12/16 SOQ + VIO-PRED-11 + L441; coiled-spring window 12/16-12/22; Will's three studies; tool defect queue item 6.

## CARRY-FORWARD

- ⛔ Read `PROME/registry/SITE_STOPS.md` before any script's first fetch of the day; a desk's own stop guard does not know other desks' stops.
- Vendor quotes lag about 15 minutes: a 14:13 pull showed 13:58 quotes. Background `sleep` ended early twice today (14:13 instead of 14:20; 16:11 instead of 16:22): stamp every pull with `date`, never with the planned time.
- Option IVs: solve from mids on the parity forward (`skew.py`); the vendor IV field mixes stale option quotes with live spot.
- Pages: if Cboe History 12/09 differs materially from the 21.08 TICK on the pages, correct both pages (edit_version, then the repo source).
- MOVE: yfinance only (UNCORROBORATED). CFE quotes endpoint: read monthly contracts only.
- `workbook/KB.tsv` mixed line endings: append in binary with CRLF; DerivedFrom separator is a comma.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-12 40%, VIO-PRED-13 25%, VIO-PRED-11 frozen 50% (my view about 5%). Unscored: -12 about 35% (was 30% at the close; NVDA +1.35% after hours at 17:31 on a no-restatement 10-Q, KB-VIO-433), -13 about 20%. 12/10 branches: 10-Q read flat and CPI at the centre, VIX 19.5-21 (about 55%); weak 10-Q read or core CPI 0.4, VIX 23-25 (about 25%); between (about 20%).
