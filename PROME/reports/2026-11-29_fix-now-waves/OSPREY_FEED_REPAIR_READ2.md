# Second independent reader ledger: strike_feed.py OWED-45 part 2, commit a1ae638315

Reader: independent, did not write the change. Date: 2026-11-29. I worked read-only against the repo and changed nothing there. All runs used copies in this directory:
- `new/scripts/`: the current scripts directory. `git diff a1ae638315` on the scripts, ledger and KB is empty, so the copy equals the commit.
- `old/strike_feed.py`: `git show a1ae638315^:` (Part 1, 0d64dead68).
- `STRIKES.tsv`: the live ledger. It is byte-identical to the author's fixture (`cmp`).
- `KB.tsv`: the live `workbook/KB.tsv`. It is byte-identical to the KB at the commit.

Every case uses the production lexicon (ledger + KB) through the real `load_ledger()` and `diff()`. The config cases go through the real `main()`.

My scripts, all in this directory: `common.py`, `mycases.py`, `mycases2.py`, `cfgcases.py`, `fuzz.py`, `hoo.py`, `realnames.py`, `explore.py`, `rows.py`.

## 1. Author's suite

`python3 -B -m unittest discover -s tests -p 'test_strike_feed_*.py'`: **97 run, 97 passed, 0 failed.**

## 2. My cases (36 graded, plus a 200,000-candidate fuzz and a 213-row hold-one-out)

On the live ledger and KB lexicon, 129 facility-name tokens remain identities. Several of them are ordinary English words, or ordinary words in transliterated Russian: `aframax`, `siren`, `progress`, `leader`, `golden`, `sapphire`, `sparta`, `romanian`, `bukhta` ("bay"), `krasny` ("red"), `yuzhnaya` ("southern"). The ledger and the KB never write these in lower case, so the property cannot demote them.

### (a) Declared blind spot: Title-Case headline, a different strike

| # | Candidate (date) | Expected | New code returns | Old code | Result |
|---|---|---|---|---|---|
| R-a1 | "Ukrainian Drones Hit Aframax Tanker Near Novorossiysk" (10/7) | NONE (a different ship; Aframax is a tanker size class) | absorbed `RU-20261006-AFRAMAX-RIO-SOCHI` on `aframax` | same | **FAIL** |
| R-a2 | "Air Raid Siren Sounds As Drones Hit Odesa Port" (9/3) | NONE | absorbed `RU-20260903-SIREN` on `siren` | same | **FAIL** |
| R-a3 | "Talks Make No Progress As Drones Hit Tanker In Black Sea" (8/28) | NONE | absorbed `RU-20260827-DOMINICAN-SINKING` (PROGRESS IV) on `progress` | same | **FAIL** |
| R-a5 | "Ukraine's Leader Says Drones Hit Russian Tanker" (9/12) | NONE | absorbed `RU-20260912-ARMADA-LEADER` on `leader` | same | **FAIL** |
| R-a6 | "Fire At Golden Horn Fuel Depot After Drone Attack" (7/20) | NONE | absorbed `RU-20260719-GOLDEN-LEO` on `golden` | same | **FAIL** |
| R-a1L | control: R-a1 written in sentence case with "aframax" in lower case | NONE | NONE, with AFRAMAX-RIO named as WEAK | absorbed | PASS |

The live sources do write Title Case. In the committed MATCHES files, `moscowtimes` and `militarnyi` titles are Title Case ("Ukrainian Drone Strike Sparks Fire at Afipsky Oil Refinery in Russia"). The blind spot therefore applies to sources the feed actually reads.

### (a′) Outside the declared blind spot: the word is capitalised in SENTENCE case too

| # | Candidate (date) | Expected | New code returns | Old code | Result |
|---|---|---|---|---|---|
| R-a4 | "Drone hits tanker in Romanian waters near Constanta" (11/15) | NONE (a different strike; a nationality adjective) | absorbed `RU-20261114-SULINA-2-TANKERS` on `romanian` | same | **FAIL** |
| R-a8 | "Romanian Navy Reports Drone Debris Near Constanta" (11/14) | NONE | absorbed `RU-20261114-SULINA-2-TANKERS` on `romanian` | same | **FAIL** |
| R-a7 | "Ukrainian drones hit Aframax tanker near Novorossiysk" (10/7; press convention capitalises Aframax) | NONE | absorbed `RU-20261006-AFRAMAX-RIO-SOCHI` | same | **FAIL** |
| R-e5 | "Drones hit fuel depot at Kruglaya Bukhta in Sevastopol" (4/18) | NONE (`bukhta` = "bay") | absorbed `RU-20260418-TIKHORETSK-3` (Kazachya Bukhta) | same | **FAIL** |
| R-e6 | "Drones strike Krasny Oktyabr plant in Volgograd" (6/8) | NONE (`krasny` = "red") | absorbed `RU-20260608-KRASNYYAR-LPDS` | same | **FAIL** |
| R-e7 | "Drones hit Yuzhnaya oil depot in Odesa region" (9/8) | NONE (`yuzhnaya` = "southern") | absorbed `RU-20260908-CPC-SPM` | same | **FAIL** |

The declared blind spot says that only Title Case escapes. That is too narrow. Three kinds of word escape in ordinary sentence-case headlines:
- proper adjectives (nationality words);
- class terms that writers conventionally capitalise (Aframax);
- transliterated common nouns that sit inside place names (Bukhta, Krasny, Yuzhnaya).

The lower-case-evidence lexicon can never demote any of these.

### (b) True duplicate on a real name that our records or the candidate write in lower case

| # | Candidate (date) | Expected | New code returns | Old code | Result |
|---|---|---|---|---|---|
| R-b1 | "Drones hit Blue Stream compressor station" (7/7) | `RU-20260707-KRASNODARSKAYA-GAS` | NONE, with its own row named as WEAK (`stream` is demoted by the KB) | absorbed | FAIL (extra work only; the author declared it) |
| R-b2 | "Tanker Wine Trader struck off Sulina" (10/15) | `RU-20261015-SULINA-WINE-TRADER` | NONE, with its own row named as WEAK | absorbed | FAIL (extra work only; declared) |
| R-b3 | "Drones Hit Tuapse Refinery Again" (4/20), summary "Read more: #tuapse #ukraine" | `RU-20260420-TUAPSE` | NONE, with its own row named as WEAK. The lower-case hashtag in the summary demotes the real name (AC-W8 iii) | absorbed | FAIL (extra work only; not declared) |

On the whole ledger, real place names that the ledger or KB write in lower case are demoted everywhere: `crimea` and `finland` (`realnames.py`, 92 of 344 row tokens are ordinary). The company name `Transit-Express` is demoted through its parts. All of these go the safe way: a true duplicate becomes a visible NONE.

### (c) All capitals and all lower case

| # | Candidate (date) | Expected | New code returns | Result |
|---|---|---|---|---|
| R-c1 | "UKRAINIAN DRONES HIT UNNAMED TANKER IN SEA OF AZOV" (10/1) | NONE | NONE, with UNNAMED-VESSEL named as WEAK | PASS |
| R-c2 | "UKRAINIAN DRONES HIT AFRAMAX TANKER NEAR NOVOROSSIYSK" (10/7) | NONE | absorbed AFRAMAX-RIO-SOCHI | **FAIL** (the same as R-a1) |
| R-c3 | "drones hit purovsky gas condensate plant in yamal" (9/9) | `RU-20260909-PUROVSKY-GCPP` | NONE, with PUROVSKY named as WEAK. In an all-lower-case headline every name is ordinary | FAIL (extra work only) |
| R-c4 | "TANKER ARMADA LEADER STRUCK OFF SOCHI" (9/12) | ARMADA-LEADER | ARMADA-LEADER | PASS |

### (d) A real facility name that is also an ordinary English word (true duplicates)

| # | Candidate (date) | Expected | Returns | Result |
|---|---|---|---|---|
| R-d1 | "Tanker Siren struck by drone off Novorossiysk" (9/3) | `RU-20260903-SIREN` | the same | PASS |
| R-d2 | "Search-and-rescue tug Sapphire hit in Odesa" (9/13) | `RU-20260913-SAPPHIRE-SAR` | the same | PASS |
| R-d3 | "Russian drones sink Progress IV off Izmail" (8/27) | `RU-20260827-DOMINICAN-SINKING` | the same | PASS |

These pass only because nothing we hold writes "siren", "sapphire" or "progress" in lower case. The same fact makes R-a2 and R-a3 fail.

### (e) Hyphenated, possessive and transliterated forms

| # | Candidate (date) | Expected | New code returns | Old code | Result |
|---|---|---|---|---|---|
| R-e3 | "Drones hit Golden Leo's sister ship" (7/19) | GOLDEN-LEO | GOLDEN-LEO | same | PASS |
| R-e4 | "Drones hit Kirishi-based KINEF refinery" (11/9) | `RU-20261109-KIRISHI-KINEF` | the same, on `kinef` | same | PASS |
| R-e2 | "Slavyansk-na-Kubani refinery hit by drones" (11/26) | `RU-20261126-SLAVYANSK-ECO` | NONE, with SLAVYANSK-ECO now named as WEAK through the hyphen part | NONE, nothing named | FAIL (safe; an improvement on the old code) |
| R-e1 | "Drone strikes Novatek's Ust-Luga complex" (11/11) | `RU-20261111-UST-LUGA-PORT` | NONE, nothing named (`ust-luga` is df-generic) | same | INFO: existed before this change |
| R-e1b | the same headline (7/10) against the ledger compound `NOVATEK-Ust-Luga` | `RU-20260710-USTLUGA-NOVATEK` | NONE, nothing named: the tokens never meet | same | INFO: existed before this change |

### (f) The new config key `lexicon` (through the real `main()`, `cfgcases.py`)

The fixture is a row `Zedcorp Consortium terminal`, a KB that writes "consortium" in lower case, and the candidate "Drone strikes Consortium berth at Zedport".

| # | Config | Expected | Returned | Result |
|---|---|---|---|---|
| F0 | `["<KB>"]` (control) | NONE | rc 0, NONE; header names the KB and lists `consortium` | PASS |
| F1 | key missing | falls back to the ledger alone, and says so | rc 0, absorbed `RU-ZC`; MATCHES header "ledger + nothing else"; nothing on stdout | PASS with a note: the fallback is Part 1's behaviour and is visible only in the MATCHES header |
| F2 | `[]` | the same as F1 | the same as F1 | the same |
| F3 | `"workbook/KB.tsv"` (a string, not a list) | an error, or the KB is read | rc 0, the KB is **not read**: the code iterates the string's characters, so the MATCHES header lists one "MISSING" path per character. Absorbed `RU-ZC`. Nothing on stdout | **FAIL (minor)**: a silent fallback to Part 1 |
| F4 | `null` | loud | rc 2, `cannot read config/ledger: 'NoneType' object is not iterable`; no output files | PASS (loud) |
| F5 | `[123]` | loud | rc 2, a join() TypeError; no output files | PASS (loud) |
| F6 | `["<a directory>"]` | reported as missing | rc 0, MISSING listed in the header; absorbed | PASS with the F1 note |
| F8 | `["<absent file>"]` | reported as missing | rc 0, MISSING listed in the header; absorbed | PASS with the F1 note |
| F7 | the KB contains one byte that is not valid UTF-8 | the KB is skipped or reported; the run still writes its candidates | rc 2, `cannot read config/ledger: 'utf-8' codec can't decode byte 0xff`; **no FEED_CANDIDATES and no MATCHES file: every candidate of that run is absent** | **FAIL (minor; NEW in this commit)**: before this commit the KB was not read, so a bad byte in the KB could not stop the feed |

## 3. Direction against the code before this commit

- **Code reasoning.** In the new code, `ident ⊆ (words ∩ r["words"])`, which is the old `shared`. So a row that is strong under the new code (an identity hit in the facility name, or two identity words) was also strong under the old code. If the new code absorbs a candidate, the old code absorbed it into some row. The hyphen `parts` enter only `shared`, which names a near-match; they never enter `ident`. `main()` changed only the lexicon load, the note text and the header lines.
- **Fuzz** (`fuzz.py`, my own generator, not the author's). 200,000 candidates against the live ledger with the KB lexicon. The generator varies:
  - words: one to four ledger-vocabulary words (generic words included);
  - suffixes: `-based`, `-flagged`, `'s` and `’s` on about 15% of candidates;
  - case: Title Case, all capitals, all lower case or mixed;
  - summaries: on 30% of candidates, real ledger Facility prose as the summary; on 10%, lower-case names;
  - dates: ±2 days around ledger dates.

  Results:

  | Outcome | Count |
  |---|---|
  | unchanged | 197,742 |
  | absorbed → NONE | 2,251 |
  | **NONE → absorbed** | **0** |
  | row swaps | 7 |
  | exceptions | 0 |

  All 7 swaps passed the AC-W12 test: the new row has a facility-name identity word that the candidate carries, and the old row had none, or it shares fewer identity words.
- **A candidate vanishing.** Through `diff()`, none can: every kept item still gets exactly one FEED row. One new way exists for a whole run to vanish: F7, a KB that is not valid UTF-8. That run exits 2 and writes no files. It is loud (stderr and the exit code); I did not check whether the boot runner reads the exit code.

## 4. The declared cost: hold-one-out, 141 → 125

I reproduced the author's measure (`hoo.py`). Each row's own Facility + Region is the candidate, against the full ledger and against the ledger without that row:

| Measure | Old code | New code |
|---|---|---|
| true dedupe | 141 | 125 |
| held-out false absorption | 6 | 2 |

This matches the author's figures exactly.

All 16 lost true duplicates are the safe kind. Each one returns **NONE, and names its own row as the WEAK near-match**. In `main()`, that means:
- a FEED row with ledger_match NONE and the note "WEAK near-match NOT absorbed: <own id>…";
- a MATCHES row `NOT_ABSORBED_WEAK:<own id>`.

None of the 16 is absorbed into a different row. None is dropped, and none was gained. The 16 are SHESKHARIS-RESTRIKE (`fleet`), CHEMTANKER-YALTA, NOVOROSSIYSK-OIL-TERMINAL, VOLGOGRAD-AREA, TEDY-TUG, TANZANIA-CARGO, ODESA-VESSELS-RU, CARGO-SHIP-RU, UNNAMED-VESSEL, RYAZAN, SULINA-YARA-J, SULINA-WINE-TRADER, KSTOVO-NORSI, YANOS-YAROSLAVL, VOLGOGRAD-LUKOIL and AZOV-DEPOTS. In the present-row case, no candidate is absorbed into a wrong row under either code.

## Verdict: NOT VERIFIED

This change is strictly safer than the code before it. It never absorbs anything the old code left as NONE, and its cost is visible NONE rows. It still does not remove the defect it names: one ordinary word in a facility name can still absorb a different strike. The declared blind spot is also narrower than the real one.

| Failing case | Severity | Reproduce (live ledger + KB, `diff()`) | Can it HIDE a new strike? |
|---|---|---|---|
| R-a4 / R-a8 / R-a7 / R-e5 / R-e6 / R-e7: in **sentence case**, a proper adjective, a conventionally capitalised class term or a transliterated common noun absorbs a different strike | **Blocking against the defect as stated.** Not a regression: the old code does the same. It lies outside the declared blind spot | e.g. `{"title":"Drone hits tanker in Romanian waters near Constanta","summary":"","date":2026-11-15}` → `RU-20261114-SULINA-2-TANKERS`; `"Drones hit fuel depot at Kruglaya Bukhta in Sevastopol"` 4/18 → `RU-20260418-TIKHORETSK-3` | **Yes** |
| R-a1/a2/a3/a5/a6/c2: Title-Case or all-capitals headlines (Aframax, Siren, Progress, Leader, Golden) absorb a different strike | **Blocking against the defect as stated.** This is the declared blind spot, but two live sources (moscowtimes, militarnyi) write Title Case, so it is in use. Not a regression | e.g. `"Air Raid Siren Sounds As Drones Hit Odesa Port"` 9/3 → `RU-20260903-SIREN` | **Yes** |
| F7: a byte in `workbook/KB.tsv` that is not valid UTF-8 makes the whole run exit 2 with no FEED and no MATCHES file | Minor; **new in this commit** | the KB copy with `\xff\xfe` inserted; `main()` → rc 2 | Only if the exit code and stderr go unread: the run is loud, but every candidate of that run is absent |
| F3: a `lexicon` written as a string instead of a list is silently not read; F1/F2/F6/F8 also fall back without a stdout line | Minor | `"lexicon": "workbook/KB.tsv"` | It falls back to Part 1: `consortium`, `stream`, `suezmax`, `trader` and `stabilisation` regain strength. It hides only what Part 1 hid |
| R-b3 (a lower-case hashtag in the summary), R-c3 (an all-lower-case headline), R-b1/R-b2 (declared) | Minor | e.g. `"Drones Hit Tuapse Refinery Again"`, summary `"#tuapse"`, 4/20 → NONE | No: these only make extra work (a visible NONE that names the right row) |

## What I could not check

- Live sources: no network. I judged casing from the titles in the committed MATCHES files only.
- Whether the boot or runner path notices a non-zero exit (F7).
- Cyrillic-script candidates.
- Real RSS summaries. I used ledger prose and synthetic text as summaries.
- Whether my (a) and (a′) headlines would pass the keep rule under the live config. I tested at `diff()` level, except the F cases.
- Future KB drift.
