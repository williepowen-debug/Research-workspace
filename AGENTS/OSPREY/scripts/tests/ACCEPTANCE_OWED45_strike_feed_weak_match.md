# ACCEPTANCE — strike_feed.py weak-match repair (OWED-34 fourth residual = OWED-45 false match)

**Written 2026-11-29, before any code edit** (fix-now session, PROME brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`; packet `inbox/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md` row 2).

## The defect, in its own terms

`diff()` absorbs a feed candidate into an existing `STRIKES.tsv` row when they are within ±1 day and share ONE proper-noun token (df<4) from the row's Facility+Region cells. An absorbed candidate carries a `<strike_id>` in `ledger_match` instead of `NONE`, and boot step 5b(iv) obliges a human to disposition only the `NONE` rows. So a false absorption hides a candidate.

The Facility cell is long prose. The proper-noun test (first letter upper-case) also admits capitalised emphasis words and place words that are not identities. Every false absorption in the committed `MATCHES_*.tsv` files (9/15 → 11/27) rests on exactly ONE such token:

| Run | Candidate (title) | Absorbed into | Carrier | Truth |
|---|---|---|---|---|
| 9/19, 9/20 | "Ukrainian Drone Strike in Sochi Wounds 5" | RU-20260913-KOMYSH-UNNAMED | `crimea` (Region) | FALSE |
| 11/14 | "Russia's largest oil refinery slammed by drones in 8-hour attack" (Omsk 11/11) | RU-20261111-UST-LUGA-PORT | `processing` (emphasis word in Facility prose) | FALSE — hid a refinery-class candidate |
| 11/14 | "Finland Says It Detected Strike on Russian Warship in Baltic Sea" (Naro-Fominsk) | RU-20261111-UST-LUGA-PORT | `finland` (Region) | FALSE — hid a C3-adjacent candidate |
| 11/14 | "Ukrainian Drones Kill 2 in Western Smolensk Region as Baltics and Finland Issue Air Alerts" | RU-20261111-UST-LUGA-PORT | `finland` | FALSE |
| 10/21, 10/23 | "Annexed Crimea Begins Lifting Fuel Rationing ..." | RU-20261018-STPETERSBURG-PNT | `tankers` (emphasis word) | FALSE |

## What a correct result looks like (written first)

- **AC-W1 (the reproduction):** each of the five false absorptions above, replayed against the current ledger with the carrier present in its text, is NOT absorbed: it is emitted with `ledger_match = NONE`, so boot step 5b(iv) makes a human disposition it.
- **AC-W2 (nothing silent):** a refused near-match is named, never dropped: its `note` names the nearest row and the token(s) it shared, and it is written to the committed `MATCHES_*.tsv` with a `ledger_match` value that cannot be mistaken for an absorption (`NOT_ABSORBED_WEAK:<strike_id>`).
- **AC-W3 (ordinary true matches still absorb — the neighbour that must still pass):** a candidate that shares a token from the row's FACILITY NAME (the Facility cell before its first ` — `, ` - `, `: `, `; ` or `. `), e.g. Syzran, Afipsky, KINEF / Kirishinefteorgsintez, Slavneft-YANOS, Kaleykino, Salavat, Petersburg (PNT), Ruchyi, is still absorbed into the same row.
- **AC-W4 (two shared tokens still absorb):** a candidate sharing two or more tokens with a row is absorbed even when neither is in the facility name (Tambov: `michurinsky,tambov`; `druzhba,tambov`; Bulgaria: `bulgaria,marshall`).
- **AC-W5 (overlap — the stronger row wins):** when a candidate shares one weak token with row A and one facility-name token with row B, both within ±1 day, it is absorbed into B, never A, whatever the ledger order.
- **AC-W6 (direction):** the repair can only turn an absorption into a `NONE`; it never absorbs a candidate the old rule left as `NONE`, and never changes WHICH row a strong match names except under AC-W5. Measured on the live ledger by hold-one-out: false absorption must not rise; any fall in true dedupe is the declared cost (a `NONE` a human reads: the safe direction).
- **AC-W7 (no regression):** the 76 existing L624/L661 tests still pass.

## Considered neighbours (WQ-229 five categories)

- ordinary: AC-W3. · overlap: AC-W5. · wrong owner: N/A — the feed classifies nothing and writes only its own two output files; no other desk reads `ledger_match`. · missing information: a ledger row whose Facility cell has no separator (the whole cell is its name) — covered by AC-W3's Makhachkala-style head; a candidate with no date stays `UNDATED` (unchanged). · concurrent activity: N/A — the script is run attended, one run at a time, by this desk only.

## Not in scope

- What counts as a strike, a channel row or a clock reset: unchanged (the feed does not classify; a human rows every `NONE`). No gate, trigger, band or letter is touched.
- The df≥4 generic-token rule, the stoplist, the ±1-day window (⑤, closed 10/8), transliteration folding (⑥, note only): unchanged.
- OWED-45's other half (dispositions live in the git-ignored `FEED_CANDIDATES_*.tsv`): not fixed here.

## State at commit

IMPLEMENTED · TESTED (author's tests only) · NOT INDEPENDENTLY VERIFIED — PROME decides whether a second reader is needed.
