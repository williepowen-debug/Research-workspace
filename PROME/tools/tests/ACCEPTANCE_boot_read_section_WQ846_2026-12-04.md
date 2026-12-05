# ACCEPTANCE: `PROME/tools/boot_read.py --section` (WILL_QUEUE 846 RULED A, Will 2026-12-04 21:05 ET)

Written 2026-12-04 21:06 ET (`date`) by PROME (context 579be1f8, laptop), BEFORE any edit to the tool. Ruling row: `PROME/WILL_QUEUE.md` § RECENTLY DONE, 846. The defect in its own terms: the reader can only page a document from its first character, so a session that needs one heading reads everything before it.

## Conditions
- **S1** `--section "<text>"` returns pages that start at the one Markdown heading whose title equals <text> (leading `#` marks and surrounding spaces ignored) and stop before the next heading of the same or a higher level, or at end of file. Sub-headings below it are inside the section.
- **S2** It refuses (rc 2, an `error` naming the count) when no heading matches and when more than one matches; it never guesses. A heading-shaped line inside a fenced code block is not a heading.
- **S3** A long section pages with the existing `--offset` / `--sha256` continuation; an offset outside the section is refused; `eof` is true only at the section's end.
- **S4** A section digest never continues a whole-document read and a whole-document digest never continues a section read: the two refuse each other. A changed source refuses the continuation.
- **S5** A section read can never be recorded as a completed read: `--section` with `--read-state`, `--context-id`, `--ack-read` or `--reuse` is refused, and every section page carries `"mandatory_read": false` and `"partial": true`.
- **S6** Without `--section` the tool's output is byte-identical to before for every existing option (whole-document reads, the orch view, read-state).
- **S7** `--section` with `--view orch-compact-v1` is refused.

## Neighbours
- **Ordinary:** one section of a real boot document, paged to its end (test).
- **Overlap:** duplicate titles refuse; nested sub-headings stay inside; a fenced `# comment` is ignored (tests).
- **Wrong owner:** the read receipt belongs to whole reads; S5 refuses to write one (test).
- **Missing information:** no match, empty text, a file with no headings: each refuses (tests).
- **Concurrent activity:** the file changes between two pages: the digest refuses the second (test).

reads: 2

## Reads and disposition (2026-12-04 21:10 ET, PROME context 579be1f8)
Read 1, independent (Sonnet), 40 sections of five real documents extracted by hand and compared, plus its own counterexamples: S1 to S7 hold; S5 has no bypass (the section branch runs before the read-state path and never imports it); whole-read output byte-identical to the prior version. TWO blocking defects, both fixed in one line (the heading pattern): a heading indented one to three spaces was not a boundary; a title ending in `#` lost it and could match the wrong heading. Two tests added (14 pass). Read 2, bounded to that fix, eleven counterexamples of its own and the heading lists of three real files unchanged: CLEAN. No edit after read 2. State: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED.

**Declared residue, not fixed:**
- A setext heading (a line underlined with `===` or `---`) is not a boundary; the repository's boot documents use `#` headings.
- A heading line that is only `#`, and a heading inside a blockquote, are not boundaries; `## ##` yields the title `##`.
- A closing code fence that carries an info string is treated as a closer; a form feed or U+2028 inside a line counts as a line break.
- A byte-order mark makes a first-line heading unmatchable (it refuses, it does not guess).
- `--context-id ""` with `--section` is not refused; nothing is written.
- Titles are matched exactly and case-sensitively: a near miss refuses and does not list the headings available.
- No runner or manual names `--section` yet; `PROME/BOOT.md` § Bounded reads is unchanged, so the option is for targeted reads only and every mandatory read stays whole.
