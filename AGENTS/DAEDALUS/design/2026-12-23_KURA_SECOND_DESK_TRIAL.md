# KURA at a second desk: the read-only trial (plan)

> **SUPERSEDED 2026-12-23 17:15 ET, before anything ran.** Will, verbatim: "Lets just do a full install honestly.  I dont want to wait for trials.  The trials will be as I go". KURA is installed at BOND (`AGENTS/BOND/workbook/KURA.md`, commit subject "BOND: install KURA workbook librarian"). The decision rule below no longer gates anything; its 4-confirmed and three-quarters bars stay as the yardstick for reading run 1.

**Written:** 2026-12-23 17:15 ET, DAEDALUS. **State when written:** PLAN; nothing has run and no desk's file has changed.
**Authority:** Will, DAEDALUS's chat, 2026-12-23 17:13 ET, verbatim: "yes lets spread KURA." DAEDALUS reads this as option A of the three-run report (the recommended one, put to him in that chat as "one read-only trial after SAM's 1/9 audit"). An install at a second desk is a separate step and waits for the trial result.

| Item | Plan |
|---|---|
| Desk | **BOND** (proposed). Largest table of the fleet (733 lines, 1,002,249 B). It has a Status column, so live rows can be separated, and its facts come mostly from official sources a reader can check |
| When | After SAM's audit due 2027-01-09, and not while BOND is live |
| Who | One Opus helper, launched by DAEDALUS. Read-only on BOND's directory; writes one report under `AGENTS/DAEDALUS/runs/` |
| Scope | Live rows only, in parts if they do not fit one read; coverage stated row by row, so a partial read is not reported as whole |
| Question | Which live rows are wrong, out of date, contradicted by another row, or corrected by a packet that never reached the table? Each claim needs the row, the exact text and a named source |
| Judge | BOND rules on every claim. DAEDALUS checks at least five claims at source, or all if fewer |

## Decision rule, written before the trial

| Result | Then |
|---|---|
| At least 4 live rows confirmed wrong, and at least three quarters of all claims confirmed | Propose a BOND version to Will |
| Fewer than 4 confirmed | Do not build; KURA stays at SAM |
| 4 or more confirmed, but under three quarters of claims | Do not build yet; the helper costs the desk too much checking |

The bar of 4 is what KURA's first full run found at SAM on 12/18 (4 rows of 209). It is a judgment, not a measured threshold.

## Known differences from SAM

- BOND's table is over three times SAM's 300,122 B. SAM's method of loading a shortened index each run does not scale unchanged.
- BOND's columns differ (13, against 9), so SAM's brief cannot be copied as it stands.
