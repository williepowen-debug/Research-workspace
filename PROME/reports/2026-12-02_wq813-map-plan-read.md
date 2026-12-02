# WQ-813 blind PLAN read (read-only; sonnet COLDREADER)
Target: AGENTS/_NETWORK.md, last commit bfa1091d5d, 242 lines (wc -l), 0 CR (grep -c $'\r'), 0 uncommitted diff, ends "\n". 0 existing "KREW" in file.

| # | Claim -> artifact -> check -> result | Verdict |
|---|---|---|
| 1 | Anchor `        HOMER[HOMER<br/>Housing asset market]` once, line 33, 8-space indent -> `grep -n 'HOMER\[HOMER'` + `cat -A` -> one hit, line 33, 8 spaces, no trailing space/CR. Line 34 = `    end` (cat -A / sed), line 21 = `subgraph CREDIT[...]`. | ✅ |
| 2 | Anchor `    WAL -->\|single-name print / credit reads\| REGINALD` once, line 102, 4 spaces -> grep: sole hit line 102 (OZK line 101 differs). Line 103 is blank, then BROCK edges (104+). | ✅ |
| 3 | Mermaid validity: node form matches neighbours (`ID[ID<br/>text]`); inserted inside CREDIT subgraph before `end`; REGINALD (line 25) and TERRY (line 18) declared; labels letters+spaces only; edge form `A -->\|x\| B` same as neighbours; `grep linkStyle/classDef/class/click` = none, so no edge-order index. KREW id unique. Not rendered (no mmdc on box; node only) - validity is by form comparison. | ✅ (render NOT run) |
| 4 | Invariants: 242 -> 245 true on disk; REGINALD L25, TERRY L18 true; no edge into KREW true by construction; KRE-prefixed labels from packet. | ✅ |
| 5 | Chain summary: Credit row is line 220 (confirmed). Text: "LABOR -> CARL -> REGINALD -> HENRY/LIQUID, with CREED ... GIBBS supplies..." - no FLG/OZK/WAL single-name feeds, no FLG->TERRY. Claim holds. No other row names KREW/KRE. Line 5 Status, Ownership rules and the two-topologies note need no change. | ✅ |
| 6 | Pointers: KREW/CLAUDE.md L27 (PRODUCES INSTRUMENT_VIEW for TERRY, REGINALD_BRIEF for REGINALD) match; L28 CONSUMED BY Will/TERRY/REGINALD (brief only) match; L78 WALTER "not a signal recipient at launch" match; L80 "REGINALD and TERRY have each been asked to accept, partly accept or decline" match. _INDEX.md L62 KREW row present; _CREDIT.md L18 KREW row present. DAEDALUS packet ACTION 4 is at packet line 31 (not "ACTION 4" label on the same line: wording sits in item 4); node `KREW[KREW<br/>KRE instrument desk]`, `KREW -->\|KRE record brief\| REGINALD`, `KREW -->\|KRE instrument view\| TERRY` character-for-character equal to plan. DOCKET line 1384 quote "the Chain summary row that mirrors them, if one does" matches. | ✅ |
| 7 | Parsers of _NETWORK.md: grep of .py/.sh under scripts, AGENTS/DAEDALUS/scripts, PROME/tools, .claude: only PROME/tools/tests/test_spawn_list_desk_commit_attribution_L455.py:55, which only names the path as a fixture commit file. Other hits are historical JSON/TSV records, AGENTS/DEWEY/scripts/breach_notices.py and WALTER research finish_routing.py (not opened - one-off research scripts; reference by name). No Mermaid-parsing script found. | ✅ (breach_notices.py, finish_routing.py not opened) |
| 8 | Own check A: SURFACES.tsv row 24 records _NETWORK as "13,612 B ... last commit 2026-11-07 (b46830e89f)" - a self-describing figure that will be stale after the edit; and the plan's "last commit bfa1091d5d" differs from that row's b46830e89f (the later commit is the file's actual last commit on disk). Not a defect in the plan. | ⚠️ advisory |
| 9 | Own check B: plan says "Credit/..." lines "21 to 34" - true (subgraph L21, end L34). | ✅ |
| 10 | Own check C: git status on _NETWORK.md clean, so the exact-match edit will not collide with a dirty tree. Rosters/PROME/ROSTER.md L125 already has the KREW row. | ✅ |
| 11 | Plan line 5 says KREW has had no session / sent no file; not checked (outside the file scope). | not checked |

## Not checked
Real Mermaid render; whether the plan's "last commit bfa1091d5d" is the file's HEAD for other bytes; content of KREW's STATUS Open asks; the 6 other WALTER/DEWEY scripts that name the path.

## Verdict
No ❌. The edit as planned is anchored, valid and consistent. One ⚠️ (SURFACES.tsv byte/commit figures go stale after the edit; self-describing, not for this edit).
