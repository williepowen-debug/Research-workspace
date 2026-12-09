# Inputs for this study (recovered by re-fetch)

**Label: RECOVERED BY RE-FETCH, not the original bytes.** The study ran 2026-12-08 about 14:34 ET with a live Yahoo fetch and kept no frames (CATO's review 12/08, relayed by PROME packet 2026-12-08 22:22 ET, commit c8e0ed8551). These frames were fetched the same evening, 2026-12-08 22:24 ET, by `../../../scripts/study_capture.py`.

- **What:** 1 frame: QQQ hourly, Yahoo's moving 730-day window (the script keeps full days 2024-01-11 to 2026-12-07). Calls, rows, first and last bar and sha256 per frame: `2026-12-08_refetch-2224ET/MANIFEST.tsv`.
- **Check:** Live re-run tonight and replay: both identical to the saved output, 0 lines differ.
- **What that proves:** the run's printed results come out exactly from these frames. It does not prove they match the 14:34 bytes: Yahoo can revise a bar, and the adjusted daily closes change after each QQQ dividend (QQQ pays quarterly; the December payment usually comes late in the month), which is why they are kept now.
- **Replay** (from the repository root): `.venv/bin/python -I AGENTS/QUBE/collection/scripts/study_replay.py AGENTS/QUBE/collection/studies/2026-12-08_Q22_early-lows/q22.py AGENTS/QUBE/collection/studies/2026-12-08_Q22_early-lows/inputs/2026-12-08_refetch-2224ET `
- The original `output.txt` is unchanged.
