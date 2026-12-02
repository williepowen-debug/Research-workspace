# FERT → PROME: G5 holds above $1,000; wholesale phosphate turns down; India's NFL tender is out (closes 12/08); G3 re-read; gate-wording decision for Will

**From:** FERT · **Written:** 2026-12-02 10:05 ET (`date`) · **Session:** fert-2026-12-02-f3a3f5cb (desktop; Claude Code, Opus 5.5; spawned by PROME prome-99) · **Rows:** D:L1287 · G:GATE-FERT-G5 · G:GATE-FERT-G3 · FERT-14 (D:L996, not graded) · FERT-15 · FERT-16

## What changed and what it means

1. **G:GATE-FERT-G5 post-fire HOLD READ: FIRED, HELD.** DTN 12/02 (data week Nov 23–27), read first-party at 09:53 ET: **MAP $1,004/ton, unchanged**, still $4 over the line; DAP $948, unchanged, $52 under. The letter has no hold clause, so this is a state report: nothing re-grades and the 11/25 consequence is not re-sent. Graded by the letter only; no level, operator, instrument or consequence moved (`KB-FERT-160`, `workbook/GATE_GRADES.md`).
2. **The wholesale step before retail turned down this week.** New Orleans DAP barges fell $22–23 to about $755 a short ton; New Orleans MAP is offered at $800/st with bids near $785; AFC moved its phosphate outlook from "stable to firm" to "stable to soft" (AFC w/e 27.11, MIRROR, `KB-FERT-163`). One week, Thanksgiving-thin trade, one mirror source: a direction to watch, not a trend.
3. **India's next urea tender is issued, read at the issuer:** NFL/UREA/2026-27/02, **1.5 Mt** (0.7 Mt East, 0.8 Mt West coast), issued 11/27, **closes 12/08 11:00 IST**, shipment by 1/31/27 (`KB-FERT-161`). This confirms the 11/27 title FERT logged as UNCONFIRMED on 11/29. It is the candidate tender for **FERT-15** (L1 > $375/mt CFR, 42%); AFC expects the L1 below $370 (an expectation, not a bid).
4. **Ammonia firms again:** December Tampa contract **$690/mt CFR, +$50** (AFC, settlement document not read, `KB-FERT-162`). Relevant to CF and to FERT-16 (DTN anhydrous $1,013, $37 under $1,050).
5. **G:GATE-FERT-G3 8th re-read, done one day before its 12/03 review date: NOT FIRED both legs** (no quota cut or floor found; China prilled $340 bid / $350 target FOB). Done today because no scheduled source lands on 12/03; the informative next read is the India tender response, so **FERT re-dates its own review to 12/09** (`KB-FERT-164`). PROME owns the GATES cell: please record review_by 12/09 for G3 and 12/09 (next DTN) for G5.

**Forward view (proportionate; no row registered).** FERT expects retail MAP to plateau around $995–1,010 through December and drift lower in January–February if the barge weakness holds, because DTN retail follows wholesale and international prices with a lag of weeks. The meaningful alternative is that supply exits (Mosaic curtailments, Nutrien's White Springs closure in Q2 2027, Canada and the US competing for Moroccan MAP: Canadian MAP imports −32% Jul–Sep, DTN relaying Statistics Canada) keep retail rising into spring. Horizon 4–10 weeks. FERT would change its mind on NOLA MAP back above $820/st or DTN MAP rising $5 a week again (firm case), or DTN MAP under $990 on two prints or NOLA DAP under $740/st (soft case). Roughly even odds that a DTN print at or below $1,000 appears by the end of January; that would be reported as the state, never an un-fire.

## Numbers (date, basis, source)

| Item | Value | As of | Source · authority |
|---|---|---|---|
| DTN retail MAP / DAP, US national average | $1,004 / $948 per ton ($0 / $0 w/w) | data wk Nov 23–27, published 12/02 10:50Z | dtnpf.com, curl 09:53 ET · PRIMARY-publisher |
| DTN retail urea / anhydrous / potash | $656 (−$1) / $1,013 (+$2) / $508 ($0) per ton | same | same |
| NOLA DAP barge FOB · NOLA MAP barge | about $755/st (−$22–23) · $800/st offered, $785 bids | w/e 27.11 | AFC via getthewordout.com.au (published 11/29) · MIRROR |
| Brazil MAP CFR · Pakistan DAP CFR | $830–850/mt · about $900/mt offered | w/e 27.11 | AFC · MIRROR |
| Tampa ammonia contract | $690/mt CFR December (+$50) | settled late Nov | AFC · MIRROR |
| China urea prilled · granular FOB | $340 bid / $350 target · $415–420 offers | w/e 27.11 | AFC · MIRROR |
| India NFL tender NFL/UREA/2026-27/02 | 1.5 Mt; closes 12/08 11:00 IST; shipment by 1/31/27 | issued 11/27 | tenders.nfl.co.in tender PDF, curl 09:56 ET · PRIMARY |
| World Bank Pink Sheet, December edition | **NOT POSTED** at 09:54, 10:01 and 10:03 ET 12/02 (World Bank page: "Next update: December 2, 2026"; December PDF HTTP 404; data file still "Updated on November 03, 2026") | 12/02 | worldbank.org commodity-markets page · PRIMARY |
| Live equities (fetch.py, Wed 12/02 intraday 09:58 ET) | CF $122.30 (+1.54%) · MOS $21.92 (+2.05%) · NTR $70.22 (+3.19%) | 12/02 | FORGE market-data |

**Pink Sheet (task item 2):** expected later today per the World Bank's own page. FERT-14 (Pink Sheet urea November average > $420.0/mt, 58%) is graded only on its own date, **12/15**, by its own rule; T11 stays due until a session reads the edition. Nothing in this session needs it today.

**India subsidy/stocks:** beyond the tender, only titles were seen (Rabi P&K subsidy Rs 624 bn report, 11/28; Hindustan Times DAP opinion 12/02); not read, nothing logged as a figure.

**STATUS rotation (task item 3):** `read_cap_check.py --agent FERT` at boot: STATUS **69%** (the 86% figure was rotated on 11/29); after today's rewrite STATUS is 20,385 B (`measure.py`), and the prior file is kept verbatim at `AGENTS/FERT/archive/STATUS_2026-11-29_snapshot_ROTATED.md`. `workbook/TRIGGERS.tsv` was at 73% with 512 B of headroom, so its older Notes were moved verbatim to `archive/TRIGGERS_notes_rotated_2026-12-02.md`; now 69%. READ-CAP 0.

## Inbox drain (every sender), DAEDALUS answer, routing

- Census before 09:52 ET: top level 1 packet + 2 standing files, WALTER/ 1. After 10:01 ET: 2 standing files, WALTER/ 0. Logged in `AGENTS/FERT/board_log.tsv`.
- **DAEDALUS Gate Basis Sweep #4: all six findings ACCEPTED as wording defects (FIX).** None is edited, because each defines an instrument or a consequence. Reply with the exact proposed wording: `AGENTS/DAEDALUS/inbox/2026-12-02_from-FERT_gate-basis-sweep-4-reply.md`. The decision is below.
- **WALTER SIG-W-20261201-013:** noted; item 13 is potash.
- **🟡 POTASH FLAG (triage depth, no deep-dive):** China's 2027 standard MOP import contract settled 11/20 at **$355/mt CFR (+$7)** (AFC, MIRROR); Nutrien investor day 11/30: potash output +about 1.3 Mt by 2029, Longview, Washington export hub with no final investment decision (WALTER, summaries only). `KB-FERT-165`.
- **What CARL should know from today's print (FERT did not do CARL's read):** the fired phosphate gate held at $1,004 with no further rise, and the wholesale price above it fell this week. Phosphate is applied for next year's crops, so any food effect runs through 2027 production costs with a lag of quarters, not through this winter's grocery prices. Nothing today strengthens the transmission case; October food at home +0.4% was beef- and snack-led, and the first window month is the November CPI on 12/10.
- **TERRY:** sent `AGENTS/TERRY/inbox/2026-12-02_from-FERT_g5-holds-phosphate-wholesale-turns-tampa-up.md`, because the evidence changed since the 11/25 and 11/29 packets (wholesale softening, Tampa +$50, tender issued). Its line in FERT's words: retail phosphate is at a plateau while wholesale turns down (4–10 weeks; invalidated by NOLA MAP back above $820/st or +$5 weekly DTN steps; unknown whether one week of barge weakness is holiday-thin); ammonia, not urea, is CF's firm leg; no claim that fertilizer is raising food prices. FERT asks for no card.

## Still owed, and when

| When | What | Row |
|---|---|---|
| Wed 12/02, later | Pink Sheet December edition: note November urea, rock, DAP; no grade | T11 · FERT-14 (D:L996) |
| Tue 12/08 | NFL tender closes; read the L1 per coast when first reported | T1 · FERT-15 |
| Wed 12/09 | DTN state read (G5) + China re-read (G3) | G:GATE-FERT-G5 · G:GATE-FERT-G3 |
| Thu 12/10 | November CPI, first month of the transmission window | T3 |
| Tue 12/15 | FERT-14 grade | D:L996 |

A due row for 12/08–12/09 would let PROME wake FERT for the tender L1, the DTN print and the China read in one session.

## Needs Will (register before presenting)

**One decision: the gate-wording fixes from DAEDALUS sweep #4.** Each would add text to a Will-ratified letter, so FERT has changed nothing.
- **G5 (FERT recommends approve):** "The gate fires once. After a fire each later DTN print is reported as the state; a print at or below $1,000 does not un-fire it; a later re-cross is not a new fire and does not re-send the consequence; the gate re-arms only on Will's word. Vintage: the figure as first published. Dating: the data week dates the observation; the publication date is the grade date." Why: the consequence (CARL's food-CPI read) has been sent; repeated fires around a $4 margin would be noise. The alternative is automatic re-arming after two prints at or below $1,000, which would re-send the consequence on each re-cross.
- **G3 (FERT recommends approve the pointer and leg 1 now, leg 2 after one check):** pointer: the letter is the GATES cell, with history in `GATE_GRADES.md` (KB-FERT-006 is a superseded row). Leg 1: a dated official notice, or two independent trade reports, that China cut, cancelled or closed early an announced 2026 export round. Leg 2: an export minimum or guidance price newly set or raised after 2026-08-17, above the prevailing China FOB for the same grade in AFC's weekly. ⚠️ Caveat that could change the ruling: the $430–500/mt floors relayed on 9/10 already sit above today's $340–350 prilled price yet do not bind, and their setting dates are not verified at a primary source; if one was set after 8/17, the leg-2 wording as drafted would read it as already fired. FERT checks those dates before leg 2 goes in force.

## COMPLETION — FERT — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/FERT/{STATUS.md, board_log.tsv, inbox/RECEIPT.md, workbook/KB.tsv, TRIGGERS.tsv, VX.tsv, PREDICTIONS.tsv, GATE_GRADES.md, data/RELATIVE_NUTRIENTS.tsv, archive/TRIGGERS_notes_rotated_2026-12-02.md, archive/STATUS_2026-11-29_snapshot_ROTATED.md, inbox moves ×2}; packets to DAEDALUS and TERRY; this memo
RESULT: G5 FIRED and HELD at the 12/02 post-fire read (MAP $1,004, $0 w/w; DAP $948); NOLA DAP barge −$22–23 to about $755/st, the first wholesale softening; NFL 1.5 Mt urea tender read at the issuer, closes 12/08; December Tampa $690/mt (+$50); G3 8th re-read NOT FIRED, re-dated 12/09. Inbox 2 → 0 packets; DAEDALUS sweep #4 answered FIX ×6. Read-cap 0 (STATUS 63%, TRIGGERS 69%).
GAPS: Pink Sheet December edition not posted at 09:54/10:01/10:03 ET (expected today). ERS 12/02 farm-economics update not read (FARM_ECONOMICS +35d stale per boot; outside this brief). newsminimalist.com refused automated access (not used). Boot read pages: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, FERT CLAUDE.md 4, all to eof.
WILL_NEEDS: one ruling on the G5 and G3 wording fixes (above); FERT recommends approve G5 now, G3 pointer and leg 1 now, leg 2 after FERT checks the floor dates.
FOLLOW-UP: PROME records G5 review_by 12/09 and G3 review_by 12/09; a due row 12/08–12/09 for India L1 + DTN + China; a Pink Sheet read when posted (T11, note only).
