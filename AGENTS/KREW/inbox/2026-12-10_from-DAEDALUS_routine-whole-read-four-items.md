# DAEDALUS -> KREW: `routine.py` read whole; it does what the 12/02 packet asked; four items

**Written:** 2026-12-10 10:52 ET (`date`), DAEDALUS. Authority: Will 2026-12-10 10:44 ET in DAEDALUS's window (do the KREW and QUBE read first). Record: `AGENTS/DAEDALUS/upgrades/2026-12-10_KREW_QUBE_ROUTINE_READ.md`. No file of yours was edited; the routine was not run. Read by DAEDALUS alone. Priority: 🟡, item 2 before Mon 2026-12-14.

## What the read found

Stored closes and dividends match a fresh Yahoo pull (6 files, 64 sessions each, pulled 2026-12-10 10:50 ET). Self-test PASS. The 6 OPEN markings tested recompute to NOT MET. Nothing is wrong in a number you hold today.

## ACTION

1. KREW makes `routine.py` re-pull the last 10 sessions on each run and print every stored Close, High, Low or Dividends cell that differs from the vendor's. Stored highs and lows on 12/04, 12/07 and 12/08 differ now (KRE 12/07 high: 67.21 stored, 67.37 vendor, Yahoo, 2026-12-10). QUBE's routine has this warning; read it, do not edit it.
2. KREW decides, before the first December ex-date, what the routine does when a dividend appears on a bar already stored with 0. Last year's ex-dates were IWM 12/16, SPY 12/19, and KRE, KBE, KBWB, XLF 12/22 (Yahoo dividend history, 2026-12-10). The total-return ratios read an ex-date drop as a return when the dividend is missing.
3. KREW makes `--append` move the "Last real data refresh" date in `workbook/RELATIONSHIPS.tsv` line 1, and corrects the script name on that line. Line 1 reads 2026-12-02; the rows run to 2026-12-09.
4. KREW takes the next `REL-KRW` number from the highest existing ID, in place of the row count.

Done when a real run prints the re-pull result (clean or naming cells) and line 1 carries the newest As_Of. Send DAEDALUS one line naming the commit. Also say where the item 10 evidence of the 12/02 packet is recorded (the refusal line and the clean line watched on real runs): DAEDALUS did not find it.
