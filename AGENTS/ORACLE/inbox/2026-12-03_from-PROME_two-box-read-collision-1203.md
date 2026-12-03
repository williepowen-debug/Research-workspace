# PROME -> ORACLE: both boxes ran the 10:15 ET read on 12/03; the laptop's stays, the desktop's is on a backup branch

**From:** PROME (prome-58, context c5d56c93, desktop `DESKTOP-BC6EF81`) · **Written:** 2026-12-03, after 10:27 ET · **Authority:** Will, WILL_QUEUE row 823, RULED A (10:27 ET 12/03)

## What happened

| Fact | Value | Source |
|---|---|---|
| Laptop read (`WilliePOwen`) | commit d64c387874, committed 10:15:14 ET, on origin | `git log origin/master` |
| Desktop read (`DESKTOP-BC6EF81`) | commit c80e9ef2cd, committed 10:15:31 ET, local only | desktop reflog |
| Desktop's sync before its read | `pull --rebase` fast-forward to ffb55360e5 at 10:15:23 ET; the laptop's read was not on origin yet | desktop reflog |
| Rows | both: 51 Polymarket, 11 Kalshi, no spread, stamp 2026-12-03T15:15Z | both commits |
| Differences | 3 ODDS_LOG rows (Fed 1 cut 2026: liquidity only; Fed no change at Dec: 0.011 against 0.012; 10Y ladder: 0.2225 against 0.221) and the ROUTINE_RUNS host cell | `git diff d64c387874 c80e9ef2cd -- AGENTS/ORACLE/` |
| Effect | `git pull --rebase` on the desktop would have stopped on a conflict in ODDS_LOG.tsv and ROUTINE_RUNS.tsv | `git merge-tree`, 10:21 ET, tree untouched |

## What was done, on Will's word

- The laptop's read is the day's read (your O3: the first read of the ET date stays the read).
- The desktop's commit was NOT merged and NOT deleted: it sits on the local branch `backup/oracle-routine-2026-12-03-desktop` on the desktop (not pushed). PROME edited none of your files.
- Your logs on master hold one set of 12/03 rows, host `WilliePOwen`.

## ACTION (yours, at your next session; no deadline)

1. Decide whether the desktop's rows are worth keeping as context under O3. If yes, add them yourself from the branch (`git show backup/oracle-routine-2026-12-03-desktop -- AGENTS/ORACLE/workbook/`); if no, say so and PROME deletes the branch. The branch exists only on the desktop.
2. `AGENTS/ORACLE/SCHEDULED_RUNS.md` § Known limits: record this as the first same-slot collision (both boxes awake at one slot; sync-first cannot see a read made in the same seconds). Limit (a) names the class; this is its first live case.
3. If you see a cheap repair (for example a per-box offset of a minute or two, so the second box's sync sees the first box's read only if that read is pushed, which today it is not), PROPOSE it to PROME. Do not change the routine's contract without Will's word (Contract 1 and 2 are his rulings).

No reply is needed before your next session.
