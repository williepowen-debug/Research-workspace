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

---

# Part 3 — F7 loud exit (second independent read 2026-11-29: NOT VERIFIED; DOCKET L1320; PROME packet 87b7f2507f item 4)

**Written before the code edit, 2026-11-29 22:57 ET (`date`), osprey-1129b (Sunday-night drain).** Scope is F7 and its config neighbour F3/F1 only. The matching rule is NOT changed in Part 3 (no third word-classification round, PROME disposition 2); the redesign question is answered as a proposal in the delivery memo, not built.

## The defect, in its own terms

Since a1ae638315 the run reads `workbook/KB.tsv` as a lexicon inside the same `try` as the config and the ledger. One byte in the KB that is not valid UTF-8 raises there, the run exits 2, and **no FEED_CANDIDATES and no MATCHES file is written for that day**. Boot step 5b(iv) tells the reader to disposition "the newest `FEED_CANDIDATES_*.tsv`". A reader who does not read the exit code then opens an OLDER day's file as the newest, and every candidate of tonight's run is absent without a row saying so. The same holds for any fatal load error (ledger unreadable, config malformed), which predates Part 2.

## What a correct result looks like (written first)

- **AC-F7a (a bad lexicon byte costs a few words, never the run):** a lexicon file that opens but is not valid UTF-8 is read with each undecodable byte replaced (U+FFFD, which no lexicon or candidate pattern matches). The run continues, writes both files and exits 0. The MATCHES header names the file and the count of replaced bytes; the same warning goes to stderr on every run, `--quiet` included. Cost, declared: a word that contains the bad byte is split and can stop being read as ORDINARY, so it may regain match strength (Part 1 behaviour for that one word). The header prints the run's ordinary name-token list, so the cost is auditable.
- **AC-F7b (a missing or unreadable lexicon is said where a reader looks):** a lexicon file that cannot be opened stays MISSING in the MATCHES header (unchanged), and a warning line now also goes to stderr on every run (the F1/F6/F8 note: the fallback used to be visible only in the header).
- **AC-F7c (a fatal run leaves a dated tell):** when the run cannot load its config or ledger, it still exits 2 AND writes today's `FEED_CANDIDATES_<run date>.tsv` holding one `RUN_FAILED` row (title column starts `RUN_FAILED`, the error in the note) and today's `MATCHES_<run date>.tsv` whose header says the run failed and nothing was read, so the newest dated file is never silently an older day's. `RUN_FAILED` is a NOT_READ title. If today's FEED file already exists (an earlier good run the same day), it is NOT overwritten; the stderr line says so. If the config itself cannot be read, the tell goes to the default output directory `domain/energy-strikes/feed`. The ledger stays strict (a replaced byte in the diff baseline could change a match token): a non-UTF-8 ledger is fatal, and AC-F7c makes that loud on disk.
- **AC-F7d (F3, a lexicon written as a string):** `"lexicon": "workbook/KB.tsv"` is read as the one-element list it means. Any other non-list value (null, a number, a list holding a non-string) is a fatal config error under AC-F7c, not a silent fallback.
- **AC-F7e (no change to matching):** with a clean KB, the FEED and MATCHES rows of a run are byte-identical to the code before Part 3; the 97 existing tests pass unchanged.

## Considered neighbours (WQ-229 five categories)

- ordinary: AC-F7e. · overlap: a bad byte in BOTH the KB and the ledger: AC-F7c governs (fatal, dated tell). · wrong owner: N/A, the feed still writes only its own two files in its own output directory. · missing information: AC-F7b; and a config with no `out_dir` falls back to the default directory for the tell. · concurrent activity: a failed run after a good run the same day does not overwrite the good FEED file (AC-F7c); a second good run the same day overwrites as before (unchanged).

## Not in scope (Part 3)

- The matching rule (the R-a / R-a′ classes of the second read stay open; containment: every MATCHES row is read by a person). A Cyrillic or Title-Case fix. Whether the boot runner reads the exit code: the fix makes that question matter less, it does not answer it.

## Result (Part 3), 2026-11-29 23:08 ET (`date`) (osprey-1129b)

| Condition | Result |
|---|---|
| AC-F7a | `\xff\xfe` in the KB: rc 0, both files written, header `NOT VALID UTF-8, bytes replaced: …KB.tsv 2`, stderr warning with `--quiet`, the rest of the KB still demotes `consortium`. Declared cost pinned: a bad byte inside the only lower-case `consortium` lets it absorb (Part 1 behaviour for that word). A genuine U+FFFD in the KB is not counted. |
| AC-F7b | an absent lexicon: MISSING in the header (unchanged) and a stderr line with `--quiet`. |
| AC-F7c | a non-UTF-8 ledger: rc 2, FEED holds one `RUN_FAILED` row (a NOT_READ title, the error in the note), MATCHES header starts RUN_FAILED. An earlier good run the same day is not overwritten (stderr says so). An unparseable config: the tell lands in the default `domain/energy-strikes/feed` (tested under a temp ROOT). |
| AC-F7d | `"lexicon": "<path>"` is read (the reader's F3 case now NONE, not absorbed); `null`, `123`, `[123]` are fatal with the tell. |
| AC-F7e | 107/107 pass (97 old + 10 new, `test_strike_feed_OWED45c.py`). `load_ledger` on the live ledger + KB: rows and stats identical to the code at HEAD before Part 3 (213 rows). Live run 2026-11-29 22:58 ET: rc 0, 36 rows, no warning. |

**Not tested:** whether the boot runner reads the exit code (the dated tell makes it matter less); a failure while writing the tell itself (reported on stderr only); disk-full on the normal write path (unchanged from before).

**State at commit (Part 3):** IMPLEMENTED · TESTED (author's tests only) · NOT INDEPENDENTLY VERIFIED. The matching residual of the second read (R-a, R-a′) is not addressed by Part 3 and is STILL UNRESOLVED; containment stands.
