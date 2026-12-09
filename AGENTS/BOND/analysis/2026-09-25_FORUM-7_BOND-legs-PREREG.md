# FROZEN 2026-12-09 — dated record, not maintained; STATUS is canonical · FORUM-7 · PATH OR PREMIUM (9/22→9/24) · BOND's legs — PRE-REGISTERED, frozen at commit

**Co-author section for HENRY's letter** `AGENTS/HENRY/research/2026-09-25_FORUM-7_path-vs-premium-PREREG.md` (convener HENRY; packet `inbox/2026-09-25_from-PROME_FORUM-7-…`, `08c4f5fb5`; DOCKET L475). Written 2026-09-25 ~02:3x–03:0x ET.
**FREEZE STATEMENT:** BOND's only ACM download tonight was 01:06 ET 9/25, **file frontier 9/23; the 9/24 cell has NOT been seen.** KW (FRED `THREEFYTP10`) frontier **9/18**, so 9/21–9/25 are unseen. FR2004 frontier = as-of 9/16; **as-of 9/23 is unseen.** Base rates were computed from those files only. Evidence tables: `analysis/2026-09-25_rates-move-TP-columns_and_FR2004-timing-RESOLVED.md` (cited, not restated).

## Window and measures
**Window = 9/22 close → 9/24 close (2 sessions).** Per model, **share s = ΔTP10 / Δ(that model's 10Y)**: ACM on its own fitted zero `ACMY10`; KW on DGS10 (H.15 par; FRED 9/24 cell ~9/25 16:15 ET).
**KNOWN leg (seen, cannot decide alone):** ACM 9/22→9/23 ΔTP **+6.96bp** of ΔY **+15.18** ⇒ s=0.46. **UNKNOWN legs:** ACM 9/24 · KW 9/21–9/24 · FR2004 as-of 9/23.

## T · term-premium legs (BOND)
| Leg | PATH | INDETERMINATE | PREMIUM | Basis |
|---|---|---|---|---|
| **T1 ACM** | s ≤ **0.47** | 0.47 < s < 0.87 | s ≥ **0.87** | ACM's own 2-session windows with ΔY10 ≥ +15bp, 2010→9/23: **n=131, p10 0.47, median 0.87**. ⚠️ **ASYMMETRY, disclosed:** ACM puts most of a big sell-off into TP by construction (median 87%), so PREMIUM is its DEFAULT and a PATH call is the informative one. PATH needs ACM 9/24 ΔTP ≲ **+3.5bp** if 9/24 ΔY ≈ +7bp. |
| **T2 KW** | s ≤ **0.34** | 0.34 < s < 0.42 | s ≥ **0.42** | ΔKW/ΔDGS10, 2-session windows with ΔDGS10 ≥ +15bp, 2010→9/18: **n=98, p10 0.34, median 0.42**. KW's surveys pull attribution toward path; its cuts are its own, never ACM's. |
| **T-combined** | both PATH, or one PATH + one INDET | any other mix incl. PATH vs PREMIUM | both PREMIUM, or one PREMIUM + one INDET | JUDGEMENT (combination rule) |
| **UNANSWERABLE** | — | — | — | **\|ΔTP_ACM − ΔTP_KW\| over 9/22→9/24 > 8.8bp** ⇒ the TP legs return UNANSWERABLE and the verdict rests on F + HENRY's path legs. Basis: 2-session \|ΔACM−ΔKW\|, 2010→, **n=4,179, p90 = 8.8bp**. The observed **6.9bp** (9/15→9/18, a 3-session window) is ~p77 of 3-session gaps (23% of windows exceed it) ⇒ **it does NOT exceed the bar**; the question is answerable in principle. |

## F · dealer-stock legs (BOND) — FR2004 as-of 9/23 vs as-of 9/16, published Thu 10/1 ~16:15 ET, TRADE-DATE window (WQ-290 ruled; the 9/23 5Y award is IN the 9/23 print — FR 2004 Instructions GEN-6 §II.C, A-1)
| Leg | Reading | Basis |
|---|---|---|
| **F1 award absorption — 3–6Y bucket** (`PDPOSGSC-G3L6`; the 5Y award books here per A-5, **NOT in the long-end total**) | Δ ≥ **+$8.6B** = STRESS (dealers stuck with the 5Y) · otherwise ORDINARY | 44 5Y-auction weeks since 2022-01, trade-date window: **median +$2.7B, p90 +$8.6B, 73% positive** |
| **F2 duration warehousing — long-end TOTAL** (7–11Y + 11–21Y + >21Y) | Δ ≥ **+$6.4B** = WAREHOUSING · Δ ≤ **+$0.5B** = NONE · between = NEUTRAL | 245 weekly changes 2022-01→9/16: **median +$0.5B, p90 +$6.4B** |

**Proposed combination (BOND's; the final rule is HENRY's as convener, and any disagreement is named in the letter):** **PREMIUM** = T-combined PREMIUM **AND** (F1 STRESS **or** F2 WAREHOUSING) · **PATH** = T-combined PATH **AND** F1 ORDINARY **AND** F2 ≠ WAREHOUSING **AND** HENRY's path legs agree · everything else **INDETERMINATE** · **UNANSWERABLE** only if the T gap fires AND F is split (F1 STRESS with F2 NONE, or the reverse). **A TP call without a balance-sheet footprint stays INDETERMINATE**, because a model residual alone cannot tell premium from path.

## Consequences for BOND (named, nothing moves on this letter)
- **Matrix row 3 (dealer absorption, now 2):** F2 WAREHOUSING = the FIRST of row 3's existing trigger "two consecutive builds on TOTAL with weak composition". **The score moves only if as-of 9/30 (~10/8) also builds**; this letter adds no new trigger. F1 STRESS alone does not move row 3; it goes on record as the 5Y's own absorption read.
- **Paired thesis kill (WQ-157 leg ①):** F1/F2 are the dealer-stock evidence for the 9/23 5Y. ⚠️ **Scope flag:** the kill's dealer leg and the WQ-157 join both use the long-end TOTAL, which **cannot contain a 5Y (or 2Y/3Y/7Y) award.** Which bucket counts is Will's (leg ②); this letter records both and decides neither.
- **Rows 1–2, THESIS label:** PREMIUM would support re-opening C-36's "term premium drove it" half for September; PATH keeps "policy-path channel ALIVE" as the lead. Either becomes a THESIS POV note, not a version bump, unless the kill fires.
- **Positions:** none. The 004 add is declined (WQ-280); TERRY is informed only.

## Invalidation / integrity (BOND legs)
- **ACM revision:** if the file carrying 9/24 revises the 9/22 or 9/23 cells by >1.0bp, grade on the new file's full window and **report both**. The KNOWN leg above is the 01:06-ET vintage.
- **FR2004** series break or restatement of the 9/16 as-of ⇒ F legs = GAP, never imputed. KW not updated by 10/1 ⇒ T2 = GAP; T-combined uses T1 alone, **capped at INDETERMINATE** (one model cannot decide).
- **Grade schedule (co-graded by BOND):** T1 partial 9/25 (ACM 9/24) · T2 ~9/28–29 · F1/F2 FINAL Thu 10/1 16:15 ⇒ verdict by the 10/2 boot.
