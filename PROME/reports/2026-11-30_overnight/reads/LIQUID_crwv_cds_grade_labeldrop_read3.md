ACCEPT WITH RESIDUE: the FINAL label is gone from every output path, values are unchanged, and the cancel logic survives; 0 ❌, 7 ⚠️.

# Independent read 3 (bounded, the last of the episode): AGENTS/LIQUID/scripts/crwv_cds_grade.py, e62562b91e → 388533a6cd

**Reader:** independent repair reader spawned by PROME; I wrote neither the tool nor the change. Read 13:50 to about 14:05 ET 2026-11-30 (`date` 13:50:45 EST at start). **Artifact:** `git show 388533a6cd:…` sha256 bf5e186f…9983, identical to the working tree. **Scope:** the 210-line diff only, plus the code it calls. **No network:** my harness `code/run.py` and `code/fx.py` replace `subprocess.run` with a function that raises, so `load()` cannot download. **Real files:** read 2's cached DTCC SEC credit files for 11/20 to 11/29 still existed (`/tmp/claude-1000/-home-willi-Research-workspace-PROME/a841dd0e-…/scratchpad/dtcc/`); I copied them to my scratchpad `/tmp/claude-1000/-home-willi-Research-workspace-PROME/5e7704ad-23c5-4de5-b1d7-f3d31dfce7de/scratchpad/` (code/, dtcc/, fx/). Nothing in the repository was written except this file.

## Read 2's three ❌ after this change

| Read 2 finding | Now | Basis |
|---|---|---|
| ❌ 1 span anchored on the execution date | **MOOT** | No FINAL label exists to be wrong. A late print now shows its first file (X8: executed 11/20, `first file 2026-11-27`; real 6600891988: `first file 2026-11-27`) |
| ❌ 2 two later business days not enough | **MOOT** | No count of files grants anything. The note says cancels "have arrived 3 business days after the trade"; a fact, not a bound (⚠️ 5 on wording) |
| ❌ 3 trade date's own file not required | **MOOT for the label; the wrong note is FIXED; PARTLY live as a quiet line** | Unreadable or absent trade-date file: the date line says "requested but UNAVAILABLE: prints from it are missing" (X4, selftest). A trade-date file that is present but EMPTY gets a WARN at the top but its date line reads "0 live CoreWeave prints" with no note (X3, ⚠️ 3) |

## Claims ledger (claim → artifact → command → observed → proposed change)

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| C1 | FINAL, or any claim of settledness, is gone from every output path | L8, L13-16 (docstring, printed by the no-argument help), L167, L177, L186, L190, L202-205, L215, L219, L228, L232-234 | `grep -n -i -E "final\|settled\|confirm\|complete"` on the file and on the real-run output | In output, "final" appears only inside "no date is labelled final". Every date line carries PROVISIONAL, including UNAVAILABLE dates, dates with 0 prints, and the "no-execution-date" group (X7). Per-print lines carry no tag but sit under a tagged date line. No "settled", "confirmed" or "complete" anywhere. The help text says "every date PROVISIONAL, no FINAL label" (L8); L14-16 still describe the deleted rule as history (⚠️ 7) | none for the label | VERIFIED |
| C2 | No other script consumes the deleted names or the label | importers of the module | `grep -rln crwv_cds_grade`; `grep -ohE "\bg\.[a-zA-Z_]+"` in the 5 importers | Importers use only `conv_spread`, `crwv_rows`, `imm_prev`. `gate069_legs.py` only names this script for a human (L9, L389, L457). The extra `_first` key in `crwv_rows` output is additive | none | VERIFIED |
| C3 | 16 selftests PASS offline | L242-341 | `python3 -I code/run.py code crwv_cds_grade --selftest` (subprocess stubbed to raise) | 16 PASS, `SELFTEST PASS`, rc 0. The commit message says "selftest 17 PASS"; the addendum and the file say 16 (⚠️ 6) | Correct the count in the next record | VERIFIED |
| C4 | Real files 11/20 to 11/29: 40 live prints; latest valid 5-year 1,326 clean / 1,371 dirty at 21:07Z 11/24, unchanged; no WARN | `main` L170-234 | `run.py … crwv_cds_grade dtcc 2026-11-20 … 2026-11-29`, then the same with e62562b91e; `diff` of print lines with the file suffix stripped | 40 prints; 21:07Z CORR 6530428445 and re-report 6600891988 both 23.35pt → 1,326 / 1,371; **print lines identical between the two versions** (`SAME_VALUES`); no WARN line | none | VERIFIED (on these cached files) |
| C5 | A cancel naming a correction still kills the root, in any order; chains and cycles terminate | `crwv_rows` L140-159 (only L141 and L155-156 changed) | selftest K and L; my X1, X9, R2 | X1 (cancel in 11/25 names N-c2, which arrives in 11/26 as a correction of N-c1): 0 live, root dead ✔. X9 (EROR in the latest file, timestamped before both corrections, names the 2nd): dead ✔. R2 (cycle X↔Y plus a self-correction of P): terminates, P live ✔ | none | VERIFIED |
| C6 | "first file" and "latest-version file" are computed right | L141, L155-156, L234 | X2, X2b, X8; real run; `xdup.py` (ids in more than one file) | X2 (NEWT 11/24, CORR 11/25, CORR-of-CORR 11/27): `first file 2026-11-24; latest version file 2026-11-27`, value 25.00pt (the 11/27 one), tagged CORR ✔. X2b (the 11/27 correction carries an EARLIER event time): shows 20.00pt and `latest version file 2026-11-25` though 11/27 holds a later-published version (⚠️ 1, read 2's ⚠️ 3 residue, now under a label that says "latest"). `_first` is the LAST copy if one id appears in two files; on the real files 0 ids appear in more than one file | none beyond read 2's ⚠️ 3 fix | VERIFIED |
| C7 | An unreadable or absent requested file prints "requested but UNAVAILABLE" | L174-179, L203-204 | X4 (11/25 absent, network blocked; 11/26 not a zip); selftest M2-shaped case | Both: top line `UNAVAILABLE … cancels or corrections it carries are NOT applied`; date line `trade date's own file requested but UNAVAILABLE: prints from it are missing` ✔. The 11/24 line says only "last file read 2026-11-27", not that 11/25 and 11/26 cancels are missing (⚠️ 4) | none required | VERIFIED |
| C8 | WARN fires on an empty or early-ending weekday file, not on a weekend file | L184-187 | X3, X6; real run; `evrange.py` | Empty weekday file: WARN ✔. Weekend empty file: no WARN ✔. With no holiday table, the rule is weekday-only: a holiday file that ends before 21:00Z WARNs (X6, safe direction). **The real Thanksgiving 11/26 file does not WARN only because its last event is 23:31:53Z** (453 rows, 7 after 21:00Z). Half-day 11/27 ends 22:21:52Z, no WARN. A copy cut after 21:00Z does not WARN (X3: 11/25 ending 21:04Z; ⚠️ 2) | see ⚠️ 2 | VERIFIED |
| C9 | A malformed execution timestamp is guarded | L194-199, L206, L215, L218-220 | X7 (one empty, one "garbage-ts", one empty with unreadable maturity) | No crash; grouped under `no-execution-date`, not converted. That group's line wrongly says "(trade date outside the files requested; reported late)" and the maturity line prints a stray "Z" (⚠️ 7). A row SHORT of columns (value None) would still crash at L206 or L213; loud, safe direction | none required | VERIFIED (strings); INFERRED (None crash, by reading) |

## Minor findings (⚠️), with the direction each fails in

| # | Finding | Artifact | Direction | Proposed change | Token |
|---|---|---|---|---|---|
| ⚠️ 1 | "latest version file" names the latest by EVENT time, not by publication. In X2b a correction published in a later file is ignored and the line still says "latest version". This is read 2's ⚠️ 3 (declared residue; 2 cases in the cache, 0 CoreWeave); the new label states it more strongly | L152-156, L234 | Wrong value, presented as latest; rare | Sort fixes by (`_file`, event time, id), or rename the field "version shown" | VERIFIED (behaviour); INFERRED (which winner is right) |
| ⚠️ 2 | The WARN threshold 21:00Z leaves a gap. Real files run to 23:31Z-23:45Z; the 11/24 file has 143 rows and 27 kills after 21:00Z, and the latest valid 5-year print itself is at 21:07Z. A copy cut between 21:00Z and the file's end raises no WARN and is never re-fetched (read 2's ⚠️ 1 residue). Whether DTCC ever serves such a partial cumulative file is UNKNOWN | L185 | Missing print or missing cancel with no warning; conditional | Raise the threshold toward the observed end (22:00Z still clears the 11/27 half-day at 22:21Z), or add the re-fetch | VERIFIED (gap, counts); UNKNOWN (upstream) |
| ⚠️ 3 | An EMPTY trade-date file is WARNed at the top, but its own date line says "0 live CoreWeave prints" with no note, unlike the UNAVAILABLE case | L203-205 | Missing prints, warned only in the header | Add "(own file WARNed: empty or partial)" to that date's line | VERIFIED (X3) |
| ⚠️ 4 | "last file read YYYY-MM-DD" on every date line can read as "every file through that date was read" when a middle file was UNAVAILABLE | L202 | Missing cancel, warned only in the header | Say "files read: N of M requested; unavailable: …" | VERIFIED (X4) |
| ⚠️ 5 | LATE_NOTE "cancels have arrived 3 business days after the trade" can be read as a bound; read 2's lag sample was cut off at the 8-file edge | L167 | Over-trust of a wait | "at least 3 business days" | INFERRED |
| ⚠️ 6 | Commit message says 17 selftests; there are 16 | commit 388533a6cd | Record only | Correct in the next record | VERIFIED |
| ⚠️ 7 | Nits: the no-execution-date group gets the "outside the files requested" note; a stray "Z" on its maturity line; the help text (L14-16) still describes the deleted finality rule, labelled "Earlier" | L203-204, L215, L14-16 | Cosmetic | Own note for that group; trim the docstring history | VERIFIED |

## My counterexamples (none is in the author's suite)

| ID | Fixture | Output |
|---|---|---|
| X1 | NEWT N (11/24 file), CORR N-c1 (11/24), CANC naming N-c2 (11/25 file), CORR N-c2 of N-c1 (11/26 file) | 0 live prints; root killed ✔ |
| X2 | NEWT V 23.35pt (11/24), CORR 20pt (11/25), CORR-of-CORR 25pt (11/27) | 25.00pt → 1,410 / 1,457, CORR, `first file 2026-11-24; latest version file 2026-11-27` ✔ |
| X2b | as X2, but the 11/27 correction names V directly with event time 11/25 09:00Z | 20.00pt, `latest version file 2026-11-25` (⚠️ 1) |
| X3 | 11/24 file header only (padded over 1,000 bytes); 11/25 file ending at a 21:04Z NEWT | WARN 11/24 ✔; no WARN 11/25 (⚠️ 2); 11/24 line has no note (⚠️ 3) |
| X4 | 11/25 absent with the network blocked; 11/26 a 2,800-byte non-zip | Both UNAVAILABLE at the top and on their date lines ✔; 11/24 line silent (⚠️ 4) |
| X5 | two NEWTs at 21:07Z, 23.35pt and 20pt | both printed, in id order ✔ |
| X6 | holiday-weekday file (11/26) with 2 rows ending 15:00Z; empty 11/28 and 11/29 | WARN on 11/26 (safe); none on the weekend ✔ |
| X7 | NEWTs with execution timestamp "", "garbage-ts", and "" with maturity "n/a" | no crash; 3 under no-execution-date (⚠️ 7) |
| X8 | NEWT executed 11/20, first published in the 11/27 file; 11/20 not requested | 11/20 line PROVISIONAL "outside the files requested"; `first file 2026-11-27` ✔ |
| X9 | NEWT T; CORR T-c1 (11/25); MODI T-c2 (11/26); EROR naming T-c2 in the 11/27 file, timestamped before both | T dead ✔ |
| R2 | cycle X↔Y plus a self-correction of P | terminates; P live, first 11/24, latest 11/25 ✔ |

## Neighbour categories

- **Ordinary:** tested. The real 11/20 to 11/29 run reproduces the claimed 40 prints and 1,326 / 1,371; print values identical to e62562b91e.
- **Overlap:** tested. X1, X9, R2 (cancel and correction chains across files); X2, X2b (three versions of one print); X5 (identical timestamps).
- **Wrong owner:** unchanged by this diff (`is_crwv` untouched; selftest G still passes). No other script reads the label (C2).
- **Missing information:** tested. X3 (empty file), X4 (absent and unreadable), X7 (malformed timestamps), X8 (trade date not requested).
- **Concurrent activity:** a partial copy fetched while DTCC is still writing is the ⚠️ 2 gap; not testable offline beyond the X3 fixture.

## Not checked

- The conversion math (`legs`, `conv_spread`, `imm_prev`): untouched by this diff.
- A row short of columns (None values): crash predicted by reading only.
- Whether DTCC serves partial or empty cumulative files, and cancel lags past 3 business days (both need the network or more files).
- `crwv_xfile.py` and the other importers were not run; only their use of module names was checked.

## Completion states

- **IMPLEMENTED:** yes. **TESTED:** author's 16 pass; my X1 to X9 and R2 behave as stated above.
- **INDEPENDENTLY VERIFIED:** yes for the label drop, the UNAVAILABLE note, the WARN on empty weekday files, first-file provenance, and unchanged values and cancel logic.
- **STILL UNRESOLVED (residue):** ⚠️ 1 to ⚠️ 7 above; the owner's declared ⚠️ 1 (no re-fetch), ⚠️ 3 (event-time winner) and ⚠️ 6 (TERM, REVI) of read 2.
