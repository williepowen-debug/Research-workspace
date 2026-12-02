# OTTO "pure move" commits: independent read (2026-12-01)

Reviewer: independent read-only pass. Every comparison is `git show <sha>^:<path>` against `git show <sha>:<path>`; the working tree was not used for any verdict. Helper scripts used: `cons.py` (multiset of non-blank lines, exact strings, no stripping), `heads.py` (byte offset of every heading), `contig.py` (each moved group must appear as one contiguous run of the old file, in the old order). All three are in this scratchpad directory.

## Verdicts

| # | Commit | Verdict |
|---|---|---|
| 1 | 552cf996b2 WINTERKORN_MEMORY to archive + re-order | **PURE WITH RESIDUE**: text is conserved, but 2 in-file pointers now dangle and the file is still read past the single-read cutoff |
| 2 | e0dd4f1b61 THESIS preamble to THESIS_HISTORY.md | **PURE WITH RESIDUE** (minor only) |
| 3 | b055e3f830 THESIS sections re-ordered | **PURE WITH RESIDUE**: no text changed, but one positional pointer in the INVALIDATION table now points the wrong way |
| 4 | f151e2b4ad SHELF_ACTIVITY banner to line 1 | **PURE** |
| 5 | a8c508add8 STATUS LENDER WATCHLIST folded into KEY DOCS | **PURE** |
| 6 | 6659860360 MAINTENANCE pre-October entries to archive | **PURE WITH RESIDUE** (minor only) |
| 7 | dabbfdecda backfill script to archive | **PURE WITH RESIDUE** (minor only) |

Counts: **3 blocking** (B1 and B2 were introduced by these commits; B3 was there before them, is disclosed, and the commit makes it smaller), **9 minor**.

## Conservation and scope (a, b): every commit

| Commit | Files touched (`git show --stat`) | Unexplained file? | Lines lost | Lines added (verbatim) and judgement |
|---|---|---|---|---|
| 552cf996b2 | WINTERKORN_MEMORY.md, WINTERKORN_MEMORY_ARCHIVE.md | none | **0** | 6: `---`; `## Moved 2026-12-01 (OTTO s052, DAEDALUS changelist item 1): verbatim, byte-for-byte; not a read for a normal run`; `### Older LAST RUN entries (2026-11-12, 11-05, 10-28, 10-14)`; `### Cleared PENDING banners (10/14 dispositions, Jun-9, Jul-25)`; `### Dispositioned 2026-10-14 PENDING blocks (CALENDAR-AMBIGUITY block kept in place, still open)`; `### Consumed NEXT RUN HINTS (written 11/19, 11/12, 11/05, 10/28, 10/14; each 'kept as history')`. All are archive headings that state no rule. The "Dispositioned" label is slightly wrong for one bullet (M3). |
| e0dd4f1b61 | THESIS.md, THESIS_HISTORY.md (new) | none | **0** | 4: the pointer `**Reconciliation notes (10/19, 10/25 ×2) and version history before v1.6:** moved verbatim 2026-12-01 to [THESIS_HISTORY.md](THESIS_HISTORY.md) (not live state).`, plus the history file's title, a provenance line and `---`. They state no rule. "(not live state)" is a label. It is supported by THESIS L4's own sentence "The addenda below are dated history and carry no live instruction." |
| b055e3f830 | THESIS.md | none | 0 | 0. Sorted-line md5 is identical, both files are 75,269 B, and **each `## ` block is byte-identical as a block** (tables travel with their headers). |
| f151e2b4ad | SHELF_ACTIVITY.tsv | none | 0 | 0. Lines 1 and 2 are swapped, 1,845 B both sides, sorted md5 identical, LF endings both sides. |
| a8c508add8 | STATUS.md | none | 2: `## LENDER WATCHLIST`, `---` | 0. The pointer line `> Five-name lender watchlist, no current rating colour → verbatim STATUS_COLD.md §23 (s044); older rows cold §15/§19.` moved verbatim under KEY DOCS. The lost heading and separator carry no rule. |
| 6659860360 | MAINTENANCE.md, archive/MAINTENANCE_2026-06-02_to_2026-08-27.md (new) | none | **0** | 4: the pointer `*Entries 2026-06-02 to 2026-08-27 (s020 and earlier) moved verbatim 2026-12-01 to [archive/...](archive/MAINTENANCE_2026-06-02_to_2026-08-27.md).*`, plus the archive title, a provenance line and `---`. They state no rule. There are no September entries, so "before October" in the title is accurate. |
| dabbfdecda | scripts/ to archive/backfill_collection_period.py | none | n/a | Rename at 100% similarity; blob b8ae5cc1bf is identical on both sides. |

Line endings: CR count is 0 before and after for all nine files, so no CRLF flip is hidden by the line-split check (VERIFIED).

## Blocking findings

**B1. A positional pointer in THESIS's INVALIDATION table now points the wrong way (b055e3f830).** VERIFIED
- Claim: the re-order changed only position, so no in-file reference moved its target.
- Where: `AGENTS/OTTO/thesis/THESIS.md` new **L56** (byte 14,102 area), the "Recovery ratio <28%" row of RISK FACTORS / INVALIDATION: *"…it is a level test, recovery is noisy month to month, and it does not identify cause. Weigh it with the SDT limit above."*
- Commands: `contig/positional scan` (python over `git show b055e3f830^:` and `b055e3f830:`, listing every above/below/following with its section before and after) and `grep -n -E 'SDT limit|Instrument limit' t_new.md`.
- Observed: before the commit, INVALIDATION (L275) came after SECONDARY THESIS (L67), so "above" reached the SDT "⚠️ Instrument limit (found 2026-11-05, s041)" paragraph. Now INVALIDATION is at L38 and that paragraph is at **L258 (byte 50,381)**, below it. Lines 1–55 mention the limit only as a summary clause in the L4 version line. Every other above/below reference in the file stays inside its own section and still resolves.
- Proposed change (an owner wording edit, not a move): replace "the SDT limit above" with "the SDT instrument limit (SECONDARY THESIS § SEVERITY-DIVERGENCE TEST, 'Instrument limit')".

**B2. Two pointers in open PENDING blocks of WINTERKORN_MEMORY now lead nowhere (552cf996b2).** VERIFIED
- Claim: the moved LAST RUN entries were history, and nothing live points at them.
- Where: `AGENTS/OTTO/docket/WINTERKORN_MEMORY.md` new **L316** (byte 63,983, PENDING "2026-11-05 — DISCOVERY: Tricolor criminal + SEC, report-every-run items"): *"Kollar/Seibold: see LAST RUN."* And new **L352** (byte 70,153, PENDING "2026-11-12 — HELD-ROW FACTS"): *"Pretrial papers 194–198 (11/09–11/10), see LAST RUN."*
- Command: `git show 552cf996b2:…WINTERKORN_MEMORY.md | grep 'see LAST RUN'`, then a search of the archive for the targets.
- Observed: § LAST RUN now holds only 11/27 and 11/19. The L316 target, *"Kollar/Seibold allocutions: NOT POSTED … 98 days after the 7/30 unsealing"*, is now `WINTERKORN_MEMORY_ARCHIVE.md` **L170** (inside the 11/05 entry). For L352, the 11/12 LAST RUN entry, now archive L150–160, only points back to "PENDING 2026-11-12", so the pointer is circular and its detail on ECF 194–198 is in neither file. Both pointers sit in PENDING blocks that OTTO has not dispositioned. The header (L5) does say that older run entries go to the archive, so a reader can recover the first one by hand.
- Proposed change: append "(the 11/05 LAST RUN entry, now in `WINTERKORN_MEMORY_ARCHIVE.md`)" to L316, and "(the 11/12 LAST RUN entry, archived; it carries no further detail)" to L352. Or, under the same item 1 rule, move the two consumed LAST RUN lines back.

**B3. WINTERKORN reads WINTERKORN_MEMORY whole, and it is still over one read (552cf996b2).** It was over before this commit, the commit message discloses it, and the commit improves it. VERIFIED
- Claim: the size-driven move puts the load-bearing sections inside one read.
- Where: `WINTERKORN_MEMORY.md`, 88,625 B, declared `whole` in `PROME/registry/READS.tsv` L758 (WINTERKORN step 0).
- Command: `heads.py` offsets (below).
- Observed: STANDING MONITORS starts at **399**, CALIBRATION at **14,087** and NEXT RUN HINTS at **27,969**, all inside 32,550. CHANGES starts at 31,842 (inside 32,550), LAST RUN at 39,988 and PENDING at 46,510 (both inside 54,250 only). Bytes **54,250–88,625** are past a single read. They hold open PENDING items from 11/05 (Rule 2004 campaign, partway through) to 11/27: OTTO decisions, the 11/05 SPEC ERRATA (68,498), the 11/27 CRMT SCOPE "Proposed, not added" (85,668), the TOOLING/BLOCKED escalation telling OTTO to tell Will about the 403 (L432, 87,992), and the **"Future format for new PENDING items" template (L439, 88,449)**, which tells WINTERKORN how to write. The spec's step 0 says to load § PENDING.
- Proposed change: OTTO dispositions PENDING 10/28–11/27, as the commit already owes. Until then, move the format template and the PENDING instructional paragraph to the top of § PENDING. That is a pure move.

## Minor findings

**M1. Banners in NEXT RUN HINTS now point at hints that were moved out (552cf996b2).** VERIFIED. New L151 (27,988): *"dated October14 hints below are retained as historical run output"*; new L157: *"…supersedes the 11/19 block below"*. Both targets are now in the archive (L160 onward). "current overlay above" still resolves (the overlay is new L11, above). Proposed: add "(→ WINTERKORN_MEMORY_ARCHIVE.md)", or leave as is, since both are history labels.

**M2. THESIS L4 refers to addenda "below" that have moved (e0dd4f1b61).** VERIFIED. *"The addenda below are dated history and carry no live instruction."* They are now in THESIS_HISTORY.md. The pointer line two lines down names that file, so the reference still resolves. No change needed.

**M3. One moved 10/14 bullet had no disposition (552cf996b2).** VERIFIED. The 10/14 SPEC ERRATA block (archive, under "### Dispositioned 2026-10-14 PENDING blocks") has a fifth bullet, "TSV size", which says CATALYSTS.tsv was 46,501 B and *"If OTTO wants a byte cap or a shorter-notes rule for the TSV, it would go in the spec."* The 10/14 disposition banner covers only "all four fixed" (judge, bank list, RETURN template, docket ids). I checked WINTERKORN.md: Larson is present, "Judge Burns" is gone, 72046805 is present, the "Pruned" template is gone, and there is no byte-cap rule. CATALYSTS.tsv is now **100,404 B** (`git show 552cf996b2:…/CATALYSTS.tsv | wc -c`), and WINTERKORN reads it whole. Proposed: OTTO records a decline or a cap in its own words.

**M4. The moved s039 note carried reading guards (e0dd4f1b61).** VERIFIED and INFERRED. Moved text: "current bank observations are dated individually, not summed"; "July/August panel/market examples below are historical where labelled"; "The newer negative-equity observation below replaces Q2 as current context without changing SDT verdicts, causal confidence, probabilities, colours or thresholds." Where these still stand in live text:
- The bank-sum retirement is restated at THESIS L358 (VERIFIED).
- The financing caveat is restated at THESIS L261 and L319 (VERIFIED).
- The negative-equity scope is only partly restated: the heading at L288 says "not an SDT verdict" and L290 says "No inflation-adjusted or causal conclusion follows". The explicit "no change to probabilities, colours or thresholds" is now only in THESIS_HISTORY.md.

The superseded numbers in the 10/19 note (3/8, 0.276875) are replaced at L330 by 3/9 and 0.286111, so they are correctly history. Judgement: the L4 sentence quoted in M2 already says the addenda carry no live instruction, so this is residue, not a rule lost.

**M5. Some "Was:" figures in the commit messages do not match the files (552cf996b2, b055e3f830).** VERIFIED.
- 552cf996b2 says "Was: monitors at 82,550". The parent file has STANDING MONITORS at **83,230**; 82,550 is the DAEDALUS changelist's figure.
- b055e3f830 says "Was: INVALIDATION 54,523, PREDICTIONS 63,643". The parent (e0dd4f1b61) has **51,608 / 60,795**, and e0dd4f1b61^ has 54,995 / 64,182.

All of the "new" offsets in both messages match exactly. These are record errors only, and a commit message cannot be amended without rewriting history, so the correction belongs in the next OTTO MAINTENANCE entry.

**M6. A "standing rule" in a moved MAINTENANCE entry has no live home (6659860360).** It was in this state before the commit too. Archive L42 (2026-08-14 entry): *"Standing rule: field-count EVERY tsv touched in a session, hand-edited ones first."* SEARCH-NOT-FOUND in OTTO CLAUDE.md, LESSONS.md, MEMORY.md and STATUS.md (patterns `field-count|every tsv|tsv.{0,40}(touched|field|column|tab)|awk -F`). CLAUDE.md L139–140 classes MAINTENANCE as reference-only with no boot read, so the rule was not operative before the move either, and no live file points into the moved entries:
- CLAUDE.md L5 and L567 say only "→ MAINTENANCE.md", and the pointer line there leads on to the archive.
- STALE_PUNCHLIST L50 cites "MAINTENANCE (c)", the 10/14 entry, which is still in MAINTENANCE.md.

Proposed: OTTO decides whether this belongs in its closeout steps or in LESSONS.

**M7. Pointers to the moved backfill script are now stale (dabbfdecda).** VERIFIED and INFERRED.
- CLAUDE.md L531 (acknowledged in the commit message).
- `AGENTS/DAEDALUS/profiles/OTTO.md` L29 lists `backfill_collection_period` under `scripts/`. This one is not acknowledged and is DAEDALUS-owned.
- The script's own Usage docstring still names `scripts/`; a pure move cannot change it.

Behaviour: the script does `sys.path.insert(0, <own dir>)` and then `from panel_10d import …`, and there is no `panel_10d.py` in `archive/` (`git ls-tree`). Run from archive/, it should therefore stop at import and write nothing (INFERRED; not executed). That is the intended outcome.

**M8. The STATUS fold leaves a stale description in the charter (a8c508add8).** VERIFIED. CLAUDE.md L270 still lists "lender watchlist" among STATUS contents. That is now a pointer line under KEY DOCS, which is acceptable. No script parses the heading (`git grep` across OTTO scripts, `scripts/` and PROME). The other mentions of "STATUS.md LENDER WATCHLIST" are in dated research files (2026-10-25 FINDINGS and READOUT) and the DAEDALUS changelist.

**M9. Cosmetic issues (552cf996b2).** The "Standing context (durable)" bullets now run straight into `## CHANGES SINCE LAST RUN` (new L173–174), with no blank line or `---`. In the archive, the group headings are `###`, the same level as the `###` blocks under them, so they do not nest. Neither changes how anything renders or parses.

## (c) Re-order meaning checks
- **THESIS (b055e3f830):** I scanned every above, below, following, earlier and "see" reference, with its section before and after. Only **B1** crosses a section boundary in the wrong direction. Three other cross-section references still hold: L117 "Secondary hypothesis below" (PRIMARY at 104, SECONDARY at 190); L12 "three consecutive readings named below" (the SDT, still below); L173 "stage 4 … above" (inside TRANSMISSION CHAIN). Neither commit-3 version contains a numbered §N or a step list that spans sections. Tables are intact because every `## ` block is byte-identical. No live file points into THESIS by line number (`git grep 'THESIS(\.md)?:[0-9]+'` over OTTO, PROME, DAEDALUS profiles and scripts finds only other desks' THESIS files). The STATUS matrix cites THESIS by stage number, not by position.
- **WINTERKORN_MEMORY (552cf996b2):** each kept `## ` section only lost lines; there are no inserts or replacements (difflib per section). One blank line is added at the end of PENDING. Positional references: "current overlay above" still resolves. The dangling ones are B2 and M1. The spec WINTERKORN.md names sections only by heading (`## LAST RUN`, `## PENDING`, and so on) and never by order, and its write rules ("append ## LAST RUN", "adjust ## PENDING") work in any section order.

## (d) Offsets for the size-driven moves (`heads.py`, byte offset of the heading line)

| File (after commit) | Total B | Load-bearing section starts | Inside 32,550? | Inside 54,250? |
|---|---|---|---|---|
| WINTERKORN_MEMORY.md | 88,625 | STANDING MONITORS 399 · CALIBRATION 14,087 · NEXT RUN HINTS 27,969 | yes · yes · yes | yes |
| (same) | | CHANGES 31,842 · LAST RUN 39,988 · PENDING 46,510 | 31,842 yes; the others no | yes, but PENDING runs to 88,625 (B3) |
| THESIS.md | 75,269 | Conviction/SDT-cut rule (L12) <8,312 · KEY THRESHOLDS 9,686 · RISK FACTORS / INVALIDATION 10,079 · PREDICTIONS 17,862 | yes | yes |
| (same) | | Past 54,250: the end of the SDT block (L278 lead, **L280 Scope limit 54,504, L282 Cadence rule 54,838**), CARVANA 57,911 ("What would resolve"), POSITION VIEW 65,971, CROSS-AGENT LINKS 67,375 (outbound triggers) | no | no |
| MAINTENANCE.md | 22,616 | whole file | yes | yes |

THESIS past 54,250 is minor, not blocking. THESIS is not a declared whole-read in READS.tsv (OTTO rows L750–758). The SDT cadence rule also lives in CATALYSTS.tsv row 2026-11-15 (VERIFIED). The outbound triggers live in CLAUDE.md § Signal Triggers (Outbound), L313 onward (VERIFIED). The SDT "Scope limit" (Exeter is not known to be immigrant-concentrated) has no second home that I found (INFERRED). A reader who reads THESIS whole would miss it.

## (e) SHELF_ACTIVITY.tsv readers (f151e2b4ad)
- Code readers at f151e2b4ad: only `AGENTS/OTTO/scripts/shelf_halt_monitor.py`. It **appends** (`LEDGER.open("a")`) and writes a header only when the file does not exist. It never parses the file, so the banner position cannot be mistaken for the header row (VERIFIED by reading `write_row`).
- `scripts/ledger_staleness.py` `is_frozen()` reads 6 lines. It collects `#` lines until the first tab-bearing non-`#` line, and treats a line-1 "LIVE" token as a live declaration unless line 1 itself carries a marker.
- I loaded a copy of the module from scratch (no `main`, no writes) and called `is_frozen()` on scratch copies of both versions. **Old: False**, because line 1 matched `LINE1_LIVE_RE` and no marker. **New: True**, because line 1 `_line_has_marker` is True. `is_event_driven` is True for both. This is consistent with the commit's claim (VERIFIED).
- The data header row is still line 10, unchanged. The "INTERPRETATION CORRECTION … labels below" line is still above the rows it qualifies.

## (f) MAINTENANCE pointers (6659860360)
`git grep -i MAINTENANCE` across OTTO's live files (CLAUDE.md, STATUS.md, MEMORY.md, LESSONS.md, STALE_PUNCHLIST.md, WINTERKORN.md, scripts) finds only generic pointers ("→ MAINTENANCE.md", the closeout step that says to log there). One dated pointer exists, STALE_PUNCHLIST L50 "MAINTENANCE (c)", and its entry stayed. CHANGELOG L305 "MAINTENANCE (instrument build + 4 parser defects)" now resolves through the pointer line to the archive. `scripts/read_cap_check.py` L331 mentions MAINTENANCE.md only in a comment. The archive's relative paths resolve: there are no markdown links in the moved MAINTENANCE text, and the header's `../MAINTENANCE.md` is correct. No instruction that a live file sends OTTO to follow was moved. M6 is the one orphan rule, and it was in the same state before the move.

## Checks of my own (beyond the brief)
1. **Contiguity and order** (`contig.py`): every moved group in all three destinations (WINTERKORN archive, THESIS_HISTORY, MAINTENANCE archive) is a contiguous verbatim run of the old file, in the old order. The only non-contiguous lines are the added headings listed above. The existing WINTERKORN archive content was not altered (no delete or replace opcodes in the destination). PASS.
2. **Machine reader of the re-ordered memory:** `boot.py` `winterkorn_last_run()` (regex `^## LAST RUN\s*$(.*?)(?=^## |\Z)`, then the max `### YYYY-MM-DD`), re-implemented and run on both versions, returns 2026-11-27 before and after. The cadence certification is not broken by LAST RUN moving to the middle and being followed by `## PENDING`. PASS.
3. **CR / line-ending flip:** splitting into lines would hide a CRLF to LF change, so I counted `\r` bytes: 0 before and after for all nine files. PASS.
4. **Section-block identity (THESIS):** every `## ` block is byte-identical as a block before and after. This is stronger than the author's sorted-lines check, which could not detect a line moving between sections. PASS.
5. **Relative links in history files:** THESIS_HISTORY.md's three `../research/…/READOUT.md` links resolve at e0dd4f1b61 (`git cat-file -e`). PASS.
6. **Commit-message figures against the artifact:** byte totals match `git cat-file -s` for every file. Two "Was:" figures do not match (M5).
7. **Disposition audit of what was moved as "dispositioned" or "consumed":** each 10/14 block was checked against the 10/14 banner, and the four errata against WINTERKORN.md. This found M3. The 10/14 BASELINE AUDIT residue (Bridgecrest, OTTO-35 resolve row) is carried in the live 11/27 hints #4 and #6 (VERIFIED). Do-not-re-run items that appear only in consumed hints (for example "full 'Rule 2004' re-diff unless past Dkt 1486", and the NY Fed Q4-2025 date hunt) had already been dropped by WINTERKORN's own 11/27 hints, not by this move. Noted, not a finding.

## Not checked
- I did not run `ledger_staleness.py`, `read_cap_check.py`, `boot.py` or the backfill script. I only called a pure function from a copy of the module, as described in (e), and re-implemented the parser in check 2. Nothing in the repository was executed.
- I did not render the Markdown files. The rendering claims in M9 are INFERRED from CommonMark rules.
- I did not grep other desks' trees beyond PROME, DAEDALUS profiles, WALTER and BROCK for pointers into the moved WINTERKORN entries (UNKNOWN for the rest of the fleet).
- I did not check whether the 10/28–11/27 PENDING items are already resolved by OTTO elsewhere (STATUS or ML). That bears on how urgent B3 is, not on whether the move was pure.
- I did not check the THESIS content past 54,250 against PREDICTIONS.tsv for other homes beyond those named in (d).
- I did not judge whether the moved MAINTENANCE "Lessons" text holds other implicit rules beyond the `Standing rule` / must / never sample in M6.

## Re-check of B1 to B3 (follow-up; three diffs only, `git show` against each parent)

Each commit touches exactly one file under AGENTS/OTTO/ (`git show --stat`). No other commit touched THESIS.md between b055e3f830 and 9c5ed4c451, or WINTERKORN_MEMORY.md between 552cf996b2 and a414f3864d, apart from these fixes (`git log <a>..<b> -- <path>`).

### B1, 9c5ed4c451: FIXED (VERIFIED)
- Diff (`git show --word-diff=plain 9c5ed4c451`): the only change is in THESIS.md L56, which went from `[-SDT limit above.-]` to `{+SDT's "⚠️ Instrument limit" paragraph (§ SECONDARY THESIS, under THE SEVERITY-DIVERGENCE TEST).+}`. Nothing else changed in the row or the file (1 insertion, 1 deletion), and no number or threshold moved.
- The targets exist under those names at 9c5ed4c451:
  - L190 `## SECONDARY THESIS — "The Invisible Exit"`
  - L237 `### ⭐ THE SEVERITY-DIVERGENCE TEST (SDT) — the armed Secondary-thesis falsifier`
  - L258 `**⚠️ Instrument limit (found 2026-11-05, s041).** The script computes last month minus first month, per deal…`
  The pointer quotes each name as a prefix of the full heading, so a grep or a search finds all three.
- Is it the same limit the old "above" meant? INFERRED yes. The row's caveat ("recovery is noisy month to month") is the Instrument limit's subject (monthly SD 2.81–4.15pp; two-endpoint difference). The limit is dated 11/05 (v1.6), the same version that added the recovery rung. The only other SDT limits are the "Detection floor" (L256) and the "limit below this table's verdict rows" (L251). The second is the Instrument limit itself, and the first is marked "Superseded by the limit below".

### B2, 6af9d50d01: pointer FIXED; one new defect in the added text (VERIFIED)
- Diff: only two lines changed (2+/2−).
  - **L316** (block `2026-11-05 — DISCOVERY: Tricolor criminal + SEC`) now reads: *"Kollar/Seibold: see the LAST RUN 2026-11-05 entry, now in `WINTERKORN_MEMORY_ARCHIVE.md` (§ Moved 2026-12-01, Older LAST RUN entries; 'Kollar/Seibold allocutions: NOT POSTED')."* All three targets exist at 6af9d50d01: archive L146 `## Moved 2026-12-01 …`, L148 `### Older LAST RUN entries …`, L161 `### 2026-11-05 (18:09–18:24 ET …`, and L170 `- **Kollar/Seibold allocutions: NOT POSTED** at any channel I can reach…`. Correct.
  - **L352** (block `2026-11-12 — HELD-ROW FACTS`; L358 after a414f3864d) now reads: *"Pretrial papers 194–198 (11/09–11/10): detail in `research/2026-11-12_wake/READOUT.md` §3 (194 proposed voir dire, 195 letter on the government's voir dire, 196 request to charge, 197 opposition to proposed jury instructions, 198 defence motion in limine and opposition; no suppression reference)."* The readout exists, and its §3 is `## 3. Chu suppression-ruling check (ECF 108) — readable now`.
- The supporting readout text, quoted verbatim from §3 (L34): *"Trial preparation is proceeding on the public record: ECF 194 proposed voir dire, 195 letter on the government's voir dire (RECAP PDF read, no suppression reference), 196 request to charge, 197 opposition to proposed jury instructions, 198 defence motion in limine and opposition to the government's (ECF 184)."*
- **New defect N1: the negative claim now covers more documents than the readout supports.** In the readout, "no suppression reference" is attached to **ECF 195 only**, the one document whose PDF was read. The pointer moves the phrase to the end of the list, so it now reads as covering ECF 194–198, four of which were never opened. No new word was added; the phrase was moved, and moving it changed what it covers. The pointer also drops "to the government's (ECF 184)" from 198, which leaves "opposition" without an object. This is minor. Proposed: *"…195 letter on the government's voir dire (PDF read, no suppression reference), 196 …, 198 defence motion in limine and opposition to the government's (ECF 184))."*
- Minor: the commit message names the blocks as "the 10/28 US v. Chu item" and "the 11/12 Chu suppression item". At the artifact they are the **11/05** Tricolor criminal + SEC block and the 11/12 **HELD-ROW FACTS** block.

### B3, a414f3864d: NOT FIXED as a finding. The interim steps are done; the file is still read past 54,250 B with open items there (VERIFIED)
- **Template.** It moved byte-identical: the exact 6-line byte string occurs once in the parent at byte 88,802 and once in the commit at **byte 31,842 (ends 32,053)**, inside the first 32,550 B. It now sits at the end of `### Standing context (durable)` (which starts at 31,100), just before `## CHANGES SINCE LAST RUN`, which moved to 32,054. Section offsets in the new file: STANDING MONITORS 399 · CALIBRATION 14,087 · NEXT RUN HINTS 27,969 · CHANGES 32,054 · LAST RUN 40,200 · PENDING 46,722. File size 89,019 → 89,238 B.
- **Multiset of non-blank lines** (`cons.py a414f3864d …WINTERKORN_MEMORY.md`): 327 lines in each version. Exactly one line differs.
  - Old: `- omniagentsolutions.com/ACM: 403 to OTTO 11/27; per the root blocked-site rule, not retried and not worked around. Will should be told by OTTO (the rule says "tell Will").`
  - New: the same line plus ` ✅ **OTTO 2026-12-01 (s052): done, Will told in OTTO's boot report 12/01 ~20:2x ET** ("Blocked sites: Verita (Tricolor) and the Car-Mart claims agent both block this computer"); nothing left for WINTERKORN to act on.`
  Blank-line effects: the template's old spot leaves a double blank line before `---`. There is also no blank line between the last Standing-context bullet and "Future format…", so a Markdown renderer folds that line into the "Spawn cadence" bullet. Cosmetic.
- **The disposition adds more than "Will was told in the 12/01 boot report"** (new defect N2). It adds:
  - (i) a time, ~20:2x ET;
  - (ii) a quotation of the boot report, which is not checkable in git (UNKNOWN);
  - (iii) a **second factual claim: "Verita (Tricolor) … block[s] this computer."** The same file still tells WINTERKORN to use Verita, inside one read, at **L30** (STANDING MONITORS: *"Verita works by POST: `/document/list/6384` …"*) and **L170** (Standing context: *"Verita works by POST (…). Halt-on-ambiguity only if that and the secondary mirrors both fail."*). The block notice is at L438, byte 88,598, past a single read. So the instruction to use Verita, inside one read, conflicts with the block notice beyond it, and the next WINTERKORN run (due at the first OTTO session on or after 12/04) sees only the instruction. The root blocked-site rule still applies on contact, so this is wasted effort, not evasion. Proposed: OTTO adds a dated "Verita blocked from this box 12/01 (root blocked-site rule: do not retry or work around; use secondary mirrors)" line next to L30 and L170, and trims the L438 addition to the disposition alone.
- **Open instructions to act still past byte 54,250** (from a scan of every line at or past offset 54,250 for decide / call / ask / flag / propose / escalate / route / tell / fix, read by hand; incidental matches dropped). All sit in PENDING blocks addressed to OTTO:

| Line | Byte | Block | Open action |
|---|---|---|---|
| L302 | 57,225 | 11/05 Rule 2004 campaign | "Whether 'was one of Tricolor's lenders' meets 'financed … via' is OTTO's call", which also bears on the 10/28 Note's "no new party named" sentence |
| L311 | 61,440 | 11/05 First Brands criminal | "**OTTO decides:** whether 'new investigative fronts' or the 2/9 trial risk warrants a WALTER signal …, and what STATUS says about 2/9" |
| L317 | 63,253 | 11/05 First Brands Ch.7 | new bank name: "I have not proposed it; OTTO's call, REGINALD's sizing" |
| L336–347 | 66,744–68,680 | 11/05 BASELINE AUDIT delta | propose-only rows awaiting OTTO accept or decline |
| L349–353 | 68,858+ | 11/05 SPEC ERRATA (ESCALATION-LOG) | "the spec is OTTO's to fix": the CourtListener SEARCH-first wording (L350) and the Verita host path, i.e. use `https://veritaglobal.net/tricolor/document/list/6384` and confirm `Court Docket:` blocks before banking a zero (L351) |
| L358 | 70,513 | 11/12 HELD-ROW FACTS | the row's what_to_check still names the search API: "(OTTO's row, OTTO's edit)" |
| L381–382 | 75,720 | 11/12 TOOLING (ESCALATION-LOG) | `COURTLISTENER_TOKEN` must be in the spawning shell "if OTTO wants search in WINTERKORN runs" |
| L386 | 77,106 | 11/19 Chu D&O tower | "whether that matters is OTTO's call" |
| L411 | 82,695 | 11/27 Tricolor global mediation | OTTO-33 "publicly implicated" / OTTO-31 Wilmington leg: "OTTO's call" |
| L413 | 83,540 | 11/27 Tricolor global mediation | "**Proposed row (propose-only):** 2027-01-31 … Proceeds Bar Date; decline if routine" |
| L424 | 86,355 | 11/27 CRMT ABS / SCOPE (ESCALATION-LOG) | "~12/29 CRMT sale-order deadline … add it if OTTO wants" |
| L425 | 86,979 | 11/27 CRMT ABS / SCOPE | "A paid route (PACER) is ask-first. Next free try: a CourtListener docket id surfacing in a feed, press or BROCK packet" |

  No other "tell Will" item remains open past 54,250 B; L438 is the one now marked done. L351, the Verita host-path erratum, bears directly on N2.
- Proposed: the PENDING disposition pass the commit already owes before the 12/04 run, unchanged. Until then, the Verita conflict (N2) is the item to fix first.

### Re-check summary
- B1 FIXED. B2 FIXED (pointer). B3 NOT FIXED (the template part and the tell-Will part are done; the file is still read past one read, with the 12 open items above).
- New blocking: **N1**, the B2 pointer extends "no suppression reference" from ECF 195 (the only PDF read) to 194–198. **N2**, the B3 disposition adds a Verita-blocked claim at byte 88,598 that conflicts with the "Verita works by POST" instructions at L30 and L170, which sit inside one read.
- New minor: the B2 commit message names the wrong blocks; ECF 198's "opposition" lost its object; blank-line and Markdown nesting are cosmetic after the template move.

## Final re-check of N1 and N2 (third and last read of this episode; two diffs, `git show` only)

Scope check: 46f1cc727c and 45d838e210 each touch only `AGENTS/OTTO/docket/WINTERKORN_MEMORY.md`. They are the only two commits on that file after a414f3864d (`git log a414f3864d..45d838e210 -- <path>`).

### N1, 46f1cc727c: FIXED (VERIFIED), one minor
- One line changed: `cons.py` shows 1 lost and 1 added, out of 327 non-blank lines on each side. The new L358 text: *"Pretrial papers 194–198 (11/09–11/10): detail in `research/2026-11-12_wake/READOUT.md` §3 (194 proposed voir dire; 195 letter on the government's voir dire, RECAP PDF read, no suppression reference; 196 request to charge; 197 opposition to proposed jury instructions; 198 defence motion in limine and opposition to the government's (ECF 184); the PDFs of 194, 196, 197 and 198 were not read)."*
- Each ECF item against readout §3 (L34), which says: *"ECF 194 proposed voir dire, 195 letter on the government's voir dire (RECAP PDF read, no suppression reference), 196 request to charge, 197 opposition to proposed jury instructions, 198 defence motion in limine and opposition to the government's (ECF 184)."*

| ECF | Pointer says | Readout says | Supported? |
|---|---|---|---|
| 194 | proposed voir dire | proposed voir dire | yes, verbatim |
| 195 | letter on the government's voir dire, RECAP PDF read, no suppression reference | the same, in parentheses | yes, verbatim |
| 196 | request to charge | request to charge | yes, verbatim |
| 197 | opposition to proposed jury instructions | the same | yes, verbatim |
| 198 | defence motion in limine and opposition to the government's (ECF 184) | the same | yes, restored verbatim |

- **Minor:** "the PDFs of 194, 196, 197 and 198 were not read" is not stated in the readout. The readout records a PDF read only for 195 and says nothing either way about the others. The `raw/` directory holds feeds and FTS JSON but no PDFs, not even 195's, so it cannot settle the question either. The statement is a reasonable inference, but it is phrased as a fact. More exact wording: "the readout records no PDF read for 194, 196, 197 or 198."

### N2, 45d838e210: NOT FIXED (VERIFIED)
- **Differing lines** (`cons.py`: 3 lost, 3 added; nothing else changed), verbatim:
```
-- **Tricolor Ch.7 docket (Verita; Judge Michelle V. Larson, N.D. Tex.; Ch.7 trustee Anne Elizabeth Burns)**. *(This line said "Judge Burns" until 10/14; Burns is the trustee. The spec still says it; escalated.)* **Verita works by POST**: `/document/list/6384`, form fields `DocketNumber`, `StartDate`/`EndDate` (mm/dd/yyyy), `DocumentName` (keywords joined by "or"), `PageSize`=2000, `CurrentPage`=1; parse the `Document Name:` / `Date Filed:` blocks. **TLS (10/14):** this box's system bundle no longer contains the G2 intermediate (curl `ssl_verify_result`=20). Fetch `http://certificates.godaddy.com/repository/gdig2.crt` (DER), convert it with `openssl x509 -inform DER`, `cat` it onto `/etc/ssl/certs/ca-certificates.crt` in the scratchpad, and pass `--cacert` (verify result 0). **Never `-k`.** §341 continued to **2026-11-11 10:00 AM CT**, re-verified 10/14 (the 6/2 notice is still the latest). The trustee projects the Final Report for 9/30/2030 (Dkt 1113). **New thread:** the trustee's Rule 2004 examination of BlackRock / the Senior Preferred Members (Dkt 1298, GRANTED 9/1), with the confer deadline 10/16 as a TSV row. Watch for an agreed order or competing orders.
+- **Tricolor Ch.7 docket (Verita; Judge Michelle V. Larson, N.D. Tex.; Ch.7 trustee Anne Elizabeth Burns)**. *(This line said "Judge Burns" until 10/14; Burns is the trustee. The spec still says it; escalated.)* **⛔ CURRENT (OTTO 2026-12-01, s052): Verita returns HTTP 403, a Cloudflare block, to OTTO's automated client since 2026-12-01 (ML-OTTO-408; seen by OTTO's s051 session, machine not recorded; not re-tried tonight). Root rule: do not retry, change the client or work around it. Will reads the docket by hand from his own browser (WQ-801 A; full list export 12/01 in `research/2026-12-01_sweep/manual/`). The recipe below is history, as it worked through 11/27.** **Verita works by POST**: `/document/list/6384`, form fields `DocketNumber`, `StartDate`/`EndDate` (mm/dd/yyyy), `DocumentName` (keywords joined by "or"), `PageSize`=2000, `CurrentPage`=1; parse the `Document Name:` / `Date Filed:` blocks. **TLS (10/14):** this box's system bundle no longer contains the G2 intermediate (curl `ssl_verify_result`=20). Fetch `http://certificates.godaddy.com/repository/gdig2.crt` (DER), convert it with `openssl x509 -inform DER`, `cat` it onto `/etc/ssl/certs/ca-certificates.crt` in the scratchpad, and pass `--cacert` (verify result 0). **Never `-k`.** §341 continued to **2026-11-11 10:00 AM CT**, re-verified 10/14 (the 6/2 notice is still the latest). The trustee projects the Final Report for 9/30/2030 (Dkt 1113). **New thread:** the trustee's Rule 2004 examination of BlackRock / the Senior Preferred Members (Dkt 1298, GRANTED 9/1), with the confer deadline 10/16 as a TSV row. Watch for an agreed order or competing orders.
-- **Verita works by POST** (`/document/list/6384`, Go Daddy G2 intermediate). Halt-on-ambiguity only if that and the secondary mirrors both fail.
+- **Verita: BLOCKED to OTTO's automated client since 2026-12-01 (HTTP 403, Cloudflare; ML-OTTO-408); do not retry or work around it.** Docket entries now come from Will's hand export (WQ-801 A); list what PDFs OTTO needs and OTTO asks Will. History: it worked by POST (`/document/list/6384`, Go Daddy G2 intermediate) through 11/27. Halt-on-ambiguity only if the hand export and the secondary mirrors both fail.
-- omniagentsolutions.com/ACM: 403 to OTTO 11/27; per the root blocked-site rule, not retried and not worked around. Will should be told by OTTO (the rule says "tell Will"). ✅ **OTTO 2026-12-01 (s052): done, Will told in OTTO's boot report 12/01 ~20:2x ET** ("Blocked sites: Verita (Tricolor) and the Car-Mart claims agent both block this computer"); nothing left for WINTERKORN to act on.
+- omniagentsolutions.com/ACM: 403 to OTTO 11/27; per the root blocked-site rule, not retried and not worked around. Will should be told by OTTO (the rule says "tell Will"). ✅ **OTTO 2026-12-01 (s052): done. OTTO's boot report to Will on 12/01 (~20:2x ET) listed the Car-Mart claims agent as blocking automated access.** Nothing left for WINTERKORN to act on.
```
- **Both target lines are inside the first 32,550 B.** The L30 per-case dockets line (STANDING MONITORS) starts at byte **8,032**, and the CURRENT notice is near its start. The L170 standing-context line (NEXT RUN HINTS) starts at byte **31,774**.
- **Sourcing.** ML-OTTO-408 (`workbook/ML.tsv` at 45d838e210) reads: *"Verita claims-agent docket BLOCKED to this box: POST /tricolor/document/list/6384 (11/26-12/01, TLS verified) returned HTTP 403, Cloudflare 'Sorry, you have been blocked' … Stopped per root rule; no workaround; Will told."* That supports the 403, the Cloudflare block and the 12/01 date. `research/2026-12-01_sweep/manual/` exists (CourtDocs1.xlsx, README.md). I did not read the text of the WQ-801 A ruling: it was SEARCH-NOT-FOUND in WILL_QUEUE.md and WQ_LEDGER.tsv, and is cited in STATUS (UNKNOWN).
- **Machine scope: not overclaimed (VERIFIED).** L30 says *"seen by OTTO's s051 session, machine not recorded"*, and L170 says *"OTTO's automated client"*. Neither line says laptop or desktop. The only "this box" left on these lines is inside the historical TLS recipe.
- **BLOCKING: other lines in the first 54,250 B still tell WINTERKORN to use Verita by automated POST.** Both are "read this first" overlays at the top of STANDING MONITORS, ahead of the new notice at L30:
  - **L18 (byte 1,601)**, `WINTERKORN 2026-10-28 run, read this first.`: *"(2) Verita POST works again 10/28 (TLS verify 0 with the G2-augmented bundle). One 403 came on a quick second POST and cleared on retry, so space the calls."* This is advice to retry after a 403, which the root blocked-site rule forbids.
  - **L20 (byte 2,530)**, `WINTERKORN 2026-11-05 run, read this first.`: *"(1) Verita: POST to `https://veritaglobal.net/tricolor/document/list/6384` (no `www` …). Documents download at `/tricolor/document/<id>` … no 403 tonight with 2–4 s spacing."*

  Proposed: prefix each "(Verita)" clause with "history through 11/27; BLOCKED since 12/01, see the per-case dockets line", or move these two overlays to the archive, since both are dated run notes.
- Other lines in the first 54,250 B that imply Verita access, all minor:
  - **L24 (byte 4,829)**, the 11/19 overlay: *"…the chain must verify to the system root … before trusting a Verita read."* This is a recipe step and does not tell anyone to fetch.
  - **L11 (byte 421)**, the 10/25 overlay: *"Verita recipe verified TLS then HTTP 403 on October25; a working recipe is not guaranteed present access."* This is consistent with the block.
  - **L160 (byte ≈28,9xx)**, the live 11/27 hints #2: sweep targets *"vehicle-sales deadline 11/30 (extension or end of sales; Holman's next application by 12/10)"* and *"order on Dkt 1510"*. These are Verita-docket items with no source named. L170 now says they come from Will's hand export, so this is resolvable.
  - **L243, L248, L257, L259 and L281** (LAST RUN and PENDING records): "Verita POST ×1", "[CONF Verita Dkt …]". These are dated past-tense records and do not instruct.
- **The retained recipe is labelled, but its lead phrase is still present tense (minor).** L30 reads *"The recipe below is history, as it worked through 11/27."* and is followed directly by the unchanged bold **"Verita works by POST"**:. A reader skimming the bold text gets "works". Proposed: "Verita worked by POST (through 11/27)".
- **L170 changes a rule, not only a label (minor).** The halt condition went from *"only if that [POST] and the secondary mirrors both fail"* to *"only if the hand export and the secondary mirrors both fail"*. A new instruction, *"list what PDFs OTTO needs and OTTO asks Will"*, was also added; it is not grammatical and does not say who lists. Both follow from the block, but they go beyond "lead with the current fact" and should be named as owner rule edits in the commit, not as wording.
- **Disposition line (VERIFIED, minor).** It is trimmed as asked: *"OTTO's boot report to Will on 12/01 (~20:2x ET) listed the Car-Mart claims agent as blocking automated access."* The Verita claim is gone from it. It still carries the unverifiable time (~20:2x ET).

### Final re-check summary
- N1 FIXED. N2 NOT FIXED: the two target lines are correct and inside 32,550 B, but the overlays at L18 and L20, also inside 32,550 B, still tell WINTERKORN to POST to Verita, and L18 advises retrying after a 403.
- Blocking: 1 (L18 and L20, above).
- Minor: the N1 "were not read" wording is an inference; the bold "Verita works by POST" lead is still present tense; L170 changes the halt rule and adds an unclear PDF-ask instruction without saying so; the disposition keeps an unverifiable time; L24 and L160 imply Verita reads.
- This was the third read of the episode. Under the read budget, any fix to L18 and L20 is a fix after the final read, so it stays unreviewed unless Will names a further read.
