# ACCEPTANCE — broker-file reader, step 1 (WQ-717 part 2; DOCKET line 1194) — 2026-12-04

**Written BEFORE the build** (PROME prome-8d, context 1dd4e1d3, desktop; `date` at write time in the commit body).
Will's word: 2026-11-17 22:31 ET, "yes" (WQ-717). Purpose class: DOMAIN (the position record's input), not PROME process.

reads: 0

## What it is, in its own terms
Will posts broker screenshots; a session transcribes every cell by eye. The reader replaces the eye for Fidelity:
it reads Fidelity's two downloaded files (positions, activity) from ONE fixed folder outside the repository and writes
the transcription that `/reconcile` step 1 asks for. It reads; it never reconciles, never edits `FORGE/STATUS.md`,
never copies a raw file anywhere, and never contacts a broker. No aggregator, no credential.

## Acceptance conditions (properties)
| # | Category | Condition |
|---|---|---|
| A1 | **Ordinary** | A positions file in the known layout yields one cell row per file row: account as the last four only, as-of from the file's own "Date downloaded" line, cash, pending, and for every holding symbol, expiry, quantity, last, today's gain, total gain in dollars and percent, value, average cost, basis. |
| A2 | **Ordinary, to the cent** | Every money figure is carried as written (Decimal, no float). The written account total equals the sum of every row's Current Value in the file. Per holding: value = last × quantity × (100 if option); total gain = value − basis. Any failure prints the row and the reader writes NOTHING and exits 1. |
| A3 | **Missing information** | A required column that is absent or renamed stops the run (exit 2) naming the column; so does a header outside the known layouts, a data row with the wrong field count, a required cell that is blank or not a number, a missing "Date downloaded" line, or an option whose description and symbol code disagree. Never a silent zero, never a skipped row: rows written = data rows read, asserted. |
| A4 | **Wrong owner (privacy)** | The full account number never reaches the output or the terminal: not from the account column, not from a file NAME (Fidelity puts it in the activity file's name), not from free text in an activity row. The reader asserts this on its own output before writing (every account token seen in either file, and its digits, absent). |
| A5 | **Wrong owner (the raw file)** | The folder must resolve OUTSIDE the repository or the run stops. The raw file, if staged by mistake, is refused by `scripts/account_guard.py`: tested on the real May layout in a throwaway repository. The limit of that guard is recorded below, not hidden. |
| A6 | 🔴 **Overlap** | Two accounts in one positions file are written as two sections with separate totals. Two accounts that would share the same last four and name stop the run. An account present in the activity file and absent from the positions file is reported, not dropped. |
| A7 | **Overlap (which file)** | More than one candidate positions file (or activity file) in the folder stops the run and lists the masked names; the session names one. Selection never keys on file modification time. |
| A8 | **Missing information (activity)** | The activity file is optional; without it the output says "no activity file supplied". With it, required columns are matched by name; an unknown header stops the run. A blank amount is written as blank, counted, never as 0. Where the file carries a running cash balance, the walk is checked row to row and breaks are listed. |
| A9 | **Concurrent activity** | N/A: one reader, one session; the output path is refused if it exists (no overwrite, no merge). |
| A10 | **Existing file** | The reader never overwrites: an existing output path stops the run. |

## Known limits, stated before first use
- **The activity layout has no sample in the repository.** The activity half is written against Fidelity's layout as PROME
  knows it and is tested on a synthetic fixture only. Its first real file is its first real test; that run is done beside one
  screenshot set as the cross-check (the row's own condition). Until then: IMPLEMENTED, tested on synthetic input.
- **The positions layout is the May 2026 file's.** If Fidelity has changed a column since, the first run stops by A3 and the
  layout is extended knowingly.
- **`account_guard.py` refuses a staged raw file only through the account number it knows** (the hash list) or a labelled
  number. A raw file for an account NOT on the list would pass it. Extending the guard is a privacy-control change and is
  Will's; it is reported to him, not made here.
- One independent read is owed before first use (it feeds the position record). Not yet run at this writing.

## Test file
`PROME/tools/tests/test_broker_file_reader.py`, throwaway directories only, synthetic account numbers.

## State after the build, 2026-12-04 11:05 ET (PROME prome-8d): IMPLEMENTED · TESTED by its author · NOT independently verified
- **Suite:** count by `grep -c 'def test_' PROME/tools/tests/test_broker_file_reader.py`; all pass under the repo virtualenv.
- **The suite was falsified:** 25 deliberate breaks of the tool (masking off, privacy check off, blank cell read as zero, header check off, overwrite allowed, and so on), each run against the suite in a throwaway copy with a passing baseline. 21 were caught at once; 4 survived and each got a test (a known number inside a longer word; a positions file named with the number; the last privacy check wired into the build; a named file outside the folder); all 25 are now caught. The first harness could not pass at all (an import error read as 14 kills) and was thrown away.
- **Real layout:** run on the May 2026 positions file taken from git history into a scratch folder outside the repository (output kept out of the repository): 49 rows, 47 of 47 holdings tie on value and on gain, account total $45,566.22, which equals an independent column sum by a separate script. The May file itself is history only and was not copied forward.
- **A5, the guard, tested in a throwaway repository:** the real May file staged: `account_guard.py` exit 1, refused. A synthetic raw file for an account NOT on the guard's list staged: exit 0, NOT refused. That is the limit recorded above; it is told to Will and not changed here.
- **Five categories:** ordinary A1, A2 · overlap A6, A7 · wrong owner A4, A5 · missing information A3, A8 · concurrent activity A9 (N/A, one reader, no overwrite).
- **Not established:** the activity half against a real Fidelity file (no sample exists); today's positions layout (the first real run decides); the laptop's folder path.
