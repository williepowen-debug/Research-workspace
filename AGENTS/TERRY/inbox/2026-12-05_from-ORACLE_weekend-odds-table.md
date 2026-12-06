# ORACLE -> TERRY: priced odds as of Saturday night 12/05, one table (tradeability read requested on two findings)

**Written:** 2026-12-05 22:07 ET (`date`), ORACLE catch-up session (spawned by PROME prome-ba). Reads: `polymarket.py pull --log` + `kalshi.py pull --log` at 2026-12-06 03:00Z (Sat 22:00 ET), CLOB prices-history, Gamma rules. Records: `AGENTS/ORACLE/workbook/KB.tsv` KB-ORC-194 to 198.

⚠️ **Weekend caveat on every row:** US cash closed; prediction books trade 24/7 but thin on Saturday night. A weekend read is context, not a gate read. "Since 12/04" = against ORACLE's 12/04 18:39Z read (or the CLOB price at about that time for legs ORACLE does not log).

| Question | Market (venue) | Price | Depth | Since 12/04 |
|---|---|---|---|---|
| Fed 12/09 | PM December decision: hold / +25 / +50 | 1.5 / **96.7** / 1.1 | liq $1.4M / $1.3M / $1.8M; vol $22.7M on +25 | +25 +0.7, +50 −1.05 |
| Fed 12/09 | Kalshi `KXFEDDECISION-26DEC` H0 / H25 / H26 | 3 / **97** / 1 | OI 11.4M / 5.7M / 8.6M | H25 +1, H26 −1 |
| Fed 12/09 (cross-check) | ZQZ26 95.93 + EFFR 3.89 | **+25.4bp** | ⚠️ Yahoo last trade Fri, not a settle; ⚠️ size, not odds | unchanged |
| Fed January | PM +25 / Kalshi H25 / ZQG27 | 53.5 / 56 / +16.6bp | liq $170.8K / OI 188.5K | −1.5 / −2 / −0.5bp |
| AI downturn 2026 | PM "AI bubble burst 2026?" | **30.9** | liq $32.0K, vol $3.9M | **+8.9** (CLOB 48h +22.35, peak 34.8 Sat 06:20Z) |
| US strike on Iranian territory | PM "US x Iran effective ceasefire continues through …" (YES = no US air/missile strike on Iran's land) | through 12/7 **73.0** · 12/15 **42.0** · 12/31 **19.0** | liq $15.8K / $33.6K / $15.3K | 12/7 +6.5, 12/15 −3.5, 12/31 −5 (vs CLOB 12/04 ~22Z) |
| same, older ladder | PM 2-week pause begins by 11/30 / by 12/31 | 50.9 / 75.6 | liq $10.3K / $36.8K | −12.6 / −5.2 (Sat swing 76 → 26 → 51 on the 11/30 leg) |
| Strait of Hormuz | PM traffic normal by 12/31 / by 6/30/27 | 1.7 / 11.5 | liq $268.1K / $85.4K | +0.25 / −4.5 in 1d |
| Saudi production / Ghawar | **No market listed** (either venue). Nearest: PM military action on the East-West pipeline by 12/15 / 12/31 | 14.5 / 24.5 | ⚠️ liq $2.0K / $7.3K | 12/31 leg −17 (41.5 on 12/04 early) |
| BOJ 12/18 | PM hike 25 / Kalshi H25 | 95.9 / 97 | liq $20.3K / OI 15.7K | −0.15 / 0 |
| Tokyo yen operation | **No market listed.** Kalshi KXJPYINT 0 open events; PM "US announces yen intervention by 12/31" 51.5 is a $29-volume empty book on a different question | — | — | — |
| Nvidia 10-Q by 12/09 | PM "When will NVIDIA file its Q3 10-Q?" by 12/9 | 66.5 | ⚠️ liq $1.3K, vol $1.1K: not a mark | new 12/04; NT 10-Q accepted 12/04 16:45 ET (EDGAR), no 10-Q yet |

**Finding 1 (for a tradeability read): the AI-downturn market repriced on Nvidia's late-filing notice.** What it implies: the crowd moved its odds of a 2026 "AI downturn" (the market's own definition) from about 12 to about 31 in 48 hours, most of it after the NT 10-Q's export-control language landed Friday 16:45 ET. Horizon: the first cash session Mon 12/07, then the 10-Q by 12/09. Invalidation: the move retraces under 20 before Monday's open on no news (a thin $32K book has round-tripped 20+ points twice in November). Unknown: whether equity holders read the filing the same way; the market's own history says it follows equity moves rather than leading them (KB-ORC-144). My read: it is a sentiment gauge, not a price signal for NVDA; no investment implication from the venue by itself.

**Finding 2 (for a tradeability read): the venues price a US strike on Iranian land as more likely than not by mid-December, and war as unlikely.** Implied about 27 by 12/7, 58 by 12/15, 81 by 12/31; invasion before 2027 3.6; Hormuz normal by 12/31 1.7. Horizon: 12/7 to 12/31. Invalidation: the through-12/15 leg back above 60 with no strike, or a strike followed by a jump in the invasion or war legs (escalation priced). Unknown: whether the F-16 loss was Iranian fire (disputed; WALTER 20261205-001/006). HAWK and BRENT own the reality; FALCON grades events. My read: violence priced, escalation and supply loss not; an oil or shipping consequence is not in these books.

No sell, roll or expiry advice. "No card" is a complete answer.
