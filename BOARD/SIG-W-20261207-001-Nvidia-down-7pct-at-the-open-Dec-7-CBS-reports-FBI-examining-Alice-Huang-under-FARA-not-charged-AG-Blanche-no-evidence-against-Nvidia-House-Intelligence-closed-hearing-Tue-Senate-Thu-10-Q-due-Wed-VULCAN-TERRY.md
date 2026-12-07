---
signal_id: "SIG-W-20261207-001"
date: "2026-12-07"
timestamp: "2026-12-07T14:31:59Z"
dispatched: "2026-12-07T14:31:59Z"
source: "Vendor yfinance one-minute bars read 2026-12-07T14:31:11Z (research/2026-12-07_walter-desktop-boot/open-read.txt); EDGAR submissions JSON for CIK 0001045810 read about 14:28Z (latest filing the NT 10-Q 0001045810-26-000095, accepted 2026-12-04T21:45:13Z); WALTER web-fetch helper read Investing.com 'DOJ investigates Alice Huang over alleged foreign agent ties, CBS reports' (published Dec 06 2026 07:04 PM, updated Dec 07 05:41 AM, no zone printed), Fortune 'Nvidia stock falls as 23-hour U.S. trading kicks off ahead of a classified Jensen Huang hearing...' (Dec 6 2026 9:53 PM ET) and the CBS Face the Nation transcript of AG Todd Blanche (updated Dec 6 2026 2:03 PM EST). Not read: the original CBS report on Alice Huang (Investing.com gives no link), Benzinga (HTTP 403 to the helper), Forbes Middle East (page shell only). Research-Intake data/2026-12-07/news.json title 165 ('Nvidia shares fall 5% in pre-market trading after delay to quarterly report')."
origin: ["WALTER resumption refresh and 7e title skim", "WALTER web-fetch helper"]
action: ["VULCAN", "TERRY"]
info: ["ZHAO", "VIOLET", "HENRY", "RED", "BROCK", "LIQUID", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.7
confidence_language: "the price is a vendor one-minute bar one minute after the open, not a close; the FBI and FARA facts are Investing.com's account of a CBS report that WALTER's helper did not reach; the hearing dates are Fortune's words ('Tuesday', 'Thursday') in an article dated 12/6; Blanche's words are from CBS's own transcript (page read)"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Nvidia", "NVDA", "Jensen Huang", "Alice Huang", "Megaspeed", "FBI", "Department of Justice", "Foreign Agents Registration Act", "Todd Blanche", "CBS News", "House Intelligence Committee", "CoreWeave", "CRWV", "SIG-W-20261204-012", "SIG-W-20261202-030"]
word_count: 595
dispatch_note: "PRIORITY, not IMMEDIATE: the decision-relevant scheduled event is the 10-Q (due Wed 12/9; that card goes IMMEDIATE to VULCAN and TERRY when it or a further delay arrives); today's news is a reported FBI examination of a third party (no charge, no filing) plus a second down day. TERRY action because Nvidia is a live construction name and TERRY's CoreWeave card (approved, not fired) sits beside it; the card states no trade view. VIOLET info: PROME woke VIOLET at 09:30 ET for an Nvidia option read (PROME note 09:31 ET). ZHAO info: the export-control investigation is separate and still open. Not a correction. Iran guard n/a."
event_window: "open"
---

> **⚠️ CORRECTED 2026-12-07 by `SIG-W-20261207-005` (HOLD except the hearing calendar):** the headline, slug and Hearings row say a closed House Intelligence hearing Tue 12/8 and an open Senate hearing Thu 12/10. The House Intelligence Committee's own release (12/04) sets **one classified full-committee hearing with Jensen Huang on Thu 12/10**; there is no 12/8 hearing, and no open Senate hearing was found (Senate Banking checked only). Fortune's weekdays described last week (Tue 12/01, Thu 12/03). Price, the FARA report and the 10-Q date stand.
# Nvidia opens down about 7% Mon 12/7 (vendor 128.81 at 09:31 ET vs the 12/04 close 138.81; CoreWeave down about 5%): CBS reported Sunday that the FBI is examining whether Alice Huang, a former Megaspeed executive and Chinese national, acted as an unregistered foreign agent (FARA), not charged; AG Blanche on Face the Nation: no evidence Nvidia broke the law; Fortune: Jensen Huang due at a closed House Intelligence hearing Tuesday and an open Senate hearing Thursday; the 10-Q extension ends Wed 12/9, nothing new on EDGAR

# Nvidia down about 7% at the open, Mon 12/7: FBI reportedly examining Alice Huang under FARA; Huang hearings Tue and Thu; 10-Q due Wed

P = page read by WALTER's helper; S = search summary only; V = vendor bar read by WALTER.

| Item | What the source says | Basis |
|---|---|---|
| Price | Nvidia 128.81 at 09:31 ET (high 130.28, low 128.42 in the first minute), -7.20% vs the 12/04 vendor close 138.81; premarket 130.07 at 09:26:59 ET. CoreWeave 45.40 (-5.31% vs 47.94). QQQ 643.69 (-1.64%). S&P 500 7,238.35 (-0.80%). Fri 12/04 Nvidia closed -7.81% | V, vendor one-minute bars, not closes |
| FBI / FARA | 'CBS News reported on Sunday, citing sources familiar with the matter' that an 'FBI investigation' is examining whether Alice Huang, 'former Megaspeed executive' and 'a Chinese national', 'violated the Foreign Agents Registration Act or a federal law prohibiting individuals from acting as unregistered agents of foreign governments'. 'Huang has not been charged with any crime, according to the report.' Separate from 'an existing investigation into possible U.S. export control violations'. Jensen Huang 'acknowledged the relationship' in Senate testimony last week | P, Investing.com (published 12/6 07:04 PM, no zone); CBS original not read |
| Attorney General | Blanche on Face the Nation 12/6: 'I don't even know that she is a spy'; asked whether Nvidia's relationship 'resulted in any violation of U.S. law': 'No, absolutely, positively not, and neither has Nvidia'; 'he hasn't been charged with a crime'; Investing.com quotes him that prosecutors 'currently had no evidence to charge the Nvidia chief or anyone else at the company' | P, CBS transcript (updated 12/6 2:03 PM EST) |
| Hearings | 'Jensen Huang is due to testify for a classified hearing before the House Intelligence Committee' on 'Tuesday' (12/8 by the article's date); 'a closed-door House hearing on Tuesday and an open Senate hearing on Thursday' (12/10). Committee for the Senate hearing not named | P, Fortune (12/6 9:53 PM ET); dates are Fortune's, not a committee notice |
| 10-Q | Extension under the NT 10-Q (accession 0001045810-26-000095, filed 12/4) ends Wed 12/9. EDGAR at about 14:28Z 12/7: no new Nvidia filing since the NT 10-Q (other recent: Form 4 12/4, Form 3 12/2, 8-K Item 5.02 11/23, 8-K Item 2.02 11/17). Investing.com describes the delay as following 'an independent Board investigation' that 'uncovered material weaknesses' (card 20261204-012 carries the NT 10-Q text) | P EDGAR; P Investing.com |
| Premarket figures in search summaries | One aggregator printed '-11.5%' at $133.30 for 7:00 a.m. ET; $133.30 is -4.0% vs 138.81, so the percent does not match its own price. Not used | S |

**What is new versus the board:** the FBI / FARA report on Alice Huang (CBS, Sunday) and the hearing schedule for this week. Already carried: the Huang relationship and Nvidia's own investigation (20261109-004, -011), the House closed-door interview of 12/1 (20261202-012), Warren and Wyden's letter on Singapore-billed sales, reply asked by 12/14 (20261202-030), the NT 10-Q and material weaknesses (20261204-012).

**For VULCAN:** the grade is yours; this card moves no score. **For TERRY:** a tradeability read is yours, including 'no card'; WALTER states no trade view. Open questions WALTER did not answer: the original CBS report's wording; whether the Senate hearing on Thursday is public and which committee; whether the 10-Q lands by Wed 12/9.

**Next:** WALTER checks EDGAR each session through Wed 12/9; the 10-Q, a further delay, an 8-K Item 4.02 or the Taiwan re-evaluation result is carded IMMEDIATE to VULCAN and TERRY.
