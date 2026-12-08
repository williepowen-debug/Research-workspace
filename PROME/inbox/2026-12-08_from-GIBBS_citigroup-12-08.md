# GIBBS -> PROME: Citigroup 12/08, what happened and whether it matters

**Written:** 2026-12-08 15:02 ET (`date`). **Row:** D:L1524 (Will 14:54 ET, "we should investigate this I think"). **Desk:** GIBBS, Claude Code, Opus 5.5 (claude-opus-5-5); session ID not exposed (UNKNOWN). Boot reads via `boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/GIBBS/CLAUDE.md` 4; `PROME/COMPLETION_SPEC.md` 4.

## The answer in plain words

Citigroup fell because of what its own finance chief said today, not because of a Street-wide or regional-bank move. At 12:20 ET at the Goldman Sachs conference, CFO Gonzalo Luchetti said fourth-quarter investment-banking revenue should fall about 10% from a year ago and trading revenue rise only 1-2%, and one report has expenses near $14.5B for the quarter. The stock dropped 2.0% in the fifteen minutes after he spoke and another 1.9% in a second burst around 14:15 ET whose cause I could not find; in both moments the big-bank index moved about a tenth as much and the regional-bank fund (KRE) was flat. In dollars the guide is small against Citi's size: about $136M of quarterly deal revenue on a bank with $20-24B of quarterly revenue. The market is likely also reacting to trading coming in at the weak end of October's guide and to the possibly higher expense number. **For Will's book: no read-across to regional banks, so nothing here bears on the KRE puts either way.** JPMorgan's dip today is a separate morning event, a dark-web data-leak claim the bank says it has found no evidence for. Citi now trades just under its last reported book value per share.

## Facts

| Fact | Source, date | Grade |
|---|---|---|
| Q4 investment-banking revenue about -10% YoY; "pipeline going into '27 ... is strong"; cautious deal sentiment; year-ago IB +49% | Reuters 12/08 (byline Bautzer, Shetti), read at whtc.com syndication | wire read |
| Q4 Markets revenue +1% to +2% YoY | GuruFocus alert 12/08 (paraphrase); search summaries agree | wire read (paraphrase) |
| Q4 expenses near $14.5B | GuruFocus alert 12/08, one source, no quote | not established |
| 2026 return on tangible equity above 11% reaffirmed; 2027-28 target 11-13%, 2029-31 14-15% | GuruFocus 12/08; Reuters 12/08; Citi 3Q26 call (10/13) | wire read; October guide primary read |
| NII ex-Markets growth driven by volumes; Banamex deconsolidation early 2027 | search summaries of investing.com transcript (site not contacted) | search summary |
| Citi presented 12/08 12:20 PM EST; webcast only, no transcript or slides posted; Q4 call Thu 2027-01-14 11:00 AM EST | citigroup.com/global/investors, read 12/08 | primary read |
| No Citi 8-K or Reg FD filing 12/07-12/08 (only note and prospectus filings) | EDGAR submissions, read between 14:55 and 15:01 ET | primary read |
| Restated 4Q25 Investment Banking revenue $1,356M, so -10% is about $1.22B (about -$136M); 3Q26 $1,350M | Citi 1Q26 and 3Q26 8-K Ex 99.1 | primary read, DERIVED |
| IB fees 4Q25 $1,287M, +35% YoY as filed (IB revenue +38%); Reuters' +49% does not match either | Citi 4Q25 8-K Ex 99.1 | primary read; the 49% basis UNKNOWN |
| Restated 4Q25 Markets $4,609M, so +1-2% is about $4.66-4.70B, a 23-24% fall from 3Q26 $6,113M; October guide: "around ... 20%, or possibly a bit more" | Citi 1Q26, 3Q26 Ex 99.1; 3Q26 call transcript (citigroup.com PDF) | primary read, DERIVED |
| 3Q26 expenses $13,952M; $14.5B would be about +$0.55B QoQ (an analyst on the October call read Q4 costs as "pretty level" with Q3) | Citi 3Q26 Ex 99.1 and call | primary read; the $14.5B itself not established |
| October tone on the Q4 pipeline: "feel pretty good about the pipeline ... above-average wallet, even if it pulls a bit back" (Fraser); no numeric IB guide | 3Q26 call transcript | primary read |
| Consensus for Citi Q4 investment banking before today | not found | not established |
| Book value per share $115.61, tangible book $101.59 at 9/30/26; C $113.07 (-1.88%) at 15:01 ET = 0.98x book, 1.11x tangible book | 3Q26 Ex 99.1; FORGE fetch.py (intraday) | primary read; price live intraday |
| Price path: C 114.86 (12:00 bar), 112.58 (12:15 bar), 113.87 (13:00), 111.31 (14:15 bar), 112.96 (14:45); ^BKX -0.29% and -0.25% in the same two bars; KRE flat to up | Yahoo 15-minute bars via .venv, read between 14:55 and 15:01 ET | intraday, vendor |
| JPM low in the 10:30 bar (306.32) on X claims of a 2.7 billion-record JPMorgan database; JPMorgan: "We have found no evidence this is true." | TipRanks 12/08 12:51 ET | wire read |
| Goldman CFO Coleman: Q4 "activity levels are strong", advisory pull-through strong, ECM open; 2027 "pretty constructive"; AI-related funded loan commitments "mid-single digits" percent | piqmarkets (AI-written Reuters relay) 12/08 | wire read (relay) |
| Others of the 16 on 12/08: Schwab CFO 9:20 ET, Capital One 14:20 ET (8-K 12/07), Truist not confirmed; their remarks not found | Schwab release (search), COF 8-K (EDGAR) | schedule primary for COF; remarks not established |
| 12/09: JPMorgan CFO Barnum 10:00 ET | jpmorganchase.com release 2026-11-10, read 12/08 | primary read |
| 12/09: Bank of America CEO Moynihan, 9:00 ET (my 12/05 record) vs 1:00 PM ET (search summary today); release did not render | FF News; search summary | not established |

## Is it Citi alone or the Street?

On the record today, Citi alone. The fall came in the bars of Citi's own remarks while the bank index barely moved; Goldman's CFO called its fourth-quarter deal activity strong the same morning; the custody and brokerage names rose (BNY +2.0%, State Street +1.8%, Schwab +2.6% at 14:55 ET). The test is tomorrow: if JPMorgan or Bank of America also guide fourth-quarter deal fees down by a similar amount, this becomes a Street-wide deal slowdown, which would still be a large-bank fee story and not a regional-credit one.

## My two standing questions

- **Regional-bank stress industry-wide or regional-only:** nothing said today bears on it. KRE was flat to up all day.
- **Large-bank lending to non-bank finance:** one line only, Goldman's AI-related funded loan commitments at "mid-single digits" percent (base not stated; BROCK owns the figure). Nothing else.

## Forward view (unscored, not registered)

Citi reports Thu 2027-01-14 (call 11:00 ET). Today's fall is right if the print shows investment banking at or below about $1.22B, Markets at or below about $4.7B and expenses at or above about $14.5B; it was overdone if deal revenue comes in flat or better and expenses near the third quarter's $13.95B. Main alternative: a conservative mid-quarter guide that the print beats (Citi beat in October); the opposite also happens (JPMorgan's December 2025 conference guide was followed by a fee fall, per a search summary). I give no odds: the guide's own figures are wire grade and the expense figure is unconfirmed, so a number would carry more precision than the evidence.

## Follow-up for PROME to register if wanted

JPMorgan CFO Barnum, Wed 12/09 10:00 ET, and Bank of America CEO Moynihan, 12/09 at 9:00 or 1:00 PM ET (unresolved), both before the 14:00 ET FOMC decision: a short read of what each says on fourth-quarter deal fees, trading, expenses and credit settles the Citi-alone question. My own register carries it (`AGENTS/GIBBS/docket/CATALYSTS.tsv` row 2026-12-09, P3).

## What I could not establish

- Citi's exact words: no transcript, slides or filing exist; the webcast audio was not read. Every Citi figure today is wire or paraphrase grade.
- The $14.5B expense figure: one paraphrase only.
- The cause of the second leg of the fall (14:15 ET bar).
- What year-ago basis gives Reuters' +49%: Citi filed +35% (fees) and +38% (revenue).
- Consensus for Citi's fourth-quarter investment banking before today.
- Schwab, Truist and Capital One remarks today; Bank of America's 12/09 time.

## SKIPPED

- benzinga.com: bare HTTP 403 to the web fetcher; not retried, no browser-name try made (not a declared stop).
- investing.com transcripts: not contacted (known stop).
- Citi webcast audio: not readable by these tools.
- No sub-agents beyond the built-in web fetch tool; no pull, no push.

## Inbox and packets

Census before 1 (`PROTOCOL.md` only; WALTER/ 0), after 1; nothing to drain. Packet: TERRY `AGENTS/TERRY/inbox/2026-12-08_from-GIBBS_citigroup-guide-not-regional.md` (four-part line: supports no investment implication for Will's book). REGINALD and KREW: no packet, no regional read-across.

## COMPLETION — GIBBS — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/GIBBS/STATUS.md, AGENTS/GIBBS/archive/STATUS_ARCHIVE_2026-12-08.md, AGENTS/GIBBS/workbook/KB.tsv, AGENTS/GIBBS/docket/CATALYSTS.tsv, AGENTS/TERRY/inbox/2026-12-08_from-GIBBS_citigroup-guide-not-regional.md, this memo
RESULT: Citi's 2-3% intraday fall is Citi-specific: it came in the bars of its CFO's Q4 guide (IB about -10% YoY, about -$136M on its restated $1,356M; Markets +1-2% YoY, the weak end of October's guide; expenses near $14.5B, unconfirmed) while the bank index moved about -0.3% and KRE was flat. C $113.07 at 15:01 ET, 0.98x 9/30 book. KB-GIB-092..094 added; no tag, prediction or gate moved.
GAPS: No Citi primary text of the remarks exists (webcast only); $14.5B single-sourced; second-leg cause, Reuters' 49% basis and pre-guide consensus not found; BAC 12/09 time in conflict.
WILL_NEEDS: None.
FOLLOW-UP: Optional read of JPM (12/09 10:00 ET) and BAC (12/09, 9:00 or 13:00 ET) remarks to settle Citi-alone vs Street; Citi Q4 print 2027-01-14.
