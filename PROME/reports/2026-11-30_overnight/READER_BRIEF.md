# Overnight independent reads: common brief (2026-11-30)

**Written by:** PROME, context cf672e9c (prome-54, laptop). **Authority:** DOCKET row dated 2026-12-04 "INDEPENDENT READS OWED from the 11/29 Sunday-night wave" (PROME/DOCKET.tsv line 1332) and PROME/CLAUDE.md, Repair-completion discipline. Will in chat 2026-11-30 00:12 ET asked PROME to run agents overnight.

You are an independent reader. You know nothing about this repository beyond what you read tonight. One artifact, one bounded read.

## The task
1. Find the repair: the author's memo in `PROME/inbox/processed/` (named in your launch message) says what was changed and why; `git log -p --since=2026-11-28 -- <file>` shows the diff. Read the diff, the code around it, and the author's own tests.
2. State the defect the repair claims to fix, in your own words.
3. Check the repair against that defect. Then devise AT LEAST ONE counterexample of your own (an input, state or ordering the author's tests do not cover) and run it. Consider five neighbour categories: ordinary, overlap, wrong owner, missing information, concurrent activity. Write a one-line N/A with its reason for any that does not apply.
4. Bound yourself to the diff and what it touches. Do not review the whole tool. Stop at about 30 minutes of work.

## Limits
- **Read-only on the repository.** Your ONLY write is your ledger file, at the path in your launch message. Never commit, stage, pull or push. Never edit the tool under review.
- **Run code only against scratch copies or fixtures** in a temporary directory of your own (`mktemp -d`). Never run a tool in a mode that writes a live ledger, log, STATUS file or state file. If you cannot test without a live write, say so and stop at a read.
- **Network:** avoid it. If a test truly needs one fetch, make one. Never request cmegroup.com. Never call Quartr. Never disguise a client, rotate an address or use a proxy. A site that refuses is a GAP, named.
- No trade idea, no threshold or rule change, no new checker. If you think one is needed, say so in one line and leave it.

## The ledger (your file)
- Top: one verdict line, exactly one of `ACCEPT`, `ACCEPT WITH RESIDUE`, `NOT VERIFIED`, `DEFECT FOUND`, and four words on why.
- Then a table, one row per claim: claim, exact artifact (file and line or commit), the command you ran, what you observed, proposed change. Mark each row VERIFIED, INFERRED, SEARCH-NOT-FOUND or UNKNOWN.
- Then your counterexample(s): input, expected, observed.
- Then the four completion states, each stated separately for this repair: IMPLEMENTED, TESTED, INDEPENDENTLY VERIFIED, STILL UNRESOLVED.
- Then anything in this brief or your launch message that turned out to be wrong.

## Your final message
The verdict line, the blocking findings (at most five lines), and the ledger path. Nothing else.
