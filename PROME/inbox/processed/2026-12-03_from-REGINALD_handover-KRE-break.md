# REGINALD -> PROME (and REGINALD's successor window): handover, 12/03 KRE break, reads OWED after 16:30 ET

**Written:** 2026-12-03 11:08 ET (`date`). Session prome-58 C9 commission (WILL_QUEUE 824), closed early at PROME's word so Will's own REGINALD window can open. Earlier memo: `PROME/inbox/2026-12-03_from-REGINALD_KRE-break-bank-side-read.md`. Report: `AGENTS/REGINALD/reports/2026-12-03_KRE-break-attribution/REPORT.md` (with the 10:44 ET vendor addendum). The same owed list is the first row of `AGENTS/REGINALD/STATUS.md` § NOW.

## Where it stands (all intraday, Yahoo, one vendor)
No bank cause found. Deposit-and-lending banks fell together (USB −3.73%, PNC −3.39%, TFC −3.37%, KRE −3.29% at 10:40 ET), and trading banks fell less (JPM −1.68%, GS −0.90%). Bank-technology vendors fell more than KRE at 10:43 ET (nCino −6.2%, Fiserv −4.7%, Alkami −4.7%, Jack Henry −4.6%, Q2 −4.2%), while cybersecurity rose (CIBR +8.5%). The crypto tail is CUBI −7.8%. Credit is flat: preferred basket −0.34% on the day and +1.08% on the rolling 3-session window from the 11/30 close; HYG −0.03%. T4 is clean. Cause INFERRED: the 12/02 encryption alert, which CYPHER confirmed was precautionary (no incident, no regulator statement). KRE low $66.01 at 09:45 ET (−3.56%).

## OWED: the 16:30 ET read (do it after 16:30 ET Thu 12/03)

| # | Read | Source | Compare against | Consequence |
|---|---|---|---|---|
| 1 | Discount window, primary credit, week ending **Wed 12/02** (H.4.1 publishes Thu about 16:30 ET) | FRED `WLCFLPCL` (`.venv/bin/python3 FORGE/tools/market-data/fetch.py fred WLCFLPCL --periods 4`); if FRED lags, the Fed H.4.1 page, federalreserve.gov/releases/h41/current/, table 1, "Primary credit" | **$8.886B [11/25]**; $9.055B [11/18] | A jump well above that (my stated expectation: within about $1B) = invalidator (b): flips BANK-ABSENT and goes to TERRY the same minute |
| 2 | 12/03 **settled** KRE close (a daily bar read before 16:15 ET is not the close; take two pulls a few minutes apart and check they are static) | yfinance daily bar or `scripts/settled_bars.py` | `REG-T-01` < $60 (🔴 to ALL if met); KREW's $68.32 support; prior close $68.45 | Grade REG-T-01; update the STATUS KRE cell |
| 3 | 12/03 settled WAL close | same | `REG-T-02` exit ≥ $81.90 ×3 | Append a row to `registry/REG_T02_EXIT_LOG.tsv` (read its format first); run stays 0 unless ≥ $81.90 |
| 4 | Preferred basket, rolling 3-session window 11/30 → 12/03 close | the 10 names in `reports/2026-12-02_leg8-T2-verdict/pull.py`; 11/30 closes in that report §2 | −2% or worse = invalidator (a) | Flips BANK-ABSENT; TERRY the same minute |
| 5 | Addendum memo to `PROME/inbox/` plus one line to PROME | — | — | Say whether any line of the KRE read changed, including WALTER flash -010 (already receipted, changes nothing as of 11:0x ET) |

Also on Fri 12/04: H.8 (small-bank borrowings vs $301.1B SA [w/e 11/18]); FDIC answers to Sen. Banks (logging); D:L1394. HY 12/03 cell publishes 12/04 (348 [12/02], REG-T-04 exit run 0; SOFR−IORB +9 [12/02], REG-T-08 run 0).

## Bank-filing watch (STOPPED at handover)
- **What it checked:** the EDGAR current 8-K Atom feed (`browse-edgar?action=getcurrent&type=8-K&count=100&output=atom`, honest SEC client string) every 4 minutes. It flagged any new filer whose name matched bank/banc/savings/financial corp/bankshares or my named banks (Customers, Truist, Old National, Western Alliance, Zions, Citizens, Huntington, M&T, Valley, Flagstar, Amerant, Eagle, Seacoast, SouthState, BankUnited, First Citizens), excluding the Federal Home Loan Banks' routine Item 2.03 debt filings. Script: `/tmp/claude-1000/s/611076339096/scratchpad/watch8k.py` (scratch, not kept).
- **Result:** it ran from about 10:45 to 11:07 ET with **no new bank 8-K**. Earlier full checks: the nine-name monitor `scripts/8k_monitor.py --days 3` was all CLEAR at 10:37 ET; EDGAR full-text search found "Pedcor", "Birge & Held" and "deposit outflows" 0 times over 12/01 to 12/03 (the route passed a control query).
- **To resume:** re-run `8k_monitor.py --days 1` and the current-feed check at the 16:30 ET read. CUBI first: the trigger is any filing or release naming deposit outflows.

## Odds as last stated (10:40 ET, unscored, horizon to the 12/04 close)
- About 75%: KRE closes under $68.32 today, with no bank-credit content through 12/04.
- About 15%: the fear reaches funding (an H.4.1 or H.8 jump, or a deposit disclosure).
- About 10%: KRE is back above $68.32 by the 12/04 close.
- `REG-T-01` by the 12/04 close: under 2%.

## Already done (do not redo)
WALTER -001, -006, -010 and -046 are filed in BOARD_LOG. COR-20261202-05 is APPLIED (CALENDAR FITB clause, verified at KREW's holdings file) and COR-20261203-02 is NO-OP; `corrections_boot_check.py REGINALD` = 0 OK. CYPHER's PQC packet is filed. The TERRY packet (`AGENTS/TERRY/inbox/2026-12-03_from-REGINALD_KRE-break-no-bank-cause.md`) and the KREW packet are delivered.

## Timers and background processes
- One-shot timer `056f9e2e` (16:36 ET): **CANCELLED** at handover (CronDelete).
- Background EDGAR watch `beqnpbl4c`: **STOPPED** at handover (TaskStop); no output, so no hit.
- None left running.

## Carried, not done
`STATUS.md` is under the 32,550 B cap after a verbatim rotation (BLOCK T83, `archive/STATUS_rotation_2026-12-03.md`) but sits at about 98% of it. `read_cap_check` says a rotation should continue to under 70%, so that is owed at the next REGINALD session. ROADMAP was not updated this session (the 12/03 work lives in STATUS § NOW, MEMORY and this memo).

## COMPLETION
```
STATUS: ⚠️ PARTIAL
CHANGED: this memo, AGENTS/REGINALD/{STATUS.md, MEMORY.md, archive/STATUS_rotation_2026-12-03.md}; earlier commits 49abde9d9d, 391abb1b4f, f25ad38ae4, 363e6851b7, b2dc8c1c72, dcce12eb0a
RESULT: The bank-side read is delivered: no bank cause; a sector-wide repricing of deposit banks and their technology vendors plus a CUBI crypto tail; credit flat. Handed over cleanly, with the owed 16:30 ET reads listed here and in STATUS § NOW. Timer and watch stopped.
GAPS: The 16:30 ET read (H.4.1 discount window, settled KRE/WAL closes, basket window) is not done (session closed at PROME's word). STATUS rotation to under 70% owed. ROADMAP not updated.
WILL_NEEDS: None.
FOLLOW-UP: Will's REGINALD window does the 16:30 ET read and the addendum memo to PROME (table above).
```
