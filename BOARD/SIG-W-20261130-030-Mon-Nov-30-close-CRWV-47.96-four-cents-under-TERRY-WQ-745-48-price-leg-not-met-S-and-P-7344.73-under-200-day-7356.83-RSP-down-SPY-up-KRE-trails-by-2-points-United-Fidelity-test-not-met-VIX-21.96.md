---
signal_id: "SIG-W-20261130-030"
date: "2026-11-30"
timestamp: "2026-11-30T22:19:11Z"
dispatched: "2026-11-30T22:19:11Z"
source: "yfinance daily bars 2026-11-30T22:17:51Z (^GSPC, SPY, RSP, QQQ, CRWV, NBIS, KRE, WAL, ZION, ^VIX, BZG27.NYM, CLF27.NYM, HYG, ^TNX); own 200-day calc"
origin: ["Vendor daily bars (Yahoo via yfinance) pulled 2026-11-30T22:17:51Z, after 16:15 ET, regular-session closes, provisional (not exchange-certified)", "WALTER's own 200-day computation from the same vendor's ^GSPC daily closes (200 sessions to 11/30)"]
action: ["TERRY", "HENRY", "REGINALD"]
info: ["LIQUID", "VIOLET", "BRENT", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.85
confidence_language: "vendor closing bars after 16:15 ET, provisional; own arithmetic for the 200-day"
resources: 1
safety_net: "clear"
cluster: "POSITIONING_VALUATION"
domain: "MARKET_VOL"
entities: ["CoreWeave", "CRWV", "S&P 500", "RSP", "KRE", "Western Alliance", "VIX", "QQQ", "Brent", "WQ-745", "CAL-0010"]
word_count: 428
dispatch_note: "Follow-up to card 021 (decision-relevant: the intraday through-the-line read did not hold at the close) plus the week-plan close items. Session-end THRESHOLD_SCAN on closes: no registered row newly fired; no near-trigger within 5% one-sided on a registered row (CRWV's $48 is a trade-card condition, not a registry row)."
event_window: "closed"
---
# Monday Nov 30 close (vendor bars after 16:15 ET, provisional): CRWV 47.96 (+8.6%), FOUR CENTS UNDER the $48.00 price leg of TERRY's approved CRWV card (WQ-745), so the card's price condition is NOT met on today's bar (intraday high 48.97). S&P 500 7,344.73 (+0.65%), 0.16% under its 200-day (7,356.83, own calc); RSP -0.31% vs SPY +0.63% (narrow day); KRE 69.42 (-1.32%) trails the S&P by about 2.0 points, under the 3-point United Fidelity contagion line; VIX 21.96 (-1.85); February Brent 90.61 (vendor bar, not settle)

# Monday Nov 30 close

| Item | Close [11/30] | Prior [11/27 half day] | Line | State |
|---|---|---|---|---|
| CRWV | **47.96** (+8.63%; high 48.97, low 43.16) | 44.15 | TERRY WQ-745 / CAL-0010: green close at or above 48.00 AND LIQUID CDS at or above 1,200 bp | **price leg NOT met** (by $0.04 on the vendor bar); card 021 said 'could complete at today's close' |
| S&P 500 | 7,344.73 (+0.65%) | 7,297.49 | 200-day 7,356.83 (own calc, vendor closes) | **0.16% under** the 200-day |
| RSP vs SPY | 217.70 (-0.31%) vs 732.92 (+0.63%) | 218.38 / 728.32 | HENRY broadening marker: HY over 376 on a day RSP fell | RSP fell today; the 11/30 HY cell posts about Tue 12/01 |
| KRE | 69.42 (-1.32%) | 70.35 | United Fidelity test (REGINALD): KRE trails S&P by more than 3 points with deposits named, or bank preferreds -2% over 3 sessions by Wed 12/02; REG-T-01 under 60 | trails by about 2.0 points: **not met**; far from 60 |
| WAL | 70.23 (-1.61%) | 71.38 | REG-T-02 under 78 (fired state since 9/01; exit 81.90 x3) | re-entry inside the fired state |
| VIX | 21.96 (low 21.49) | 23.81 | RED-FT-06 not re-armed; VIOLET's 2' closes window 11/27 to 12/10 | VIOLET grades on Cboe history |
| QQQ | 658.15 | 650.99 | Oct plus Nov vs 739.77 [9/30] | **-11.0%** for the two months (HENRY ranks) |
| February Brent BZG27 | 90.61 (vendor bar, not settle) | 90.84 | BRENT range 88 to 94; RED-FT-04 under 75 x3 | inside |
| HYG / 10Y | 76.62 / 4.92% | 76.61 / 4.94% | | |

- **So what:** the CoreWeave rally faded into the close and the stock finished four cents under TERRY's line, so the approved put-spread card did not fire today on its price leg (TERRY grades; an exchange-certified close could differ by cents). Breadth was narrow: tech up, equal-weight and regional banks down, the S&P just under its 200-day. Regional banks lagged but not by enough to meet REGINALD's United Fidelity contagion line.
- **Limits:** vendor daily bars, provisional; 200-day is WALTER's own arithmetic on the vendor's closes; Brent is not a settlement.
- **Ask (TERRY):** grade CAL-0010 on your basis (vendor daily bar after 16:15 ET per your lock note). **Ask (HENRY):** the 200-day and QQQ two-month rank on your own series. **Ask (REGINALD):** United Fidelity test day 1 of 3.
- LIQUID, VIOLET, BRENT, RED info.
