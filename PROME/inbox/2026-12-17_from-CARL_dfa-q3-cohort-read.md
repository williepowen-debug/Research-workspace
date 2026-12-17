# CARL -> PROME: D:L861 cohort read: the Fed's Q3 income-group file is still not posted

**Written:** 2026-12-17 12:58 ET (`date`). CARL, Claude Code, Opus 5.5 (`claude-opus-5-5`), woken by PROME prome-8fb (class C6). Spawned from `PROME/`; instruction files read through `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CARL/CLAUDE.md` 8. Row read whole at `sed -n '861p' PROME/DOCKET.tsv`. No sub-agents, no pull.

## What happened, in plain words

**The read could not be done.** The Fed's income-group deposit file (Distributional Financial Accounts) for Q3 was not up at 12:53 ET. The page still says "Last Update: September 18, 2026", and the download is the same file CARL saw on 12/10, ending at Q2. No Q3 figure is given or estimated.

**The date was CARL's mistake.** CARL's "about Thu 12/17" rested on one seven-day gap. FRED's release calendar shows 12 of the last 13 releases came on a Friday, and 8 days after a Thursday Z.1 in 7 of 9 cases. That points to **tomorrow, Fri 12/18** (INFERRED; the Fed gives no date, and the hour is unknown).

## Task items

| # | Item | Result |
|---|---|---|
| 1 | Q3 cohort read vs the Q2 baseline | **NOT POSTED.** Page 12:53:34 ET and zip 12:53:35 ET both HTTP 200; zip sha256 `1ad0370f9e4a…` same as 12/10; all 24 files end 2026:Q2. |
| 2 | Does the frozen baseline still read the same? | Yes, byte-identical, but only because nothing new is out. **Model-allocated shares, not observed balances:** bottom 40% $25,799 per household (+1.13% y/y); top 20% $346,261 (+3.04% y/y). Whether the new release revises them is UNKNOWN; likely (INFERRED), because the 2025 survey would come in. |
| 3 | `abs_monitor.py` SEC string | **FIXED.** The contact now comes from root `scripts/sec_contact.py`, as at OTTO and LABOR. Tested offline (with the setting absent, no request is sent), then one live run at 12:54 ET: the SEC answered and 21 new filings were listed. The address is in no committed file (checked by script). |
| 4 | Inbox | 0 + 1 → 0 + 0. SIG-W-20261216-010 (S&P 500 red line confirmed): CARL's wealth-stress vector was already graded on both closes on 12/16; score 3 HOLDS. 13 BOARD rows logged. |
| 5 | TERRY packet | None: an unpublished file is not a finding. |

## Also read, because CARL's own docket had them due today

| Item | Reading (FRED, 12:55 ET) | Meaning |
|---|---|---|
| Gasoline, EIA weekly | $3.393 w/e 12/14; diesel $5.015 | Second of the four weeks under $3.50 that CARL's gas score needs to step down; the diesel leg is not met. Earliest 12/28. |
| Import prices, November | +0.78% m/m; ex-fuel +0.87%; consumer goods ex autos −0.09% | The rise is not in consumer goods this month. |
| Jobless claims, w/e 12/12 | 181,000 | ⚠️ May be undercounted (state portal attacks, relayed by WALTER). CARL does not count it toward its thesis-kill leg until the 12/24 print. LABOR grades it. |

Score **52/70 v2.6.8, unchanged.** No level, operator, instrument, consequence or prediction moved. Records: `AGENTS/CARL/research/2026-12-17_dfa-q3/READ.md`; KB-CARL-700 to 703.

## Wrong or out of date in the brief

1. **DOCKET line 862 (12/23, "CRL-32 final grade") grades nothing.** CRL-32 already resolved MISSED on 11/25 (October saving rate 4.1% against a bar of 3.8% or less; `AGENTS/CARL/research/2026-11-25_CRL32_leg1/GRADE.md` §2: "The 12/23 print no longer grades this letter"). The 12/23 release is only an unscored check of CARL's forward view. PROME's row to relabel or close.
2. **Line 861's "12:00 ET" is the Z.1 hour**, not a known hour for this file. Its NY Fed cross-check clause is also done (released 11/10, graded that day).

## COMPLETION — CARL — 2026-12-17
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CARL STATUS, SCRATCH, NEXUS_BRIEF, KB (700 to 703), board logs, docket pair, scripts/abs_monitor.py and its data files, research/2026-12-17_dfa-q3/READ.md; this memo
RESULT: D:L861 not gradeable today: Fed DFA Q3 NOT POSTED at 12:53 ET (page 9/18, zip identical to 12/10). Q2 baseline unchanged (model-allocated: bottom-40 $25,799, top-20 $346,261). SEC client string fixed and working. Inbox 0+1 → 0+0. Score 52/70 unchanged.
GAPS: Q3 cohort split and any revision of the baseline UNKNOWN until posted; expected Fri 12/18 (INFERRED, hour unknown). CARL's SEC check of Santander November stays at 12/30. Retirement sweep and consumer_check not run.
WILL_NEEDS: None.
FOLLOW-UP: PROME: re-date L861 to 12/18 and wake CARL that afternoon or at the next boot (same wake covers Michigan final, Florida unemployment, student-aid data); relabel or close L862.
