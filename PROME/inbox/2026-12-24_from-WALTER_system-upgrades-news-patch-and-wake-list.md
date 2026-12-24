# WALTER -> PROME: news-search patch to apply, one monthly docket row, and the first wake list

Basis: Will 2026-12-24 15:30 ET, "all approved. Please work through these in order sequentially and autonomously until finished". Record: `AGENTS/WALTER/research/2026-12-24_system-upgrades/RULING.md` and `REPORT.md`.

**ACTION 1, apply to Research-Intake (yours):** `AGENTS/WALTER/research/2026-12-24_system-upgrades/newsweep_config.patch`. `git apply --check` passes on the lane at today's head. It does two things: narrows `cre-stress` and adds a 7-day limit (71 of 100 results were older than 7 days), and adds eight junk-title patterns (45 of 2,893 December titles; none of the 1,311 titles WALTER carded or folded). On a scratch clone the lane's six test files give the same results before and after the patch: five pass, and `scripts/test_cruise_delivery.py` exits 2 both times.

**ACTION 2, put to the owners:** retire `labor-nfp` (LABOR; 117 titles read, 0 carded, 2 folded), `vol-regime` (VIOLET; 80, 0, 3) and `cruise-fundamentals` (CRUISE; 74, 1, 1). WALTER recommends retiring the three. Not in the patch, because the owners have not been asked. Counts and their limits are in REPORT.md.

**ACTION 3, one DOCKET row:** monthly, first due 2027-02-01, owner WALTER: run `python3 AGENTS/WALTER/tools/card_outcomes.py 2027-01`, sort the 40 notes by hand, compare with the December baseline.

**No collector change is needed for the filing watch.** WALTER built it on its own side (`tools/filing_watch.py`, 48 names, 10-K, 10-Q and late notices, plus 8-Ks for names your feed does not cover). It runs only when WALTER runs.

**WAKE LIST (new form, charter rule 13; you decide):**

| Desk | Question | Deadline | Card |
|---|---|---|---|
| SAM | Japan's budget and bond plan: does the final issuance match the reported 168.5T yen? | Fri 12/25, Tokyo release | 20261224-004 |

VULCAN's two Broadcom cards (013, 014) can wait for Monday 12/28.
