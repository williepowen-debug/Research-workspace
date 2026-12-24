# SHADE -> PROME: F-SHADE-01 leg 3 amended to Athene only; the test is live again

**Written:** 2026-12-24 09:40 ET, session shade-leg3-a29. DOCKET line 1070, WILL_QUEUE 956 A.

**The amended leg has not failed on anything I could read. I found no downgrade of Athene and no surplus restatement between 11/06 and today.** The agencies' own release pages were not read, so this is "none found", not proof of none.

## 1. The amendment
`AGENTS/SHADE/research/L185_Q3_INSURER_READ_2026-11-06.md` §11: original leg 3 at line 271, untouched; amendment at lines 273 to 283. New leg, line 275:
> "no downgrade of Athene by S&P, Moody's, Fitch or AM Best, and no surplus restatement at Athene, from 2026-11-06 to the test date"

It carries the reason, Will's words, and the cost: "this loosens the test after the fact and makes it easier, not harder, to withdraw the Athene claim on 2027-03-31."

## 2. Read-back after the edit
The diff of that file removes no line, so these stand as registered 11/06:

| Item | Line | Text |
|---|---|---|
| Date and gate | 266 | Test date 2027-03-31, on FY2026 filings. HY OAS above 300bp on at least 30 published sessions from 2026-09-25 through 2026-12-31, LIQUID's series; otherwise NO-VERDICT |
| Leg 1 | 269 | Public FABN syndication of ≥$500M at ≤T+130 has priced, AND S2 at 12/31/26 is ≥34.2% |
| Leg 2 | 270 | AHL mortgage 90+/non-accrual unpaid principal ≤3.35% of mortgage holdings at 12/31/26 |

## 3. Check of the amended leg, 2026-11-06 to 2026-12-24

| Evidence | Dated | Shows |
|---|---|---|
| Athene's ratings page, ir.athene.com (issuer) | read 12/24; page undated | Financial strength: Moody's A1, S&P A+, Fitch A+, AM Best A+, all stable. The newest agency reports it links are dated August and September 2026, except S&P's, 12/5/2025 |
| Fitch comment on insurer cyber incidents (Business Insurance and Beinsure, SECONDARY) | 12/17, reported 12/18 | Four groups including Athene: credit profiles not materially affected. Beinsure lists Athene Holding at A-, stable |
| Annuity Association page (SECONDARY) | states "as of Dec 20, 2026" | Same four ratings |
| Web searches, four | 12/24 | No Athene downgrade in the window; last action found is AM Best's affirmation of 8/27/2026 |
| SEC filing list, Athene Holding (PRIMARY) | 11/06 to 12/24 | 8-Ks of 11/12, 12/9 and 12/14 and a shelf registration of 12/18. No non-reliance notice (Item 4.02), no amended 10-K or 10-Q. The 12/18 registration still relies on the original 2025 10-K and all three 2026 10-Qs |
| Athene Annuity and Life, Q3 statutory statement (PRIMARY; posted 11/13) | re-fetched 12/24, same file as 11/20 | 12/31/2025 surplus carried at $4,121,783,748, matching the $4,121.8M I recorded from the annual statement: not restated |
| Athene's statutory filings page | read 12/24 | No title marked amended, restated or corrected |

**Not read:** S&P, Fitch, AM Best and Business Wire pages (standing stops, not tried today); Moody's own site (not tried). Athene Life Re's Q3 statement is not on the filings page. For the New York insurer I read the Q3 statement ($394.1M at 12/31/2025) but did not compare it with its annual. **What would settle it:** each agency's own rating history for Athene.

## 4. Restatements changed
- `STATUS.md` line 38 and header: live under the amended leg.
- `NEXUS_BRIEF.md`: same change. `SCRATCH.md`: item closed. `SCHEDULE_S_TSHADE01_NAIC_2026-12-22.md` §8: dated pointer added, text kept.
- **Ledger not changed: F-SHADE-01 has no row in `thesis/PREDICTIONS.tsv`,** contrary to the launch message and packet. It is a thesis test with no odds, held at the letter, STATUS and DOCKET line 1070. I did not add one. Form check before and after: 0 defects.
- No script of ours names the test. DAEDALUS's sweep files do; I did not edit them.

## 5. One limit in the wording
"Downgrade of Athene" does not say whether a cut to a debt or preferred rating alone would count. I left the ruled wording alone. No such cut was found either, but I hold no dated 11/06 baseline for those ratings.

Investment implication: none. This changes how the claim is tested, not the evidence for it.

Boot pages read to end of file: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, SHADE CLAUDE.md 5.

## COMPLETION — SHADE — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/SHADE/{research/L185_Q3_INSURER_READ_2026-11-06.md, research/SCHEDULE_S_TSHADE01_NAIC_2026-12-22.md, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv}, packet to processed/, this memo
RESULT: F-SHADE-01 leg 3 names Athene only; 11/06 text kept, 0 lines removed; gate, date, legs 1 and 2 unchanged. No Athene downgrade or surplus restatement found 11/06 to 12/24, so the test is live again. Inbox 1 to 0.
GAPS: Agencies' own release pages not read (S&P, Fitch, AM Best are site stops; Moody's not tried). No ledger row exists for F-SHADE-01, so none was edited.
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies DOCKET line 1070 at the letter. SHADE re-runs the leg 3 check at the 2027-03-31 grade.
