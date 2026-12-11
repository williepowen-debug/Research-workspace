# Robinhood capture, 2026-12-10 evening: TRANSCRIPTION

**Written:** 2026-12-10 18:58 ET (`date`) by PROME session prome-59 (laptop). **Source:** one image Will posted in PROME's chat at 18:57 ET 12/10 (prompt-hook clock), with the words "I have update here for you from robinhood". PROME saw the image; it is not stored in the repository.

## A. What the capture shows (every visible cell)

- Account label: **Individual** (no account number shown). Badge: Gold Card.
- **Account value $1,969.50.** Chart range selected: 1M. Under the value: **+$2,405.85 Past month** (green). No "Today" figure is shown on this view.
- **Buying power $1,176.50.**
- Panel "Options", six lines, then the "Lists" panel begins (so the options list is complete as displayed). No stock list, no cash line, no Recent list, no orders panel, no clock.

| # | Line as displayed | Expiry | Qty as displayed | Total return $ | Total return % |
|---|---|---|---|---|---|
| 1 | CRWV $44.5 Put | 12/11 | 1 Buy | -$89.00 | -35.60% |
| 2 | QQQ $640 Call | 12/11 | 1 Buy | -$158.00 | -39.50% |
| 3 | GME $27 Call | 12/18 | 2 Buys | -$2.00 | -4.76% |
| 4 | HYG $76 Put | 1/15/2027 | 2 Buys | -$30.00 | -19.74% |
| 5 | KRE $25 Put | 1/15/2027 | 1 Buy | -$52.00 | -98.11% |
| 6 | KRE $60 Put | 3/19/2027 | 1 Buy | +$30.00 | +15.23% |

Years on lines 1 to 3 are NOT SHOWN (INFERRED 2026). Marks, fills, fill dates and per-contract prices are NOT SHOWN.

## B. DERIVED cost and value (P/L $ divided by P/L %, the only whole-dollar fit; LABELLED DERIVED)

| # | Line | P/L ÷ % | Cost DERIVED | Value DERIVED (cost + P/L) |
|---|---|---|---|---|
| 1 | CRWV $44.5P 12/11 ×1 | 250.00 | $250.00 | $161.00 |
| 2 | QQQ $640C 12/11 ×1 | 400.00 | $400.00 | $242.00 |
| 3 | GME $27C 12/18 ×2 | 42.02 | $42.00 | $40.00 |
| 4 | HYG $76P 1/15/2027 ×2 | 151.98 | $152.00 (the mirror's cost, 11/27 list) | $122.00 |
| 5 | KRE $25P 1/15/2027 ×1 | 53.00 | $53.00 | $1.00 |
| 6 | KRE $60P 3/19/2027 ×1 | 196.98 | $197.00 | $227.00 |
| | **Sum** | | $1,094.00 | **$793.00** |

## C. Tie check

Lines $793.00 DERIVED + buying power $1,176.50 = **$1,969.50** = the account value shown. **TIES to the cent**, on the assumption that buying power is the whole cash balance (no cash line is shown).

## D. As-of

No clock on the capture. Posted 18:57 ET Thu 12/10, after the regular close; the marks are whatever Robinhood showed at that time (INFERRED: 12/10 closing or after-hours marks). NOT settles, NOT executable quotes.

## E. Deltas against the mirror (`git show HEAD:FORGE/STATUS.md`, the 12/02 intraday card)

| Line | Class | Note |
|---|---|---|
| CRWV $44.5P 12/11 ×1 | NEW | fill and date NOT SHOWN; Will's own trade unless he says otherwise; separate from TERRY's CoreWeave spread card (WQ-745), which is NOT FIRED |
| QQQ $640C 12/11 ×1 | NEW | fill and date NOT SHOWN; not TERRY's QQQ bounce-put card (that is a Jan-15 650/635 put spread, NO ORDER reported) |
| GME $27C 12/18 ×2 | NEW | fill and date NOT SHOWN; no desk covers it |
| KRE $60P 3/19/2027 ×1 | NEW | fill and date NOT SHOWN |
| HYG $76P 1/15/2027 ×2 | MARK ONLY | -$68.00 / -44.74% on 12/02, now -$30.00 / -19.74% |
| KRE $25P 1/15/2027 ×1 | MARK ONLY | unchanged, -$52.00 / -98.11% |
| QQQ $657P Dec-02 ×1 · USO $145C Dec-02 ×1 · QQQ $655P Dec-03 ×1 · CRWV $41P Dec-04 ×1 · USO $139C Dec-04 ×1 · DIA $509P Dec-11 ×1 | GONE | disposition NOT SHOWN (sold, expired or exercised not shown); nothing booked. The DIA line is dated after this capture, so it did not leave by expiry |
| T stock ×1 | UNKNOWN | no stock list shown, as before (D-20, NOT PURSUED) |

Account value $1,391.20 (12/02 intraday) to $1,969.50: +$578.30. Buying power $377.20 to $1,176.50: +$799.30. The "+$2,405.85 Past month" is the broker's own figure for the 1M chart range; its treatment of deposits is NOT SHOWN, so it is not a realized result.

## F. Post-snapshot events

None supplied by Will. PROME-supplied context, not broker-verified: 12/10 closes QQQ $632.60, CRWV $43.93, KRE $63.75 (vendor daily bars, PROME's dashboard pull and TERRY's memo, 12/10).
