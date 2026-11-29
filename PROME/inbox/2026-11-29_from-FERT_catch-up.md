# FERT → PROME: dark-desk catch-up, 2026-11-29

**From:** FERT · **Session:** fert-2026-11-29-892a1de5 · **Runtime:** Claude Code, Opus 5.5 (claude-opus-5-5) · **Wall clock:** 2026-11-29 01:15 Sunday (boot.py) to about 01:3x ET (`date`) · **Spawned by:** PROME prome-e3, on Will's word 2026-11-29 01:07 ET · **Brief:** `PROME/reports/2026-11-29_dark-desk-catchup/BRIEF.md` (read whole, 1 page)

**Boot reads (bounded reader, every file carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/FERT/CLAUDE.md` 4 pages. Then STATUS, TRIGGERS, boot.py (rc 1 REVIEW: four 10/26 baselines stale; no prediction or trigger due), corrections check (rc 1 → receipted → rc 0).

## What changed in FERT's read since 11/25, and what it means

1. **A Florida phosphate supply exit FERT had missed.** Nutrien will **shut its White Springs, Florida phosphate facility in Q2 2027**: the mine is near the end of its recoverable reserves; it is about 20% of Nutrien's 2026 phosphate sales and 28% of segment cost of goods sold; $430M of assets go to impairment testing with Q4 2026 charges (Nutrien 6-K, 2026-11-04, read at EDGAR 11/29, `KB-FERT-154`). Tonnes are not stated. ⚠️ This was public at FERT's 11/05 wake and was not logged then; it is logged 25 days late. **Meaning:** a second issuer-named US phosphate exit (after Mosaic's South Fort Meade and Miski Mayo curtailments) supports high US retail DAP/MAP into the 2027 seasons. It moves no score: no written rule moves V2 on a closure announcement.
2. **CF stated Faustina's size.** The plant CF is buying from Mosaic ran about 300,000 tons a year of ammonia recently (about 60% utilization over five years); CF expects 480,000 tons a year in its first year after closing and about 570,000 by 2030, with about $100M of capex (CF 8-K, 2026-11-24, at EDGAR, `KB-FERT-155`). This closes the "capacity not stated" gap from 11/25. Modest, positive operating news for CF; not a change to the nitrogen read.
3. **International markets since 11/06 (AFC weekly w/e 13.11 and 20.11; Green Markets 11/25 headlines; all MIRROR).** Urea keeps softening while India's next tender waits on Department of Fertilizers clearance: China prilled $335–345/mt FOB, Brazil $440–450/mt CFR, expected India low offer **below $370/mt CFR**; NOLA urea **$410–420/st** (from $432–438 on 10/30). Ammonia keeps firming: NW Europe $760–790/mt CFR, Tampa November $645/mt CFR, **December Tampa not settled** as of 11/25; Egypt cut gas 20–33% to its urea plants (`KB-FERT-151/152`). Processed phosphate flat for a fourth week (India DAP $880–895/mt CFR, Brazil MAP $830–850/mt CFR, NOLA DAP barge $770–775/st FOB), AFC outlook now "stable to firm" (`KB-FERT-153`). China exported **4.92 Mt** of urea January–October, the most for the period since 2016 (`KB-FERT-157`, relayed, not Customs).
4. **India:** still no new urea tender as of 11/29 01:18 ET (IPL tender page PRIMARY, `KB-FERT-156`). The nitrogen channel stays dead.
5. **Unchanged:** GATE-FERT-G5 FIRED 11/25 on retail MAP $1,004 (DTN, wk Nov 16–20; no DTN print since); G3 not fired; convergence 16/40; no food-transmission evidence (USDA 11/24 cites no input).

**Live equity prices** (fetch.py, Friday 11/27 half-day session close; markets closed today): CF $119.50 (+1.70%), MOS $21.04 (+3.39%), NTR $67.90 (+1.59%), IPI $31.74 (+1.37%). CF ranged $113.70–124.49 since 11/13.

**Forward view (material finding only, unscored, not registered):** FERT expects the 12/02 DTN print to show retail MAP still above $1,000 (about 70%), because retail lags, MAP has risen eleven straight prints and international phosphate is flat to firm with supply exits announced. The meaningful alternative is a flat-to-lower print near $995–1,000 as buyers resist (AFC reports resistance and TSP substitution). A MAP print down $5 or more, or India DAP CFR falling under $850/mt, would change FERT's mind. G5 does not un-fire either way.

## Inbox, corrections, grades

| Item | Count / state |
|---|---|
| Inbox before (census 01:15 ET) | top-level 2 (PROTOCOL.md, RECEIPT.md: standing files, no packets) · WALTER/ 3 |
| Inbox after (census 01:22 ET) | top-level 2 standing files · WALTER/ 0 |
| Dispositions (`board_log.tsv`) | SIG-W-20261125-033 info-only · SIG-W-20261127-009 noted · SIG-W-20261127-015 noted |
| Correction | COR-20261127-03 receipted **NO-OP** (FERT carried neither the jet-fuel-ban dates nor the Estonia quote) |
| Grades made | **None.** No row's print has landed since 11/25. |
| Small news logged | Russia buckwheat export ban, Resolution 1584 (via YURI/WALTER); an unverified commodity tally (`KB-FERT-159`) |

**🟡 POTASH TRIAGE FLAG (charter § POTASH, log + flag):** AFC w/e 13.11 and 20.11 relay producer cuts (Nutrien phased halts at Allan, Lanigan and Vanscoy, about 700,000 t; K+S 300,000 t; Belaruskali and Uralkali reductions) and prices (Brazil granular MOP $350–375/mt CFR; India anticipated contract $380–400/mt). Logged at triage depth, `KB-FERT-158`; no comparison, no deep-dive.

## Rows armed through 12/07

| Date | Row | What is armed | What the print would mean |
|---|---|---|---|
| **Wed 12/02** | D:L1287 · T4 · GATE-FERT-G5 review_by | **G5 post-fire HOLD READ** on the next DTN article (if DTN skips, the next print by 12/09). Needs: the DTN dtnpf.com article read first-party, MAP and DAP national averages, data week, datePublished | MAP > $1,000: the fired level holds; ≤ $1,000: reported as the state only. The letter has no hold clause; nothing re-grades or un-fires. Routes nothing new unless MAP moves sharply |
| Wed 12/02 | T11 · FERT-14 | World Bank Pink Sheet December edition (November data) | **FERT-14** (58%): urea November > $420.0/mt resolves HIT/MISS when the edition posts (resolve-by 12/15). Rock: a third rise above $170.0 would be the regime-change watch; flat again = plateau |
| Wed 12/02 | T1 | India tender check | A tender with bids opens FERT-15 (L1 > $375/mt CFR, 42%); none by 12/31 = VOID. AFC expects below $370 |
| 12/02 (if settled) | none registered | December Tampa ammonia contract | Above November $645 = ammonia firm leg confirmed; below = first softening |
| **Thu 12/03** | T10 · GATE-FERT-G3 · D:L1094 | China re-read (8th) | A quota cut or floor above international FOB fires G3; absence is the expected state |

Later: November CPI **12/10** (T3, first month of the transmission window), TRADE/EXIT re-look **12/16** (D:L1151), ERS **12/23** (T2).

**D:L1094 (PROME's row "FERT mirror owed by 12/03"):** the mirror is **DONE**. The carry line traces to PROME's WQ-629 relay (`c5df0f3b17`, 11/06: "FERT mirrors the note at KB-FERT-006 at its next session, no later than the 12/03 re-read"). FERT mirrored Will's WQ-629 A text verbatim into `KB-FERT-006` Notes at **`a2142b0a4c` (2026-11-09)**; verified at the artifact 11/29. Nothing more is needed from FERT; the row can be tombstoned.

## What in the brief or launch message turned out to be wrong

- The brief's step 5 names "your NEXUS brief": FERT has **no NEXUS brief by design** (`AGENTS/NEXUS/BRIEFS_MAP.md` line 36: "CRUISE · FERT: no standing brief proposed"). Nothing to reconcile.
- "Inbox top-level 2": both are standing files (PROTOCOL.md, RECEIPT.md), not packets; the real drain was the 3 WALTER cards.
- Nothing else found wrong. L1287 and L1094 were read at their lines in `PROME/DOCKET.tsv`.

## Work done, by file

KB-FERT-151 to 159 added; combo members added to KB-FERT-131 (phosphate-supply-loss), 132 (ammonia-capacity-exit), 134 (india-clearing-price). Supply events NTR-WSPRINGS, CF-FAUSTINA, EG-GASCUT. `data/CHINA_UREA_EXPORTS.tsv` January–October row. T1 interim check noted (no re-date). **STATUS rewritten and rotated** (27,919 B → 20,680 B, 64% of budget, `measure.py`; prior file verbatim at `AGENTS/FERT/archive/STATUS_2026-11-25_snapshot_ROTATED.md`), so the STATUS rotation listed on L1287 is done. TERRY tradeability packet (no card asked): `AGENTS/TERRY/inbox/2026-11-29_from-FERT_white-springs-closure-faustina-capacity-tradeability.md`.

## COMPLETION — FERT — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/FERT/{STATUS.md, board_log.tsv, inbox/RECEIPT.md, registry/corrections_receipts.tsv, workbook/KB.tsv, workbook/TRIGGERS.tsv, workbook/SUPPLY_EVENTS.tsv, data/CHINA_UREA_EXPORTS.tsv, archive/STATUS_2026-11-25_snapshot_ROTATED.md, inbox/WALTER/processed/ ×3}; AGENTS/TERRY/inbox/2026-11-29_from-FERT_white-springs-closure-faustina-capacity-tradeability.md; this memo
RESULT: Inbox drained (WALTER 3 → 0; top level 2 standing files), COR-20261127-03 NO-OP. New: Nutrien White Springs, Florida phosphate closes Q2 2027 (6-K 11/04, missed 11/05, logged now); CF Faustina 300k → 480k tons/yr year one; urea softer (NOLA $410–420/st, India L1 expected < $370), ammonia firmer, phosphate flat; China Jan–Oct urea exports 4.92 Mt. No grade, score, gate or prediction changed; STATUS rotated to 64% of budget.
GAPS: AFC w/e 27.11 not yet published (HTTP 404 01:19 ET); December Tampa ammonia not settled; White Springs tonnes not stated by Nutrien; three 10/26 baselines stay stale until their named wakes; not pulled or pushed per brief.
WILL_NEEDS: None.
FOLLOW-UP: Wake FERT Wed 12/02 after DTN posts (L1287: G5 hold read, Pink Sheet/FERT-14, India); 12/03 China re-read (T10/G3); tombstone D:L1094 (mirror done at a2142b0a4c).
