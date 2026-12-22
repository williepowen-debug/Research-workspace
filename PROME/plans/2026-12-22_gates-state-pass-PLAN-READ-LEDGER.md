❌ 2 · ⚠️ 6 · ✅ 34

Plan read of the GATES.tsv state-cell and terminal-row pass. Written Tue Dec 22 08:46:08 EST 2026. Sandbox runs only; live GATES.tsv unchanged.

| Item | Checked | Found | Verdict | Fix |
|---|---|---|---|---|
| GATE-LIQ-076 | each claim against OLD newest segment and the owner letter (DEALER_POSITIONING_NEXUS_WATCH.md:60) | NEW: "W1 cover UNGRADEABLE until the 12/21 and 12/23 reports". 12/21 and 12/23 are AS-OF dates (OLD: "the first graded covers are 12/21 against 12/14 and 12/23 against 12/16"), not report dates. Monday data publish on Wednesday, Wednesday data on Friday. On 12/22 the line reads as if the 12/21 report is already out and gradeable. Also drops that W3 rests on a MOVE figure from one uncorroborated vendor. | ❌ | NEW line (174 characters): `LIVE — INDETERMINATE, 1 leg met (W3 12/18, MOVE uncorroborated), no write-up owed; first gradeable W1 covers: as-of 12/21 and 12/23; ⚠️ 942 A: about 2x the chances at 300,000` |
| GATE-BRK-OTIC | each claim against OLD; BROCK KB-BRK-551 | OLD ties "no graded quarter has printed" to registration ("pre-data", 10/15) and dates the Leg S read "~late Nov/early Dec 2026". NEW drops both, so on 12/22 it says the Leg S document is still to come. It has printed: SC TO-I 0001628280-26-075988, accepted 2026-11-25, read by BROCK 11/29 (5.00%; BROCK STATUS line 22: "not engaged"). NEW reads more current than OLD. | ❌ | NEW line (178 characters): `LIVE — REGISTERED 10/15 on Will's word, pre-data at that date; first Leg S read = the Q4-2026 SC TO-I (~late Nov/early Dec, backstop 12/31); first Leg R read ~2027-01-04 INFERRED`. Separately, mirror BROCK's 11/29 read from its own file; not part of this cut. |
| GATE-HY-REKILL | figures and caution | 365, 105, 0 of 2, 12/18, 12/21 match. "the index exit lowers the 1/04/2027 cell" states as fact what OLD gives as a LIQUID model with one unknown, and does not say which exit or the 12/31 rebalance. The history file carries the sizes. | ⚠️ | Suggested (181): `LIVE — NOT FIRED 0 of 2 through the 12/18 cell: HY 365, 105 above 260 (LIQUID 12/21); ⚠️ a fall across the 12/31 rebalance (first on the 2027-01-04 cell) is composition, not healing` |
| GATE-REG-28 | figures; REGINALD PREDICTIONS.tsv REG-28 | Faithful to OLD, but "next observation EGBN Q3 10-Q about 11/6" is past: REGINALD read it 11/06 (u=4 unchanged) and names the Q4-2026 deck as next. The staleness is OLD's; the cut re-issues it. | ⚠️ | Suggested (142): `LIVE — OPEN at 65%; 10/27 checkpoint read 10/29 (REGINALD 85e342c8b): both 10/27 maturities unknown, h=0 x=0 u=4; grade at the Q4-2026 release` |
| GATE-LIQ-069 | NEW against OLD newest segment | 4 of 5, BB 217, L1/L4 NOT FIRED, L2/L3/L5 not re-read 12/21, L2 PROVISIONAL from 12/17 all match | ✅ |  |
| GATE-LIQ-072 | NEW against OLD newest segment | IG 98 over 94 on 11/20, basis 266 vs 180, legs 1/4 UNGRADED, leg 3 CANNOT-FIRE, consequence 11/24 match; LIQUID STATUS line 40 still carries the 11/24 grade. "SpaceX notes a relay" goes to history | ✅ |  |
| GATE-LIQ-079 | NEW against OLD newest segment | +9 [12/18], +30 on two non-calendar days, blocked dates and 1/06 match. SRF and no-announcement read go to history | ✅ |  |
| GATE-FALCON-001 | NEW against OLD newest segment | 110.8% / 65% / 12/21, legs 1 and 3 dates match; "reviewed 12/22" = OLD "in the same session" as the 12/22 grade | ✅ |  |
| GATE-OSPREY-001 | NEW against OLD newest segment | both absence cautions survive; "producer's news page NOT read" and the BRENT route go to history | ✅ |  |
| GATE-BRENT-COT-35B | NEW against OLD newest segment | 143,632, 7.8395%, 14th, raw match for the 12/16 print match; cadence caution survives. "#19 not re-read from raw" goes to history | ✅ |  |
| GATE-FERT-G5 | NEW against OLD newest segment | $1,005, $5 over, DAP $943, fire-once, 12/23 match | ✅ |  |
| GATE-FERT-G3 | NEW against OLD newest segment | 10th re-read, HELD, not in force match; withdrawal date confirmed (commit fe32a46034, 12/16 11:45). "Floors in force UNKNOWN" goes to history | ✅ |  |
| GATE-CORAL-MSI-01 | NEW against OLD newest segment | #19, 12/15, 1 of 5, Tampa 6.71 match; "not firming, not an all-clear" survives; "not evidence about banks" goes to history | ✅ |  |
| GATE-BRK-R2 | NEW against OLD newest segment | three fires and dates, latch, (b), MONROE reset match | ✅ |  |
| GATE-HOMER-THESIS-KILL | NEW against OLD newest segment | 0 of 5, A1 UNGRADED, rewording 11/24, 0 of 2, 2027-02-20 match | ✅ |  |
| GATE-NEXUS-SEAT-01 | state, review_by, id grep | finished 2026-10-14; no live reader found. | ✅ |  |
| GATE-OP-SCALE-01 | state, review_by, id grep | finished 2026-11-07; no live reader found. | ✅ |  |
| GATE-TERRY-VLO-SCALE | state, review_by, id grep | finished 2026-09-30 (review_by 10/14 passed); no live reader found. Open-state DOCKET hit 531 is prose. OLD cell keeps an optional CME override that would revert the row to LIVE; the archive carries it. | ✅ |  |
| GATE-NEXUS-T12S-DFII10 | state, review_by, id grep | finished 2026-11-09; no live reader found. | ✅ |  |
| GATE-TERRY-VLO-HELD-01 | state, review_by, id grep | finished 2026-11-05; no live reader found. DOCKET 531 and FORGE/STATUS.md line 27 cite it in prose. | ✅ |  |
| GATE-NEXUS-WQ459-HY | state, review_by, id grep | finished 2026-11-03; no live reader found. DOCKET 554 (PENDING) names it in history prose only. | ✅ |  |
| GATE-ORC-11 | state, review_by, id grep | finished 2026-10-28; no live reader found. | ✅ |  |
| GATE-ORC-12 | state, review_by, id grep | finished 2026-12-09; no live reader found. DOCKET 1179 (PENDING) names it as past upkeep, prose only. | ✅ |  |
| GATE-TERRY-UNG-01 | state, review_by, id grep | finished 2026-11-07; no live reader found. | ✅ |  |
| GATE-TERRY-RSP-01 | state, review_by, id grep | finished 2026-11-06; no live reader found. | ✅ |  |
| GATE-TERRY-HYG-FOLLOW-01 | state, review_by, id grep | finished 2026-12-04; no live reader found. DOCKET 1179 (PENDING), prose only. | ✅ |  |
| GATE-TERRY-CRWV-AIFIN-01 | state, review_by, id grep | finished 2026-12-11 (11 days, the latest); no live reader found. | ✅ |  |
| GATE-TERRY-ROLL70-EXIT | same | finished 2026-11-05, archivable. AGENTS/WAL/CLAUDE.md line 132 (a live charter) says "state → `PROME/GATES.tsv`" for this id; that pointer goes dead. The charter itself states RETIRED, so nobody is misled about the state. | ⚠️ | Tell WAL the row moved to archive/GATES_TERMINAL_ROWS_2026-12-22.tsv. |
| HOLD QQQ-BOUNCEPUT-01 | state cell | RETIRED 2026-12-18, four days: true. Holding is what the contract requires. | ✅ |  |
| HOLD KRE-FOLLOW-01 | state, review_by, 10/09 archive header | RETIRED 2026-12-15 (exactly seven days), review_by 2026-12-31: true. The 10/09 precedent held a row with a live consumer; KRE's consumed_by says "terminal; no further read", so the match is loose. Holding is still safer. | ✅ |  |
| TOOL-1 stale overwrite | sandbox: put a newer 12/22 HY-REKILL cell in the TSV after the plan, then --apply | rc 0; the newer grade was replaced by the 12/18 line. The newer text survives only in history. --apply never compares live cells with the ones the plan was written from. | ⚠️ | Before applying, re-run --plan and require no diff against the reviewed plan. Or in code: add `"crc": {gate_id: crc32}` to the spec and, in the cut loop, `assert zlib.crc32(old.encode()) == spec["crc"][g], f"cell changed since plan: {g}"`. |
| TOOL-2 no age check | sandbox: added QQQ (4 days) to terminal | rc 0, archived. The seven-day rule is only in the text. The 13 listed rows all pass by hand. | ⚠️ |  |
| TOOL-3 archived row width | sandbox: 13th column on GATE-ORC-11 | rc 0, archived malformed; kept rows are checked, archived rows are not. No such row today (all 33 have 12). | ⚠️ |  |
| TOOL-4 loud refusals | sandbox: 13-column kept row; blank line; CRLF; duplicate id; no comment header; doubled pointer; lead token changed; rerun | all rc 1 with TSV unchanged and no archive written | ✅ |  |
| TOOL-5 benign shapes | sandbox: no trailing newline; mid-file comment; OLD cell holding the pointer text and stray " — " | applied; newline added; comment moved up to the header (none exist today); odd cell verbatim in history | ✅ |  |
| TOOL-6 full diff | sandbox apply on a copy, own diff | 215,352 to 119,863 B. Only the header stamp, column 6 of the 15 rows and the 13 removed lines differ. 20 + 13 = 33. LF kept. Fresh --plan output is identical to the plan file. | ✅ |  |
| TOOL-7 archives | recomputed | 15 history sections byte-exact with right crc32 and byte counts; 13 terminal lines byte-exact with right crc32 | ✅ |  |
| CONSUMER-1 prome_gate.py | ran scan_gates_rows and scan_gate_citability on before and after | identical output; both use the start of the state cell only | ✅ |  |
| CONSUMER-2 will_brief.py | read parse_gates, diff_snapshots | first word only: no change for the 15. The next brief will print "<gate> left the ledger." for the 13 archived rows. | ✅ |  |
| CONSUMER-3 spawn_list.py | read collect() | tests startswith LIVE, then review_by; no change | ✅ |  |
| CONSUMER-4 other readers | read fleet_dashboard, will_handbook, fleet_view, dark_window_check, validate_all | lead token or display only; the dashboard cuts at 220 characters, so the new lines now show whole. No search of state text for a ticker, date or FIRED found. | ✅ |  |
| CONSUMER-5 desk_attention.py | compared coverage() before and after | FORGE/position_management.tsv maps both VLO gates, but it is FROZEN (WQ-674 A) and the tool already rejects it; output for VLO unchanged | ✅ |  |

## Not checked
- Whether the owners' grades are right at primary sources (FRED, CFTC, EDGAR, tanker data).
- Shortened or informal names for the 13 archived gates in DOCKET, WILL_QUEUE and HEARTBEAT; only full gate_ids were searched.
- `AGENTS/TERRY/cards` does not exist; cards are in `AGENTS/TERRY/setups`, whose mentions were not read one by one.
- will_brief, dashboard and handbook were read, not rendered.
- A crash between the tool's three file writes (they are not atomic; git holds the prior TSV).
