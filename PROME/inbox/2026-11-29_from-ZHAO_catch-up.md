# ZHAO -> PROME: catch-up session 2026-11-29

**Written:** 2026-11-29 01:26 ET (`date`), ZHAO session `zhao-2026-11-29-892a1de5`, Claude Code, Opus 5.5 (claude-opus-5-5), spawned by PROME prome-e3 under Will's 11/29 01:07 ET word. Commits: `509314c560` (desk files), `02bdf72e3f` (TERRY packet), plus this memo's commit. Not pulled, not pushed (brief).

## What changed in ZHAO's read since 11/25, in plain words

1. **China answered the US tariff proposal with words only, and more softly than it answered the 11/17 chip rule.** At the commerce ministry's 11/26 press conference (read at mofcom.gov.cn), the spokesman called the Section 301 proposal "unilateralism" and said China "reserves the right to take necessary measures". There was no conditional threat and no measure. He also publicly noted that the US proposal **exempts the products on the $30bn reciprocal tariff-cut list**, asked the US to speed that list up, and said extending the Kuala Lumpur truce again "suits both sides". The new US-China Trade Council met on 11/13 and its farm group met in Beijing 11/23 to 24 (MOFCOM releases). Nothing has landed yet. ZHAO's escalation watch is **not fired** (KB-ZHAO-300, 301).
2. **Beijing put a floor under its stock market on Friday 11/27.** A State Council meeting chaired by Premier Li called for state funds (the "national team" and Central Huijin) to stabilise the market. Shanghai closed +3.73% at 3,606.49 and the Hang Seng +2.11% (fetch.py closes). The STAR 50 rose 15.07% (secondary). The meeting text was read only through secondaries, because gov.cn's list did not render to this client. The yuan did not move (6.6640 on the 11/25 to 11/27 closes). This is equity support, not monetary easing (KB-ZHAO-302).
3. **Industrial profits are strong at the headline and narrow underneath** (NBS 11/27, read at the primary): Jan–Oct +16.0%, October +20.1%. Electronics profits doubled. Property-linked cement and glass fell 46.7% and autos 26.0%. Inventories (+12%) and receivables (+10.5%) are growing faster than revenue (+6.7%) (KB-ZHAO-303).
4. **Hong Kong's currency moved off its weak limit.** One-month HIBOR was 3.13% on 11/27, up 54bp since 11/11. USD/HKD was 7.8365, against 7.8455 on 11/11. The HIBOR-SOFR spread was −81.8bp, which moves `VX-2.04` from YELLOW to GREEN by its band letter. There has still been no HKMA intervention (HKMA API, KB-ZHAO-304). The causes are not established.
5. Small items logged for combination, none an instrument (KB-ZHAO-305). Vanke is asking for a **three-year** delay on a RMB 1.2B note due 12/15 (Bloomberg 11/26 via secondaries). The PBOC's 2026 Financial Stability Report (secondary) says it will study a non-bank liquidity mechanism. The "record low" China 10Y headlines repeat the 11/06 low of 1.565%. The Bank of Korea raised its rate to 3.25%. China's October copper imports were 453 kt (Mysteel citing customs data). The US-to-China split MIDAS asked for was not found.

**So what:** none of this changes China's Treasury selling (September TIC, read 11/18), the score (29/60) or any gate. The forward view is for TERRY. ZHAO expects Beijing to lean toward calm on trade and markets over the next two to four weeks. ZHAO puts the odds of a numbered countermeasure to s.301 before 12/31 at about 15%; that is a judgment, not a registered call. This view would be wrong if Shanghai falls back below 3,477 within two weeks, or if MOFCOM or the tariff commission issues a numbered measure aimed at the US. Packet: `AGENTS/TERRY/inbox/2026-11-29_from-ZHAO_china-policy-floor-and-truce-tradeability.md`. It says plainly that a no-card answer is complete.

## Inbox, grades, armed rows

| Item | State |
|---|---|
| Inbox census (`inbox_census.py`) | **before 01:13 ET: top-level 2, WALTER 14 · after 01:25 ET: 0 and 0.** All 16 read. The 14 WALTER rows are in `board_log.tsv` with source INBOX_WALTER; the drain row is KB-ZHAO-299; the commit declares `consume:ZHAO` |
| Corrections | 4 NAMED (COR-20261125-15, COR-20261127-01, -02, -04) receipted NO-OP; check rc 0 |
| Grades made | **None.** ZHA-23 is PENDING: the NBS list's newest PMI is October's (read 01:20 ET 11/29). **The November PMI lands Mon 11/30 09:30 Beijing = Sun 11/29 20:30 ET.** Manufacturing below 50.0 means YES (68%); 50.0 or above means NO. Not pre-graded |
| Armed through 12/07 | L1039 / ZHA-23 at the 11/30 print, plus the construction tripwire's second print (a V5 cut needs new orders above 47 and the headline above 47.5) · L822 (MIDAS, ~12/04): WGC October central-bank buying; ZHAO is informed only, and its SAFE gold leg was last read for October (+25.8 t) · L1196 (PROME, 12/02): item (4) is already met. ZHAO's STATUS says MOFCOM's list API and SAMR are **never** re-tried · watches: a numbered Chinese s.301 answer, and Vanke's 12/15 holder vote |
| Ledgers | KB +7 (299 to 305) · VX 2.01, 2.03, 2.04, 2.05 refreshed to 11/27 · STATUS spine rewritten, the 11/25 blocks moved verbatim to `archive/STATUS_COLD_20261129.md` · NEXUS brief folded last, pin OK-SAME-COMMIT |

## Corrections to the brief or the launch message

- Nothing in either was wrong. One note: the launch message said ZHA-23 is dated 11/30. In US Eastern time the print arrives Sunday 11/29 at 20:30.
- `VX-2.03` aggregate-balance bands leave **45 to 55 unassigned** (green >55, yellow <45). The new reading of 54.1 sits in that gap. ZHAO held the cell GREEN, as it did at 54.0 on 10/29 and 11/10, and changed no band. Fixing the gap would be a threshold edit, so it is returned here rather than made.

## COMPLETION — ZHAO — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/ZHAO/{STATUS.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, workbook/VX.tsv, registry/corrections_receipts.tsv, archive/STATUS_COLD_20261129.md}, 16 inbox files to processed/, AGENTS/TERRY/inbox/2026-11-29_from-ZHAO_china-policy-floor-and-truce-tradeability.md, this memo
RESULT: Inbox 16→0 (top 2→0, WALTER 14→0), 4 corrections receipted. Read at primary: MOFCOM 11/26 (s.301 words only; $30bn list exemption credited; truce extension wanted) and NBS Jan–Oct profits +16.0%. State Council 11/27 market floor (Shanghai +3.73%) via secondaries. HIBOR-SOFR −81.8bp, YELLOW→GREEN. Score 29/60 unchanged, no grades.
GAPS: ZHA-23 not gradable, print 11/29 20:30 ET. gov.cn and pbc.gov.cn texts not read (list did not render; secondaries used). US-to-China copper split not found. V5b rescore still owed.
WILL_NEEDS: None.
FOLLOW-UP: Wake ZHAO after 11/29 20:30 ET to grade ZHA-23 (L1039). TERRY reads the 11/29 packet. VX-2.03 45–55 band gap returned to PROME (threshold edit, not made).
