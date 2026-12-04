# Funding-squeeze cases, one by one: what else do they share? (EXPLORATORY; opened 2026-12-03 19:37 ET on Will's "go through previous cases to look for other patterns", 19:36 ET)

**Status before any case is read:** exploration, not a test. Nothing here moves THESIS.md odds. Every pattern found is labelled SEEN, with its count; one worth keeping becomes a defined question, tested later on cases it was not found in (there are few, so most will stay SEEN).
**Cases:** (1) every Q24 episode (SOFR99 minus IOER/IORB +15 bp or more on 2 consecutive ordinary days, 2018 on), (2) month-end-only spikes (+20 bp or more on a month-turn day with no ordinary day at +15 within 3 days either side), (3) Fed repo facility days of $15B or more since 2021-08 (FRED RPONTTLD).
**Per case:** peak spread; ordinary days at +15 in the 5 days after (spillover); facility use; calendar cause (tax date, month or quarter or year end); KRE's 20-session return and drawdown before; KRE minus SPY before; Baa corporate spread (FRED BAA10Y; ICE high-yield is on FRED only from 2023) level and 20-day change; bank reserves (WRESBAL) and their 13-week change; KRE 5 and 19 sessions after, minimum within 19, and KRE minus SPY after.

## Results (read 19:39 ET; `run.py`, `cases.csv`, `RESULT.txt`). All SEEN unless a Q says otherwise.

**Cases:** 17 squeezes that reached ordinary days (Q24's mild tier), 9 month-end-only spikes, 6 Fed repo facility days of $15B or more since 2021-08 (cause tags are approximate: late-December days are tagged "none").

| Pattern looked for | What the cases show | Label |
|---|---|---|
| Funding stress comes after KRE weakness | KRE was down 5%+ over the previous 20 sessions in 8 of 17; up 4%+ in 5 | SEEN, mixed |
| KRE bounces after funding stress when it was already weak | 6 of 8 up over 19 sessions (median +4.6%), but every weak 20-session stretch since 2018 did similar (+3.1% median, 527 days): the funding adds little | SEEN; the bounce itself tested on 2006–17 as **Q25: NO EDGE** |
| Credit widening alongside makes it worse | weak KRE + Baa spread up 20 bp+: 2 of 3 fell (12/2018 −6.4%, 3/2020 −32.7%); 2006–17 descriptive: a further 3% fall in 14 of 17 (82%) against 50% all days | SEEN; worth a defined test (credit is LIQUID's and REGINALD's) |
| Squeezes cluster when reserves are falling toward scarcity | 10 of 17 ordinary-day cases came 11/2018 to 10/2019 (reserves about $1.5–1.8T, falling); 4 more 10/2025 to 2/2026 | SEEN (LIQUID's domain) |
| Month-end-only spikes are harmless; spillover is not | month-end-only median 19-session −2.1% (4 of 9 up); spillover +1.4% (10 of 17 up): no separation | SEEN, no difference |
| Off-calendar facility use is the dangerous form | one case (2/17/2026, then −11.3%) | ONE CASE |

**Now:** KRE −6.1% over 20 sessions, Baa spread +2 bp over 20 days (calm), one ordinary day at +17 bp (12/02), facility use month-end only and drained. That is the "weak, credit calm" profile, which has no edge either way (Q25).

## v2, 19:58 ET (CATO KR-A1 and KR-A2 applied: business-calendar month turns; KRE entry on the publication day; v1 kept as `*_v1_superseded`)
Weak before: 9 of 17 (v1 8); after-weak up 6 of 9, median +5.1% (v1 6 of 8, +4.6%); weak + Baa up 20 bp+: 2 of 3 fell (−4.9%, −33.6%; +9.8%); month-end-only median −1.5%, 4 of 8 up (v1 −2.1%, 4 of 9); spillover median +0.2%, 9 of 17 up (v1 +1.4%, 10 of 17); 2/2026 case −11.8%. No row of the table above changes its reading.
