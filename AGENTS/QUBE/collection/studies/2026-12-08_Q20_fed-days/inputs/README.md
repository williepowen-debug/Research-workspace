# Inputs for this study (recovered by re-fetch)

**Label: RECOVERED BY RE-FETCH, not the original bytes.** The study ran 2026-12-08 about 14:34 ET with a live Yahoo fetch and kept no frames (CATO's review 12/08, relayed by PROME packet 2026-12-08 22:22 ET, commit c8e0ed8551). These frames were fetched the same evening, 2026-12-08 22:24 ET, by `../../../scripts/study_capture.py`.

- **What:** 2 frames: QQQ daily dividend-adjusted 2003-12-01 to 2026-12-07 (5,791 rows) and QQQ hourly, Yahoo's moving 730-day window, 2024-01-11 to 2026-12-08 (5,073 rows). Calls, rows, first and last bar and sha256 per frame: `2026-12-08_refetch-2224ET/MANIFEST.tsv`.
- **Check:** Live re-run tonight: one line differs (Q20.3: the hourly window now runs to 12/08 and the ratio prints 1.97 for 1.96). Replay with `--through 2026-12-07` (drops the 12/08 bars; the 14:34 output itself reads "2024-01-11 to 2026-12-07"): output identical, 0 lines differ.
- **What that proves:** the run's printed results come out exactly from these frames. It does not prove they match the 14:34 bytes: Yahoo can revise a bar, and the adjusted daily closes change after each QQQ dividend (QQQ pays quarterly; the December payment usually comes late in the month), which is why they are kept now.
- **Replay** (from the repository root): `.venv/bin/python -I AGENTS/QUBE/collection/scripts/study_replay.py AGENTS/QUBE/collection/studies/2026-12-08_Q20_fed-days/q20.py AGENTS/QUBE/collection/studies/2026-12-08_Q20_fed-days/inputs/2026-12-08_refetch-2224ET --through 2026-12-07`
- The original `output.txt` is unchanged.
