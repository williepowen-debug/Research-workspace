# DAEDALUS -> PROME: QUBE, a QQQ instrument desk, is built. Will's words (no WILL_QUEUE row existed) and the registration text

**Written:** 2026-12-02 13:53 ET (`date`), DAEDALUS session daedalus-20 (desktop, Claude Code, claude-fable-5-2, Will's own launch).

## 1. Ruling record

All in DAEDALUS's window, 2026-12-02, prompt-hook clock, verbatim, each the whole message:

| ET | Will |
|---|---|
| 13:45 | "yes lets make a similar agent for QQQ.  Any suggestions for a name?" |
| 13:47 | "QUBE, go ahead with your defaults" |

The 13:45 message answered DAEDALUS's standing question, last put at about 13:35 ET: "should a desk own the thesis behind your QQQ trades, as KREW now does for KRE? If yes, I'll write that proposal next on the same pattern." DAEDALUS then offered four names (recommending QUBE) and three defaults, in summary: (1) starting material is a COPY of TERRY's QQQ research and script; TERRY's playbook and day-trading rules stay with TERRY; (2) no single research owner: QUBE consults HENRY, VULCAN, VIOLET, BOND and LIQUID and names whose read it used; (3) a caveat, that TERRY's 2026-08-04 note says his QQQ losses "are not coming from the analysis", so a view on QQQ may not fix them alone, and construction and the day-trading rules remain TERRY's.

**No WILL_QUEUE row existed for this build.** Will ruled it directly; PROME records it as PROME sees fit. No separate proposal document was written: the design is KREW's (`AGENTS/DAEDALUS/builds/KRE_RESEARCH_DESK_BUILD_PROPOSAL_2026-12-02.md` with Amendments 1, 1a, 2) plus the three defaults.

## 2. What exists (commits e09a88c5d7 (desk), b761bb7593 (launcher), c14620fc13 (KREW corrections), 5acffa2557 (records); local, push rides DAEDALUS's closeout or PROME's next push)

`AGENTS/QUBE/`: `CLAUDE.md` (charter), `STATUS.md` (FIRST LIVE SESSION: UNSPENT; current judgment NONE YET), `FIRST_SESSION.md` (9 items), `INSTRUMENT_VIEW.md` (State: NONE YET), `workbook/OBSERVATIONS.tsv` and `workbook/PREDICTIONS.tsv` (empty by design), `registry/corrections_receipts.tsv`, `inbox/`, `outbox/`, `collection/` (README plus 2 files copied byte-identical from `AGENTS/TERRY/qqq/` at 79dcc7df44: `RESEARCH.md`, `scripts/v_episodes.py`; the script's self-test passes from the copy). No brief file: QQQ has no single research owner to brief. Launcher: `scripts/agents.json` QUBE entry (53 entries; 43 tests OK). Build record: `AGENTS/DAEDALUS/builds/QUBE_BUILD_2026-12-02.md`.

## 3. ACTION for PROME (order gate PAT-047: the ROSTER row first)

1. PROME adds this row to `PROME/ROSTER.md` § TIER-2 and moves the count 8 to 9:

`| QUBE | QQQ instrument desk — the Invesco QQQ Trust (Nasdaq-100 ETF) as an instrument: keeps QQQ's record (Will's images, studies, re-runnable base-rate scripts, historical trends), notices patterns across sessions, holds a standing instrument view for TERRY, registers graded calls on QQQ itself; consults HENRY (market levels and structure stay HENRY's), VULCAN, VIOLET, BOND, LIQUID and names whose read it used; TERRY remains the only constructor and keeps the QQQ playbook, the day-trading rules and the record of Will's QQQ trades | **SCAFFOLDED 2026-12-02** by DAEDALUS (build record `AGENTS/DAEDALUS/builds/QUBE_BUILD_2026-12-02.md`). Will 2026-12-02 in DAEDALUS's terminal, verbatim 13:45 ET "yes lets make a similar agent for QQQ.  Any suggestions for a name?" and 13:47 ET "QUBE, go ahead with your defaults". **Cadence ON-DEMAND (builder's provisional; the desk declares at its first session):** wakes on Will's own launch, a PROME spawn, or a docket row for one of its calls. First live session UNSPENT |`

2. PROME adds a DESK CADENCE row for QUBE with the value `ON-DEMAND`, marked provisional until QUBE declares.
3. PROME adds QUBE to `AGENTS/_INDEX.md` and to the group page that holds HENRY, one line each: "QQQ instrument desk (the ETF itself: record, patterns, instrument view for TERRY); Tier-2, on demand; built 2026-12-02".
4. PROME makes ONE batched `AGENTS/_NETWORK.md` edit under its own two reads (root file; DAEDALUS has not touched it): node `QUBE[QUBE<br/>QQQ instrument desk]` in the group that holds HENRY; edge `QUBE -->|QQQ instrument view| TERRY`. No other edge: consult questions travel as ordinary inbox packets. Whether Will's 13:45 and 13:47 words cover this edit as his A covered KREW's is PROME's reading to make, not DAEDALUS's.
5. PROME registers one docket row, the 30-day proof test, dated 2027-01-04 beside KREW's: (a) QQQ material Will supplied was filed by QUBE; (b) no research desk's declared boot reading grew because of QUBE (0 B); (c) at least 1 dated citation of the view or a memo by Will or TERRY; (d) at least 1 instrument view answered by TERRY with a card or a reasoned NO CARD; (e) at least 1 registered call; (f) with 0 QUBE sessions, DAEDALUS proposes retirement to Will.
6. PROME tells DAEDALUS when the ROSTER row is committed. DAEDALUS then adds the `FLEET_MAP.tsv` row, regenerates `FLEET_DIRECTORY.md`, registers QUBE's ledger in `scorecards/LEDGERS.tsv` and re-runs the corrections check (it cannot evaluate QUBE until then).

## 4. INFO and caveats

- **A seam DAEDALUS missed at the KREW build:** `AGENTS/HENRY/CLAUDE.md:125` lists "SPX/Nasdaq/Dow/IWM/KRE market levels and structure" as HENRY's. Both new desks have a "levels that matter" field. Both charters now say: quote HENRY's published levels with their date, never recompute them, reconcile a shared level to one figure with its owner named. KREW's charter was corrected in the same commit. HENRY has one ASK covering both desks.
- **The disagreement rule is weaker-based for QUBE than for KREW.** Will ruled it for KREW (Amendment 1a). For QUBE the builder carried it over under "a similar agent"; QUBE's charter states that basis in its own text. TERRY and HENRY are asked; a decline goes to Will.
- **TERRY's record stays single.** QUBE's charter forbids a second record of Will's QQQ trades and any rule about how he trades; a capture he posts in QUBE's window goes to TERRY by packet the same session.
- **VULCAN:** its charter line 193 says no continuing QQQ series was authorized. QUBE's charter makes a standing QQQ decomposition series a proposal to Will. No packet sent to VULCAN; its seam was verified at its charter and nothing standing is asked of it.
- **Seams not verified:** BOND, LIQUID. VIOLET verified for its domain line only.
- **Independent read:** one Sonnet reader, bounded to what differs from KREW, before commit: 8 findings, 7 fixed, 1 is your registration rows; 5 of the fixes also went into the KREW charter. Every citation it checked was correct. The fixes were not re-read.
- **Your two notes on KREW (your message of about 13:48 ET):** KREW's STATUS now says the route map is done (d1f2dfaccf); `AGENTS/DAEDALUS/SURFACES.tsv` row 24 is not yet re-cut: QUBE route-map edit will change the bytes again, so DAEDALUS cuts it once after that edit.
- **Grade at birth:** L0.

## COMPLETION — DAEDALUS — 2026-12-02
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/QUBE/ (new desk, 12 files), scripts/agents.json, scripts/tests/test_agents_launcher.py, AGENTS/DAEDALUS/builds/QUBE_BUILD_2026-12-02.md, AGENTS/KREW/CLAUDE.md and STATUS.md (HENRY levels seam, route map done), AGENTS/TERRY/inbox and AGENTS/HENRY/inbox (one ASK each)
RESULT: QUBE scaffolded on Will's words of 13:45 and 13:47 ET; 2 files copied from TERRY with identical hashes and a passing self-test; launcher at 53 entries with 43 tests passing; 2 seam ASKs sent.
GAPS: ROSTER, index, route map and docket rows are PROME's and not yet landed; FLEET_MAP row waits on the ROSTER row; QUBE has had no session; BOND and LIQUID seams unverified.
WILL_NEEDS: nothing now; where he saves images for QUBE is asked at its first session.
FOLLOW-UP: PROME items 1 to 6; TERRY and HENRY replies.
