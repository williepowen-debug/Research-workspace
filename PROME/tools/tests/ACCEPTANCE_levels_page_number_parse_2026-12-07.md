# ACCEPTANCE — levels_page.py: a price followed by sentence punctuation in a desk's free-text cell

**Written 2026-12-07 18:35 ET (`date`), BEFORE the edit, by PROME session 36de6670 (desktop).** Finding: PROME's own rebuild of 18:34 ET 12/07 on QUBE's commit 7695c7436d stopped with `ValueError: could not convert string to float: '652.06.'` at the gap parse in `build_levels`. Nothing was written and nothing was published by that run; the page published 18:31 ET stands.
**reads: 1** (one result read, 2026-12-07, a read-only Opus reader, covering both defects; no plan read: a tool repair, not a canon edit).

## The defect, in its own terms
`build_levels` reads a gap's or zone's range from the ledger row's Notes cell with the number pattern `[\d.]+`, which takes any run of digits and dots. QUBE's new row CM-QUB-017 writes `gap 648.66-652.06. Selection rule ...`: the sentence's full stop is taken as part of the number, and `float` refuses it. The same pattern reads the prices in the Anchors cell (`YYYY-MM-DD@price`). The ledger is append-only and the desk's prose is the desk's; the reader has to take a price that is followed by punctuation.

## The contract chosen
In the two free-text reads (Anchors and Notes) a price is digits, optionally followed by one dot and digits. Punctuation after it is not part of it.

## Acceptance conditions
1. QUBE's ledger as committed at 7695c7436d builds: CM-QUB-017 is drawn at 648.66 to 652.06.
2. Every marking drawn before this edit keeps the same level, lo and hi: the KRE levels file is byte-identical to the 18:30 ET build, and each QQQ row that existed in that build keeps its id, level, lo and hi.
3. A range followed by a full stop, a comma, a semicolon or a closing parenthesis reads as the two prices; whole-number prices read; an anchor price followed by a full stop reads.
4. A gap or zone whose Notes cell carries no range still falls back to the lowest and highest anchor price, as before.
5. `--selftest` carries conditions 3 and 4 on fixed text and exits 0.

## Neighbours considered
- **Ordinary:** condition 2.
- **Overlap:** CM-QUB-017 overlaps CM-QUB-010 (648.66 to 653.39 together). The build must place them in one area; the count of places is read from the build's own line and reported, not asserted here.
- **Wrong owner:** N/A for this edit. Other desks' lines are read from their structured tables by a whole-cell match (`re.fullmatch`), a different read that is not changed; see Not covered.
- **Missing information:** condition 4.
- **Concurrent activity:** N/A. One read of each committed file, no write to a desk's file.

## Not covered
- The two whole-cell matches for REGINALD's and HENRY's threshold cells keep `[\d.]+`. A malformed cell such as `6.5.0` would stop the build with an error, loudly, before anything is written; it would not publish a wrong level. Not changed, so that a cell such as `65.` is not newly dropped without a message.
- Prices written with a thousands comma. Neither fund trades there.
- What the page says about CM-QUB-015, 016 and 017 (states and wording): read at the build's output and reported to Will; the gradings are QUBE's.

## Second defect, found by the first build that passed (written 2026-12-07 18:36 ET (`date`), BEFORE its edit)
`base_state` treats any Status cell that contains the word "hindsight" as a marking drawn on past prices. QUBE's CM-QUB-017 says `OPEN (drawn the day it formed; not hindsight)`, and the build printed "Not yet tested (drawn 2026-12-07 on past prices)" for it and counted it in the track line among markings "drawn on past prices". The page would say the opposite of what the desk wrote. A different defect from the number read, in the same file; the one result read covers both.

**Contract chosen:** a Status that says "not hindsight" is not a hindsight marking. It takes the state the function already gives an OPEN marking that is neither tracked nor hindsight: "Open", counted by the track line as "open". No new state wording is designed here.

6. `OPEN (drawn the day it formed; not hindsight)` returns "Open"; the track line of a set that holds one such marking says "1 open" and does not count it as drawn on past prices.
7. Every Status wording in use before 12/07 returns what it returned: the two "tracked level" wordings give "Recomputed each session", the "hindsight: drawn ... on past anchors" wording gives "Not yet tested (drawn <date> on past prices)". The KRE levels file stays byte-identical to the 18:30 ET build; in the QQQ file only CM-QUB-011 (regraded by QUBE's CM-QUB-015) and CM-QUB-010 (QUBE's note CM-QUB-016 in front of its text) differ from that build among the thirteen older rows, and neither in level, lo or hi.
8. `--selftest` carries condition 6 and the three older wordings on fixed text and exits 0.

Neighbours for this one: ordinary, condition 7; overlap, a Status with both phrases ("hindsight ... not hindsight") is read as not hindsight, the desk's explicit denial wins; wrong owner, N/A (other desks' lines never pass through `base_state`); missing information, an empty Status returns an empty state as before; concurrent activity, N/A.

## Completion note
Written 2026-12-07 18:39 ET (`date`).

- **IMPLEMENTED:** `NUM`, `anchor_points` and `note_range` in `PROME/tools/levels_page.py`, used by `build_levels` for the Anchors and Notes cells; one changed condition in `base_state`; two new groups of fixed cases in `--selftest` ("number parse", "open state").
- **TESTED (author):** `--selftest` exits 0 with both new groups ok; the build on QUBE's 7695c7436d completes; the KRE levels file is byte-identical to the 18:30 ET build; among the thirteen older QQQ rows only CM-QUB-011 (state and text, QUBE's regrade) and CM-QUB-010 (text and area, QUBE's note and the new overlapping gap) differ, neither in level, lo or hi.
- **INDEPENDENTLY VERIFIED, conditions 1 to 8:** the reader imported the functions without running a build, compared old code (from `git show HEAD:`) with new on all 21 drawable rows and all 28 Status cells of both ledgers (one difference each, CM-QUB-017, as intended), ran its own counterexamples, and checked each condition at the built files. Verdict CLEAN WITH RESIDUE, 0 blocking, 3 minor. Its scripts were in the session scratchpad, not kept.
- **STILL UNRESOLVED:** the residue below. Nobody has opened the published page since the second republish (datasets read back only).

## Declared residue (2026-12-07 18:39 ET; the reader's minor findings, none fixed: a fix after the last read would be unreviewed)

1. The denial is read only as lower-case "not hindsight" with one space. "Not hindsight", "no hindsight", "non-hindsight", "not-hindsight" still read as a hindsight marking, the opposite of what the desk wrote. No live row uses these forms. Until fixed, the builder of the day reads each new OPEN row's state on the build output by eye (carried on the next rebuild's DOCKET row).
2. The denial is matched anywhere in the cell: "hindsight, but not hindsight-biased" now reads "Open". This is the contract chosen above (the desk's explicit denial wins). No live row.
3. A malformed number in a Notes range ("648..66-652.06", "648.-652.06", ".66-652.06") used to stop the build or read oddly; it now finds no range and quietly uses the lowest and highest anchor price. Today every live gap and zone has the same written and anchor range. A future typo whose written range differs from its anchors would show the anchor range with no message.
4. Unchanged by this repair and seen by the reader: a price glued to a following date with no separator is misread; an earlier "gap 1-2" elsewhere in a note wins over the real range; "Gap" with a capital, an en dash or the word "to" fall back to the anchors; thousands commas are misread.
