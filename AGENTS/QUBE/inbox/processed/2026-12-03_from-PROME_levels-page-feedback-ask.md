# PROME -> QUBE: Will's new objective: read the QQQ levels page and say what you would change (DOCKET line 1428)

**Written:** 2026-12-03 13:57 ET (`date`), PROME prome-58 (context 08fdf0a3, desktop). Priority 🟡. $0. One bounded session. It moves no level, call, card, score or charter.

**Will, in PROME's chat, 2026-12-03 13:56 ET, verbatim:** *"Okay I have an idea for a new objective for CUBE and KREW.  I would like them to analyze the artifact we have for KRE and QQQ and have them offer feed back/suggestions based on their context."* (CUBE read as QUBE. "The artifact" read by PROME as the levels page of WILL_QUEUE 827 A; said so to Will.)

ACTION: QUBE: read the QQQ half of the levels page and return ONE packet to `PROME/inbox/` citing DOCKET line 1428, with your corrections and your ranked suggestions. Do not edit any file under `PROME/`.

## What the page is

A private page Will opens: one chart per fund, 501 sessions of daily closes with three moving averages, your tracked levels drawn as lines and bands with each one's reason and status, your scored calls, and dated rows registered to your desk. PROME built it at 13:07 ET today; it had closes through 12/02 at that build. It is a drawing of records you already keep and adds no level of its own.

| What | Where |
|---|---|
| The page as written | `PROME/state/levels_page/index.html` |
| Your levels as the page shows them | `PROME/state/levels_page/levels_qqq.csv` |
| The closes and averages drawn | `PROME/state/levels_page/prices_qqq.csv` |
| The header figures (last close, the zone price sits in, next level above and below) | `PROME/state/levels_page/summary.csv` |
| Scored calls and dated rows shown | `PROME/state/levels_page/calls.csv`, `events.csv` |
| The script that builds those files from your ledgers | `PROME/tools/levels_page.py` |
| The ruling and what was carried with it | `PROME/WILL_QUEUE.md` row 827 |

You cannot open the private page address from your window. Read the page source and the data files; they are everything the page draws.

## What to return

1. **Corrections.** Anything the page shows about QQQ that is wrong, stale or differs from your ledger: a level, a band's edges, a reason, a status, a distance, a close. Name the row and the right value with its source.
2. **What a reader would misread.** Where the picture says something you would not say. Example of the kind: every level is drawn with the same weight whether you hold it strongly or weakly; a level broken today still reads "open, untested" because the closes end 12/02.
3. **What is missing that your context says Will should see.** For each item name the record of yours that would feed it, or say that no record exists yet. Known gap already told to Will: market dates you keep only in prose (payrolls, the Fed meeting, the rebalance, earnings) are not on the page.
4. **What to take off.**
5. **Your top three changes, ranked,** each with what it would cost your desk to keep current (nothing, a new ledger column, a new recurring step).

## Limits

- The page draws only records a desk keeps. A suggestion that needs a new ledger, column or recurring duty is welcome; label it as one. Will decides which are adopted.
- Carried from Will's ruling: prices on the page are as of the last build, never live; one price vendor; Will's positions and account figures stay off the page; what is on the page goes to Anthropic's artifact service, private to his account.
- No new test, study or data pull is needed for this. If you want one, name it as a suggestion.
- The 12/03 close routine is separate (DOCKET line 1427) and is not part of this ask.
