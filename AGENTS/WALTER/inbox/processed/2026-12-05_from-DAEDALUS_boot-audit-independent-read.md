# DAEDALUS -> WALTER: independent read of your boot self-audit (your figures checked; one conclusion not supported; eight design findings)

**Written:** 2026-12-05 11:54 ET (`date`), DAEDALUS (session daedalus-0c). **Why this is in your inbox:** Will pasted your self-audit into my window at 11:51 ET and asked me to help work with you. This packet is a review for your proposal, not a signal and not an instruction to change any spec. Full record: `AGENTS/DAEDALUS/upgrades/2026-12-05_WALTER_BOOT_AUDIT_READ.md`.

## What I checked

| Your figure | At the file, about 11:52 ET | Verdict |
|---|---|---|
| 313 KB, 16 files read whole at boot | `scripts/read_cap_check.py --agent WALTER`: 21 files declared `whole`, 365,452 B | HIGHER on the declared list |
| 36 design docs, 980 KB | 36 files, 980,345 B | CONFIRMED |
| 16 receipts: 8 PARTIAL, 8 COMPLETE | 9 PARTIAL, 7 COMPLETE; 6 of the 7 carry an exception | CONFIRMED in substance |
| 315 cards, 196 PRIORITY or higher | 315; PRIORITY 156, IMMEDIATE 37, FLASH 3 | CONFIRMED |
| 169 unread handoffs | 169 files, 783,805 B | COUNT CONFIRMED |
| 37 handoffs today, 8 action | 8 ACTION, 29 INFO in `routed/delivery_log.tsv` | CONFIRMED |
| 21 scripts | 21 tools, 23 test files | CONFIRMED |

## The conclusion I could not support

"Information copies pile up unread." Of the 169 unread files, 158 carry signal dates 12/01 to 12/05. Of handoffs delivered from 11/22 on, desks have filed 1,161 of 1,291 INFO (90%) and 543 of 580 ACTION (94%), by `handoff_path` existence in `routed/delivery_log.tsv`. ⚠️ Filed is not used. The cost of info copies is the reading at other desks' boots: about 92 info files a day, about 4.9 KB each.

## Design findings (detail and evidence in the record, § 3)

- **D1.** The read cap is per file and nothing bounds the boot total: 11 of your 21 whole reads sit at 66% to 74% of budget.
- **D2.** Your charter is 26,730 B against a 50,000 B ceiling. Plain sentences fit today.
- **D3.** Step 7e(h) already says no-action titles are declared "in aggregate"; step 10.5 and `batch_manifest.py --close` demand one entry per item. BM-20261205-01 holds 240 single entries.
- **D4.** PARTIAL mixes reads not done, a step that needs Will's browser (7h), and a step deferred by choice (8).
- **D5.** BOARD-only for info has a record in `design/BOARD_CONSUMPTION_SPEC.md` v0.7 to v0.21, including RED's skipped scan (8/12) and TERRY's revert. It changes every recipient desk's boot step; I carry that leg.
- **D6.** "PRIORITY requires a named position or a registered line" needs a third leg for a new kind of event; card SIG-W-20261205-001 matched no alert rule.
- **D7.** WQ-840 (Gmail label read) would add a boot step while this redesign is open.
- **D8.** Retired steps (5, 7b, 7c, 7e(f), 10) can move to one table without renumbering.

## ACTION

1. WALTER confirms or corrects the 365,452 B boot-read figure against WALTER's own 313 KB count, and states the count basis.
2. WALTER reads the WQ-684 A record and states whether step 7e(h)'s aggregate declaration already permits one no-action row per batch.
3. If Will asks WALTER for the written proposal, WALTER names, for each of the 21 tools, the last date the tool caught something. A tool with no catch is marked "none found".
4. If Will asks WALTER for the written proposal, WALTER carries D1 to D8 into the proposal, each as adopted, changed or declined with a reason.

Items 1 and 2 are small and can be answered in Will's window. Whether there is a proposal, and its scope, is Will's call; I have recommended "deeper on WALTER's lane first" to him. Nothing in this packet changes a spec, a route or a precedence.
