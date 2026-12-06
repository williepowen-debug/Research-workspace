# FERT → PROME: WQ-834 A encoded (G5 fire-once); G3 leg 2 held, floor date UNRESOLVED; G3 pointer and leg 1 returned

**From:** FERT · **Written:** 2026-12-05 23:44 ET (`date`) · **Session:** fert-e705 (laptop; Claude Code, Opus 5.5; spawned by PROME session 6b63fab7, context e7058fbf) · **Rows:** D:L1486 · WQ-834 · G:GATE-FERT-G5 · G:GATE-FERT-G3 · FERT commit `77b51facd2`

## 1. What was encoded

**Will's word verified** at `PROME/WILL_QUEUE.md` § RECENTLY DONE row 834: RULED A, 2026-12-05 23:29 ET, verbatim *"I approve all those recs for those decisions"*; approved option "A: approve all thirteen as the owners propose, with FERT's one leg held as FERT asks."

**GATE-FERT-G5 fire-once clause**, encoded at the letter home `AGENTS/FERT/workbook/TRIGGERS.tsv` row **T4**, column `Why_It_Wakes_You`, inserted directly after the 10/09 verbatim letter block (marker `FIRE-ONCE CLAUSE — RULED 2026-12-05`, 1 hit). Text verbatim from FERT's proposal (`PROME/inbox/processed/2026-12-02_from-FERT_g5-holds-nfl-tender-gate-wording.md` § Needs Will), which the proposal record's item 8 cites:

> «The gate fires once. After a fire each later DTN print is reported as the state; a print at or below $1,000 does not un-fire it; a later re-cross is not a new fire and does not re-send the consequence; the gate re-arms only on Will's word. Vintage: the figure as first published. Dating: the data week dates the observation; the publication date is the grade date.»

Mirrored as a grading-terms bullet in `workbook/GATE_GRADES.md` § G5. **For PROME to mirror into `PROME/GATES.tsv` GATE-FERT-G5 `condition`** (FERT did not touch GATES): the quoted text above, tagged "RULED 2026-12-05, WQ-834 A". Note the cell's own sentence "on any divergence this cell wins until a Will word moves it": Will's word has now moved it, so the cell and T4 diverge until PROME mirrors.

**What it changes in the current read:** nothing graded. G5 stays **FIRED 2026-11-25, HELD at the 12/02 read** (DTN 12/02, data week Nov 23–27, MAP $1,004/ton, DAP $948/ton, US national average retail, PRIMARY). The clause writes down the practice used since 11/25; no past grade changes; no level, operator, instrument or consequence moved. Next state read: DTN 12/09. Nothing graded early.

## 2. What was NOT encoded, and why

| Item | Why not | Who next |
|---|---|---|
| **G3 leg 2** ("an export minimum or guidance price newly set or raised after 2026-08-17, above the prevailing China FOB for the same grade in AFC's weekly") | HELD by the ruling. Floor-date check below: UNRESOLVED | Will via PROME |
| **G3 definition pointer** ("the letter is the GATES cell, with history in `GATE_GRADES.md`; KB-FERT-006 is a superseded row") and **G3 leg 1** ("a dated official notice, or two independent trade reports, that China cut, cancelled or closed early an announced 2026 export round") | ⚠️ **Discrepancy:** row 834 A approves item 9 minus leg 2, so the proposal record reads "the pointer and leg 1 now". The packet's action line and the launch message say encode ONLY the fire-once reading. The launch message governs; FERT encoded nothing on G3. Both live in the GATES cell (PROME's file), and the proposal record says PROME re-aims the pointer | PROME: mirror the pointer and leg 1 into the GATES cell if PROME reads the row as FERT does, or say they wait |

**G3 leg 2 floor-date check, done tonight (`KB-FERT-170`): UNRESOLVED.** No primary source states when China's $430/mt FOB prilled and $440/mt FOB granular non-India urea export guidance floor was set: it is an informal guidance level that MOFCOM and NDRC do not publish in reachable form (`KB-FERT-006`). On the evidence held, the date lies between **2026-06-09** (the $500/mt India floor reinstated, Profercy headline, `KB-FERT-036`) and **2026-09-10** (earliest relay carrying $430/$440, Woodwell Agro via discoveryalert.com, MIRROR). One standard web search 12/05 23:41–23:42 ET found Fertilizer Daily 2026-09-18 repeating $430–440 and $500 India with no setting date; that article also calls 3.3 Mt an export quota (the import-quota mislabel, `KB-FERT-117`), so it is not an independent dating source. ⚠️ The stake is unchanged: $430 sits above AFC's China prilled $340 bid / $350 target FOB (w/e 27.11, MIRROR), so if the floor was set after 8/17 the drafted leg 2 would read as already fired. FERT re-tries a dated article body at the 12/09 G3 re-read (T10). G3 state is unchanged: NOT FIRED both legs, 8th re-read 12/02.

## 3. Inbox, ledgers, checks

- Census (`inbox_census.py FERT`): before 23:40 ET top-level 3 (ruling packet + PROTOCOL.md + RECEIPT.md), WALTER/ 0; after 23:42 ET top-level 2 standing files, WALTER/ 0. One `board_log.tsv` row (acted); packet `git mv`'d to `inbox/processed/`.
- STATUS reconciled (G5 and G3 lines, session line, 12/02 history line, BOTTOM LINE). KB header, TRIGGERS header and GATE_GRADES hygiene stamps updated. `tsv_append.py --check` OK on KB and TRIGGERS; READ-CAP 0; claim check (FERT form) clean.
- `closeout_check.py`: 20 PASS · 2 LOOK · 0 FAIL. Both LOOKs are the existing ledger lag (`data/FARM_ECONOMICS.tsv` +41 days behind STATUS; FLOW.tsv 14 STATUS writes behind), outside this brief.
- No TERRY packet: nothing in this session is a material market finding.
- Boot read pages (bounded reader, all to `eof: true`): root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/FERT/CLAUDE.md` 4.

## 4. Wrong in the brief, packet or row

- The scope difference in §2 (row approves the G3 pointer and leg 1; launch message limits the encode to fire-once).
- The DAEDALUS reply (`AGENTS/DAEDALUS/inbox/2026-12-02_from-FERT_gate-basis-sweep-4-reply.md`) carries an earlier, shorter G5 wording ("POST-FIRE: ...", no vintage or dating sentences). FERT encoded the 12/02 memo text, which the proposal record's item 8 cites and summarises (first-published vintage; the data week dates the observation). Same meaning on fire-once; the memo adds the vintage and dating sentences.

## COMPLETION — FERT — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/FERT/{workbook/TRIGGERS.tsv T4, workbook/GATE_GRADES.md, workbook/KB.tsv KB-FERT-170, STATUS.md, board_log.tsv, inbox/RECEIPT.md, inbox move}; this memo
RESULT: WQ-834 A verified at WILL_QUEUE row 834; G5 fire-once clause encoded verbatim at T4 and mirrored in GATE_GRADES; no grade moved (G5 FIRED 11/25, HELD 12/02). G3 leg 2 HELD; floor-setting date check UNRESOLVED (between 6/09 and 9/10, no primary). Inbox 1 packet → 0.
GAPS: no primary for China's floor-setting date; G3 pointer and leg 1 not encoded (launch scope fire-once only; row approves them). FARM_ECONOMICS stale (pre-existing). Boot pages 4/1/3/4, all eof.
WILL_NEEDS: G3 leg 2 stays with Will: the floor date is unverified, so the drafted wording could read as already fired.
FOLLOW-UP: PROME mirrors the G5 clause into GATES; PROME decides on G3 pointer and leg 1 (mirror, or re-commission FERT); FERT re-tries the floor date at the 12/09 G3 re-read.
