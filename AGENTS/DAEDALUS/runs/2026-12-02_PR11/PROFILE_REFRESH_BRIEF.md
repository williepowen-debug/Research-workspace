# Profile whole-refresh — drafter brief (Production Review 11, 2026-12-02)

You draft a WHOLE refresh of one desk profile for DAEDALUS, the fleet's architect. A profile is DAEDALUS's durable understanding of a desk: where its files are, how it expresses each design dimension in its own words, and what must not be broken. Section tasks read the profile, not the raw desk, so a wrong line in it misleads later work. The current profile body is months old and has known wrong statements.

## Rules

1. **Read-only**, except two files you write: the draft `AGENTS/DAEDALUS/profiles/_drafts/<DESK>_2026-12-02.md` and its evidence file `AGENTS/DAEDALUS/profiles/_drafts/<DESK>_2026-12-02.evidence.tsv`. Edit nothing else. Run no repository scripts or tests. Make no commits.
2. **Read the desk at the pinned cutoff `46bee4f26c`**, never the working tree (desks are live): `git show 46bee4f26c:<path>`, `git ls-tree -r -l 46bee4f26c AGENTS/<DESK>/`, `git log 46bee4f26c -- <path>`. Run every git command from the repository root (`cd /home/willi/Research-workspace` in each command). PROME's directory is `PROME/`, not `AGENTS/PROME/`.
3. **Read whole:** the desk's `CLAUDE.md` and `STATUS.md`. **Read by head and structure:** every other file a boot or closeout step names, each falsification surface (exit protocol, kill tree, kill memo, thesis file, changelog), the predictions ledger (header, counts by state, open rows), thresholds, the trade surface, and the desk's own check scripts (docstring and the checks they run). **List, do not read:** archives, processed inboxes, raw sources. Give the tracked file count and bytes per top-level folder.
4. **Inputs to read first:** the template `AGENTS/DAEDALUS/profiles/_TEMPLATE.md`; the current profile `AGENTS/DAEDALUS/profiles/<DESK>.md` (working tree; treat every statement in it as a claim to re-check, not as fact); the desk's section in the Production Review 11 reader report (`grep -l "^## <DESK> " AGENTS/DAEDALUS/runs/2026-12-02_PR11/reader_*.md`), which names the three statements most wrong today; the desk's row in `AGENTS/DAEDALUS/FLEET_MAP.tsv` (`grep -P '^<DESK>\t'`).
5. **Every factual statement about the desk carries evidence**: a path and line at the cutoff, or a commit. Sizes are measured (`git cat-file -s 46bee4f26c:<path>`), never copied from the old profile.
6. **Write what is true now. Do not narrate history.** A reader of the new profile needs the current anatomy, not the story of what changed. One line of "changed since the prior body" per section at most.
7. **Size: at most 16,000 bytes.** Tables over prose. Normal spaced words; never glue words together to save bytes.
8. **Time: stop at about 20 minutes.** If you run out, write what you have and list what you did not reach in section 7.

## The draft file

Follow the template's section order: 1 Identity · 2 File anatomy · 3 Per-dimension local representation · 3b Invalidation-surface inventory · 4 Deviations from standard · 5 Load-bearing context / DO NOT TOUCH · 6 Maturity snapshot · 7 Open questions / comprehension gaps. Start the file with exactly these header lines (fill the brackets):

```
# Agent Profile — <DESK>

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** [files read whole · files read by head · what was only listed]
**Staleness:** refresh when ANY fires — [2 to 4 triggers] · day clock: 60 days.
*Machine-evaluable:* `[one shell line that prints each trigger's current value]`
```

Staleness triggers must be **structural**, the kind that fire a few times a year: a named file appearing, disappearing or being bannered; the set of boot reads changing (name the set, not a count); the charter's section list changing; a class or ladder leg changing. Do **not** key a trigger on a score, a prediction count, a byte size or a version number that moves every few weeks: the old profiles did, and those triggers fired constantly and were ignored.

Section notes:
- **Section 3b** lists exactly the surfaces the falsification scanner should read for this desk: file, what it kills or flips, where its in-content date stamp is (quote the stamp line), and how a fired state is written. A Utility or Meta desk with no falsification surface says so explicitly.
- **Section 5** is the list a maintainer most needs. Keep an item from the old profile only if you verified it is still true at the cutoff; say which old items are dead.
- **Section 6** does not grade. It names, per ladder leg, which file and lines a grader reads. The grade lives in `FLEET_MAP.tsv`.
- **Section 7** says plainly what you could not verify or did not read.

## The evidence file

Tab-separated, one row per checkable claim, at least 25 rows, header line `section	claim	path	line	quote`. `path` is repository-relative; `line` is the line number at the cutoff; `quote` is 15 to 80 characters copied **verbatim** from that line (no tabs). DAEDALUS runs a script that opens each path at the cutoff and looks for the quote within two lines of the number: a row that fails is treated as an invented citation. For a size claim use `quote` = `BYTES=<n>` and `line` = 0.

## Your reply

When done, reply in at most 150 words: the draft's size, the three most important things that changed from the old profile, and what you did not reach.
