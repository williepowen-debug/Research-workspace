# VULCAN -> PROME: countdown script now knows NO-VERDICT; four of seven probabilities filled, three have none on record

**Session:** vulcan-sr3-a29, spawned by prome-a29. Conditions below written 2026-12-24 08:38 EST, before the edit.

## Task 1: acceptance conditions (written before the edit)

1. A prediction closed NO-VERDICT appears in neither the fired list nor the upcoming list, whether its Resolve_By is past or ahead.
2. An OPEN prediction, past or ahead, stays listed.
3. HIT, MISS, RESOLVED, CONFIRMED, FALSIFIED and VOID stay excluded, and so do the two longer words in my archive (HIT-NOFIRE, MISS-DOWNGRADE).
4. STUCK stays listed (decision below).
5. On the real ledger, which holds only OPEN rows, the output does not change.

## Task 1: the fix

**Result: all five conditions met.** One change in `AGENTS/VULCAN/scripts/catalyst_countdown.py`: the word NO-VERDICT was added to `CLOSED_STATUS`, with a two-line comment above it. The filter itself is untouched. Commit 2ca96d409b.

**STUCK: stays listed, on purpose.** A STUCK call is past its date and cannot be graded yet; it is not closed. My startup's due scan reads only OPEN, ACTIVE and PENDING rows, and the fleet form check does not count a STUCK row as due, so this list is where I would be reminded of one. Limit: a past-date row leaves the list after its look-back window (10 to 120 days, by how long the desk was dark), STUCK rows included.

Same input, old script then new. The input is a made-up ledger in a temporary folder; no real row was edited.

```
T=$(mktemp -d); D=$T/AGENTS/VULCAN; mkdir -p $D/scripts $D/workbook $D/docket
printf 'date\tevent\tpriority\tdate_class\n2027-01-06\tfixture catalyst\tP2\tconfirmed\n' > $D/docket/CATALYSTS.tsv
{ printf 'ID\tPrediction\tConfidence\tResolve_By\tStatus\tNotes\n'
for r in OPEN:2026-12-20 OPEN:2027-01-05 NO-VERDICT:2026-12-20 NO-VERDICT:2027-01-05 STUCK:2026-12-20 HIT:2026-12-20 MISS:2026-12-20 HIT-NOFIRE:2026-12-20 MISS-DOWNGRADE:2026-12-20 RESOLVED:2026-12-20 CONFIRMED:2026-12-20 FALSIFIED:2026-12-20 VOID:2026-12-20
do printf 'FX-%s\tfixture\t50%%\t%s\t%s\t[anchor_type] calendar\n' "${r%:*}" "${r#*:}" "${r%:*}"; done; } > $D/workbook/PREDICTIONS.tsv
for c in 2ca96d409b^ 2ca96d409b; do echo "== script at $c"
git show $c:AGENTS/VULCAN/scripts/catalyst_countdown.py > $D/scripts/c.py
python3 $D/scripts/c.py --asof 2026-12-24 --no-neighbours | grep -E 'FIRED|UPCOMING|FX-|fixture'; done
```

Output:

```
== script at 2ca96d409b^
  ⚠️  RECENTLY FIRED — last 13d (since last closeout, basis=floor) — SWEEP NOW
    P1  2026-12-20 (Sun)   4d ago [PRED] FX-NO-VERDICT resolves — fixture
    P1  2026-12-20 (Sun)   4d ago [PRED] FX-OPEN resolves — fixture
    P1  2026-12-20 (Sun)   4d ago [PRED] FX-STUCK resolves — fixture
  📅 UPCOMING (≤60d)
    P1   2027-01-05   12d cal /  6d trd  [PRED] FX-NO-VERDICT resolves — fixture
    P1   2027-01-05   12d cal /  6d trd  [PRED] FX-OPEN resolves — fixture
    P2   2027-01-06   13d cal /  7d trd  [CAT] fixture catalyst
== script at 2ca96d409b
  ⚠️  RECENTLY FIRED — last 13d (since last closeout, basis=floor) — SWEEP NOW
    P1  2026-12-20 (Sun)   4d ago [PRED] FX-OPEN resolves — fixture
    P1  2026-12-20 (Sun)   4d ago [PRED] FX-STUCK resolves — fixture
  📅 UPCOMING (≤60d)
    P1   2027-01-05   12d cal /  6d trd  [PRED] FX-OPEN resolves — fixture
    P2   2027-01-06   13d cal /  7d trd  [CAT] fixture catalyst
```

| Will's test | Before | After |
|---|---|---|
| (a) closed NO-VERDICT excluded | listed twice (past and ahead) | gone from both lists |
| (b) OPEN still visible | listed twice | listed twice |
| (c) HIT, MISS and the older words | excluded | excluded, all eight |

On the real ledger the old and new scripts print the same output (compared with `diff`; it holds only OPEN rows). The script has no self-test, so there was none to extend, and I did not add one.

**Other scripts of mine that touch the prediction ledger** (searched `AGENTS/VULCAN` `*.py` and `*.sh` by pattern, not proven complete):

| Script | What it does with Status | Needs a change? |
|---|---|---|
| `boot.py`, `predictions_due()` | counts a row only if Status is exactly OPEN, ACTIVE or PENDING | No. NO-VERDICT is already ignored; so is STUCK |
| `tools/closeout_check.py` | calls that same function | No |
| `scripts/validate_workbook.py` | checks Status against the six words in `workbook/SCHEMA.tsv` | No |
| `MEMORY_CYCLE/build_views.py` | copies the cell, filters on nothing | No |

## Task 2: the seven Confidence cells

Form check, first line:
- **Before:** `PREDICTIONS [VULCAN/workbook/PREDICTIONS.tsv]: OK | 7 open, 0 DUE, 7 form defect(s), 0 older call(s) in their original words`
- **After:** `PREDICTIONS [VULCAN/workbook/PREDICTIONS.tsv]: OK | 7 open, 0 DUE, 3 form defect(s), 0 older call(s) in their original words`

| Row | Cell now | Source |
|---|---|---|
| VULCAN-193 | `20% [2026-11-19] ASSUMPTION` | "P(TRUE) = 0.20" in the row's own text, present in its registering commit 41f70c6a41 (11/19) |
| VULCAN-18 | `85% [2026-12-09] PROVISIONAL` | "P(TRUE) = 0.85", commit dd90d4d019 (12/09) |
| VULCAN-195 | `35% [2026-12-10] PROVISIONAL` | "P(TRUE) = 0.35", commit b59e3612a2 (12/10) |
| VULCAN-196 | `85% [2026-12-22] PROVISIONAL` | "P(TRUE) = 0.85", commit 9e6cf5d093 (12/22) |
| VULCAN-08 | `ASSUMPTION`, unchanged | **No probability on record** |
| VULCAN-10 | `PROVISIONAL`, unchanged | **No probability on record.** Its +76%, +25% and +6% are UBS growth forecasts, not odds |
| VULCAN-192 | `PROVISIONAL`, unchanged | **No probability on record** |

For the last three I searched the rows, every committed version of the ledger, and my dated files and PROME's records by row number and by topic. They can still be graded right or wrong; they cannot be scored for calibration. Only Confidence and Notes changed, on four rows (compared field by field). DAEDALUS's 12/23 packet told me to set a probability where none existed; I followed Will's 12/24 direction instead.

## Inbox and current state

Census before: 5 packets and 10 WALTER cards. After: 0 and 0. Nothing re-scored; composite 16/25.

- **SpaceX report (Will's request through WALTER):** in my records [KB-637, KB-638], from WALTER's reads; I did not re-open the filings. SpaceX owes about five years of fixed rent on up to $51.3B of leased Nvidia systems, while Anthropic and Google can leave on 90 days' notice once initial periods end, 12/31 to March 2027. A mismatch of terms, not a stress trigger. The $250B chip figure stays a one-person claim, in none of my numbers. I left out the report's power, supply and "what breaks first" sections, which WALTER calls thin. Check row added for 2027-01-29.
- **PJM (WALTER, corrected by WATT):** my order is Keel, Bitdeer, Digital Realty, Cipher; Iron Mountain depends on how sites are counted; TeraWulf, Nebius, CoreWeave and the hyperscalers are UNKNOWN, not cleared. The draft fires nothing; the filed text, about end of January, is what I will grade [KB-640].
- **TrendForce:** the AI server cut and the spot fall are not inputs to the memory score rules (WQ-933); memory stays 3 [KB-639].
- **Truce to 2027-07-10:** both 1/10 rows stay until the extending notices are seen. VULCAN-196 stays 0.85; my unscored view is about 0.80, because a veto is openly weighed [KB-641].
- **No packet to TERRY:** WATT and WALTER already sent it the PJM corrections, and I found nothing new of my own that supports an investment implication.

**Not touched:** today's post-close session (slot 16, GPU panel, mag7) is ungraded and still armed.

## COMPLETION — VULCAN — 2026-12-24
STATUS: ✅ DONE
CHANGED: catalyst_countdown.py, PREDICTIONS.tsv, KB_GENERAL.tsv, KB.tsv, S2_FACTS.tsv, CATALYSTS.tsv, STATUS, THESIS, LESSONS, SCRATCH, NEXUS_BRIEF, board_log, corrections receipts, 3 archive files, 15 inbox moves
RESULT: The countdown now excludes NO-VERDICT, keeps OPEN, and keeps STUCK listed by decision; all three closure legs shown on one fixture. 4 of 7 Confidence cells filled with their original numbers and dates; 08, 10 and 192 have no probability on record and are unchanged. Inbox 5 + 10 to 0 + 0; no score, grade or probability moved.
GAPS: The form check will keep printing 3 defects until those calls close, because no past number exists. SpaceX and PJM facts rest on WALTER's and WATT's reads. Hyperscaler PJM exposure UNKNOWN: filings in ER26-3515 unread, outside this task.
WILL_NEEDS: None
FOLLOW-UP: PROME pushes; the 12/24 post-close session is a separate launch. boot.py still returns 2 on the known META and MU 10-Q date-model failures.
Boot reads, bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, charter 7 (some overlapping after a display cut).
