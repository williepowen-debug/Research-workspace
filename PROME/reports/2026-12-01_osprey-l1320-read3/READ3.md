**VERDICT: VERIFIED WITH RESIDUE.** 0 blocking findings, 8 minor ones. No path found by which the L1320 code absorbs, merges or mislabels a different strike as already recorded. The residue: the conservation check is weaker than the property AC-N4 states, and UNDATED rows still sit outside the binding boot obligation (an older gap that AC-N1's wording papers over).

Independent read 3 of DOCKET L1320 (OSPREY strike_feed.py, no absorption). Reader: PROME-spawned independent reviewer, 2026-12-01. Code under review: `AGENTS/OSPREY/scripts/strike_feed.py` at ea6e7a51ac (acceptance 1cc3d43297). The work was read-only against the repo. `git status --short` was clean after every run. All outputs went to this scratchpad (TMPDIR set to it, out_dir set to a scratchpad temp dir, fetch stubbed, today() fixed at 2026-12-01).

Harness files (scratchpad): `harness.py` (a generic main() runner with any sources, pages, ledger and lexicon, and the KB lexicon on by default) · `cx.py` (CX1 to CX9) · `cx10.py` (old against new on mixed sources) · `cx11.py` (a fuzz of the re-pin view against the old verdict) · `test_strike_feed_L1320_reader.py` (a copy of the author's test with READER_TITLES filled with 12 titles). Each was run with `TMPDIR=<scratchpad> python3 -B <file>`. The test copy was run with `python3 -B -m unittest test_strike_feed_L1320_reader.py`.

## Counterexamples

| # | What I tried | Harness / command | Observed | Result |
|---|---|---|---|---|
| CX1 | 12 different strikes dated beside a ledger row (±1 day) that shares strong tokens: Afipsky re-strike 11/19, Ilsky 11/17, **Novokuibyshevsk** (a different plant) beside the Kuibyshev 11/25 row, Volgograd tank farm, Cyrillic `НПЗ в Сызрани`, a third Sulina tanker, Novatek at Ust-Luga, TANECO, KINEF 11/10, Salavat, Nurlino+Subkhankulovo, Samara LPDS. The live-ledger fixture and the **KB lexicon on** were used. | `cx.py` CX1. The same 12 titles also went through `test_strike_feed_L1320_reader.py` (AC-N7, no lexicon). | rc 0, 12 rows, all `NONE`, 4 with a STRONG first hint. `conservation OK: rss1 kept=12 written=12`. Reader test copy: 14/14 OK. | PASS |
| CX1b | AC-N6 with the KB lexicon on (the author's comparison passed no lexicon). | `cx.py` CX1b, old fixture e9df7fe734 against new code | The old code absorbed 4 of the 12: Novokuibyshevsk → KUIBYSHEV, third tanker → SULINA-2-TANKERS, KINEF, Nurlino/Subkhankulovo → SUBKHANKULOVO. In the new code all 4 are `NONE` with a STRONG first hint naming that row. The six leading fields are equal and in the same order. | PASS |
| CX2a | De-duplication: the same title and the same URL twice in one RSS feed, plus once more in a second source. | `cx.py` CX2a | 3 rows (s1, s1, s2). There is no de-duplication across items or sources. | PASS |
| CX2b | De-duplication in an html_index source (no follow): two different anchor texts on the same href, plus a third that differs only by a `#fragment`. | `cx.py` CX2b | 2 rows. "Second tanker hit off Sochi" was collapsed into the first listing of the same href, silently. This happens in `parse_html_index` (L661 AC14), not in L1320. The old code does the same. | PASS for L1320 (an older limit, see m8) |
| CX3a | Fault in the conservation check: a writer that drops one candidate and writes another twice, so the count is preserved. | `cx.py` CX3a (patches `write_feed`) | rc 0 and `conservation OK: rss1 kept=2 written=2`. The Saratov candidate is gone and Syzran appears twice. | FAIL (m2) |
| CX3b | Fault: a writer that blanks `ledger_match`, so the row is no longer `NONE` and no longer a row that boot 5b(iv) obliges anyone to disposition. | `cx.py` CX3b | rc 0, `ledger_match=''`. | FAIL (m2) |
| CX3c | Fault: `ledger_match` set to an id shaped like a strike_id that is not among the usable ledger ids. | `cx.py` CX3c | rc 0, `ledger_match='RU-NOT-IN-LEDGER'`. | FAIL (m2) |
| CX4 | A drop before the count: a real headline whose pubDate has a year typo (2025-11-30), at days_back 10. | `cx.py` CX4, new and old | Silently dropped by the age filter (strike_feed.py:592) before `kept`. Summary `rss1: 2 items, 1 kept`, `conservation OK`. Same in the old code. | PASS for L1320 (older, not worse; m3) |
| CX5 | An undated real headline ("Tanker struck by sea drone off Novorossiysk", no pubDate). | `cx.py` CX5 | Written as `UNDATED` and conserved. The summary line prints `NONE=1 … NOT_READ=0`; UNDATED is counted nowhere. The live feeds of 10/08 and 10/10 carried real Windward tanker-attack rows as UNDATED. | PASS in code, procedural residue (m1) |
| CX6 | Empty or malformed ledgers: header only · zero bytes · every row short · a row whose strike_id is `NONE` · CRLF line endings · a missing file. | `cx.py` CX6 | Header only, zero bytes, short rows and CRLF: rc 0, the candidate is a `NONE` row (CRLF still hints). strike_id `NONE`: rc 2 RUN_FAILED (a loud false alarm, the safe direction). Missing file: the F7 tell, rc 2, FEED and HINTS written. | PASS |
| CX7a | A conservation failure: is the committed HINTS file marked as coming from a failed run? | `cx.py` CX7a (a writer that drops the last row) | The FEED file carries RUN_FAILED and rc is 2, but **HINTS has no RUN_FAILED mark**. The rewrite reuses the same writer, so again only 1 of the 2 kept rows sits below the RUN_FAILED row. | FAIL, minor (m5) |
| CX7b | F7: a good run earlier the same day, then an unreadable ledger. | `cx.py` CX7b | rc 2. The good FEED and HINTS are not overwritten, and stderr says so. | PASS |
| CX8a | An href from an html_index with an embedded newline followed by `#frag`. | `cx.py` CX8a | The conservation re-read drops the `#` continuation line of the quoted field, giving `ww: kept=2 written=1`, rc 2. A loud false alarm. | PASS (loud; m6) |
| CX8b | A NUL byte inside an anchor title. | `cx.py` CX8b | rc 0, 1 row (Python 3.12 csv accepts NUL). | PASS |
| CX8c | A URL longer than csv's 131,072-character field limit. | `cx.py` CX8c | **Uncaught `_csv.Error` raised inside `conservation_check` gives a traceback (rc 1).** FEED and HINTS are written and look normal, with no RUN_FAILED row and no conservation line. The old code never re-read the file, so this exit path is new. | FAIL, minor (m4) |
| CX9 | A real headline that itself starts with a NOT_READ word (`EMPTY_FEED of fuel: …`). | `cx.py` CX9 | Not counted as written, so `kept=1 written=0`, rc 2. Loud, never silent. | PASS |
| CX10 | AC-N6 (old against new) on sources the author did not combine: a Palaemon `follow_newest` bulletin, a Windward html_index (one undated, one slug-dated item), RSS and a dead source, with keep_all off and on. | `cx10.py` | Same row count, same six fields, same order, for both settings. KINEF and Sulina change from absorbed to `NONE` with STRONG hints. The bulletin, UNDATED and FETCH_FAILED rows are unchanged. Conservation OK on every source. | PASS |
| CX11 | Did the re-pins lose an assertion? `l1320_view.sv(new.diff)` against `old.diff` on 5,000 fuzzed candidates over the live ledger with the KB lexicon, including 5 cases with a tied top key (which exercises the tie-break). | `cx11.py` | 0 mismatches. The stable `sorted(..., reverse=True)` keeps ledger order among equal keys, the same as the old strict `>`. | PASS |

Baseline (not my evidence, recorded only): the author's six files ran 121/121 OK (`python3 -B -m unittest` over test_strike_feed_L1320/L624/L661/OWED45/OWED45b/OWED45c). Test counts per file are unchanged from 1cc3d43297 (32/44/8/13/10). All 23 removed `assert` lines belong to the re-pinned classes (`self.m.diff` → `sv`, note → hint, MATCHES → HINTS, `MATCHED=0` → `assertNotIn("MATCHED")`, the L624 column list plus `hint`, the OWED45c `RU-ZC` → `NONE`+STRONG). VERIFIED with `git diff 1cc3d43297 ea6e7a51ac -- AGENTS/OSPREY/scripts/tests/ | grep "^-.*assert"`.

## Findings

### Blocking: none

No counterexample produced a kept candidate written with a ledger strike_id, a candidate merged into another, or a candidate lost by the L1320 code. `diff()` (strike_feed.py:368-380) can only return `"NONE"` or `"UNDATED"`, and `main()` writes that label (line 606-608). VERIFIED by CX1, CX1b, CX10 and CX11.

### Minor (ranked)

**m1. UNDATED rows are outside the binding disposition obligation. Older gap, procedural, material to the defect class.**
- Claim: AC-N1 says NONE and UNDATED are "both … rows a person dispositions". The binding boot step obliges only NONE rows, and the README tells the reader that UNDATED is safe. A real strike that arrives without a parseable date (Windward html_index items are the live case: real tanker-attack headlines were UNDATED on 10/08 and 10/10) can be skipped by someone following the procedure literally. The run summary does not count UNDATED either.
- Where: `AGENTS/OSPREY/CLAUDE.md:37` (5b(iv) "disposition every `NONE` row") · `AGENTS/OSPREY/domain/energy-strikes/feed/README.md`, "Reading a file" table, row `UNDATED` ("never matches; safe direction") · `strike_feed.py:643-646` (summary counts NONE and NOT_READ only).
- Verification: `cx.py` CX5. `awk -F'\t' '$7=="UNDATED"' AGENTS/OSPREY/domain/energy-strikes/feed/FEED_CANDIDATES_2026-10-0*.tsv FEED_CANDIDATES_2026-10-10.tsv`.
- Observed: the UNDATED row is written and conserved; the summary reads `NONE=1 … NOT_READ=0`; the 10/08 and 10/10 live feeds hold 2 UNDATED Windward tanker rows each. VERIFIED.
- Proposed change: 5b(iv) "every `NONE` or `UNDATED` row". In the README UNDATED row: "a candidate with no date: row it or dismiss it with a reason (it cannot be hinted)". In the summary: `UNDATED=n`. This changes a charter obligation, so PROME decides the class (it is not a pure pointer edit). It is not caused by L1320, but L1320's own wording relies on it.

**m2. The conservation check counts rows; it does not compare identities, and its label test is negative.**
- Claim: AC-N4 says the check fails "if any kept candidate is missing". It passes when one candidate is lost and another is written twice. It also passes a candidate row whose `ledger_match` is blank or an id outside the usable ledger set.
- Where: `strike_feed.py:436-452` (`written[source] += 1`; `ledger_match in ledger_ids`).
- Verification: `cx.py` CX3a, CX3b, CX3c.
- Observed: rc 0 and `conservation OK` in all three. VERIFIED. No live code path produces these faults today: `write_feed` writes `out_rows` faithfully (INFERRED from reading lines 428-434). So this is about the strength of the guard, not a live loss.
- Proposed change: build a multiset key per kept item in the loop, `(source, pub_date, title[:200], url)`, and compare it to the re-read rows. Replace the negative test with a positive allowlist: a non-followed candidate row must read exactly `NONE` or `UNDATED`, and the followed row must start with `BULLETIN`. Add CX3a, CX3b and CX3c as fault-injection tests.

**m3. By construction the check cannot see drops before `kept`. Older, declared in the acceptance, not made worse.**
- Claim: `kept += 1` sits directly after `out_rows.append` (lines 608-612), so the check proves only that the writer is faithful. A real headline dropped by the age filter (line 592) is invisible: the year-typo case CX4. The per-source summary `N items, k kept` merges age-filter drops and keep-rule drops into one number.
- Verification: `cx.py` CX4, new and old code.
- Observed: the old and new code drop it identically. VERIFIED.
- Proposed change (outside L1320 scope): count `aged_out` separately in the summary, and optionally list aged-out items with a date more than 300 days before the run date as a doubt.

**m4. A new uncaught exit path: `conservation_check` can raise.**
- Claim: a FEED field over 131,072 characters (only a URL can be that long; titles are cut at 200 characters) makes `csv.DictReader` raise inside the check. The result is a traceback with rc 1, no RUN_FAILED row, and no summary or conservation line, while the FEED and HINTS files look normal. Nothing is lost (all rows are in the file), but the documented exit codes (0 or 2) and the "loud" contract do not hold. Realism: very low.
- Where: `strike_feed.py:439-440` and the call at 634.
- Verification: `cx.py` CX8c.
- Observed: `EXC Error: field larger than field limit (131072)`. VERIFIED.
- Proposed change: wrap the check in try/except and treat any exception as a problem, giving rc 2 and a RUN_FAILED row. Also set `csv.field_size_limit` high.

**m5. A conservation failure leaves the committed HINTS file unmarked, and the RUN_FAILED rewrite reuses the writer that just failed.**
- Where: `strike_feed.py:621-641` (HINTS is written before the check and is never touched afterwards; `write_feed` is called again for the RUN_FAILED rewrite).
- Verification: `cx.py` CX7a.
- Observed: HINTS contains no RUN_FAILED text. Under a writer that drops the last row, only 1 of the 2 kept rows sits below the RUN_FAILED row, so the rewrite's "the rows below are kept" does not hold when the writer itself is the fault. VERIFIED. The RUN_FAILED row comes first and rc is 2, so the failure is still loud.
- Proposed change: write HINTS after the check, or append a RUN_FAILED header line to HINTS on failure. Write the failure rewrite with a plain `csv.writer`, not through `write_feed`.

**m6. Comment filtering by physical line breaks csv quoting.**
- Claim: the check strips `#`-leading physical lines before parsing CSV. A quoted field that contains a newline followed by `#` therefore desynchronises the parse.
- Where: `strike_feed.py:440`.
- Verification: `cx.py` CX8a.
- Observed: a false `kept=2 written=1`, rc 2 (the safe direction). VERIFIED.
- Proposed change: replace `\r` and `\n` in every field at write time, as tabs already are (line 434).

**m7. The F7 tell writes 8 fields under the 9-column header.**
- Where: `strike_feed.py:472-473`.
- Observed: in the RUN_FAILED row, `hint` reads as `None` in DictReader (`cx.py` CX6, missing-ledger case). Cosmetic. VERIFIED.
- Proposed change: add a `""` ninth field.

**m8. Older, not L1320: html_index href de-duplication keeps the first anchor's text.**
- Claim: two different headlines served under one href collapse into one row, with no trace (CX2b).
- Where: `strike_feed.py:94-97`. This is L661 AC14 behaviour, so the same URL means the same article.
- Observed: "Second tanker hit off Sochi" disappears. VERIFIED. It is realistic only if a publisher reuses a URL. Recorded so it is on file; no change proposed under L1320.

### Other checks, at the artifact
- **Downstream readers of the hint as a verdict: none.** VERIFIED. `grep -rln` for `FEED_CANDIDATES|MATCHES_|HINTS_|ledger_match|strike_feed` over *.py, *.sh, *.js, *.json and SKILL.md files repo-wide found only OSPREY's own script, its tests and fixtures. The JSON hits are hash, audit and dashboard manifests (`PROME/state/argus_review.json`, `PROME/tools/dashboard_state.json`, BRENT audits), and the DAEDALUS hit is a prose string. Among OSPREY prose, only CLAUDE.md:292 and the feed README describe the hint, and both say a hint is never evidence. No live procedure tells anyone to skip a STRONG-hinted row (`grep` over AGENTS/OSPREY *.md, excluding archive, processed inbox and tests).
- **The check re-reads the real file.** VERIFIED: `open(path)` at line 439, and the CX3 faults were injected at the writer and caught (author) or missed (mine) according to what was actually on disk.
- **HINTS is committable.** VERIFIED: `git check-ignore` matches only `FEED_CANDIDATES_*.tsv` (`AGENTS/OSPREY/.gitignore:1`).
- **The F7 exit path is unchanged apart from the file name.** VERIFIED (CX6 missing ledger, CX7b).
- **Filter recall:** the keep rule and `tokens_in` are byte-identical in the diff. CX10 with keep_all off shows the same rows kept by the old and new code, so the redesign did not make recall worse. VERIFIED.

## What I did NOT check
- Live network fetches, real Atom feeds, or the real pages of the 7 configured sources. Everything was stubbed.
- Real outlet summaries. My titles carried no or minimal summaries; Cyrillic was tested on one title only.
- The 12/01 committed `HINTS_2026-12-01.tsv` against its git-ignored FEED file (not compared row by row).
- Two runs at the same moment (concurrent writers), and a second run the same day overwriting an earlier day's candidates after they rolled off a feed. This is older behaviour and unchanged (INFERRED from the diff).
- Whether the CLAUDE.md:292 FILES-row edit qualifies as C4 (PROME's call).
- The full accuracy of the README's older sections (bulletin doubt tells). L661 is untouched by this diff.
- Performance, and Windows line endings in the FEED output.
