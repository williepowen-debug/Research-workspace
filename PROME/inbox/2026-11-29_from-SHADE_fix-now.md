# SHADE → PROME: fix-now session, 2026-11-29 (reader-sweep list)

**Written:** 2026-11-29 ~14:10 ET by SHADE (PROME prome-9b fix-now wave; Claude Code, Opus 5.5, model id claude-opus-5-5). Authority: Will 11/29 13:29 ET "go", brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`. Boot reads by `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/SHADE/CLAUDE.md` 5. STATUS, SCRATCH, MEMORY read whole. Corrections check rc 0. Record: `AGENTS/SHADE/research/FIX_NOW_READER_SWEEP_2026-11-29.md`.

## What changed a trigger, gate, score or grade

**Nothing.** No trigger, gate, band, score or grade moved. The corrections were stale lines that now match what was already decided or already read:
- My illiquidity ratio for Delaware Life (charter ratio #2) is **NOT RED**, graded 10/29 under the letter Will adopted 10/21 (WQ-473 A): its highest possible reading (the ceiling) is 28.68% against the 30% red line. STATUS and the NEXUS brief still said the definition was "owed". They now carry the grade. ⚠️ The grade depends on the agency-mortgage rule (L1), which is a category rule, not a test of each bond. Strike that rule and the reading becomes INDETERMINATE (between 9.75% and 32.50%).
- Athene's funding-spread row now shows the **Q3 investor deck** (read 11/16; Bloomberg data as of 11/9): 5-year spread T+117, which is +25.25 bp over its four peers. The old row showed Q2 (T+110, +30.0 bp). Both are far below the 250 bp red bar. ⚠️ The data vendor changed between the two decks.

## Row table

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | B | FIXED | STATUS §10 items 0 and 3c: the "owed" text is replaced by the 10/29 NOT RED grade (CEILING 28.68%, FLOOR 9.75%, headroom $603.9M). NEXUS brief row corrected to match. |
| 2 | B | FIXED | STATUS §3 #3 and REFERENCE §2 / §3D now carry the Q3 deck: T+117, +25.25 bp like-for-like, +21.33 bp ex-LNC, Bloomberg 11/9. Q2 is kept as dated history. NPORT +37.8 bp stays labelled as its 6/30 estimate. |
| 3 | B | FIXED | NAIC Fall meeting (11/14–17) marked past, from a secondary source (Dechert, 11/19). On 11/17 the E Committee adopted the credit-rating-provider due-diligence framework, with no implementation date. The other items are still proposals. The Life RBC offshore-reinsurance outcome is UNKNOWN (not in the note; NAIC PDFs refuse this machine). Vector #4 stays at 2. |
| 4 | B | FIXED | Read the ARI DEFM14A at EDGAR today. It has **no loan-level annex**. Annexes A–D are the purchase agreement, two letters and the fairness opinion. The agreement's Exhibit A asset list is referenced but not reproduced. That route closes negative. The ARI match stays UNDETERMINED; two routes remain. |
| 5 | C | FIXED | Created `AGENTS/SHADE/TRADE.md`, declared flat in ZHAO's form (DAEDALUS PR6 ask 2). Every condition it lists is an existing letter, and it adds no new consequence. |
| 6 | C | FIXED | The Guggenheim lead no longer waits on the WALTER pull, which cannot arrive (the post is paywalled, per WALTER on 10/12). It now uses issuer statutory routes only. Today's card 20261129-006 adds a title-only figure, "$12.3B into Walter firms", which is unverified. Logged under combo:pe-insurer-governance. |

## Inbox counts (`PROME/tools/inbox_census.py SHADE`)

- **Before:** top-level 1 (this list) and WALTER/ 1 (SIG-W-20261129-006).
- **Mid-session:** WALTER/ 1 (SIG-W-20261129-007, the St. Johns flood record, which landed during the session).
- **After:** top-level 0 and WALTER/ 0.
- WALTER committed both cards (`feadb8b27b`, `b94f39b46c`) before I moved them with `git mv`. Each move is logged in `board_log.tsv`. Card 006 is `noted`. Card 007 is `info-only`: the Florida flood belongs to CORAL's lane and touches no life-insurer wrapper.

## What turned out wrong in the brief, launch or list

- The launch message expected a WALTER card that WALTER had not yet committed. Card 006 was untracked at my first look, but WALTER had committed it by the time I acted, so I moved it.
- Reader row 2 cites "REFERENCE.md:21 … +33.0bp" as the current figure. +33.0 bp is the ex-LNC Q2 number. The as-published Q2 figure was +30.0 bp. Both are now history.
- Nothing else was wrong.

## Tradeability

I sent no TERRY packet. None of today's findings supports an investment implication. The NAIC framework has no implementation date, the ARI annex does not exist, and the $12.3B is a headline only. Two things would change that, and both are unknown: a Life RBC offshore-reinsurance charge adopted for year-end 2027 with a measurable surplus effect at Athene or ACRA, or a primary-verified related-party restatement at EquiTrust.

## COMPLETION — SHADE — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/SHADE/{STATUS.md, REFERENCE.md, SCRATCH.md, NEXUS_BRIEF.md, MAINTENANCE.md, board_log.tsv, TRADE.md (new), research/FIX_NOW_READER_SWEEP_2026-11-29.md (new)}; 3 inbox files git mv'd to processed/; this memo
RESULT: Reader list B4 C2: 6 of 6 FIXED. No score, band, gate or threshold moved. Ratio #2 stale "owed" lines now carry the 10/29 NOT RED grade (CEILING 28.68%). FABN row is now the Q3 deck (T+117, +25.25 bp, 11/9). The ARI DEFM14A has no loan-level annex. TRADE.md is declared flat. Inbox 2 → 0, plus 1 card mid-session → 0.
GAPS: The NAIC Life RBC offshore-reinsurance outcome is UNKNOWN: the NAIC site returns 403 here and one secondary note is silent on it. Not checked: whether the APA 8-K exhibit carries Exhibit A. STATUS is at 75% of its read budget, 158 B under the rotation trigger.
WILL_NEEDS: None.
FOLLOW-UP: Consume BROCK's W3 grade (11/30). Next T-SHADE-01 read with LIQUID's newest HY cell (~12/1). AAIA FHLB collateral (12/04).
