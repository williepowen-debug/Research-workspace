# QQQ collection — start here

**Owner:** QUBE. **Started:** 2026-12-02 13:50 ET by DAEDALUS at build.

## What is here

| Path | What | Provenance |
|---|---|---|
| `RESEARCH.md` | TERRY's measured QQQ findings, a snapshot of 2026-08-04 | byte-identical copy of `AGENTS/TERRY/qqq/RESEARCH.md` at TERRY's last commit to that folder, 79dcc7df44 (sha256 8363a6fb5b65f72a…) |
| `scripts/v_episodes.py` | TERRY's drop-and-recovery episode analyzer for QQQ and `^NDX` | byte-identical copy of `AGENTS/TERRY/qqq/scripts/v_episodes.py` at 79dcc7df44 (sha256 266df10e534eefce…) |

Copied on Will's word of 2026-12-02 13:47 ET ("go ahead with your defaults"; default 1 was to copy TERRY's QQQ research and script, as with KRE). TERRY's folder is the original and is not edited from here. NOT copied, and TERRY's alone: `AGENTS/TERRY/qqq/README.md` (the record of Will's QQQ trades and its diagnosis), `AGENTS/TERRY/qqq/PLAYBOOK.md` (construction rules) and `AGENTS/TERRY/daytrading/QQQ_DESK_CARD.md` (intraday rules).

## Running the script from this copy

Its docstring names TERRY's path; from the repository root use this copy's path:

```
.venv/bin/python AGENTS/QUBE/collection/scripts/v_episodes.py --selftest
.venv/bin/python AGENTS/QUBE/collection/scripts/v_episodes.py --integrity
.venv/bin/python AGENTS/QUBE/collection/scripts/v_episodes.py
.venv/bin/python AGENTS/QUBE/collection/scripts/v_episodes.py --ticker QQQ
```

Self-test from this copy passed at build (2026-12-02). The full report pulls live vendor data; its figures are a dated snapshot the moment they print.

## Rules

The collection rules are in `AGENTS/QUBE/CLAUDE.md` § THE WORK. The first one comes from `RESEARCH.md` § 1: a QQQ base rate is quoted with its era split and its n, and excluding 1999–2003 is the default.

## Additions

New studies, script runs and Will's images go in dated folders here (`YYYY-MM-DD_<slug>/`), each with a manifest line: date, source, sha256. A study that fetches vendor data runs through `scripts/study_capture.py`, which saves the frames it used in the study folder (`inputs/`) so `scripts/study_replay.py` can reproduce it later (from CATO's review, 2026-12-08).

| Date | Folder | Source | sha256 |
|---|---|---|---|
| 2026-12-02 | `2026-12-02_first-session-rerun/` (QUBE's first session: script re-run at 5.07% and 6.78%, episode rows, any-day baseline, QQQ snapshot) | Yahoo Finance via `yfinance`, read 21:12–21:13 ET | per file in the folder's `README.md` (folder README itself: see git) |
| 2026-12-02 | A1–A7 data folders, `charts/`, `relationships/`, `studies/`, `QUESTIONS.md`, `FLEET_INDEX.tsv`, `from-will/` | see `DATA_MAP.md` (one row per dataset, with source, date and rebuild command) | per folder README |
