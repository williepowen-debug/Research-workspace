# BRENT SCRATCH — November 30 closeout (session brent-latenight-2026-11-29, on Will's direct word; boot 22:44 EST 11/29, last write 00:3x EST 11/30; laptop; times from `date`)

## CHANGES SINCE LAST SESSION (11/29 21:26 closeout)
- **Ghawar-wide emergency flaring in NASA FIRMS** from 23:13Z 11/28 (Uthmaniyah box 593 MW vs 4–24 normal; 214 MW at 22:54Z 11/29), at the sites the Houthis claimed 11/29. A gas-system disruption; crude loss UNKNOWN; no operator confirmation.
- **CENTCOM struck an IRGC mine-laying drone** in Hormuz 11/29, no mines laid, routes clear. IRGC tanker-mine claims (WALTER cards 012, 014) remain CLAIM-ONLY.
- Tape 22:35 ET 11/29 (vendor, thin): BZG27 91.73 (+0.89 vs Fri); BZG27−BZJ27 +5.38; CLG27 − BZG27 −8.96; January ULSD crack $72.27.
- Relays, unverified: Kpler Hormuz transits 31% of February pre-war; Reuters says OPEC+ "failed to agree" (Iraq on capacity), consistent with the primary's end-of-March 2027 dispute deadline.

## WHAT I DID THIS SESSION
- Boot rc 2 (same five finding classes as 21:13). Corrections COR-20261130-02 receipted NO-OP. Inbox 2 → 0 (WALTER card 014; DAEDALUS kill #4 roll-guard copy, which fits my roll rule, so no reply).
- Ghawar FIRMS read, note `research/2026-11-29_ghawar-flaring/NOTE.md` with regional extract. Packets: WALTER (routing to HAWK, FALCON), TERRY (no card). Memory `reference_nasa_firms_public_csv_needs_no_key`.
- Key-file sweep: THESIS current assessment 11/30 (v5.13 unchanged, CHANGELOG); NEXUS_BRIEF Status, As-of, Scope and Routines rewritten, rows rotated (74% of budget); CATALYSTS stale rows closed.
- **Orientation fixes (Will "ok go" 00:27 ET, after a cold-boot test; RULINGS § R-2026-11-30-ORIENTATION):** STATUS NOW box at top; 10 rotation receipts moved to `archive/STATUS_ROTATION_RECEIPTS.md`; refresh log and navigation moved down (STATUS 30.5 → about 27 KB). Charter steps 1, 7, 11 and DOMAIN SCOPE name FORGE/STATUS for positions. 21 graded calendar rows older than a week, plus the duplicate JMMC row, pruned to `archive/CATALYSTS_pruned_2026-11-30.tsv`. Stale THESIS, NEXUS and TRADE lines rotated. TRADE's `## POSITIONS (live)` heading kept on purpose (`pending_receipts.py` matches it exactly). KILL-LEG2-JWC-LISTING re-verified at the IUA primary 00:31 EST (newest JWLA-035; Gulf still listed; REGISTRY last_verified 2026-11-30).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Mon 11/30 by about 09:00 ET: FIRMS Ghawar re-pull.** Curl the NOAA-20, NOAA-21 and MODIS 7-day CSVs (memory `reference_nasa_firms_public_csv_needs_no_key`); box 24.95–25.45N 49.05–49.50E; normal 4–24 MW a night pass. Back to baseline = gas system restored; elevated = lasting damage. Update the note and the STATUS NOW box.
2. **Mon morning: Saudi operator check.** Aramco newsroom, SPA and the Energy Ministry for the Eastern Province gas plants and output; SABIC force-majeure notices. An output-loss statement is the upside tell (still not BG-02 unless capacity loss is confirmed).
3. **Mon morning: 69th JMMC release.** Probe `pr-detail/<id>-29-november-2026` and `-30-november-2026`, ids above 628. If found: conformity and next JMMC date → successor row, tell PROME. Otherwise keep the 11/30 row open.
4. **Mon: combo reviews** yanbu-bypass and gulf-access-cost (members logged 11/29); steps 1–2 feed both.
5. **Mon at or after 14:00 ET: TANKER-LIVENESS** first live check (grades nothing while nothing is armed).
6. **Mon 14:28–14:30 ET: first settle-window read on BZG27** (MKT-BZ-F-* lines; TRACKER line 11 M1−M3 BZG27−BZJ27). The BZF27 expiry settle grades nothing.
7. **Mon after 15:30 ET: COT #16** (as-of 11/24). Shorts must fall 19,472 or more from 137,797 for NO-VERDICT. `cot_grade.py --expect 2026-11-24`; cross-check raw `f_disagg.txt`.
8. **Tue 12/01: EU gas storage** fill vs 90% at AGSI+ (row re-dated to the window end). Instrument EU-STORAGE probed DEAD at 00:3x EST 11/30 (AGSI+ timed out) and STALE since 8/13: retry the probe first; if still dead, record NOT MEASURABLE, never a guess.
9. **Wed 12/02 10:30 ET: WPSR week 11/27.** BRT-31 window-end label; BRT-34 fourth print.
10. **Daily:** Yanbu loadings (BRT-32 letter); Ras Tanura and Jazan restart; El Segundo run-state.
11. **Carried, undated:** INCIDENTS: the 12-row re-verify pass was DONE 11/30 00:5x (0 refreshed, 0 status changes, all note-only: no restart report or new primary found; `research/2026-11-30_incidents-reverify/REPORT.md`). Boot will keep listing them until a restart report or operator statement arrives; Kirishi's 8/30 KINEF row stays owed on a primary. TSA from 11/13; USO observations and short interest; LESSONS_INDEX nudge; DXY basis break.
12. **Waiting on Will (offered 11/30 00:1x):** script the FIRMS box check; a free FIRMS MAP_KEY for multi-year history.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar flaring observed (step 1); Houthi claims on Jeddah port and the gas plants unconfirmed by any operator; Ras Tanura halt still one report. Tells: an Aramco, SPA or ministry damage statement, Brent−WTI February past $10 (−8.96), M1−M3 past +5.76 (+5.38).
- 🟠 OPEC+: no lever before 6 June 2027 or an earlier call; capacity disputes by end of March 2027.
- 🟠 Diesel: January crack $72.27 (22:35 ET 11/29) vs TERRY's $95 condition.
- 🟠 Kpler 64% all-route and 31%-of-February Hormuz figures: both unverified, different perimeters, never compare them.
- 🟡 Managed-money shorts at a ledger high (#15).
- 🟡 `pending_receipts.py` prints "EXPIRY OUTCOME REQUIRED" for the FROZEN POSITIONS rows; raised with PROME.

## POSITION DECISIONS PENDING
- None from BRENT. The position record is FORGE/STATUS (PROME). TERRY has the Ghawar tradeability packet (my read: no card).

## MAIL STATE
- Inbox: clear. This session: 3 consumed (WALTER cards 014 and 015, DAEDALUS roll-guard copy), 3 board-log rows, 3 files moved. Card 015 is WALTER's routing of my Ghawar read; WALTER's independent recomputation of every pass sum matches. Earlier 11/29 night: 13, 13, 13.
- Outbox: clear. Delivered direct this session: WALTER packet, TERRY packet.
