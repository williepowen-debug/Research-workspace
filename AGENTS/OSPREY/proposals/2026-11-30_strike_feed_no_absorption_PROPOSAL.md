# PROPOSAL (not built): strike feed without absorption — OSPREY, 2026-11-30

**Status:** PROPOSED to PROME, not built. Owner OSPREY (osprey-1130). Row D:L1320. Record KB-OSPREY-333. Prior short form: PROME/inbox/processed/2026-11-29_from-OSPREY_sunday-night.md § L1320.

## The question

Should `scripts/strike_feed.py` have its matching rule patched a third time, or redesigned? **Answer: redesign. Remove absorption.**

Today a kept news candidate that shares a capitalised token with a ledger row dated within ±1 day is "absorbed": it is written only to `MATCHES_<date>.tsv` and given no row to disposition. Two repairs (11/29, KB-325, KB-327) closed the words the readers named. The second reader (PROME/reports/2026-11-29_fix-now-waves/OSPREY_FEED_REPAIR_READ2.md, NOT VERIFIED) found the same class through doors the repairs did not name: nationality adjectives, `Aframax`, transliterated words, Title-Case sources.

## Tonight's live demonstration (author's probe, 2026-11-30 ~23:28 ET, ledger 218 usable rows, lexicon `workbook/KB.tsv`)

| Probe title | Date given | `diff()` result |
|---|---|---|
| Tanker Leader struck by drone near Khasab, Oman | 2026-11-27 (real date) | NONE |
| Saudi VLCC Dorra hit by projectile off Limah, Oman | 2026-11-28 (real date) | NONE |
| Tug hit 10 nm NE of Dibba, UAE | 2026-11-28 (real date) | NONE |
| Same Leader title | 2026-09-12 (counterfactual) | **ABSORBED into RU-20260912-ARMADA-LEADER** (Black Sea), token `leader` |
| Liberian-flagged tanker Leader hit by drone | 2026-09-13 (counterfactual) | **ABSORBED into RU-20260912-ARMADA-LEADER** |
| Aframax tanker struck by drone off Novorossiysk | 2026-10-06 (counterfactual) | **ABSORBED into RU-20261006-AFRAMAX-RIO-SOCHI**, token `aframax` |

On their real dates the Gulf hits could not have been absorbed (no ledger row within ±1 day shares a token). Moved next to a ledger row, a Gulf of Oman tanker named Leader disappears into a Black Sea row. `leader` and `aframax` are identity tokens under today's rule because our records never write them in lower case; the second reader listed both among the ordinary words that remain identities (READ2 line 19). Tonight a real tanker named Leader turned up, in another theater. A third patch would add them to a list; the list is a closed set standing in for an open one (LESSONS 7).

## The design

1. Every candidate the token filter keeps is written to `FEED_CANDIDATES_<date>.tsv` as a row to disposition. No code path drops a kept candidate.
2. The nearest ledger rows (up to two, by today's ranking) go in a `hint` column, labelled HINT, never MATCHED. The `MATCHES_<date>.tsv` audit file becomes a committed HINTS file with the same columns, or is retired (PROME's choice).
3. The token filter, the sources, FETCH_FAILED rows, RUN_FAILED (F7) and the bulletin-follow logic are unchanged.

## Cost

| Item | Figure | Basis |
|---|---|---|
| Extra rows to read per run | about 2 (49 absorptions in 23 committed MATCHES files, 9/15–11/30) | `MATCHES_*.tsv` counted 11/30, WEAK rows excluded |
| Rows already read per run | 19–46 (42 tonight) | feed headers 9/15–11/30 |
| Code | `diff()` keeps its ranking, loses the strong/absorb branch; `main()` writes every kept row | one sitting |
| Tests | absorption assertions in `test_strike_feed_L624/L661/OWED45/OWED45b` (107 tests in all) rewritten as hint assertions | one sitting |
| Review | one independent read, smaller than the last two: one property, checked by construction | PROME places it |

Containment already costs this: since 11/29 every MATCHES row is read by hand (PROME 87b7f2507f). The redesign makes the containment the design.

## The test that shows it works

1. **Conservation (mechanical):** for each source, rows written to `FEED_CANDIDATES` = items the filter kept. The run prints both counts; any difference is a failure, exit 2 with RUN_FAILED.
2. **Replay:** re-run `diff()` over the 49 historical absorbed candidates (titles and dates in the committed MATCHES files) and the six probes above; each must appear as a FEED row with a HINT, none may be missing.
3. **Reader's own counterexamples:** the independent reader writes at least one new title, for example a transliteration or a nationality adjective next to a same-day ledger row, and checks it appears as a row.

Acceptance is written before the edit, in `scripts/tests/`, as with OWED-45.

## Would a redesigned feed have caught Monday's Gulf hits?

**No. The limit was sources, schedule and scope, not matching.**

- **Schedule:** the feed runs only inside an OSPREY session. Last run 11/29 22:58 ET; the hits were first in trade press about 07:21 ET 11/30 (WALTER, SIG-W-20261201-014); the next run was 11/30 23:25 ET.
- **Sources:** the feed reads Russia/Ukraine outlets, Windward and the Palaemon index. Tonight's 42 kept rows include no Dorra, Leader, tug, Limah, Dibba or Khasab item. Whether any source carried them and the filter dropped them is UNKNOWN (the filter keeps no record of what it drops). Palaemon's 23–29 Nov bulletin (cut-off 13:00 UTC 11/30) carries the Dorra and the tug as unnamed incidents and was kept tonight as one row; it does not list the Leader.
- **Scope:** Gulf hits are FALCON's theater (charter § DOMAIN SCOPE). They fail the Channel 3 geography limb on location alone, so they would be dismissed, not rowed, under any matching rule.

## What this does not fix

Filter recall (what the token filter drops unseen), source coverage (a site that refuses automated access is unusable), and run schedule. Each is a separate question; none is proposed here.
