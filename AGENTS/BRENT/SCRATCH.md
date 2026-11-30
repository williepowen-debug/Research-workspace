# BRENT SCRATCH — November 30 00:2x EST CLOSEOUT (session brent-latenight-2026-11-29, on Will's direct word; boot 22:44 EST 11/29; laptop; times from `date`). Covers the late-night delta, the Ghawar FIRMS read and the key-file sweep. The 21:13 session's NEXT SESSION list carries forward, with the additions below.

## CHANGES SINCE LAST SESSION (11/29 21:26 closeout)
- WALTER card 014: IRGC claims a third tanker mined off Umm al-Ghanam (Oman), no hull named, CLAIM-ONLY; 'six sank' at one aggregator only. Not the named-hull trigger.
- Tape 22:35 ET (vendor, thin): BZG27 91.73 (+0.53 vs 21:04, +0.89 vs Fri); BZG27−BZJ27 +5.38; CLG27 − BZG27 −8.96; January ULSD crack $72.27.
- Search summaries: Houthi Saudi claims still unconfirmed (coalition: intercepts only); Kpler Hormuz transits 31% of February pre-war [Reuters relay, unverified]; Reuters frames OPEC+ as 'failed to agree' (Iraq on capacity), consistent with the primary's March 2027 dispute deadline.

## WHAT I DID THIS SESSION
- Boot: STATUS, SCRATCH, newest routine output (friday_2026-11-27, older than the 21:13 reads), `boot.py` rc 2 (same five classes as 21:13: HY OAS 3.770 LIQUID-owned, pending receipts D-103..105 and FROZEN expiry rows, TANKER-LIVENESS dead on a closed equity market, ledger staleness, ledger nudge). No pull needed (origin 0 ahead).
- Corrections check rc 1 → 0: COR-20261130-02 (card 009) receipted NO-OP (the 21:25 row had said no receipt owed; the checker requires one).
- Card 014 consumed (board_log row, git mv). Combo rows gulf-access-cost and gulf-flow-basis extended.
- STATUS late-night block; 11/29 afternoon block rotated (`archive/STATUS_dated_2026-11-29d_rotation.md`, 1230 B, crc32 18096c88). TRACKER stamp. NEXUS_BRIEF untouched (no figure, threshold, send or wait changed; WQ-719 A).

- **Key-file sweep (00:0x–00:3x EST 11/30, on Will's word):** THESIS current assessment re-dated 11/30 with the Ghawar FIRMS and CENTCOM facts (v5.13 unchanged; CHANGELOG entry; 11/10 and 11/4 prior assessments rotated, archive/THESIS_prior-assessment_2026-11-30.md). NEXUS_BRIEF: Status, As-of, Scope (was October 29), Routines (was 11/2) rewritten; late-night SENDING row; Ghawar WAITING row; overdue Baltic row marked NOT RECEIVED; 11/25, 11/24 and 11/20 SENDING rows rotated (archive/NEXUS_BRIEF_2026-11-30_sweep.md, 9,438 B); 88% → 74% of budget. STATUS: 21:13 block and the pre-11/29 refresh-line tail rotated (archive/STATUS_dated_2026-11-30_rotation.md); refresh and throughput lines current; 99% → 94%. CATALYSTS: Russia 9/1 row CLOSED, Iran-Oman 10/10 row marked with its 10/26 grade, EU gas storage re-dated 11/01 → 12/01 (window end). JWC: search found no JWLA-036 (IUA index not re-read). Checked, no change needed: TRADE (positions FROZEN, FORGE owns; nothing armed), REGISTRY pin rule (nearest unexpired = BZG27 by rule), open predictions BRT-07/31/32/34 (none due before 12/02), INCIDENTS Jazan 11/26 (RF-060 logged).

## NEXT SESSION (dated, future-verifiable)
1. **Mon 11/30:** re-probe the 69th JMMC release (`pr-detail/<id>-29-november-2026` and `-30-november-2026`, ids above 628; short-id form proven by 612/617). If found: conformity, next JMMC date → successor row, tell PROME. Otherwise keep the row open.
2. **Mon 11/30 settle window 14:28–14:30 ET:** first read on the new pin BZG27 (MKT-BZ-F-* and line 11 M1−M3 BZG27−BZJ27). BZF27 expiry settle grades nothing.
3. **Mon 11/30 after 15:30 ET, COT #16 (G:GATE-BRENT-COT-35B):** NO-VERDICT needs a fall of 19,472 or more in shorts (137,797 at #15). Run `cot_grade.py --expect 2026-11-24`; cross-check raw `f_disagg.txt`.
4. **Mon 11/30 combo reviews:** yanbu-bypass and gulf-access-cost (members logged tonight); a Saudi operator statement on the Houthi claims settles the first.
5. **Wed 12/02 10:30 ET WPSR week 11/27:** BRT-31 window-end label; BRT-34 fourth print.
6. Ras Tanura and Jazan restart; Yanbu daily (BRT-32 letter); El Segundo run-state (not found 11/29).
7. TANKER-LIVENESS first live check Mon 11/30 at or after 14:00 ET (grades nothing while nothing is armed).
8. Carried (not position-facing): TSA from 11/13; USO observations; USO short interest; 12 INCIDENTS ACTIVE rows past 60 days and the KINEF 8/30 row; LESSONS_INDEX nudge; DXY basis break. INCIDENTS: 12 ACTIVE rows past the 60-day re-verify budget (Ufa, Mina Al-Ahmadi, Tuapse, VTTI Fujairah, Jazan RF-039/RF-044, Kirishi, Ras Laffan and others) NOT re-verified in the 11/30 sweep; a dedicated pass is owed. Tue 12/01: EU gas storage read at AGSI+ (row re-dated).

9. **Offer pending Will's word, not started:** save the Ghawar FIRMS box check as a one-command script (method: memory `reference_nasa_firms_public_csv_needs_no_key`). Multi-year FIRMS history needs a free MAP_KEY that Will would register; told him 11/30 00:1x, no answer yet.

## OPEN THREADS / WATCHES
- 🔴 Ghawar flaring (NASA FIRMS, from 23:13Z 11/28, still about 20× normal at 22:54Z 11/29): re-pull the FIRMS 7-day CSVs Mon 11/30 (box 24.95–25.45N 49.05–49.50E, normal 4–24 MW a pass). Back to baseline = gas system restored; days elevated = lasting damage. Aramco/ministry statement or SABIC force majeure settles it. Note research/2026-11-29_ghawar-flaring/NOTE.md.
- 🔴 Saudi west-coast route: Houthi claims on Jeddah port and Eastern Province gas plants UNCONFIRMED; Ras Tanura halt REPORTED. Trigger: Aramco/SPA/MoE damage statement, a Saudi Red Sea port notice, Brent−WTI February past $10 (−8.90 tonight), M1−M3 past +5.76.
- 🟠 OPEC+: no lever before 6 June 2027 or an earlier call; capacity disputes by end of March 2027.
- 🟠 Diesel: January crack $71.92 (11/29 21:03) vs TERRY's $95 condition.
- 🟠 Kpler 64% all-route figure still unverified; Kpler 31%-of-February Hormuz transit figure (11/30 Asia relay) also unverified, different perimeter, never compare the two.
- 🟡 Managed-money shorts at a ledger high (#15).
- 🟡 `pending_receipts.py` still prints "EXPIRY OUTCOME REQUIRED" for the FROZEN POSITIONS rows; raised with PROME.

## POSITION DECISIONS PENDING
- None from BRENT. Position record is FORGE/STATUS (PROME); TRADE POSITIONS is FROZEN history. TERRY has the tradeability ask (my read: no card).

## MAIL STATE
- Inbox: clear (2 consumed late night: WALTER card 014 and DAEDALUS kill #4 roll-guard INFO copy, which fits my roll rule, so no reply is owed; 2 board-log rows, 2 files moved). Earlier tonight: 13 consumed, 13 rows, 13 moved.
- Outbox: clear. Delivered direct: WALTER packet (both Will-pasted X posts plus the FIRMS read, for routing), TERRY packet (Ghawar flaring, my read no card).
