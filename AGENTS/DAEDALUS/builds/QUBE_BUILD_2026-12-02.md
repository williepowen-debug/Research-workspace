# QUBE — build record

**Written:** 2026-12-02 13:53 ET (`date`), DAEDALUS session daedalus-20 (desktop). **Job 1 Build.**
**Authority:** Will, DAEDALUS's window, 2026-12-02 (prompt-hook clock), verbatim, each the whole message: 13:45 ET "yes lets make a similar agent for QQQ.  Any suggestions for a name?" · 13:47 ET "QUBE, go ahead with your defaults". No WILL_QUEUE row existed; PROME has the record by packet. No separate proposal: the design is KREW's (`builds/KRE_RESEARCH_DESK_BUILD_PROPOSAL_2026-12-02.md`, Amendments 1, 1a, 2) plus the three defaults below.

## The three defaults Will approved (DAEDALUS's message of 13:46 ET, in summary)

| # | Default | How it is built |
|---|---|---|
| 1 | Starting material is a copy of TERRY's QQQ research and script; TERRY's playbook and day-trading rules stay with TERRY | 2 files copied byte-identical; 3 TERRY files named as not copied |
| 2 | No single research owner: consult HENRY, VULCAN, VIOLET, BOND, LIQUID and name whose read was used | charter § IDENTITY and § Instrument view; no brief file |
| 3 | Caveat told to Will: TERRY's 2026-08-04 note says his QQQ losses "are not coming from the analysis", so a view may not fix them alone | charter § Will's QQQ trades: no second record, no rule about how he trades, captures go to TERRY the same session |

## What was built

| Path | What | Size |
|---|---|---|
| `AGENTS/QUBE/CLAUDE.md` | charter, on KREW's structure | 14,018 B |
| `AGENTS/QUBE/STATUS.md`, `FIRST_SESSION.md` (9 items), `INSTRUMENT_VIEW.md` | FIRST LIVE SESSION: UNSPENT; judgment and view NONE YET | |
| `AGENTS/QUBE/workbook/OBSERVATIONS.tsv`, `PREDICTIONS.tsv` | headers only, empty by design | 9 and 11 columns |
| `AGENTS/QUBE/collection/README.md` | provenance, run commands from the copy | |
| `AGENTS/QUBE/collection/RESEARCH.md`, `collection/scripts/v_episodes.py` | COPY of `AGENTS/TERRY/qqq/RESEARCH.md` and `qqq/scripts/v_episodes.py` at TERRY's commit 79dcc7df44 | 6,956 B and 14,747 B |
| `scripts/agents.json` | launcher entry QUBE, group "Markets & liquidity" | 52 to 53 entries |

**Not built, by design:** no brief file, no fetcher, no boot script, no KB or VX workbook, no thresholds registry, no TRADE file, no news collector, no standing QQQ decomposition series. **TERRY's, HENRY's and VULCAN's files: 0 edited.**

## Checks run (2026-12-02, 13:50 to 14:0x ET)

| Check | Result |
|---|---|
| Copy integrity, sha256 | IDENTICAL, 2 of 2 (8363a6fb5b65f72a…, 266df10e534eefce…) |
| `v_episodes.py --selftest` run from the copy | SELFTEST PASS (the script finds the repository root by folder depth; the copy sits at the same depth). The full report was NOT run |
| `scripts/read_cap_check.py --agent QUBE` | rc 0; ADVISORY: no READS declaration yet |
| `scripts/ledger_staleness.py QUBE` | rc 0, 2 ledgers scanned |
| `scripts/tsv_append.py --check` on the 3 TSVs | OK, 0 data rows each |
| `FORGE/tools/market-data/fetch.py price QQQ` from the root | works: 667.91 dollars, -0.31%, intraday quote, 2026-12-02 (a check that the command runs, not a figure to cite) |
| Boot step 6 greps | targets exist: HENRY STATUS 3 matching lines, VULCAN STATUS 1, TERRY SETUPS.tsv 4 |
| `scripts/corrections_boot_check.py QUBE` | not run at build (it cannot evaluate a desk before the map row exists). **Run 2026-12-02 13:57 ET after registration: rc 0, "0 unreceipted NAMED rows for QUBE"** |
| `scripts/tests/test_agents_launcher.py` (this one file) | 43 tests OK with the count at 53. The repository test suite was NOT run (desks are live) |
| Name collision, word search for QUBE | 0 hits |

## Independent read (one Sonnet reader, read-only, bounded to what differs from KREW, before commit)

8 findings; all citations it checked were correct. Dispositions:

| # | Finding | Disposition |
|---|---|---|
| 1 | QUBE not on the roster yet | DONE by PROME, b21ca3f923 |
| 2 | boot step 6 paths fail when run from the desk folder | FIXED ("from the repository root"); **same defect in KREW's step 6, FIXED there too** |
| 3 | filing every image Will supplies could create a second record of his trades | FIXED: trade captures are not filed, they go to TERRY |
| 4 | "sets no threshold" against registering calls that carry a resolution line | FIXED in both charters |
| 5 | WQ-601 unit 4 citation left out its limit | FIXED in both charters: the limit is quoted |
| 6 | "TERRY takes the instrument call from QUBE" could read as QUBE deciding | FIXED in both charters: the call is the input to TERRY's card; whether there is a card, and its construction, stay TERRY's |
| 7 | no way named for the desk to learn of the events it must record | FIXED in both charters: the desk runs no news watch; it logs what it meets or what Will or PROME raises |
| 8 | the 120-day age of TERRY's snapshot unverified | VERIFIED by DAEDALUS: `RESEARCH.md` line 3 says 2026-08-04; 120 days to 2026-12-02 |

The fixes were not re-read by a second reader.

## A seam missed at the KREW build, found here

`AGENTS/HENRY/CLAUDE.md:125` lists "SPX/Nasdaq/Dow/IWM/KRE market levels and structure" as HENRY's. Both instrument views carry "levels that matter". Both charters now say: quote HENRY's published levels with their date, never recompute them, reconcile a shared level to one figure with its owner named. HENRY holds one ASK covering both desks. KREW's disagreement rule still names REGINALD only; it was not extended to HENRY.

## Registration (checklist `builds/REGISTRATION_CHECKLIST.md`)

| # | Surface | Owner | State |
|---|---|---|---|
| 1 | `PROME/ROSTER.md` TIER-2 row and cadence row | PROME | DONE b21ca3f923 (verified at ROSTER lines 126 and 272); Will's words are WILL_QUEUE row 815 |
| 4, 6 | `AGENTS/_INDEX.md` and `AGENTS/_FUNDING_MACRO.md` | PROME | DONE b21ca3f923 (one QUBE line in each, verified) |
| 5 | `AGENTS/_NETWORK.md` node and 1 edge (QUBE to TERRY) | PROME | DONE a03f2b80e2 (PROME's two reads clean; no Mermaid render was run by anyone) |
| 7 | WALTER routing | none proposed | NOT-APPLICABLE at launch |
| 8, 9 | `FLEET_MAP.tsv` row (Market, L0, M), history row, `FLEET_DIRECTORY.md` regen | DAEDALUS | DONE 2026-12-02 13:57 ET, after row 1 (PAT-047); directory line 59 |
| 10, 11, 13 | TERRY and HENRY surfaces and handoffs | their owners | ANSWERED by both 2026-12-02 (c7621cc2ae, 3e5820b800); terms in the charter; precedence is WILL_QUEUE 816, OPEN |
| 12 | `scorecards/LEDGERS.tsv` row | DAEDALUS | DONE; `PROME/tools/forecast_report.py --no-history` ran rc 0 |
| 12 | `scripts/agents.json` | DAEDALUS | DONE |
| 14 | seeding: unrepresentable shocks named (PAT-073) | DAEDALUS | DONE, charter § BOUNDARIES last paragraph |
| 15 | state tokens and STRICT text | DAEDALUS | DONE for ledger headers and packet ACTION lines |
| | 30-day proof test docket row | PROME | DONE: DOCKET line 1389, dated 2027-01-04 |

## Honest ceiling

- **L0 at birth.** No judgment, no observation, no call, no consumer yet.
- **The disagreement rule is Will-ruled for QQQ (WILL_QUEUE 816 A, 14:30 ET), with the caveat he was shown:** it gives first say on QQQ to a desk with no session or record yet.
- **The desk does not address what TERRY's record diagnoses.** TERRY's 2026-08-04 diagnosis is execution, not analysis; QUBE is an analysis desk. Will was told before he approved.
- **Inherited material is thin and old:** one findings note and one script, 120 days old, not re-run beyond the self-test.
- **Seams unverified:** BOND, LIQUID; VIOLET for its domain line only. VULCAN verified at its charter, not asked.
- **Pattern memory depends on the observation log being written.**

## Addendum — TERRY's answer (2026-12-02 13:55 ET, `date`)

TERRY answered both asks in one packet (c7621cc2ae, `inbox/processed/2026-12-02_from-TERRY_KREW-QUBE-seam-answers.md`), verified at the file.

| Desk | Item | Answer | Applied |
|---|---|---|---|
| KREW | input, answer, disagreement | ACCEPT ×3. Terms: every level carries date and basis; a card triggered by a registered gate is graded by the gate's owner; the answer lands when TERRY next reads its inbox | terms written into KREW's charter; KREW STATUS ask ANSWERED |
| QUBE | input, answer, the record | ACCEPT. TERRY added its own pointer line in `AGENTS/TERRY/qqq/README.md:73`, not in the copied files | QUBE STATUS ask ANSWERED |
| QUBE | disagreement | **PARTLY: two labelled reads accepted; precedence of QUBE over a research desk NOT applied until Will's own word** | QUBE's charter rule rewritten to the interim state (two reads, unranked, no precedence claimed). The question is with PROME for a WILL_QUEUE row |

TERRY's objection was correct: the three defaults put to Will at 13:46 ET did not name precedence, so "a similar agent" was the builder's reading, not his word.

## Addendum — WILL_QUEUE 816 RULED A (2026-12-02 14:33 ET, `date`)

Will, PROME's chat, 2026-12-02 14:30 ET, verbatim per PROME's committed packet (5f39cf43e4, `inbox/processed/2026-12-02_from-PROME_wq816-RULED-A-qqq-disagreement-rule.md`): "give me drafted responses to each agent with our decisions.  I agree with the recs". The row's recommendation was A. QUBE's charter rule was REPLACED (not annotated): TERRY builds the card from QUBE's instrument call and shows the other desk's read beside it, labelled and dated, never averaged; scope is the instrument call only; HENRY's levels and H4 stay HENRY's. The "Honest ceiling" line on this rule was replaced to match. The caveat Will ruled with stays: QUBE has had no session, so the rule gives first say on QQQ to a desk with no record yet.

