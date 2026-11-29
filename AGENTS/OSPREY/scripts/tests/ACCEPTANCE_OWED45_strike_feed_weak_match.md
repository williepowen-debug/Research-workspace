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

## State at commit (first repair, 0d64dead68)

IMPLEMENTED · TESTED (author's tests only) · NOT INDEPENDENTLY VERIFIED — PROME decides whether a second reader is needed.

---

# Part 2 — the residual in the facility NAME (independent read 2026-11-29: NOT VERIFIED, cases A1–A5)

**Written 2026-11-29 14:10 ET (`date`), before any code edit** (second narrow session; PROME packet `inbox/2026-11-29_from-PROME_strike-feed-repair-independent-read-NOT-VERIFIED.md`; reader ledger `PROME/reports/2026-11-29_fix-now-waves/OSPREY_FEED_REPAIR_READ.md`).

## The residual, in its own terms

Part 1 made a token STRONG when it sits in the row's facility NAME (`facility_head`). The name head is still written by hand and still carries ordinary English words, capitalised because they open the cell or are emphasis (`Unnamed vessel`, `Purovsky Gas Condensate Processing Plant`, `Commercial cargo ship`, `Black Sea Fleet naval base`, `Unidentified 'energy infrastructure facility'`). Such a word passes the proper-noun test and the df<4 cut, so ONE of them absorbs a different strike. The reader's five live-ledger cases: A1 `processing` 9/10, A2 `unnamed` 10/1, A3 `commercial` 9/24, A4 `fleet` 8/13, A5 `unidentified` 10/15. The old code absorbed them too: the residual is not a regression.

## What a correct result looks like (written first) — a PROPERTY, not a word list

- **AC-W8 (the property):** a token is an IDENTITY only if nothing we hold writes it as an ordinary word. A token is ORDINARY when it is written entirely in lower case, as a standalone word, (i) anywhere in the ledger file being diffed (any column, any row, the header comments included, with URLs, file paths and back-ticked spans removed first, because those carry lower-cased names), or (ii) in the desk's own KB (`workbook/KB.tsv`, the same removals), or (iii) in the candidate's own title or summary. A hyphenated token is ordinary when any of its parts of 4+ characters is ordinary (`Liberian-flagged`, `dry-cargo`, `oil-products`). An ordinary token carries NO strength at all: it neither makes a facility-name match nor counts toward the two-token rule (two ordinary words are still no identity: `processing` + `condensate` must not absorb). It is still listed as a shared token, so a near-match it makes is NAMED as WEAK (AC-W2 unchanged).
- **AC-W9 (the reader's five, the reproduction):** A1–A5, run against the live ledger of 2026-11-29 (a byte copy committed as a fixture) through the real `load_ledger()` and `diff()`, each return `NONE` and name the old row as the weak near-match.
- **AC-W10 (a sixth word the code has never seen):** a ledger row whose name head opens with a capitalised ordinary word the ledger writes in lower case elsewhere, chosen by the test and absent from the reader's list, does not absorb a different strike on that word. The same word written in lower case only in the candidate's own headline is also refused.
- **AC-W11 (neighbours that must still pass):** a true duplicate sharing a real facility or vessel name still absorbs into the same row: every MUST_ABSORB case of Part 1, plus live-ledger names (`purovsky`, `kaleykino`, `kinef`, `ruchyi`, `armada`, `sapfir`) each replayed against their own row. A real name in an all-caps headline still absorbs (D1).
- **AC-W12 (C2, ranking):** among rows that are strong, a row matched through its facility name outranks a row matched only by two prose or Region identity words, whatever the ledger order. More identity words breaks a tie, then ledger order.
- **AC-W13 (D5, hyphen glued to a name):** a candidate token such as `Syzran-based` contributes its parts (5+ characters) for NAMING a weak near-match only; a part never makes a match strong. D5 therefore becomes `NONE` with the Syzran row named as the near-match, a visible row a human reads. It is not made to absorb, because that would turn a `NONE` into an absorption, the reverse of the direction property.
- **AC-W6 restated (direction, both parts):** the change may turn an absorption into a `NONE`, never the reverse, and no candidate leaves the output. It may move an absorption from row A to row B only under AC-W5/AC-W12: B has a facility-name identity match the candidate names, and A has none (or A shares fewer identity words); identity is judged after AC-W8 (iii), so a name the candidate itself writes in lower case is not one. Measured three ways: (a) a side-by-side run of the Part-1 code and the new code on the live ledger, random candidates drawn from the ledger's own vocabulary: zero `NONE`→absorbed, every row swap an AC-W5/W12 swap; (b) hold-one-out on the live ledger (each row's own Facility+Region as a terse candidate, its own row removed, then present): the count of true dedupes lost is the declared COST; (c) the committed MATCHES history 9/15 → 11/27 replayed: every absorption the new rule refuses is listed and judged.
- **AC-W7 restated (no regression):** the 84 existing tests pass, except a pinned count that this change is meant to move; each such pin is re-set with the reason written beside it.

## Considered neighbours (WQ-229 five categories)

- ordinary: AC-W11. · overlap: AC-W12 (and AC-W5). · wrong owner: N/A, unchanged from Part 1 (the feed writes only its own two files). · missing information: KB file absent or unreadable ⇒ the lexicon is the ledger alone and the run says so in the MATCHES header (a smaller lexicon only means fewer words demoted, which is the old behaviour, never a new absorption). · concurrent activity: the KB grows between runs, so a word can turn ordinary later; that moves only toward `NONE`, and the MATCHES header prints the ordinary name-tokens of that run so a run is auditable after the fact.

## Not in scope (Part 2)

- A general English dictionary: none is installed on this machine and the fleet runs on two machines; the lexicon is the desk's own record. Its known blind spot is written into the result: an ordinary word that the ledger and KB only ever capitalise, in a Title-Case headline, still counts as an identity.
- Fixing D5 by absorption (see AC-W13), D10–D13 (hypothetical shapes the reader found no live row for), the df rule, the stoplist, the window: unchanged.

## Result (Part 2), 2026-11-29 14:18 ET (`date`)

| Condition | Result |
|---|---|
| AC-W8 property | 32 facility-name tokens on the live ledger read as ORDINARY (ledger + KB lexicon; 27 on the ledger alone). Test over every such token on the live ledger: none absorbs alone. Two ordinary words (`condensate` + `processing`) do not absorb. |
| AC-W9 reader A1–A5 | all five NONE, each naming the old row as WEAK; Part 1 absorbs all five on the same fixture (checked in the test). |
| AC-W10 sixth word | `quarry` (a synthetic word): refused when the ledger writes it in lower case, or when the headline does; absorbs when nothing does (the declared blind spot, pinned). |
| AC-W11 neighbours | every identity facility-name token on the live ledger (>100), written in an all-caps headline, still absorbs into a row that carries it; Purovsky, Armada Leader explicit. |
| AC-W12 (C2) | the Bravoport row wins in both orders; with no name row, two identity words still absorb (AC-W4 unchanged). |
| AC-W13 (D5) | `Syzran-based` gives NONE, naming RU-SYZ as WEAK, also with a Region word added. Not made to absorb (direction). |
| AC-W6 direction | 200,000 random candidates, Part 1 against Part 2, live ledger + KB: 198,604 unchanged · 1,387 absorbed→NONE · **0 NONE→absorbed** · 9 row swaps, every one to a row whose name the headline carries where the old row had none. A 6,000-candidate version is in the suite. No candidate leaves the output (the output loop is unchanged; the e2e test reads both files). |
| AC-W6 cost | hold-one-out, 213 rows, the row's own Facility+Region as the candidate (Part 1's construction): true dedupe 141 → 125, held-out false absorption 6 → 2. Terse form (name head + Region): 124 → 116, false 4 → 2. |
| AC-W6 history | 48 absorptions in the committed MATCHES files 9/15–11/27: 35 would be refused today; 18 by ledger drift (the name is now df-generic), 15 by Part 1, **2 newly by Part 2**: both the 9/17 Tanzania-flagged ship (`tanzania-flagged`), true duplicates of RU-20260917-TANZANIA-CARGO. None hid an uncounted strike. |
| AC-W7 | 97/97 pass (84 old + 13 new). Pin of 15 in the Part 1 W6 test unchanged. One harness change: the Part 1 replay stand-in summary now capitalises the carried tokens, since a lower-case stand-in would itself read as ordinary under AC-W8 (iii). |

**Not tested:** a live run against the real sources (no network use this session; the next boot run is the first live one) · Cyrillic-script candidates · a real summary in place of the carried-token stand-in (the feed did not keep summaries) · whether ordinary-word refusals cost true dedupes on FUTURE vessel names made of English words (`Wine Trader`, `Blue Stream` are refused today on the KB lexicon: visible NONE) · the KB lexicon's drift: a name written in lower case in a future KB note, outside back-ticks or quotes, stops absorbing (safe direction; each MATCHES header lists that run's ordinary name tokens).

**State at commit (Part 2):** IMPLEMENTED · TESTED (author's tests and measurements only) · NOT INDEPENDENTLY VERIFIED. PROME sends a second reader.
