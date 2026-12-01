# REGINALD Research Index

> **Rebuilt 2026-07-17 (audit)** — the prior index (Feb-15 vintage) pointed at `outputs/` series that were archived 6/26 and listed none of the live 2026 research files. Prior content (RP-REG-3.x/4.x series tables, key findings) → git history + `archive/research/outputs/`.

**Read before spawning research** (per CLAUDE.md FILES table): check whether a live file below already covers the question, then check `archive/research/`.

## Live research files (this directory)

| File | Date | What it holds | Feeds |
|------|------|---------------|-------|
| **Per-bank folders (Will 12/01):** [FLG/](FLG/README.md) Flagstar · [VLY/](VLY/README.md) Valley · [WAL/](WAL/README.md) Western Alliance · [BKU/](BKU/README.md) BankUnited | 12/01 | Start-here index per bank: dated cohort figures with basis, what the work says, reading list, open questions. Not live STATUS; FLG and WAL peer desks own their theses | REGINALD STATUS; 10Y report §3b |
| **[EGBN/ — Eagle Bancorp research hub](EGBN/README.md)** | 10/20 (rate section 12/01) | Physical report/source copies, EGBN data extracts, frozen history and a source/hash manifest; originals stay authoritative | Existing EGBN release/filing review |
| [WAL FY2027 earnings-path test](../reports/2026-10-14_WAL_2027_earnings-path-test.md) | 10/14 | Public ~$11 path,reverse expense budget,mortgage/ECR/credit counterevidence;conditional sensitivities | Existing WAL Q3 outcomes;owner bridge/grades unchanged |
| **[market-technicals/](market-technicals/README.md)** | 10/12 | Will-directed home for regional-bank prices, performance, KRE holdings, charts and technical research; dated CSV snapshots, source provenance and historical-study index | Market comparison and technical research; original sources retain their homes |
| **`FHLB/`** ★ **HUB: start at `FHLB/README.md`** | 10/10 | Everything on the Federal Home Loan Banks in one place (Will-directed consolidation): the two 10/10 reports (moved here; stubs at old paths), the check of Will's external draft, key filing tables, source list (PDFs local-only), a verbatim snapshot of every FHLB ledger row, and 25 crc-stamped copies of desk + fleet material | `REG-T-06` / WQ-414 · STATUS FHLB + H.8 rows · SHADE/BROCK insurer channel |
| `CCC_HY_TRIPWIRE_2026-06-25.md` ⛔ **DEFINITIONAL SOURCE — DO NOT ARCHIVE** | 6/25 | VX-REG-18.04 full definition — 3-consec >3.6× fire rule, driver-decomp (CCC-led=substance / HY-led=beta), band derivation. **First fire 7/13 (HY-led, no escalate) adjudicated in VX.tsv 7/17.** | VX-REG-18.04, STATUS CCC row |
| ~~`Q2_PRINT_CONVERGENCE_GRID_2026-06-25.md`~~ → **`archive/research/` (8/27)** | 6/25 | Master Q2-print grid (WAL/OZK/EGBN/ZION/CFG/SSB + CORAL FL canaries), verified-reconciled w/ CARL+CORAL legs | 7/21-23 print week |
| ~~`Q2_PREREG_ADVERSARIAL_2026-06-25.md`~~ → **`archive/research/` (8/27)** | 6/25 | Two-axis consumer/CRE model (Axis A monolines lead / Axis B regional CRE terminus); WAL magnitude-grading origin (40-55bps PRICED); tripwire classes | `WAL/Q2_GRADING_FRAME_2026-07-21.md` |
| [Historical CRE-DQ drill](../archive/research/CRE_DQ_BY_TIER_2026-06-20.md) | 6/20 | Severity-graded tier-wide CRE-DQ leading-creep drill (OZK/EGBN material, BKU/SBCF small); Q2 build-vs-revert falsifier | STATUS CRE-DQ divergence row; 7/21-22 watch |
| [Historical cohort NCO decomposition](../archive/research/COHORT_NCO_DECOMP_2026-06-08.md) | 6/8 | Hyp-A resolution — genuine cohort improvement (ZION/CFG/MTB), EGBN cosmetic outlier, FITB confounded | STATUS Cohort Signal section |
| `WAL_10Q_DRILL_2026-05-21.md` | 5/21 | v2.2 trigger drill — B1 $99M life-sci walk-away, V2 inventory clean, NDFI breakout, Curley | `WAL/THESIS.md` v2.2+ |

## Archived (→ `archive/research/`, moved 6/26 + 7/17)

`Q1_10Q_SWEEP_2026-05-08.md` (retired 7/17, >60d rule) · `FL_CONVERGENCE.md` · `GSE_PLS_CRE_EXPOSURE_ANALYSIS.md` · `outputs/` (all RP-REG-3.x / 4.x / FL series — the old index's tree, incl. muni/DC-corridor/FL-insurance findings). Sub-agent research: `archive/sub-agents/{TEX,RENO}/`.

## Prompts

`prompts/README.md` — external-LLM research prompt conventions. *(Outputs no longer land in `research/outputs/` — that dir is empty/retired; new research writes dated files at this level.)*

## Open research gaps (live, from ROADMAP)

MI3/FFIEC PDD Q1 pull (overdue) · post-7/21 thesis-of-record rewrite inputs · KB malformed-block reconstruction (~ML-REG-099..116 + 139) · Atrium 67pp OZK life-sci report (unread) · WAL Investor Day Q&A transcript hunt.

---
*Updated 2026-07-17. Peer research: CREED (`AGENTS/CREED/`), OZK (`AGENTS/OZK/`), CORAL (`AGENTS/CORAL/`).*

> **Retirement pass 2026-08-27 (2nd session):** 6 files were >60d; 3 were referenced by live docs (ROADMAP/STATUS/`reports/`) and stayed. Of the remaining 3, **two archived** (both Q2-print pre-registrations — their prints all resolved in July) and **one REVERSED**: `CCC_HY_TRIPWIRE` qualified on the letter of the rule but holds the **full definition of `VX-REG-18.04`, a LIVE tripwire at a new run high** whose escalate-vs-stand-down rule is not carried anywhere else. Caught by reading this index's own description of the file, not its filename. A pointer is now wired into the `VX-REG-18.04` row so a live doc names it and the >60d rule cannot reach it again. ⚠️ **This index does not count as a live-doc reference** (8/21 amendment) — an index enumerates everything, which would make every indexed file immortal.

*October20 closeout retirement: the June20 CRE-DQ drill and June8 cohort NCO decomposition bodies moved unchanged to `archive/research/`; compatibility pointers preserve original paths. The live CCC/HY definition remains in place. EGBN frozen snapshot copies stay in their explicitly referenced hub/manifest.*
