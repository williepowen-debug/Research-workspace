0 ❌ · 4 ⚠️ (read-only review of uncommitted PROME/registry/READS.tsv; nothing edited)

## Findings (claim → artifact → command → observed → proposed change)

⚠️ F1. "transcribed VERBATIM … 18 READ rows" is not true of the file as edited.
- Artifact: PROME/registry/READS.tsv line 1131 (the new `# BRENT rows` comment line).
- Command: `grep -c '^READ	BRENT	' PROME/registry/READS.tsv` (= 20); python compare of BRENT's code block (18 rows) with registry rows (/tmp/.../q1.py).
- Observed: 20 BRENT READ rows; 4 path cells normalized (source rows 10, 13, 15, 17), row 10 split into 3. All other cols (kind, desk, mode, source_step, declared_by, date) identical to source; notes of unchanged rows identical, changed rows = source note + bracketed registrar note.
- Change: reword the comment to "18 declared rows, 20 registry rows; 4 path cells normalized (see each note)". Also the registrar notes say "For BRENT to correct" so the intent is disclosed in the rows themselves.

⚠️ F2. WALTER note omits that the attesting reader authored most of the 13 commits (self-review).
- Source: memo "Limits": "I read the 12/10 diffs listed above as their author on 12/10". Registry note keeps the x_bookmarks/walter_doctor limit but drops the author statement.
- Command: `git log --format='%h %an' b2f7e848b1..HEAD -- <charter + 26 BASIS paths>` (author field is the shared git user, so authorship rests on the commit subjects "WALTER: …": 10 of 13 subject-prefixed WALTER).
- Change: add one clause "WALTER authored 10 of the 13 and reviewed its own diffs" (anti-laundering, caveat survives). Not a false statement.

⚠️ F3. ZHAO item-4 note generalizes the source.
- Source says "today's own-directory launch took both as read under WQ-822 A. The 'spawned from PROME/' wording describes PROME spawns only." Registry note says "an own-directory launch takes this file as read under WQ-822 A" (standing present tense, not "today's"). The quoted phrase 'spawned from PROME/' IS in the source and in the READ rows' original text.
- Change: use "ZHAO's 12/10 own-directory launch took this file as read…" to match.

⚠️ F4. Side effects the registrar may not have expected (not transcription errors).
- ZHAO PREDICTIONS mode summary→scoped now makes reads_check print two ❓ RULE-8 QUESTION lines for it (78,106 B, 240% of budget) where it printed ℹ️ before; ZHAO's attestation stays dated 2026-12-08 though two BASIS rows dated 2026-12-10 were added (checker shows "basis 5 surface(s) · ATTESTED 2026-12-08", no stale flag, because the staleness test keys on commits to existing basis surfaces). Also the PREDICTIONS row's older note still says "transcribed to `summary`", now followed by the bracketed correction (both present, correction explicit).
- Change: none required; tell ZHAO the ❓ is an owner question and that a re-attestation would cover the new BASIS rows.

## Q1 — column match, all added/changed rows
- DAEDALUS: `awk` of source UPDATE row vs registry row → `ATTESTATION|DAEDALUS|AGENTS/DAEDALUS/CLAUDE.md|manifest-complete|DAEDALUS:runtime/SPAWN-0-9|DAEDALUS|2026-12-09` identical both sides. Python: source note appears verbatim, in full, after the bracketed prefix (suffix check printed the whole source note, nothing else appended). Cited files exist (processed packet 2026-12-09_from-DAEDALUS_reads-reattest-and-l1410-trigger.md; prior delta file). HEAD 3e5dc9ff52, base aaf4a3bd2e are real commits (`git cat-file -t` = commit).
- BRENT: 18 source rows vs 20 registry rows, columns 1,2,4,5,6,7 identical on all rows (python, "colsdiff []" for every row); notes of unchanged rows identical, changed rows start with the source note. Four normalized path cells: original text in each note matches the source cell EXACTLY (python `orig == source cell` True for rows 10 [3 notes], 13, 15, 17). New paths: monday_*.md → 31 files, friday_*.md → 33, eia_*.md → 33, scripts/boot.py → 1, inbox/*.md → 1, TRADE.md → 1 (`glob`). Source line count: nothing in BRENT's block dropped; nothing added. The comment line (1131) is the only non-declared addition besides the notes.
- ZHAO items 1–4: item 1 BASIS row identical (path AGENTS/ZHAO/scripts/catalyst_countdown.py, boot-defining, ZHAO:SPAWN-1b, ZHAO, 2026-12-10; note text identical to source with prefix); item 2 identical (scripts/brief_pin_check.py, ZHAO:CLOSEOUT-4); item 3 mode summary→scoped, other six columns unchanged; item 4 note appended to the CLAUDE.md and AGENTS/ZHAO/CLAUDE.md rows (cols 1–7 unchanged, date stays 2026-12-08). Both new BASIS paths exist (`ls`); boot.py lines 371–373 call catalyst_countdown.py as the note says. Item 5 (STATUS rotation) is not a READS row: correctly not transcribed.
- WALTER: cols 1–6 identical to the old row; date 2026-12-05 → 2026-12-11 per memo ACTION. Sources_step WALTER:0-9b kept.
- Not transcribed / not declared: none found beyond F2.

## Q2 — untouched rows
- `wc -l`: HEAD 1128 → 1151 (+23 = 28 added − 5 removed, matching `git diff --stat`: 28 insertions, 5 deletions).
- 5 removed lines = WALTER ATTESTATION, DAEDALUS ATTESTATION, ZHAO READ CLAUDE.md, ZHAO READ AGENTS/ZHAO/CLAUDE.md, ZHAO READ PREDICTIONS.tsv; each has a replacement line for the same desk+path (diff shown above in the run). `diff` of HEAD vs working file with those lines and the new rows filtered out → empty (rc 0): no other row changed or reordered.
- `awk -F'\t' '!/^#/ && NF!=8'` → no output (all data rows 8 fields); `grep -c $'\r'` = 0; `tail -c` ends in a single `\n` (no blank last line).

## Q3 — WALTER git log
- 26 BASIS paths from the edited file + AGENTS/WALTER/CLAUDE.md; `git log --format=%h b2f7e848b1..HEAD -- <those>` → 13 commits: 909bf3ef62 f107c8a8aa 27500232ab 25bdb59265 23045e39c2 50b359138b 790cc0481f 7189e3ce99 1e0284cbeb f252cfb8ec 2b117a1934 fa8538e1e3 5a4816dab2. Sorted note hashes (13) vs sorted log (13): the two printed lists are identical. (My `diff` one-liner errored on rev-parse; I compared the two printed lists directly.)

## Q4 — notes vs sources
- WALTER: all 13 hashes in the note appear in the memo's table; per-commit descriptions (WQ-859 A, WQ-860 B, WQ-884 A, WQ-849 C/D/E) match the memo and the commit subjects. Quoted sentence "No boot or closeout read was added, removed or changed mode since 12/05." is verbatim in the memo. Memo hash e1bd9e0149 is a real commit (WALTER → PROME, 2026-12-11 11:34 ET). I re-ran `python3 AGENTS/WALTER/tools/boot_basis_check.py` → "BOOT BASIS MATCH: 26 declared paths; execution not certified", matching the note ("on PROME's run"). Unverifiable by me: "11:35 ET, session prome-5b" (memo does say the window was opened by PROME prome-5b).
- DAEDALUS/ZHAO/BRENT notes: no wrong hash, date or file name found (see F1–F3 for wording).

## Q5 — reads_check
- BRENT: `manifest ⛔ NOT ATTESTED`; final line `❓ READS-CAP UNKNOWN [BRENT]: 14 cap-bearing row(s) checked … NOT attested`; 🟠 AGENTS/BRENT/STATUS.md 98% (rotate tier). No ❌. As the registrar expected.
- ZHAO: `manifest ATTESTED 2026-12-08 by ZHAO itself`; `⚠️ AGENTS/ZHAO/CLAUDE.md 32,796 B 101% of budget OVER BUDGET` and `🔴 FINDING: AGENTS/ZHAO/CLAUDE.md is 32,796 B — over budget on a whole read declared by ZHAO`. The over-budget charter is independent of this edit (the edit changed no path/size). Basis now 5 surfaces.
- WALTER: `manifest ATTESTED 2026-12-11 by WALTER itself`; 🟠 AGENTS/WALTER/CLAUDE.md 82% (rotate tier); no ❌/🔴. As expected.
- DAEDALUS: `⛔ ATTESTATION STALE (dated 2026-12-09)`; `⛔ STALE ATTESTATION: 'AGENTS/DAEDALUS/CLAUDE.md' was committed 2026-12-10, AFTER the attestation dated 2026-12-09`. Charter commit 6145c351da at 2026-12-10 18:23 -0500 (after the attestation). As expected.

## Q6 — my own checks
1. Duplicate (kind, desk, path, source_step) among READ/BASIS rows: `awk` count>1 → none. Same desk+path, different step: BRENT TRADE.md (BOOT-1 whole, BOOT-6c summary), ZHAO NEXUS_BRIEF/KB/PREDICTIONS/DOCKET (pre-existing pattern, accepted by checker).
2. Whitespace/column-structure check on every added row, cols 1–7 (`awk` leading/trailing space) → none; notes contain no stray tabs (NF=8 everywhere).
3. BRENT split width: the three data globs cover exactly the brace expansion {monday,friday,eia}_*.md (31+33+33 files); no wider. Caveat: the checker takes the LARGEST of all matching files, not the newest, so the "newest one only" qualifier lives only in the note (pre-existing semantics). BRENT's parenthetical "and the checks it runs over workbook/REGISTRY.tsv, …" now lives only in the note: those four ledgers are NOT rows, as BRENT's wording implied but did not declare as separate rows.
4. Replaced-line pairing and global order check (Q2) passed.
