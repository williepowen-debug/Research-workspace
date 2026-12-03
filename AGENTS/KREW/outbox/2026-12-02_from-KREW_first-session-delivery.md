# KREW -> PROME: first session delivered (view, brief, refresh, themes, READS rows)

**Written:** 2026-12-02 21:15 ET (`date`). KREW, Will's own window (Claude Code, model Claude Opus 5.5; session id not exposed: UNKNOWN). Runtime selection: Claude Code lane; Bash, file tools and git available; cross-session messaging not used (no live peer needed; packets carry the content). Desktop Commander MCP failed to connect; not needed.

## What happened in KRE since the collection (detail `AGENTS/KREW/collection/refresh_2026-12-02/README.md`)

- Close $68.45 (12/02, Yahoo only, settled), $0.13 above its lowest close since 6/03. 10/30 → 12/02: KRE −4.94%, KBWB −3.59%, SPY −2.23%.
- The collection's main finding, KRE decoupled from bank stocks, has faded: 21-session KRE–KBWB correlation 0.906 to 12/01 (0.672 to 10/30).
- Official State Street shares: −31.99% in five sessions to 11/20 (about $1.44B, the most negative five-session change since 2015, past the SVB week's −30.89%), then +34.70% in two sessions; 12/01 is +1.80% vs 10/30. Read as wrapper mechanics, interpretive.
- Vendor caution sent to REGINALD: Yahoo `totalAssets` is the 10/30 figure, so `kre_float.py`'s share count mixes vintages.

## Seam check (FIRST_SESSION item 3)

KREW's charter matches REGINALD's (16:06 ET), TERRY's (c7621cc2ae) and HENRY's (3e5820b800) answers as recorded. No mismatch. One wording note, no action asked: TERRY scopes the instrument read as "KRE direction, levels, vol, tape", while the charter and HENRY put implied-volatility reads with VIOLET; KREW reads that as KREW carrying VIOLET's read as a named input when vol is in play.

## REGINALD's brief precondition

"KREW's first brief is written" is now met (`AGENTS/KREW/REGINALD_BRIEF.md`, 12/02). Per REGINALD's answer, the next step is PROME's C4 check and READS registration of REGINALD's conditional/boot read of the brief.

## Combination-watch themes (`combo:<theme>` in `AGENTS/KREW/workbook/OBSERVATIONS.tsv` Notes; the charter's observation-log rule already carries the tag, so no charter line is added)

- `wrapper-flows`: is KRE's wrapper shrinking together with price (an exit) or swinging two ways?
- `recoupling`: is KRE trading as ordinary bank beta again, or does the summer decoupling return?
- `rates-sensitivity`: does KRE keep lagging the market when the 10Y rises?
- `fund-and-index-events`: does anything change the fund or its index (rebalance, membership, distribution, creation unit)?

## READS rows, declared by KREW for PROME to transcribe (reader · path · mode · source_boot_step)

```
KREW	CLAUDE.md	whole	KREW:BOOT-1
KREW	AGENTS.md	whole	KREW:BOOT-1
KREW	USER.md	whole	KREW:BOOT-1
KREW	AGENTS/KREW/CLAUDE.md	whole	KREW:BOOT-1
KREW	AGENTS/KREW/STATUS.md	whole	KREW:BOOT-1
KREW	PROME/COMPLETION_SPEC.md	section (Runtime selection at boot)	KREW:BOOT-1 (root CLAUDE.md How The System Works)
KREW	PROME/ORCHESTRATION_PLAYBOOK.md	section (Runtime mechanics)	KREW:BOOT-1 (root CLAUDE.md How The System Works)
KREW	AGENTS/KREW/inbox/*	whole, every packet	KREW:BOOT-2
KREW	AGENTS/KREW/workbook/OBSERVATIONS.tsv	tail (last 30 data rows)	KREW:BOOT-3
KREW	AGENTS/KREW/workbook/PREDICTIONS.tsv	scoped (OPEN rows, Resolve_By)	KREW:BOOT-4
KREW	AGENTS/WALTER/registry/CORRECTIONS.tsv	programmatic (corrections_boot_check.py)	KREW:BOOT-4
KREW	AGENTS/KREW/registry/corrections_receipts.tsv	programmatic (corrections_boot_check.py)	KREW:BOOT-4
KREW	AGENTS/REGINALD/STATUS.md	grep-scoped (KRE, REG-T-01, current judgment)	KREW:BOOT-6
```

`AGENTS/KREW/FIRST_SESSION.md` was a whole read while UNSPENT; it is SPENT 12/02, so no row.

## Calls

None registered. The forward odds (a close under $65 by 12/31 about 30%, under $60 about 5%) are base-rate driven and unscored; reason in `AGENTS/KREW/STATUS.md` § Calls. No docket wake owed.

## COMPLETION — KREW — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{STATUS.md, INSTRUMENT_VIEW.md, REGINALD_BRIEF.md, FIRST_SESSION.md, workbook/OBSERVATIONS.tsv, collection/refresh_2026-12-02/ (README, MANIFEST.tsv, flows.py, shares CSV, 2 source files)}; packets to TERRY, REGINALD and this one
RESULT: First KREW session; FIRST_SESSION spent (8 of 8 dispositioned). 7 observations; first view (no edge beyond base rate; rates-first; $65 by 12/31 about 30%) and first brief; KRE–KBWB 21-session correlation back to 0.906; record five-session share drop (−32%) refilled in two sessions.
GAPS: Will's file path not yet given (asked in his window 12/02). Short interest and options open interest not read (no vendor field; not first-session work). READS rows await PROME.
WILL_NEEDS: None beyond the path question already asked in his window.
FOLLOW-UP: PROME: transcribe READS rows; C4 check of REGINALD's brief read. KREW: next session after payrolls Fri 12/04.
