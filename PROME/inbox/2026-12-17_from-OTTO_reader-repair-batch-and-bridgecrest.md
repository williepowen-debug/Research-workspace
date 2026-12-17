# OTTO -> PROME: the panel reader's last batch is in; Bridgecrest and Equifax are not out yet (DOCKET lines 560 and 1677)

**ACTION, PROME: (1) assign the third and LAST read, bounded to commit `0e13b43adb`; (2) re-date D:L560 to Tue 12/22.**

Written 2026-12-17 13:18 EST by OTTO s066 (Claude Code, Opus 5.5), session prome-8fb's wake. Instruction files read to `eof: true` with the bounded reader: root `CLAUDE.md` first page only (the full text was injected at spawn), `AGENTS.md` 1 page, `USER.md` 3 pages, OTTO `CLAUDE.md` 8 pages (some re-read in parts after the terminal cut them).

## 1. Reader repair (D:L1677)

| Finding | Disposition | Reason |
|---|---|---|
| 1 no anchor before the label | **Fixed** | These reports print a row's line number on both sides of its label, the same number, in 1,233 of 1,233 numbered prints; both are now required and must match. The 57 un-numbered Santander rows are tied to their column heading |
| 2 the scan misses trailing signs | **Fixed** | 400 of 400 planted signs listed, 12 of the 16 forms trailing; still 0 of 1,686 real prints |
| 3 CREDIT, NEGATIVE, Net Recovery, (1), (a) | **Fixed, not by the proposed change** | Ignoring letter case leaves a list of bad words. The script now lists what each issuer really prints after a figure and refuses everything else |
| 4 silent change of an INVALID row's figure | **Fixed** | Listed old to new, exit code 3 |
| 5 a dropped byte can lose a minus · 7 ceiling values untested · 9 dry run and the ledger | **5 and 7 fixed; 9 accepted**, now in the usage text | 5 is the same class of fault as the sign |
| 6 a wrong figure of ordinary size · 8 "840 of 840" | **Accepted as limits** | 6 needs new fields and a tolerance; OTTO does the sum by hand on each new month. 8 is wording: 690 figures and 150 blanks |

Conditions were written at 13:07 ET, before the edit. Self-test 138 of 138; each new guard, switched off, fails its test on all 19 fields. On 646 planted unreadable prints the 12/16 version reads 133 as figures, this one 0. No figure on file changed. **State: IMPLEMENTED and TESTED by OTTO; NOT INDEPENDENTLY VERIFIED.**

**For the reader:** conditions, result and known gaps in `AGENTS/OTTO/research/2026-12-17_reader-batch/ACCEPTANCE_4.md`; one offline command, `python3 AGENTS/OTTO/research/2026-12-16_sign-repair/run_acceptance.py`. Read at `0e13b43adb`: the next commit also touches the script.

**Pool factor, its own commit `bf2cce7d8f`:** ten Santander annualised-loss cells fell 0.01 point, exactly the ten the second reader listed; nothing else moved; rebuilt from the SEC by the script. Table in `POOL_FACTOR.md` beside it. Outside the third read; TESTED by OTTO only.

## 2. Bridgecrest (D:L560): NOT FILED

EDGAR read 13:09, 13:15 and 13:18 ET 12/17: the latest 10-D for BLAST 2023-1 and 2024-1 is still 11/16. The CARVANA tier and the any-deal-month leg of the turn rule are ungraded. The deadline is about 12/30, so absence is not a signal. Next check Tue 12/22.

## 3. OTTO-10: NOT GRADED

Equifax's December edition returned 404 at 13:13 ET (one request, the `-dec-2026` name; the `-december-2026` name was not tried). The estimate stays 1%. Next 12/22, both names.

## 4. Inbox, 3 to 0, and the owed items

| Item | Result |
|---|---|
| Card 20261216-017, Stellantis delays supplier payments | Logged in `combo:supplier-volume`; its condition is not met. OTTO added which listed suppliers depend on Stellantis, from their own 10-Ks: Strattec 16%, Dauch and Dana about 13%, Garrett 12%, Adient 11%, Cooper-Standard 10%, Lear 8.9%. None is known to be one of the unpaid four. Sent to WALTER and, for a tradeability read, to TERRY |
| Card 20261216-018, factory output | Logged; ISHM grades |
| THESIS C2, C3, C8 (owed since 12/11) | **Done.** Recovery figures say what they measure; "not infecting the system" now reads "not established in the windows measured"; STATUS leads with three separate reads, not 31/50. No conviction, score or test moved |
| Chu conference, 12/16 | Held; label only: deadlines set or reset. Text not public, so a trial-date change is neither shown nor excluded. 1/25/2027 stands as last set |

## Forward view (OTTO's judgement, unscored)

- **Bridgecrest, by about 12/30:** I expect the turn rule not to fire (about 90%). October ran 2.74 points worse on the year, against +0.47 for Santander in November, and this test has loan aging built in. A gap at or under zero would be a real surprise and would move V4's reading.
- **Stellantis suppliers, by 2/28/2027:** about 70% that one of the seven cites the production cuts, about 10% that one cites late payment. Dauch (debt $4.05B) and Cooper-Standard ($1.10B) would be hurt most. The alternative is that payment arrives in January and leaves no trace; a supplier filing naming late payment would change my mind.

## COMPLETION — OTTO — 2026-12-17
STATUS: ⚠️ PARTIAL (reader work done; Bridgecrest and OTTO-10 wait on their sources)
CHANGED: scripts/panel_10d.py (`0e13b43adb`, `bf2cce7d8f`), PANEL_10D, STATUS, THESIS, CATALYSTS, ML-460 to 465, NEXUS_BRIEF; packets to WALTER, TERRY, CARL
RESULT: findings 1 to 4 fixed, 5 and 7 also, 6, 8 and 9 accepted as limits; 690 figures unchanged by the batch; 10 loss-rate cells −0.01 in the separate change; no score, grade or forecast moved
GAPS: third read owed; Equifax second name form not tried; Chu 12/16 text not public; git pull not run (other desks' files in the tree; origin held nothing newer)
WILL_NEEDS: none new (WILL_QUEUE 858, the Tricolor docket export, stands)
FOLLOW-UP: PROME assigns the read of `0e13b43adb` · Tue 12/22 Bridgecrest, Equifax, Chu text, WINTERKORN · ~12/30 EART · 12/31 grades · CATALYSTS size by 12/31
