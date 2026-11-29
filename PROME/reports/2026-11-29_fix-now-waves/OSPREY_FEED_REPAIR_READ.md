# Independent reader ledger: strike_feed.py weak-match repair (OWED-45), commit 0d64dead68

Reader: independent (did not write the repair). Date: 2026-11-29. Read-only against the repo. All runs used copies in this directory: `new/scripts/` (byte-identical to the file at 0d64dead68, checked with `cmp`) and `old_strike_feed.py` (from `git show 0d64dead68^:`). The live ledger `AGENTS/OSPREY/domain/energy-strikes/STRIKES.tsv` was read and never written. `git status --short AGENTS/OSPREY` was empty afterwards. My scripts: `mycases.py`, `e2e.py`, `inspect_heads.py` (this directory).

## 1. Author's suite

`python3 -B -m unittest discover -s tests -p 'test_strike_feed_*.py'` (pytest is not installed on this box): **84 run, 84 passed, 0 failed.**

## 2. My cases (31 runs: 25 graded, 6 info; plus a 200,000-candidate fuzz and an end-to-end run)

Every graded case calls the real `diff()`, with ledgers built through the real `load_ledger()`. The (a) cases use the live 11/29 ledger (213 usable rows).

### (a) A new strike that shares one word with an existing row's facility NAME

| # | Candidate (date) | Expected | Returned | Result |
|---|---|---|---|---|
| A1 | "Ukrainian drones hit Astrakhan gas processing plant, fire reported" (9/10) | NONE: a different plant from Purovsky | absorbed into `RU-20260909-PUROVSKY-GCPP` on `processing` | **FAIL** |
| A2 | "Drone strikes unnamed tanker in Sea of Azov" (10/1) | NONE | absorbed into `RU-20260930-UNNAMED-VESSEL` on `unnamed` | **FAIL** |
| A3 | "Russian missile hits commercial ship in Odesa port" (9/24) | NONE | absorbed into `RU-20260923-CARGO-SHIP-RU` on `commercial` | **FAIL** |
| A4 | "Ukraine strikes Baltic Fleet patrol ship in Kaliningrad" (8/13) | NONE | absorbed into `RU-20260812-SHESKHARIS-RESTRIKE` on `fleet` | **FAIL** |
| A5 | "Drones hit unidentified fuel depot in Bryansk" (10/15) | NONE | absorbed into `RU-20261014-SARATOV-ENERGY-UNIDENTIFIED` on `unidentified` | **FAIL** |

Cause: on the live ledger the "facility name" (the text before the first separator) still contains generic capitalised words. They pass the proper-noun test, stay under the df<4 cut, and now count as STRONG. Words of this kind I found in name heads: `unnamed` (3 rows), `condensate` (3), `unidentified` (2), `commercial` (2), `processing`, `fleet`, `group`, `consortium`, `pipeline`, `loading`, `dry-cargo`, `comoros-flagged`, `liberian-flagged`, `ore-oil`. `processing` is the same word that carried the 11/14 Omsk false absorption, so the defect class is unchanged when the word happens to sit in the name head. **The old code absorbs all five into the same rows** (checked), so this is not a regression. The repair does not reach this part of the class. AC-W3 makes it absorb by design.

### (b) A true duplicate whose text shares only one non-name word with its row

| # | Input | Expected | Returned | Result |
|---|---|---|---|---|
| B1 | Ledger row `Ust-Luga port — Novatek PROCESSING complex fire` / `Gulf of Finland, Leningrad Oblast` (11/11). Candidate "Fire at Novatek complex after drone attack" (11/11) | NONE, with the near-match named | `('NONE', ['novatek'], 'Ust-Luga port — Novatek…', 'RU-20261111-UST-LUGA-PORT')` | PASS |
| B2 (end-to-end, `e2e.py`, real `main()`) | "Drone strike hits oil terminal; Zedland issues alert", sharing only the Region word with `RU-20261111-ALPHA-PORT` | FEED row NONE with a WEAK note; MATCHES row `NOT_ABSORBED_WEAK:<id>`; not counted as MATCHED | FEED `NONE`, note "WEAK near-match NOT absorbed: RU-20261111-ALPHA-PORT shares only zedland…"; MATCHES `NOT_ABSORBED_WEAK:RU-20261111-ALPHA-PORT`; stdout `NONE=2 (of which WEAK near-match=1) … MATCHED=2` | PASS |

The author's end-to-end test does not read the MATCHES file. B2 does, and the row is there.

### (c) A candidate within one day of two rows

| # | Input | Expected | Returned | Result |
|---|---|---|---|---|
| C1 (both orders) | Row W: weak `zedland` (Region/prose). Row S: name `bravoport`. Candidate names both | RU-S | RU-S in both orders | PASS ×2 |
| C2 (both orders) | Row W2 shares TWO prose/region words (`zedland`, `kappaville`). Row S shares its facility name `bravoport`. Candidate "Drone strike on Bravoport oil terminal near Kappaville, Zedland coast" | RU-S, the row whose name is in the headline | **RU-W2 in both orders** | **FAIL** |
| C3 (both orders) | Two rows, one weak word each | NONE, with one near-match named | NONE, naming the first weak row in ledger order | PASS ×2 |

C2: two weak words count as strong (AC-W4) and outrank a single facility-name word, because the ranking key is `(strong, len(shared))`. The old code picks W2 too, so this is not a regression. It is a gap beside AC-W5, which tests only one weak word against one name word.

### (d) Odd text

| # | Input | Expected | Returned | Result |
|---|---|---|---|---|
| D1 | "UKRAINIAN DRONES HIT SYZRAN OIL REFINERY" (all caps) | RU-SYZ | RU-SYZ | PASS |
| D2 | "Syzranneftegaz" (the name inside a longer word) | not absorbed | NONE, weak near-match on `samara` | PASS |
| D3 | "Syzran, fire…" (comma after the name) | RU-SYZ | RU-SYZ | PASS |
| D4 | "Syzran's refinery" | RU-SYZ | RU-SYZ | PASS |
| D5 | "Syzran-based refinery" (hyphen straight after the name) | RU-SYZ | `NONE`, no near-match: the token is `syzran-based` | FAIL (minor; existed before the repair; old code is identical; safe direction, the row is visible as NONE) |
| D6 | "Syzran—refinery" (em dash with no spaces) | RU-SYZ | RU-SYZ | PASS |
| D7 | "Syzran: refinery" | RU-SYZ | RU-SYZ | PASS |
| D8 (info) | Empty Facility cell, Region "Samara Oblast"; candidate "…in Samara…" | weak | NONE, weak near-match named | OK |
| D9 (info) | Empty Region cell | absorbs on the name | RU-X | OK |
| D10 (info) | Ledger Facility `SYZRAN refinery—fire at the AVT unit, Samara` (unspaced em dash, so nothing is cut) | — | the whole cell is treated as the "name", so `samara` from the prose becomes strong and absorbs | Hypothetical weakness. No live-ledger row has this shape (searched). |
| D11 (info) | Ledger Facility `Kirishi refinery near St. Petersburg (KINEF)` | absorbs on KINEF | `". "` cuts the head at "St", so KINEF becomes a weak NONE | Safe direction. No live-ledger head is cut early this way (searched for St./nr./No./Co./Ltd. etc.). |
| D12 (info) | Ledger name glued to a hyphen (`Syzran-refinery — fire`) | — | NONE, no near-match | Existed before the repair |
| D13 (info) | Ledger name in lower case | — | NONE, no near-match (not a proper noun) | Existed before the repair |
| D14 | Undated candidate | UNDATED, 4-tuple | `('UNDATED', [], '', '')` | PASS |

## 3. Direction claim (AC-W6)

- **Code reasoning.** If the old rule returns NONE, no row in the window shares any token, so the new rule also returns NONE. Where the old pick shares two or more tokens, every row tied with it is strong, and the first in ledger order wins under both rules, so the result is identical. Where the old pick shares one token, the new rule either picks the first strong one-token row (AC-W5) or returns NONE naming the old pick.
- **Fuzz on the live ledger.** 200,000 random candidates: 1–4 words drawn from the ledger vocabulary plus filler, dated ±2 days around ledger dates, run through the old and the new `diff()` side by side. Results: 194,706 unchanged; 5,221 changed from absorbed to NONE, each naming the old row as the weak near-match; 73 changed row, every one an AC-W5 swap (old pick one weak token, new pick one strong token). **Violations: 0.** No absorption appeared where the old rule gave NONE.
- **End-to-end** (same five-item feed through old and new `main()`): the only change is the weak item, absorbed (old) to NONE with a WEAK note (new).
- **Verdict on AC-W6: holds.**

## 4. Can a candidate disappear from the output?

Not through this change. In `main()`, every item that passes the age cut and the keep rule gets exactly one FEED row, whatever `diff()` returns. The new `weak` branch only changes the note and the MATCHES label. The added `and not it.get("followed")` on the MATCHES write does nothing in practice, because `diff()` is never called for a followed bulletin and its `carry` is always empty. End-to-end: 5 items in, 5 FEED rows out, under both old and new code. The only paths that drop a row are the age `continue` and the keep-rule `continue`, both older than this repair and unchanged. A weak near-match is always written to MATCHES with `NOT_ABSORBED_WEAK:`.

## Verdict: NOT VERIFIED

The repair is strictly safer than the released code: no regression, and its direction claim holds. It does not fully remove the defect as stated (one weak shared word absorbs and hides a new candidate).

| Failing case | Severity | Reproduce |
|---|---|---|
| A1–A5: one generic word inside the facility-name head still absorbs a different facility | **Blocking against the defect as stated.** It is a residual of the same class the repair targets, not a regression, so keeping the change in place is fine. | live ledger; `diff({"title":"Drone strikes unnamed tanker in Sea of Azov","summary":"","date":date(2026,10,1)}, ledger)` returns `RU-20260930-UNNAMED-VESSEL` (also `processing` 9/10, `commercial` 9/24, `fleet` 8/13, `unidentified` 10/15) |
| C2: two weak words with row A outrank a facility-name word with row B | Minor. Not a regression; a gap beside AC-W5. | rows `Alpha port — fire near Zedland ferry pier at Kappaville` / `Gulf of Zedland, Kappaville` (11/11) and `Bravoport oil terminal` (11/12); candidate "Drone strike on Bravoport oil terminal near Kappaville, Zedland coast" (11/12) returns the Alpha row |
| D5: a hyphenated form of the name (`Syzran-based`) gets no match at all | Minor. Existed before the repair; safe direction (visible NONE). | ledger `Syzran Oil Refinery`; candidate "Drones hit Syzran-based refinery" |

## What I did not check

- The live RSS/HTML sources (no network) and the git-ignored `FEED_CANDIDATES_*` from real runs.
- A hold-one-out measurement on the live ledger of the kind AC-W6 describes; my random fuzz replaces it for direction only and measures neither precision nor true-dedupe loss.
- Cyrillic-script candidates, and summaries longer than 600 characters (the truncation is unchanged).
- Whether A1–A5-style headlines actually pass the feed's keep rule (asset, place and context tokens) under the live config. I tested at `diff()` level.
