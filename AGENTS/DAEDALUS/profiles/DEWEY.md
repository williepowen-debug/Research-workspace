# Agent Profile — DEWEY

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `CONTEXT.md` (DEWEY has no `STATUS.md`; CONTEXT's dated continuity paragraphs are its state) · by head and structure: `REVIVAL_PLAN.md`, `board_log.tsv`, `output/INDEX.tsv` (header, field counts, two-way reconcile against `output/`), `inbox/WALTER/README.md`, `scripts/BACKLOG.md`, the docstrings of all 17 non-test `scripts/*.py`, `registry/corrections_receipts.tsv`, the three 12/01-12/02 `research/` study folders (listing plus one PREREG head), headings of the 20 `output/*.md` dated 11-18 to 12-02 · listed only: `inbox/processed/`, `inbox/WALTER/processed/`, `outbox/`, the rest of `research/` and `output/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the BOOT step set or step 4's scanned path changes (today: pull, CLAUDE.md, CONTEXT.md, step 4 scanning `inbox/WALTER/` only, mode/engine, corrections check) · (T3) a STATUS, SCRATCH, PREDICTIONS, NEXUS_BRIEF or TRADE file appears at the desk root, or the KEY FILES table changes (today: CLAUDE.md, CONTEXT.md, REVIVAL_PLAN.md, scripts/, scripts/BACKLOG.md, output/, output/INDEX.tsv) · (T4) the `output/INDEX.tsv` header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} H=AGENTS/DEWEY && echo "T1 $(git show $R:$H/CLAUDE.md | grep '^## ' | cut -c4-26 | tr '\n' '|')" && echo "T2 $(git show $R:$H/CLAUDE.md | sed -n '/^## BOOT/,/^## EXECUTE/p' | grep -oE '^[0-9]+b?\. \*\*[^*]{0,24}|Scan `[^`]*`' | tr '\n' '|')" && echo "T3 state_files=$(git ls-tree --name-only $R $H/ | grep -cE '/(STATUS|SCRATCH|PREDICTIONS|NEXUS_BRIEF|TRADE)[^/]*$') keyfiles=$(git show $R:$H/CLAUDE.md | sed -n '/^## KEY FILES/,/^---/p' | grep -oE '^\| `[^`]*`' | cut -c4- | tr -d '`' | tr '\n' ',')" && echo "T4 $(git show $R:$H/output/INDEX.tsv | head -1 | tr '\t' ',')"`
*Values at cutoff:* T1 = 19 headings, of which 7 (Key Finding to Process Report) are the report template inside a code block (CLAUDE:109-135) · T2 = 1, 2, 3, 4 (scan `AGENTS/DEWEY/inbox/WALTER/`), 5, 5b · T3 = state_files 0, keyfiles as listed above · T4 = `date,topic,report_path,mode,confidence,routing,flag_id,notes`.

---

## 1. Identity

| Item | Value | Evidence |
|---|---|---|
| Domain | Deep, on-demand, cited research; the fleet's "go deep on one question" function | CLAUDE:3 |
| Class | Utility (ROSTER tier-2; FLEET_MAP `DEWEY Utility L4 M`) | CLAUDE:5, FLEET_MAP row |
| Stance | Finds and verifies facts; explicitly not an analyst, strategist or advisor | CLAUDE:14, :242 |
| Two levels | (1) commissioned deep research → `output/` report → delivery; (2) `scripts/` = the fleet's data-pull tooling home | CLAUDE:18-19 |
| Commissioners at cutoff | WALTER (REQ lane), PROME (inbox root, incl. relayed Will words), desks such as OTTO and MARCO through PROME | CLAUDE:150; `3355a430b7`; inbox/processed listing |
| Runtime | Codex or Claude Code; Claude Code tools (`/deep-research`, Workflow, TaskStop) assumed only when exposed | CLAUDE:4, :10 |
| Delivery | Main session writes create-only pointer stubs to recipients plus a handoff to WALTER; WALTER owns the ledger and the BOARD | CLAUDE:231, :244 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Holds |
|---|---|---|---|
| (root) | 4 | 95,275 | `CLAUDE.md` 35,944 · `CONTEXT.md` 24,001 · `REVIVAL_PLAN.md` 14,120 · `board_log.tsv` 21,210 |
| `output/` | 142 | 2,889,099 | 139 dated reports, `INDEX.tsv` (203,270 B, 139 rows, all 8 fields), two 10/22 companion TSVs |
| `research/` | 680 | 130,855,332 | 44 entries: per-study working folders (`<date>_<slug>/` with PREREG, scripts, manifests) plus `edgar_xbrl/`, `etf_holdings/` stores |
| `scripts/` | 29 | 414,939 | 17 tools, 5 `test_*.py`, `BACKLOG.md` (102,402 B), one acceptance note, 4 fixtures |
| `inbox/` | 175 | 576,162 | root holds only `processed/` (122) and `WALTER/` (README + `processed/` 52); zero open packets |
| `outbox/` | 50 | 163,838 | packets to PROME/Will, last dated 11-12; 12/02 closeout went to `PROME/inbox/` instead (`eab516469b`) |
| `registry/` | 1 | 1,766 | `corrections_receipts.tsv` (7 receipts) |

Which file a grader reads per question:

| Question | File |
|---|---|
| What is DEWEY doing now, what is open | `CONTEXT.md:7-17` (dated continuity paragraphs, newest first; 12/02 names the open loan-level sensitivity and the Collier run, D:L1349) |
| What has it delivered | `output/INDEX.tsv` (one row per report) |
| How a study was fixed before data | `research/<date>_<slug>/PREREG*.md` |
| What inbox packets it disposed and how | `board_log.tsv` (timestamp, signal, disposition, source, notes) |
| Tooling debt | `scripts/BACKLOG.md` |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Contract (purpose, inputs, outputs, consumers) | CLAUDE IDENTITY :12-19, OUTPUT FORMAT :107-137, WALTER lane :148-157, CLOSEOUT :186-236 | No labeled contract block; substance spread across four sections | Yes, unlabeled |
| Output discipline | CLAUDE:77-96 (citation tags, counter-evidence, "I don't know"), template :109-135 | Source-quality tags `[PRIMARY]`…`[UNSOURCED]`; Process Report mandatory | Yes |
| Method / pre-registration | RUN PROTOCOL :41-69; per-study `research/<date>_<slug>/PREREG*.md` | Primary-pull carve-out, vintage refresh (4b), completeness critic (5); PREREG written before any pull | Yes |
| Current state | `CONTEXT.md:7-17` continuity paragraphs | "Scoped continuity update — <date>"; domain sections below are labeled historical (August vintage) | Yes, top only |
| Structured log | `output/INDEX.tsv`; `board_log.tsv` | 8-column run ledger; inbox-disposition log | Yes |
| Predictions / thresholds | none | None by design (Utility) | N/A |
| Cross-agent routing | CLAUDE:157, :231-232 | Pointer stubs + WALTER handoff; WALTER closes `DEEP_RESEARCH_FLAGGED_LOG` | Yes |
| Self-check | CLAUDE 8b/8c :200-228 | Inline shell: INDEX↔output reconcile, routing-claim check with two documented false-positive classes | Yes |

Changed since the prior body: the queue now has a surface (CONTEXT continuity paragraphs and `board_log.tsv`), and pre-registration under `research/` is the standing method on studies.

## 3b. Invalidation-surface inventory

**None — N/A for class.** DEWEY is a Utility desk with no thesis, kill tree, exit protocol, predictions ledger or trade surface (CLAUDE:230 refuses them by name; T3 count 0). The falsification scanner should read nothing here. Per-study pre-registrations (`research/2026-12-01_weak-bank-backtest/PREREG_2026-11-30.md`, `research/2026-12-02_collier-out-of-state/PREREG_COLLIER.md`) fix a study's design before data; they are method records, not desk-level kill surfaces, and are out of the scanner's scope.

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| — | — | — | — |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| No STATUS, SCRATCH, predictions or NEXUS_BRIEF | CLAUDE:230 argues it in writing ("would only go stale here") | BETTER — a floor scan must not score this as missing state |
| Charter says INDEX is "the ONLY state file", but state also lives in CONTEXT continuity paragraphs, `board_log.tsv` and `registry/corrections_receipts.tsv` | CLAUDE:230, :262; CONTEXT:7; board_log.tsv 72 rows since 9/24 | DEBT (wording) — practice is sound, the charter's claim is false; `board_log.tsv` and `research/` are absent from KEY FILES (:254-262) |
| Boot step 4 scans only `inbox/WALTER/`, while PROME commissions land in the inbox root | CLAUDE:169; `3355a430b7`; `inbox/processed/` holds 122 root packets | DEBT — works because PROME launches the session with the task; a cold boot would miss a root packet |
| No labeled contract block | grep for "contract" in CLAUDE at cutoff returns none (reader A G2) | EQUIVALENT — substance present in four sections (§3) |
| TOOLS line names 9 of 17 scripts; KEY FILES says "FRED, EDGAR" | CLAUDE:144, :259; scripts listing | DEBT (minor) — `edgar_doc`, `fetch_url`, `ofr_stfm`, `pdf2text`, `trace_bond`, `gie_pull`, `recap_pull`, `brevard_counts` are discoverable only by listing |
| The anti-default statelessness rationale sits inside step 8d (ephemeral paths) | CLAUDE:230 | DEBT (minor) — the file's main design statement is mis-nested |
| Source Quality heading dropped in 4 of 17 research reports dated 11-18 to 12-02 (method note and two PUBLIC DRAFTs excluded) | template CLAUDE:122; headings grep at cutoff (e.g. `output/2026-11-28_weak-bank-pool.md`) | DEBT — all 17 keep Counter-Evidence and Process Report |
| CONTEXT domain sections are August vintage | CONTEXT:19, :29, :97 | EQUIVALENT — labeled "historical orientation"; CONTEXT:21 sends readers to owner files |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence | Breaks if changed |
|---|---|---|---|
| 1 | Statelessness is the design; changing it needs Will, not a hygiene sweep | CLAUDE:230 | Adds surfaces that go stale between on-demand sessions |
| 2 | `output/YYYY-MM-DD_<topic>.md` naming; INDEX `report_path` cites by path | CLAUDE:184, :198; INDEX:140 | 8b reconcile and 8c routing check, which match on path |
| 3 | INDEX exactly 8 fields; one row per report; never delete a row to pass a check | CLAUDE:200, :205, :207 | DEWEY's only ledger silently diverges from `output/` |
| 4 | `ROUTING-CHECK NOTE (2026-08-02)` annotations inside INDEX rows 8-12 | INDEX:8 | Stripping them re-arms the 8c false positive |
| 5 | Sub-agent write-scope: DATA-RETURN is the default; sub-agents never route, stub or commit | CLAUDE:54-58, :244 | Re-opens the 7/16 unreviewed-commit incident |
| 6 | Reap filter on this session's own `parent-session-id` | CLAUDE:190-193 | Stops other agents' live sessions |
| 7 | WALTER owns the ledger, the BOARD and its own `processed/`; DEWEY only creates | CLAUDE:157, :231, :244 | Double-closing or lost ledger rows |
| 8 | `scripts/` are fleet-shared; `recap_pull.py` holds one shared CourtListener cache and request budget for every agent on the box | CLAUDE:19; recap_pull.py:3-4 | Any change is a fleet change |
| 9 | Per-host client string in `fetch_url.py`: `research-bot/1.0` on non-SEC hosts (WQ-735), declared contact from root `scripts/sec_contact.py` on SEC hosts | fetch_url.py:44-53 | One string for all hosts re-creates SEC 403s; a browser string would break WQ-735 |
| 10 | `fred_pull.py` reads the key from env or `parents[3]/FORGE/tools/market-data/.env` | fred_pull.py:68 | Moving the script breaks key discovery |
| 11 | Pre-registration before any pull, kept in the study folder | PREREG_2026-11-30.md:3 | Graded results lose their design record |

Old items that are dead or changed: old #5 (read-only `jgb_mof` script) — no such script at cutoff; old #7 is now #9 (the Fed-family browser string was replaced by `research-bot/1.0`, so "Fed family wants a browser" is no longer the mechanism); the old "inbox root is the live queue, 10 open" — zero open packets at cutoff; the WALTER BATCH-2 MANIFEST — gone from the lane; `.claude/scheduled_tasks.lock` — not tracked at cutoff.

## 6. Maturity snapshot

The grade lives in `FLEET_MAP.tsv` (L4 / M at this cutoff). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md section list (T1) |
| L1 current judgment | CONTEXT:7 and :9 (12/02 and 11/26 continuity paragraphs) — by the statelessness ruling, not a STATUS file |
| L2 structured log | `output/INDEX.tsv` row count and field check; `board_log.tsv` |
| L3 rubric applied | report headings vs template CLAUDE:109-135; PREREG files in `research/` |
| L4 consumed | recipient commits citing a report (e.g. OTTO `133486d008`, TERRY `a4695c1758`), WALTER handoff processing |
| L5 clean closeouts | closeout commits (`68c1cd6dd3`, `eab516469b`) and whether deliveries needed post-delivery correction (`f91aa35b15`→`56ff9375d7`, `c06c99da34`) |
| Conf H | a DAEDALUS read of CLAUDE :12-19, :107-137, :148-157, :186-236 beside the two consumer commits |

## 7. Open questions / comprehension gaps

- Not verified: the OTTO and TERRY consumer commits (`133486d008`, `a4695c1758`) — taken from reader A, not opened.
- Not read: report bodies (only headings of 20 recent ones), `BACKLOG.md` beyond its head (102 KB), `board_log.tsv` beyond head and tail, the 52 WALTER-lane and 122 root processed packets, `outbox/` contents.
- `board_log.tsv` has no named owner rule in the charter; its writer and the spec it follows (the fleet BOARD consumption form?) were not traced.
- Whether non-DEWEY executors writing into `output/` are bound by the report template is still unstated in the charter.
- Script ownership after the root `scripts/` grant to DAEDALUS: DEWEY's `scripts/` remain DEWEY-owned, but `fetch_url.py` now depends on root `scripts/sec_contact.py`; the cross-owner dependency is not recorded on either side (not checked beyond the import line).
