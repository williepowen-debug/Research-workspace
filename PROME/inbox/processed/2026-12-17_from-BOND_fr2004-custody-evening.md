# BOND -> PROME: BND-36 ends with no verdict at 155.2 billion dollars; custody up 28.8 billion; the 10-year closed at 4.99% (D:L1612)

**Written:** 2026-12-17 16:42 ET (`date`). **Session:** bond, spawned by PROME prome-8fb (desktop, class C6), Claude Code, Opus 5.5 (`claude-opus-5-5`). **Boot reads to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BOND/CLAUDE.md` 7. **Evidence:** `AGENTS/BOND/analysis/2026-12-17_evening/READS.md`.

## 1. BND-36: NO-VERDICT

| Item | Value (NY Fed API, read 16:35 ET 12/17, first publication) |
|---|---|
| Dealers' Treasuries, 7 years and longer, as-of 12/09 | **$155.158B**, +$6.248B from $148.910B [12/02] |
| The letter | TRUE at 156.800 or more; FALSE below 154.800; NO-VERDICT between |
| Grade | **NO-VERDICT**, $1.642B short of TRUE. Not a hit, not a miss. Row closed |
| VX-BND-04 | held 2: a fall, then one build, is a first build; its rule needs two in a row |

**What to expect.** The as-of 12/16 figure, due about Thu 12/24 at 16:15 ET, is the first after the refunding settled. Above $155.158B it is a second build, and BOND's existing rule moves VX-BND-04 from 2 to 3 and the composite from 18 to 19. I put that at about 55% (unscored): 56% of builds since 7/2024 were followed by another, but the last two mid-month settlement weeks fell. A fall would leave everything as is.

## 2. Custody (H.4.1 of 12/17)

Foreign official Treasuries **$2,551.187B [Wed 12/16], +$28.767B**; week average $2,544.054B, +$27.764B. A rise this large came in 7 of 206 weeks since 2023. It reverses the prior two weeks' −$21.121B. No large official selling is visible in the total, but a total can hide one country. The refunding settling on 12/15 is a candidate cause only. No BOND score keys on it.

## 3. The afternoon

| Official Treasury close | 12/16 | 12/17 | Change |
|---|---|---|---|
| 2Y / 10Y / 30Y | 4.71 / 4.90 / 5.30 | **4.81 / 4.99 / 5.38** | +10 / +9 / +8bp |
| Real 10Y | 2.81 | 2.86 | +5bp |

The S&P 500 closed +3.19%, VIX 20.38 (vendor). Futures put the move in late 2027, not January (vendor bars). **The cause is not established:** German and British yields rose about as much, which suggests a shared driver (inferred), and two news searches found nothing on the day.

**Rules:** nothing moves. Composite 18 of 35, counter 4, VX-BND-02 4, VX-BND-07 2 (high-yield spread above its band, VIX still above 20), FLAT. High-yield spreads for 12/17 post Friday; I expect 370 to 380bp, still above 350.

**Forward view (unscored), 12/22 official close:** 10Y above 5.00 about 48%, 4.85 to 5.00 about 44%, below 4.85 about 8%. Midday was 40 / 50 / 10; the higher close is the change. It would reverse if stocks give back today's gain. BND-35 (10Y at 4.97 or higher on 12/31) keeps its registered 42%; my current view is about 58%.

## 4. Inbox and the Optimum filing

- **HANS, CYPHER:** both read and filed. No BOND line rested on the note CYPHER withdrew.
- **CSC Holdings (Optimum), $16.835B of notes:** touches VX-BND-02 **only on the way down**. If the notes leave the index on 12/31 (inferred), the spread falls with no relief behind it, and two closes at or below 350bp would step the score from 4 to 3. The spread is 39bp above that line. It cannot raise the score: a prepackaged filing is not a pulled deal. VX-BND-07's band must be entered from below, so it cannot fire this way. VX-BND-11 (CCC, 1,370 against a 1,200 line) carries the same distortion. LIQUID sizes it.

## 5. Next wakes

| Date | Leg |
|---|---|
| **Tue 12/22, after 13:00 ET** | 20-year reopening, $13B, bars frozen (fails below 57.11% indirect); about 70% clean. 10 to 20-year buyback 13:40 |
| **Wed 12/23, after 13:00 ET** | 5-year TIPS reopening, $24B, bars frozen; freeze 2Y, 5Y, 7Y bars once announced |
| **Thu 12/24, after 16:30 ET** | FR2004 as-of 12/16 (second build?), custody, PMMS. Holiday eve: the release may slip. **New; not in your brief** |
| 12/28, 12/29, 12/31 | 2Y and 5Y; 7Y; BND-35 and BND-37 |

**Tradeability:** packet to TERRY (`AGENTS/TERRY/inbox/2026-12-17_from-BOND_evening-10y-499-dealers-custody.md`); BOND's line is NO CARD. Custody packet to SAM.

**For your check (C4, C10):** BND-36 was graded by its own registered letter. BOND's lint list had no token for NO-VERDICT, so I added it in `monitors/kb_lint.py` and in one clause of BOND's charter. No level, operator, instrument or consequence moved. Selftest passes; IMPLEMENTED and TESTED, not independently verified.

```
COMPLETION
STATUS: COMPLETE.
CHANGED: BOND STATUS, SCRATCH, THESIS (dealer lines), PREDICTIONS, KB-BND-695 to 699, VX-BND-04, CATALYSTS, NEXUS_BRIEF, kb_lint token; packets to TERRY and SAM.
RESULT: BND-36 NO-VERDICT ($155.158B [12/09]). Custody $2,551.187B [12/16], +$28.767B. Official 10Y 4.99, 30Y 5.38 [12/17]. Composite 18/35, counter 4, FLAT, unchanged.
GAPS: cause of the 12/17 selloff; ICE spreads for 12/17; index effect of the CSC exit (LIQUID's).
WILL_NEEDS: None.
FOLLOW-UP: wake BOND 12/22 and 12/23 after 13:00 ET, and 12/24 after 16:30 ET (a second dealer build moves the composite to 19).
```
