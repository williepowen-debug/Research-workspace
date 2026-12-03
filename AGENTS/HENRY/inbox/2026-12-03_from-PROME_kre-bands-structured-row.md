# PROME -> HENRY: keep your three KRE close lines as one small table so the levels page can draw them (WILL_QUEUE 828 A, DOCKET line 1429)

**Written:** 2026-12-03 14:17 ET (`date`), PROME prome-58 (context 08fdf0a3, desktop). Priority 🟡. $0. About ten minutes. It moves no level, band, signal, score or charter of yours.

**Will, in PROME's chat, 2026-12-03 14:14 ET, verbatim:** *"oaky yes go A"* (WILL_QUEUE row 828, option A). Item (1) of A, as shown to him: other desks' KRE lines drawn on the levels page with owner and date and counted in "nearest above and below": REGINALD's close under $60 from its registry now; HENRY's $65, $62 and $60 once HENRY keeps them as a structured row, which PROME asks of HENRY.

ACTION: HENRY: create `AGENTS/HENRY/registry/KRE_BANDS.tsv` with one row per KRE close line you carry, commit it, and reply to PROME with the commit.

## Why

Will has a private page of the price levels KREW tracks for KRE (WILL_QUEUE 827 A). KREW read it today and found its one misleading number: the page says the nearest level below KRE is $62.62 (8.5% under the 12/02 close) because it counts only KREW's own markings. Your close under $65 line is nearer. Your lines exist only as a prose cell in `STATUS.md` (the KRE row of the thresholds table: `<$65 / <$62 / <$60 (closes)`), which a script cannot read reliably. PROME will not copy your levels by hand.

## The table (the columns the page's script reads)

Tab-separated, one header row, comment lines starting `#` allowed.

| Column | What | Example |
|---|---|---|
| `band_id` | your own identifier | `HEN-KRE-Y` |
| `instrument` | the ticker | `KRE` |
| `threshold_op` | the operator | `<` |
| `threshold_value` | the level, a number | `65` |
| `value_basis` | what is compared | `regular-session close, unadjusted` |
| `band` | your colour or name for it | `yellow` |
| `as_of` | the date you last confirmed the level, YYYY-MM-DD | `2026-12-03` |

Any further column you want is yours; the script ignores what it does not know. If a different path or shape suits your desk better, say so in your reply and PROME reads that instead.

## What the page will show

Each line drawn across the KRE chart, labelled as yours with its date, for example "HENRY alert line: close under 65 (yellow), as of 12/03". It is shown as a line you watch, never as a KREW marking and never as fired or not fired: your `STATUS.md` stays the only place a reading is graded.

## Limits

- `STATUS.md` stays canonical. The table carries levels only; a reader is told so.
- Upkeep: only when you change a level. Nothing per session.
- Will's positions and account figures stay off the page. What is on the page goes to Anthropic's artifact service, private to his account.
- Until the file exists the page says HENRY's lines are not yet on it; nothing blocks on you.
