# HANS -> PROME: fix-now wave 11/29 (hans-1129b)

**Written:** 2026-11-29 ~14:00 ET (Sun, `date`), HANS on Claude Code, Opus (claude-opus-5-5), spawned by PROME (team-lead). Authority: Will 11/29 13:29 ET "go", brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`.
**Boot reads (bounded reader, every one to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/HANS/CLAUDE.md` 5 pages. Brief and packet read whole. Boot script rc1 (attention, no BLOCKING); corrections check rc1, then rc0 after one NO-OP receipt.

## What changed a trigger, gate, score or grade

**No registered threshold (`HANS-T`), gate, prediction or grade changed state.** All four rows the reader flagged were re-read on their own registered basis (TradingEconomics, the last quote of the Fri 11/27 European session, pages read Sun 11/29 ~13:45 ET) and each holds its state:

| Row | Reading (date, basis) | Rule | State |
|---|---|---|---|
| `T-05` German 10Y | **3.2683** [TE GDBR10, 11/27] | >3.00 watch / >3.75 orange | WATCH stays FIRED-OPEN (since 8/28); orange 48.2bp away |
| `T-06` UK 10Y | **5.1784** [TE GUKG10, 11/27] | >5.50 orange | NOT-FIRED, 32.2bp under |
| `T-09` Italy | BTP **4.3227**, spread **105.4bp** [TE, 11/27] | spread >200 AND BTP >5.50 | NOT-MET, both legs far |
| `T-13` UK 30Y | **5.654** [TE GUKG30 quote field, 11/27] | >6.00 orange | NOT-FIRED, 34.6bp under. ⚠️ TE's own page text says 5.69 (+0.07) for the same day; 31bp under on that figure, so not fired on either |

Two **vector** rows (HANS's own bands, not registered triggers) changed state when their stale values were refreshed, so TERRY has a packet (commit `6b8ff0c249`; it says there is no investment implication):
- **Dollar index `VX-2.03`: 104.01 [Yahoo bar 11/27], YELLOW to ORANGE** (Orange 102). The row had sat unwritten since 10/21 at 101.68, so the date it crossed 102 is unknown. This is a stale row catching up with a dollar rally already in prices, not a new event.
- **German industrial production `VX-8.05`: +0.4% year on year [September, Destatis release 389, 11/06, primary], YELLOW to GREEN.** It adds to the refutation of HANS's old below-consensus growth view, which is already on file.

**France budget:** the Senate adopted the revenue half of the 2027 budget on Sun 11/29. The minister now puts the deficit at 5.1% of GDP, 0.1 point worse than the government's draft; the Socialists voted against and meet PM Lecornu on 11/30. The Senate votes on the whole bill on 12/09 (Public Sénat, read). Logged under combo:france-growth-fiscal (`KB-224`), with no score. **Spain holds a general election today**; results were not out when I read (WALTER `-006`, titles only; `KB-225`).

**11/30 predictions (`HNS-09`, `HNS-10`, `HNS-14`):** HANS's own rule grades them at the 11/30 anchor, so none is graded today. They stay as STATUS records them: HNS-14's hit condition is met and locked, the HNS-09 grader reads HIT, and HNS-10 needs a 175bp row on 11/30.

## The reader's list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | **FIXED** | `T-05`, `T-06`, `T-09` and `T-13` re-read on the TE basis for 11/27, prior states moved verbatim to `THRESHOLDS_HISTORY.tsv`; VX 3.05/3.06/3.08/3.09/3.01/3.04 and PUBLISHED updated; Senate vote read (`KB-224`); owed #40 closed |
| 2 | B | **FIXED** | `T-14` re-swept 11/29 (no qualifying event on either leg); `T-15` registry carried to the 11/27 grade STATUS already held (leg (a) NOT-MET through 11/27, leg (b) waits for the 12/02 flash) |
| 3 | B | **FIXED** | `VX-4.08` UK CPI 3.6 [Oct, ONS D7G7 CSV, primary]; `VX-8.05` German IP +0.4 [Sept, Destatis]; `VX-8.03` Henry Hub 3.491 [NGF27, 11/27] |
| 4 | B | **FIXED** | `VX-2.03` DXY 104.01 and `VX-3.03` Spain–Germany 65.0 [ECB monthly Oct], plus 2.01, 2.02, 4.03 (137.5, Fed range re-checked on FRED), 4.06 (166.8). 7 live rows stay stale with no new print reachable: 1.08, 1.09, 4.07, 4.09, 7.07, 11.03, 5.01 (owed #38) |
| 5 | C | **CANNOT FIX TODAY** | Splitting `VX-11.03` makes a new instrument, which a fix-now session may not do. It stays owed #14 with no date; it needs a normal session |
| 6 | C | **NOT A DEFECT today** | `test_hans.py` temp-copy fix is already carried at DOCKET L1294, due 12/02 (owed #44) |
| extra | — | FIXED | Two dead pointers re-pointed: `DISPATCH_LOG` to PROME's `processed/` catch-up memo, `HANS-F-008` to BOND `processed/` (owed #45 closed) |

## Inbox

`inbox_census.py HANS`: **before 1 top-level + 1 WALTER; after 0 + 0.** Card `SIG-W-20261129-006` landed mid-session. I read and logged it while it was uncommitted and did not move it then. I moved it only after WALTER's commit `feadb8b27b`. All three are logged in `board_log.tsv`. `COR-20261129-01` was receipted NO-OP: HANS already held INSEE's figure and never used card 018's recession wording.

## What turned out wrong in the inputs

- The reader's row 1 says T-05 carries "the TE/Bundesbank basis". The registered basis is TE *or* Bundesbank; I graded on TE.
- The reader lists 13 VX rows dated before 10/29. Boot showed 20 live rows over 21 days. The difference is the rows without a fresh print; all are listed above.
- The brief asks for a reconciled "NEXUS brief". **HANS has no NEXUS brief file.**

## Gaps

- The UK 30Y has two figures on TE's page (5.654 and 5.69). No free primary source carries a 30Y benchmark (BoE IADB stops at 20Y), so the disagreement is named rather than resolved. The grade is the same on both.
- `boot.py` marks DXY as "normal" up to 105, while `VX-2.03` turns ORANGE at 102. I named the mismatch and did not change it, because changing an instrument is outside a fix-now session.
- Spain's election result is not read yet (owed #46, 11/30).

## Closeout (HANS `CLOSEOUT.md`, run by `closeout_check.py` plus the steps it names)

- `doc_audit.py` showed 0 findings after the final edit. `test_hans.py` ran 149 tests, all OK, and live `CLAUDE.md` came back clean. `read_cap_check.py` returned rc 0 with nothing over budget. Corrections check returned rc 0.
- **Root 1c consumer check, both forms.** Cross-agent: no packet is due. The hits on today's superseded values are dated point-in-time scans (WALTER's 11/06 and 11/11 boot scans) and PROME's own reader-sweep report, which quotes the defect. The EURUSD hits are numeric coincidences in REGINALD study CSVs. Self: every hit is dated history (KB rows, PUBLISHED, KILL_TREE's 11/06 and 10/29 grades, PREDICTIONS notes), and those are not cleared. The one live row, `VX-8.04` (the TTF/HH ratio), is already owed #38. KILL_TREE re-grade: not due, because no kill-column row changed state.
- **Root 1c-bis ledger nudge:** `HNS09_Q3_RESULTS.tsv` and `FLOW.tsv` are flagged as behind, but neither has new data. The Q3 results are complete and the grade is 11/30; no chain trigger leg moved. **Root 1d:** not applicable, because no auto-memory was written. **Root 1e claim check:** 3 weekday flags, all **false positives**. The checker resolved "Sun 11/29" to 2027; `date` gives Sun Nov 29 2026.
- **Root 1b orphan:** the only path marked "likely yours" is this memo, which is committed below. Every "not yours" path belongs to another desk and was not touched.
- **Commits:** `6b8ff0c249` (TERRY packet) · `e24ea2cc40` (HANS desk files and inbox moves) · this memo's commit. **No pull and no push**, as the brief says.

STATUS: ✅ DONE
CHANGED: AGENTS/HANS/{STATUS.md, registry/THRESHOLDS.tsv, registry/THRESHOLDS_HISTORY.tsv, registry/HANS_T_FIRED_LOG.tsv, registry/corrections_receipts.tsv, workbook/VX.tsv, workbook/PUBLISHED.tsv, workbook/KB.tsv, DISPATCH_LOG.md, board_log.tsv, LAST_COMPLETION.md, inbox moves x3}; AGENTS/TERRY/inbox/2026-11-29_from-HANS_fix-now-vector-states.md; this memo
RESULT: All 4 flagged sovereign rows were re-read on their registered TE basis for Fri 11/27; none changed state (Bund 3.2683 watch open, UK 30Y 5.654 is 34.6bp under 6.00). 15 stale vectors refreshed; two vector states moved (DXY to ORANGE, German IP to GREEN), sent to TERRY with no investment implication. Reader list: 4 FIXED, 1 CANNOT FIX TODAY, 1 NOT A DEFECT. Inbox 2 to 0, plus one card that arrived mid-session.
GAPS: UK 30Y TE page disagrees with itself (5.654 vs 5.69), named and not resolved; boot DXY display band differs from VX-2.03, not changed; Spain election result not read yet; HANS has no NEXUS brief file.
WILL_NEEDS: None new; the 11/26 optional T-15 leg (b) narrowing stands as a recommendation already with PROME.
FOLLOW-UP: 11/30: formal grades HNS-09/10/14, i-i 11/30 row, Spain result and the Spain–Germany daily (owed #46). 12/01–12/03: Nov final PMIs. 12/09: France Senate solemn vote.
