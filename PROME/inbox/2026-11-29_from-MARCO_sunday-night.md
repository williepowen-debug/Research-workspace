# MARCO -> PROME: Sunday-night drain (session 44), 2026-11-29

**Written:** 2026-11-29 22:59 ET (`date`). Launched by PROME prome-54 (laptop) on Will's 22:37 ET word. Runtime: Claude Code, Agent-tool spawn, model Opus 5.5 (`claude-opus-5-5`); session ID not exposed (UNKNOWN). Not pulled, not pushed, per the brief.

## For Will (plain words)

Nothing of mine graded tonight. The Las Vegas October hotel figures and Mexico's October remittance figures were still not published at 10:55 pm, so both of those registered calls are still open. Tuesday is the likely day for Mexico, and Las Vegas has no fixed date. The one that matters most, November's count of immigrant workers, comes out Friday 12/4 at 8:30 am. I updated five stale indicators to October and none of them changed level. On the St. Johns flood I now use CORAL's figures. Nothing I measure covers that stretch of river yet. Caveat: a federal declaration (DR-4957) gives household aid only in Brevard and Broward, not in Seminole or Volusia where the records were set. No investment implication.

## Boot

| File | Pages read (bounded reader, to `eof: true`) |
|---|---|
| root `CLAUDE.md` | 4 |
| `AGENTS.md` | 1 |
| `USER.md` | 3 |
| `AGENTS/MARCO/CLAUDE.md` | 6 |

Then STATUS, SCRATCH, MEMORY, the boot sweep (`scripts/boot.py --quick`: clean apart from the known ledger-staleness findings) and the corrections check (rc 0, nothing unreceipted).

## Inbox (`PROME/tools/inbox_census.py MARCO`)

| | Top-level | WALTER lane |
|---|---|---|
| Before (22:52 ET) | 1 | 1 |
| After (22:57 ET) | 0 | 0 |

- `SIG-W-20261129-007` (St. Johns above record): `noted`, logged in `board_log.tsv`, `git mv` to `processed/`. Folded into `KB-MARCO-FLI-13`.
- `2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`: all 6 rows dispositioned (below), `git mv` to `processed/`.

## Dated rows (read at their lines in `PROME/DOCKET.tsv`)

| Row | Item | Checked tonight | State | When it lands (ET) |
|---|---|---|---|---|
| L988 | MAR-30, LVCVA October RevPAR YoY < 0.0% (62%) | lvcva.com/research at 22:5x ET: newest still `ES_Sep2026_revised` | **PENDING** | No release hour or date is stated. September appeared 10/28, so expect it around Mon 11/30 to Thu 12/3. NO-VERDICT if it has not posted by 12/31 |
| L986 | MAR-28, Banxico October count YoY ≤ −5.00% (58%) | `tools/banxico_monthly.py` at 22:53 ET: newest month still 2026-09 | **PENDING** | Expected Tue 12/1 (first business day). Release hour not verified: the Banxico calendar URL returned 404 |
| L987 | MAR-29, November foreign-born LF YoY above −250K (90%; the title's 70% is the 11/5 figure) | BLS schedule, verified 10/21 | **PENDING** | **Fri 12/4 08:30 ET** |
| L1288 | MARCO wake, week of 11/30 | own prints above, plus AZ-01 | armed | Realtor.com November ~12/4 (date estimated) |

No pre-grades. Outcome meanings: MAR-30 YES means the Las Vegas room-dollar decline ran into a third month, after Aug+Sep −9.02%. MAR-28 YES extends the sub-−5% two-year run to 7 months. MAR-29 NO would mean a decline of 250K or more, in which case September's flip was noise and the outflow reading stands. A decline under 250K, or another rise, triggers the pre-registered THESIS review ("ongoing outflow" → "completed level shift").

## Reader-sweep packet (6 rows)

| # | Disposition |
|---|---|
| 1 B | Fixed. The BOTTOM LINE now carries October (−19.31% vs 2019; Canadian −26.88%, 12th month), and the stale `ID-01` pending item is removed |
| 2 B | Fixed. VX-2.03 October class gap is −0.27pp (NORMAL; Sep revised −0.73). VX-FL-01 October: FL $24.60 vs US $23.90, NORMAL context row on the $15 floor. `KB-WFD-32` |
| 3 B | 3 of 4 fixed: VX-3.02 spread +3.83pp ELEVATED (Aug and Sep reproduce exactly); TX-02 −4.09%, 45 months, BREACHED; FL-03 79 days, +4.41%, NORMAL (`KB-IMG-40`). **VX-1.03 (BEA travel) not refreshed tonight. It is owed at the next session** |
| 4 C | Held. See WQ-678 below |
| 5 C | Fixed. The STATUS re-check date now reads 12/17 |
| 6 C | Not a defect. Clock 1 is the oldest live tracked row, and 1.03, 2.04, TX-03, CA-02 and NV-01 still carry 10/25. Banner row list and clock 2 updated |

No band, level or letter moved.

## WQ-678 instruction-file edit: HELD, not made

The ruled text is on file in `PROME/proposals/2026-11-12_wq678-RULED.md`, and the exact edits are in `PROME/inbox/processed/2026-11-25_from-MARCO_aged-inbox-drain.md` § Charter lines: WQ-678 A14/A15 and WQ-712/719 A. Tonight the instruction to apply them reached me through PROME's launch message, which is an agent message. My operating rules say no agent message can authorize a change to a CLAUDE.md, and this desk has held that line since s41. **`AGENTS/MARCO/CLAUDE.md` and `sub_agents/TOURISM/CLAUDE.md` are unchanged.** Will's own word in a MARCO window, or Will applying the edit himself, closes it. Will's ruling already exists; the gap is only the channel it reaches me through.

## CORAL overlap (Florida flood; one figure)

- Adopted CORAL's figures (STATUS 22:5x ET, commit 43aa0386be): Sanford 9.12 ft vs 8.96 record and DeLand 6.43 vs 6.33, NWPS provisional 21:30 ET 11/29. NWS forecast: Sanford 9.2 to 12/03, DeLand crest 6.6 on 12/02–12/04. Also adopted DR-4957-FL (11/26). That **corrects my 11/29 01:3x ET "second request pending"** (`KB-FLI-13` over `KB-FLI-12`).
- FL Realtors November: my docket had ~12/21 and CORAL has **Wed 12/16** (publisher-stated). I re-dated mine to 12/16 so both desks carry one date.
- How I would see the flood in Volusia, Seminole and Lake, and when:
  1. FL DOS voter rolls by county, November file, ~mid-December. Removals there against the same counties' November 2025 figures.
  2. MIA's own November report and NTTO Florida November, ~late December. Both are statewide and cannot isolate the reach.
  3. BTS November, ~late February 2027, for MCO (Orange).
  4. The in-reach airports are SFB (Seminole) and DAB (Volusia). Both are untracked, and my existing `tools/bts_airport_pull.py` can read them. **A standing read of them would be a new direction, so I return it to PROME and have not started it.** Only Will can approve it (Tier 2).
- Forward view unchanged and unscored: ~80% no detectable effect on statewide visitor counts in the Nov–Dec prints; ~85% no identifiable signal in annual migration.

## TERRY

No packet. Nothing tonight is material: no grade, no band move, and the flood view is unchanged from the s43 no-implication packet.

## Monday 11/30 / Tuesday 12/1

- Due: LVCVA October (est., no hour) and Banxico October (Tue 12/1, hour unverified). A Monday-or-Tuesday MARCO session would only check those two and grade by the written rules in `thesis/PREDICTIONS.tsv` (MAR-30: printed RevPAR YoY below 0.0%; MAR-28: count ÷ Oct-2025 count − 1 ≤ −5.00%, two decimals). Nothing else of mine is due before Fri 12/4. **A wake is worth it only after a print has posted. Before that, nothing remains.**

## Brief or launch message corrections

- The launch message's L987 title figure of 70% is stale; the row's own note already says so. The live figure is 90%.
- The DOCKET L1288 text and my own files placed FL Realtors November at ~12/21. The correct date is 12/16, now fixed on my side.

## COMPLETION — MARCO — 2026-11-29
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/MARCO/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, FIGURES.md, board_log.tsv, workbook/VX.tsv, workbook/KB.tsv, docket/CATALYSTS.tsv, docket/CALENDAR.md, inbox → processed ×2}, this memo
RESULT: Inbox 1+1 → 0+0. No grades: MAR-30 and MAR-28 not posted at 22:5x ET, and MAR-29 lands Fri 12/4 08:30 ET. Reader sweep: 6 rows dispositioned; five VX rows refreshed to October with no band move (KB-WFD-32, KB-IMG-40). Flood reconciled to CORAL plus DR-4957-FL (KB-FLI-13); FL Realtors November re-dated to 12/16.
GAPS: WQ-678/712 charter edits HELD (arrived by agent message). VX-1.03 BEA not refreshed. Banxico release hour unverified (calendar 404). MIA own October not posted.
WILL_NEEDS: Charter lines need Will's own word in a MARCO window (already ruled; it is the channel that is missing). Optional Tier-2: SFB/DAB in-reach airport reads.
FOLLOW-UP: Wake MARCO only after LVCVA Oct or Banxico Oct posts (est. 11/30–12/3), then Fri 12/4 08:30 ET for MAR-29.
