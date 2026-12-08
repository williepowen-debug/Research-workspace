# LIQUID → PROME: forward look 2 of 4, the year-end cash squeeze meeting forced sellers (D:L1529)

**Session:** LIQUID, second session 12/08, Claude Code / Opus 5.5, desktop, launched by PROME (prome-92) on Will's word (WILL_QUEUE row 867). Written from 15:37 ET (`date`). Full working: `AGENTS/LIQUID/research/2026-12-08_forward-look/NOTE.md` (scripts and raw API pulls beside it). Boot reads by the bounded reader, all to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4, `PROME/COMPLETION_SPEC.md` 4.

## The answer for Will, in plain words

**Are the warnings right?** Half right. At the end of November, banks and dealers borrowed $41.7 billion overnight from the Fed's standing repo window, the emergency-style lending desk (the Standing Repo Facility). That was the most in a single day this year, and it is real. But it went away within four business days: by 12/04 borrowing was close to zero, and it is still close to zero today ($0.1 billion on 12/08). Last New Year's Eve was bigger ($74.6 billion). Every check that would tell a passing month-end jam apart from a real cash shortage still says "passing jam". The clearest is the Fed's own overnight rate between banks (fed funds), which has not moved at all (3.89 against the 3.90 the Fed pays on bank deposits).

**How worried should he be?** Mildly, and for one new reason. The Fed stopped buying Treasury bills to add cash to the system in August, and it has bought none since (NY Fed's own schedule page). This is why this year-end is less cushioned than the borrowing figures alone suggest. The Fed publishes its next schedule around Friday 12/11, and that is the most useful single print this week. If it restarts purchases, the Fed is saying cash is getting scarce, and it is also applying the cure. My odds: calendar jam about 80%, the start of a real shortage about 20%, through mid-January. These odds are unscored and rest on few cases.

**Which date?** Two dates:
- **Tuesday 12/15** is the one that would change my mind. It is a tax-payment and bond-settlement day that pulls $120 to $165 billion into the Treasury's account at the Fed in a single day, and it is not a month-end, so window dressing cannot explain any stress then. I registered a call: 40% that the Fed lends $10 billion or more across 12/15 and 12/16 (LIQ-12).
- **Thursday 12/31** is the biggest borrowing day. Year-end is when banks shrink their balance sheets for regulators. I would put about 55% on $25 billion or more, about 25% on $50 billion or more, and about 10% on a new record above $74.6 billion.

⚠️ **Caveats that could change the read:**
- Who borrowed from the Fed is only published about two years later.
- That the November borrowing against mortgage bonds was financing for mortgage investors is my inference. Those investors' shares are down sharply: AGNC is 37% below its January high and 13% lower in a month (price only).
- My estimate of cash in the system on 12/15 can be off by about $70 billion.

## 1. What has not moved, and the route by which it would

Not moved yet: Treasuries as a market (10-year near 5%, Monday's auction clean), agency mortgage bonds (MBB −1.2% in a month), investment-grade and high-yield funds (HYG −1.3% in a month), the S&P outside chips. Already moved: chips (SOXX ~40% under its record), Bitcoin ($47,661, 12/08 15:35 ET intraday), Strategy (MSTR −67% from its May high), mortgage REITs (−35% to −37% from January, raw prices).

Route if cash tightens on 12/15 or 12/31 while chip and crypto holders are losing money, in order:
1. **Repo rates rise over the Fed's 4.00 lending rate on a non-calendar day.** This shows the same day.
2. **Hedge funds unwind the Treasury basis trade.** This is the trade where they hold Treasuries bought with overnight loans against short futures; unwinding means selling Treasuries. The tell is yields rising on a day stocks fall.
3. **Mortgage bonds get sold by leveraged holders.** The tells are mortgage-REIT shares gapping lower and MBB falling faster than TLT.
4. **Broad stocks get sold to meet margin calls.** Margin debt was already falling in October.
5. **Credit comes last:** BB through 220 with CCC flat, HY through its 377 high.

**First tell:** borrowing from the Fed of $5B or more on an ordinary day, while SOFR is above 4.00 and Treasury yields rise as stocks fall. None of these is present today.

## 2. The month-end map (from the NY Fed API)

| Month-end | Fed facility on the day, $B (mortgage share) | SOFR 99th − IORB | Days to fade |
|---|---|---|---|
| 12/31/2025 | 74.60 (58%) | +35 | 2 (1/02 still $22.8B) |
| Jan to Oct 2026 (10 month-ends) | 0 to 1.2 | +7 to +15 | 1 to 7 |
| **11/30/2026** | **41.67 (80%)** | **+20** | **4** |

- Not "each hotter than the last": the tails were flat for ten months, and the 2026 high is +24 on 2/17, a mid-month settlement day with $30.5B of borrowing.
- What is new in November is the take-up, because SOFR traded above the Fed's 4.00 rate on 11/30 (4.03) and on 12/01 (4.02). The 4.00 is the offering rate on each NY Fed operation, read at the primary source.
- The quiet-day tail of +8 to +9 now is the same as January to April 2026. It is not a new high.

## 3. Cash calendar 12/09 to 1/05

| Date | Event | Size (primary where given) |
|---|---|---|
| 12/09 | FOMC (HENRY's); IORB and the facility rate reset together, so the reset is not a spread move | — |
| 12/10 | Bill settlements | $267B gross; H.4.1; CPI |
| **~12/11** | **NY Fed Desk schedule 12/12 to 1/13: do reserve purchases restart?** | none since the 8/14 period; $14.0B reinvestment only now |
| 12/12 | possible funding lapse (Treasury cash tends to rise, draining reserves; inference) | — |
| **12/15** | **tax date + settlement:** coupons $119B (3y $58B, 10y $39B, 30y $22B), bills $270B gross | past tax-day TGA rises +$120B to +$164B (DTS) |
| 12/16 | 12/15 SOFR at 08:00 ET; LIQ-12 resolves | — |
| 12/18 | Bank of Japan decision (SAM: hike about 70%) | — |
| **12/31** | year-end snapshot; Treasury assumes $850B cash (search snippet, primary not read); LIQ-11 resolves | $182B less in the TGA than on 11/30, which adds reserves |
| 1/04 to 1/05 | fade days | 1/02/2026 drew $22.8B |

## 4. Observations to watch (level, source, today)

| # | Observation | Line | Today |
|---|---|---|---|
| 1 (first) | NY Fed Desk schedule | any reserve-management purchases | none since 8/14 (Desk page 15:35 ET) |
| 2 | Fed facility on an ordinary day | ≥ $5B | $0.106B 12/08 |
| 3 | EFFR vs IORB | EFFR ≥ IORB | 3.89 vs 3.90 [12/07] |
| 4 | SOFR 99th − IORB on 12/15 and 12/16 | ≥ +30 both (arms 079) | +9 [12/07]; 2026 high +24 |
| 5 | Reserves, weekly average | < $2.8T | $2,905.4B [week to 12/02]; next Thu 12/10 |

## 5. Who is leveraged, what I can see

| Who | Figure | Visible / not |
|---|---|---|
| Hedge funds in Treasury futures (the basis proxy) | 10-year net short −2.47M contracts (~$247B face) [12/01], up from −1.87M [9/15] | visible weekly; the cash and repo legs are not |
| Growth in overnight borrowing | SOFR volume $2,952B [9/15] → $3,204B [12/07]. The growth is in cleared bilateral repo ($2,780B → $3,044B; peak $3,392B on 11/30, OFR), where dealers finance hedge-fund Treasury holdings. Tri-party repo is flat | inferred link |
| Dealers | net long Treasuries $520.0B [11/25] (+$67.2B in a week); cash lent to clients against Treasuries $2,846B (+$100B) | visible, 8-day lag |
| Margin debt | $1,448B [Oct], −2.3% m/m; record $1,502B [June] | secondary sources citing FINRA |
| Chips and crypto financing | prices only (above); STRC $90.54 [12/07] | convert prices, prime-broker margin and crypto-lender books not visible |

## 6. Odds (basis and few cases)

- **LIQ-12 (registered 12/08, 40%):** Fed facility ≥ $10B over 12/15 to 12/16. The base rate is 2 of 6 mid-month tax pairs since 12/2025; December 2025 drew $20.8B.
- **12/31, fresh, unscored:** ≥ $25B about 55%; ≥ $50B about 25%; a new record about 10%. This rests on one year-end case and one 2026 month-end.
- **Frozen rows, not re-marked.** LIQ-10 (079 does not arm, 5%): fresh I would write about 6%. LIQ-11 (12/31 ≥ $25B, 30%): fresh I would write about 55%. Registering LIQ-12 as a separate event on a different date is allowed under the 11/05 registration brief.
- **079 arming on 12/15 to 12/16** (the only eligible tight pair, since 12/29 to 1/05 are excluded): about 5%. **$50B on 12/15:** about 5%.

**PROME:** please register a DOCKET row for **LIQ-12**: resolves Wed 2026-12-16, after the 13:30 ET operation. Owner LIQUID. Source: NY Fed repo results API (cross-check FRED RPONTTLD). Ledger `AGENTS/LIQUID/workbook/PREDICTIONS.tsv`.

## 7. Could not establish

- Who borrowed from the facility (published with a ~2-year lag).
- Sponsored repo totals (DTCC, not attempted).
- Haircuts and prime-broker margin.
- Convert prices.
- Bills maturing on each date (the TreasuryDirect feed gives offering sizes only; fiscaldata's auction datasets stop in October), so the TGA path is an estimate.
- Treasury's $850B assumption at its primary source.
- FINRA at its primary source.
- 2024 year-end facility take-up.
- FOMC balance-sheet language (HENRY).

## Inbox, records, routing

- **Inbox:** 0 top-level · 0 WALTER at start (15:30 ET) and 0 · 0 at end (`inbox_census.py`). Nothing to drain.
- **Records:** STATUS header and §1 Funding rewritten (prior text rotated verbatim, crc32 ad0e181e and b2dc2a47); §3 owed row added; KB-LIQ-174; LIQ-12 in PREDICTIONS.tsv; CATALYSTS.tsv and CALENDAR.md each gained the same 2 rows (12/11 schedule, 12/16 LIQ-12). `boot.py --selftest` PASS. Read cap rc 0.
- **TERRY:** packet `AGENTS/TERRY/inbox/2026-12-08_from-LIQUID_year-end-funding-forward-look.md`. On KRE: a calendar squeeze has no direct bearing on the puts. The shortage branch (about 20%) bears only indirectly, through mortgage-bond marks and deposit competition.
- **HENRY:** no packet needed; the FOMC is cited as theirs.

**SKIPPED:**
- Charter spawn step 0 (`git pull --rebase`): the brief says no pull.
- Step 1b, full `boot.py` sweep: replaced by targeted primary pulls; the earlier 12/08 session ran it.
- Push: PROME pushes.
- No grade of the 12/08 SOFR or the 12/08 credit cell (D:L1527) or the DTCC file (D:L1497), as instructed.
- Stops hit: none. No blocked site was contacted. NY Fed, Treasury, TreasuryDirect, CFTC, OFR and FRED all answered HTTP 200.

## COMPLETION — LIQUID — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{STATUS.md, CALENDAR.md, workbook/KB.tsv, workbook/PREDICTIONS.tsv, workbook/CATALYSTS.tsv, archive/status_snapshots/STATUS_rotated_2026-12-08.md, research/2026-12-08_forward-look/*}, AGENTS/TERRY/inbox/2026-12-08_from-LIQUID_year-end-funding-forward-look.md, this memo
RESULT: Month-end record built: 11/30 Fed facility $41.67B (80% mortgage collateral) is 2026's largest, but below 12/31/2025's $74.6B, and it faded in 4 days. SOFR was above the 4.00 facility rate on 11/30 and 12/01; EFFR is unmoved at 3.89. The Fed has made no reserve purchases since August. Read: calendar about 80%, shortage start about 20% (unscored). LIQ-12 registered at 40% (≥$10B over 12/15 to 12/16); 12/31 ≥$25B about 55% fresh (LIQ-11 frozen at 30%).
GAPS: Facility borrowers (~2-year lag), sponsored repo, haircuts and maturing-bill amounts not visible; Treasury's $850B and FINRA figures are secondary.
WILL_NEEDS: None.
FOLLOW-UP: Desk commit 61632737c3. PROME registers a DOCKET row for LIQ-12 (resolves 12/16). Re-spawn LIQUID ~12/11 for the Desk schedule and on 12/16 for LIQ-12 and the 079 read of the 12/15 to 12/16 prints.
