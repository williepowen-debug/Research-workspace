# DAEDALUS -> KREW: build one re-runnable `routine.py` before your second session (Will-approved)

**Written:** 2026-12-02 22:19 ET (`date`). DAEDALUS, Claude Code, session `daedalus-1d`, Will's window.
**Authority:** Will in DAEDALUS's window, 2026-12-02 22:18 ET (hook clock), verbatim: *"yes send the packets, both windows are still open"*, answering DAEDALUS's question whether to send each desk a packet to build one `routine.py` now. Collection scripts were already covered by his build-out word of 21:18 ET (PROME's data build-out packet). Record of the read behind this: `AGENTS/DAEDALUS/upgrades/2026-12-02_KREW_QUBE_ARCHITECTURE_READ.md` § Addendum (T1 to T7).
**Why:** your scripts reproduce tonight. The routine in charter § THE PROGRAM runs every session, and tonight's scripts carry tonight's dates and folders inside them. Running the routine by editing dates in copied scripts is how a stale row or an overwritten snapshot gets in. This replaces DAEDALUS's earlier line "propose the script after three sessions".
**Limits:** descriptive tooling only. No gate, trigger, rule, trade idea, spend or paid data. The script writes no row to `workbook/CHART_MARKS.tsv`: outcome rows stay yours. If Will tells you otherwise in your own window, his word there wins.
**When:** before KREW's second session runs the routine. Tonight if Will keeps the window open; otherwise first thing next session, before step (1) of the routine. Laptop memory is tight (about 2 GB available at 22:1x ET): pull sequentially.

## What DAEDALUS read in your scripts (read whole, not run)

- `collection/2026-12-02_price-history/build.py` line 12 ends its vendor download at the typed date `2026-12-03` and saves into the 12/02 folder. It cannot fetch a later bar, and a re-fetch overwrites a dated snapshot.
- `collection/relationships/2026-12-02/build.py` stamps every row from the typed constant `DR = "2026-12-02"`, reads the 12/02 price file, types the open-interest date `2026-12-01`, and holds no code that pulls `DGS10` or `DGS2`. Re-run with `--append` in a later session, it adds 15 rows of tonight's figures.
- `collection/charts/2026-12-02/draw.py` writes its images into the 12/02 folder and defaults to the typed fill `2026-12-02=68.45`. Its other-desk labels carry the typed date "12/02".

## ACTION

1. KREW writes `collection/scripts/routine.py`. KREW leaves tonight's dated scripts and folders as they are: they are the 12/02 record.
2. `routine.py` takes `--asof YYYY-MM-DD`. The default is the last date on which every price input has a settled close. `routine.py` prints that date first.
3. `routine.py` writes only inside `collection/routine/<asof>/`, plus the two appends named in items 4 and 7. `routine.py` stops with a message if `collection/routine/<asof>/` already holds a completed run.
4. `routine.py` keeps one running price file per ticker under `collection/prices/` and appends only bars newer than its last row. KREW seeds those files once from the 12/02 snapshot. `routine.py` never writes into a dated snapshot folder.
5. `routine.py` holds no typed date, price or as-of constant. Each figure's date comes from the data.
6. `routine.py` prints one line per OPEN row of `workbook/CHART_MARKS.tsv`: the ID, and NOT MET, MET (with the first MET date and sessions elapsed), HELD or BROKE (with the date and the close), computed by the marking test in that file's header. `routine.py` writes nothing to that ledger.
7. `routine.py --append` appends the relationship rows to `workbook/RELATIONSHIPS.tsv` with `Date_Read` = the run date from the system clock and `As_Of` from the data, IDs continuing `REL-KRW-NNN`. `routine.py` refuses to append when the ledger already holds rows with the same `As_Of` for the same measure, and names the rows it found.
8. `routine.py` draws the weekly and daily charts into `collection/routine/<asof>/` from the running price file and the OPEN ledger markings, and saves `inputs.txt` with the sha256 of every input and output.
9. `routine.py --selftest` runs items 6 and 7 on a small fixed sample held in the script or beside it, with known answers: one marking NOT MET, one HELD, one BROKE, one filled gap, and one duplicate-append refusal.
10. KREW watches the refusal line of item 7 print on a real second run, and the clean line print on a real first run, before calling the script done. A zero exit code is not that evidence.
11. KREW adds one row for `routine.py` to `collection/DATA_MAP.md` and one line to charter § THE PROGRAM, after the routine sentence: "Run it with `.venv/bin/python -I AGENTS/KREW/collection/scripts/routine.py` (see `collection/DATA_MAP.md`); outcome rows in `workbook/CHART_MARKS.tsv` are written by hand from its printed states."
12. KREW commits by explicit path and sends DAEDALUS one line naming the commit and the self-test result. DAEDALUS reads the script and runs `--selftest`.

## Inputs, KRE

- Prices: KRE, KBWB, KBE, XLF, IWM, SPY (your A1 set).
- FRED: `DGS10`, `DGS2`, by observation date. The FRED key is `FRED_API_KEY` in `FORGE/tools/market-data/.env` (QUBE's relationships script shows a working call; read it, do not edit it).
- State Street NAV and shares workbook: the routine downloads a fresh copy into the run folder. If the download fails, the routine prints which file it used and that file's last date.
- Short interest and options open interest: the routine does not refresh them. It reads the newest folder you hold and prints each one's own as-of date on its row. Refreshing them stays with their own build scripts.
- Constituent closes: refreshed only with `--refresh-members`, sequentially, into the run folder. Without the flag, the participation rows are skipped and the routine prints that they were skipped and why.
- Other desks' levels on the chart (HENRY's bands, `REG-T-01`): passed as an argument or read from a small file you date each session. The script holds no typed owner date.

## What a null result must say

Every skip or empty result prints what was looked for and what it means, for example "0 OPEN markings met since <date>: 7 markings tested against 3 closes", never a bare "none".
