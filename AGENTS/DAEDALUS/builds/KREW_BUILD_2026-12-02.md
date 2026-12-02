# KREW — build record

**Written:** 2026-12-02 13:24 ET (`date`), DAEDALUS session daedalus-20 (desktop). **Job 1 Build.**
**Authority:** Will, WILL_QUEUE 813 RULED A, DAEDALUS's window 2026-12-02 13:16 ET, verbatim "1. A, 2. KREW, 3. COpy it over for now". Proposal, Amendments 1, 1a, 2 and § RULING: `builds/KRE_RESEARCH_DESK_BUILD_PROPOSAL_2026-12-02.md`.

## What was built

| Path | What | Size |
|---|---|---|
| `AGENTS/KREW/CLAUDE.md` | charter: boot card, three-layer table, contract, boot, the work (talking with Will, observation log, patterns forming, instrument view, brief, calls, consulting, collection rules), boundaries, closeout, read caps | 11,890 B |
| `AGENTS/KREW/STATUS.md` | FIRST LIVE SESSION: UNSPENT; current judgment NONE YET; two open asks | 1,759 B |
| `AGENTS/KREW/FIRST_SESSION.md` | 8 items for the first session | 2,020 B |
| `AGENTS/KREW/INSTRUMENT_VIEW.md`, `REGINALD_BRIEF.md` | State: NONE YET | 524 B, 425 B |
| `AGENTS/KREW/workbook/OBSERVATIONS.tsv`, `PREDICTIONS.tsv` | headers only, empty by design (a seeded call would be the builder's forecast under the desk's name) | 9 and 11 columns |
| `AGENTS/KREW/registry/corrections_receipts.tsv`, `inbox/PROTOCOL.md`, `outbox/README.md` | plumbing | |
| `AGENTS/KREW/collection/` | COPY of `AGENTS/REGINALD/research/KRE/` at its last commit 1571d2c4b6 | 305 files, 60,615,855 B at copy |
| `scripts/agents.json` | launcher entry KREW, group "Banks & credit" | 51 to 52 entries |

**Not built, by design (PAT-048, launch instrument-light):** no fetcher, no boot script, no KB or VX workbook, no convergence matrix, no thresholds registry, no TRADE file, no news collector. The charter says when to propose a script (the same manual step done three times).

**REGINALD's files: 0 edited.** The source folder is untouched.

## Checks run (2026-12-02, 13:18 to 13:2x ET)

| Check | Result |
|---|---|
| Copy integrity: sha256 of all 305 tracked source files against the copy | IDENTICAL, 305 of 305, before the README banner was added (the README is the 1 file that now differs, by the banner and 4 re-pointed links) |
| README's 4 re-pointed links | all 4 resolve |
| `scripts/read_cap_check.py --agent KREW` | rc 0, STATUS 5% of budget. ADVISORY: no READS declaration yet, so this is "clean within what the scan found" |
| `scripts/ledger_staleness.py KREW` | rc 0, 2 ledgers ok |
| `scripts/tsv_append.py --check` on the 3 TSVs | OK, 0 data rows each |
| `FORGE/tools/market-data/fetch.py price KRE` from the root | works: 68.98 dollars, +0.13%, intraday quote, 2026-12-02 (a check that the command runs, not a figure to cite) |
| `scripts/corrections_boot_check.py KREW` | at build: UNKNOWN ("CANNOT-EVALUATE: unknown agent 'KREW'"). **Re-run 2026-12-02 13:29 ET after registration: rc 0, "0 unreceipted NAMED rows for KREW".** The charter says what rc 2 means |
| `scripts/tests/test_agents_launcher.py` (this one file) | 43 tests OK with the count at 52. The repository test suite was NOT run (desks are live) |
| Name collision, word search for KREW | 0 text hits (1 hit inside a binary PDF) |

## Independent read (one Sonnet reader, read-only, before commit)

11 findings; the reader's full text is in this session's transcript. Dispositions:

| # | Finding | Disposition |
|---|---|---|
| 1 | corrections check cannot evaluate KREW; the charter described rc 1 only | FIXED in charter (rc 2 = UNKNOWN, report to PROME); root cause clears at registration |
| 2 | this build record did not exist yet | FIXED (this file) |
| 3 | KREW not on the roster, index, route map or docket | DONE by PROME except the route map (DOCKET line 1384) |
| 4 | no READS declaration; rc 0 could be read as clean | FIXED in charter (say so beside the result); declaration is FIRST_SESSION item 5 |
| 5 | REGINALD citation named lines that carry the level but not the ID `REG-T-01` | FIXED: cites `registry/THRESHOLDS.tsv` for the ID and the three lines for the level |
| 6 | HENRY `:190` is the gamma-source bullet, not "dealer positioning" | FIXED: `:4` (role) and `:197` (H4) |
| 7 | TERRY § HARD BOUNDARIES 3 says "no thesis ownership", not "owns every construction" | FIXED: cites root `CLAUDE.md` and `AGENTS.md` § Cross-chain roles for construction, and says TERRY's acceptance is asked, not given |
| 8 | the disagreement rule binds two desks that have not accepted; "levels" could read as thresholds | FIXED: basis named (Will's ruling, Amendment 1a), acceptance stated as pending, a decline goes to Will; levels marked descriptive |
| 9 | "changes in substance" untested; how to tell a desk is live | FIXED: four named changes; pointer to `MESSAGING/CROSS_SESSION_MESSAGING.md`. Who commits the scaffold and the asks: DAEDALUS, this session |
| 10 | no field for where Will's files arrive; `processed/` and `archive/` do not exist | FIXED: a named line in the collection rules; "create at first use" |
| 11 | "last 30 rows" ambiguous | FIXED: "data rows" |

The fixes were not re-read by a second reader (one follow-up read bounded to the fix diff is the rule if Will or PROME wants it).

## Registration (checklist `builds/REGISTRATION_CHECKLIST.md`)

| # | Surface | Owner | State |
|---|---|---|---|
| 1 | `PROME/ROSTER.md` TIER-2 row and cadence row | PROME | DONE d9b0299ba0 (verified at ROSTER lines 125 and 270) |
| 4, 6 | `AGENTS/_INDEX.md`, `AGENTS/_CREDIT.md` | PROME | DONE 11e6256214 (one KREW line in each, verified) |
| 5 | `AGENTS/_NETWORK.md` node and 2 edges | PROME, Will-gated, one batched edit | DONE d1f2dfaccf (PROME's two reads, 0 blocking; no Mermaid render was run by anyone) |
| 7 | WALTER routing | none proposed | NOT-APPLICABLE (KREW receives no signals at launch) |
| 8, 9 | `FLEET_MAP.tsv` row (Market, L0, M), history row, `FLEET_DIRECTORY.md` regen | DAEDALUS | DONE 2026-12-02 13:29 ET, after row 1 (PAT-047); directory line 58 |
| 10, 11, 13 | REGINALD and TERRY surfaces and handoffs | their owners | ASK sent to each `inbox/` |
| 12 | `scorecards/LEDGERS.tsv` row for KREW's ledger | DAEDALUS | DONE; `PROME/tools/forecast_report.py --no-history` ran rc 0 with the empty ledger registered |
| 12 | `scripts/agents.json` | DAEDALUS | DONE |
| 14 | seeding: unrepresentable shocks named (PAT-073) | DAEDALUS | DONE, charter § BOUNDARIES last paragraph |
| 15 | state tokens and STRICT text | DAEDALUS | DONE for ledger headers and packet ACTION lines |
| 16 | sub-agent layer | | NOT-APPLICABLE |
| | 30-day proof test docket row | PROME | DONE: DOCKET line 1385, dated 2027-01-04 |

## Honest ceiling

- **L0 at birth.** A charter and a copied collection; no judgment, no observation, no call, no consumer yet.
- **The desk's value is unproven** until Will or PROME opens it. The proof test names retirement as the outcome of zero sessions.
- **Two copies of the collection exist.** They agree today; they will not once KREW adds to its copy. REGINALD's pointer line is REGINALD's edit, asked, not made.
- **Three seams unverified:** LIQUID, BOND, VIOLET.
- **How Will's images reach the desk is unknown.**
- **Pattern memory depends on the observation log being written.** Nothing enforces it but the charter and the reader of the next session.

## Addendum — corrections after the build (2026-12-02 13:53 ET, `date`)

| What | Source | Where |
|---|---|---|
| Route map: KREW is on `AGENTS/_NETWORK.md` | PROME, d1f2dfaccf; DOCKET line 1384 RESOLVED | registration row 5 above is DONE |
| HENRY's scope lists KRE market levels (`AGENTS/HENRY/CLAUDE.md:125`); the build cited only `:4` and `:197` | found by DAEDALUS at the QUBE build | KREW charter § BOUNDARIES HENRY row; HENRY asked (one packet for both desks) |
| Five findings from QUBE's reader that applied to KREW too: boot step 6 must run from the repository root; a call's own resolution line is not a threshold; the WQ-601 unit 4 limit is quoted; the KRE call is the input to TERRY's card, not a decision over it; the desk runs no news watch | `builds/QUBE_BUILD_2026-12-02.md` § Independent read | KREW charter, same commit as this addendum |

Charter size after these: 12,759 B. Not re-read by a second reader.

**Seam re-check at closeout (the new step in `builds/REGISTRATION_CHECKLIST.md` row 10, applied to both desks 2026-12-02 15:2x ET):** word search for KRE across every desk charter: CARL, CORAL, GIBBS, HOMER, OZK, WAL (each points at REGINALD for KRE as a bank-stress indicator; unchanged, and KREW's charter now says it is not that source), plus REGINALD, HENRY and TERRY already handled. Word search for QQQ: HENRY, VULCAN, TERRY only, all handled. No new seam found. TERRY and HENRY answers and the route map: see `builds/QUBE_BUILD_2026-12-02.md` addenda.

