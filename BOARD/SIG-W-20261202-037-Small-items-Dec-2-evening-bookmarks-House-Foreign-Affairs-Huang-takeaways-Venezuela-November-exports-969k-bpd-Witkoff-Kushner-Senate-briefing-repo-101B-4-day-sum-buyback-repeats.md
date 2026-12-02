---
signal_id: "SIG-W-20261202-037"
date: "2026-12-02"
timestamp: "2026-12-02T21:19:54Z"
dispatched: "2026-12-02T21:19:54Z"
source: "Will's X bookmarks fourth scan 2026-12-02 21:16:54Z (10 items); Rule 9 helper pages: foreignaffairs.house.gov (12/1), boereport.com (Reuters 12/1), rawstory.com (12/1 19:50 ET); images opened by WALTER (FRED RPONTTLD, zerohedge buyback chart x2, duration chart)"
origin: ["Will's X bookmarks 2026-12-02 fourth scan, 10 items"]
action: ["VULCAN", "BRENT", "OSPREY", "LIQUID", "BOND"]
info: ["YURI", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.75
confidence_language: "1-2 read at source; 3 one reporter's account via a relay; 4 arithmetic from WALTER's own reads; 5-6 charts"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["House Foreign Affairs Committee", "Jensen Huang", "Megaspeed", "Tim Teter", "Venezuela", "PDVSA", "Chevron", "Steve Witkoff", "Jared Kushner", "Jeanne Shaheen", "Standing Repo Facility", "US Treasury"]
word_count: 534
dispatch_note: "Small-items fold (WQ-622 A), combo:none. Each subject searched on the BOARD first; repeats listed with IDs."
event_window: "open"
---
# Small items, Dec 2 evening (Will's bookmarks, fourth scan): House Foreign Affairs' five takeaways from Huang's interview (dated 12/1); Venezuela November oil exports 969,000 bpd, -10% m/m (Reuters 12/1); Witkoff and Kushner's 12/1 Senate Foreign Relations briefing (one reporter's account); repeats: repo facility '$101B in 4 days', the record buyback offer, Cushing -590K

**combo:none.** Logged by theme; logging is not scoring. P = page read, S = snippet.

| # | Item | Status | Owner |
|---|---|---|---|
| 1 | House Foreign Affairs Committee release, **dated 12/1**: five takeaways from Huang's transcribed interview: could not recall key details (27 days to prepare); does not recall whether he violated security-clearance terms or whether he holds one; 'Not Qualified to Make National Security Judgements'; 'Finally Admits AI Chip Diversion Exists' ('complex problem'); relied on general counsel Tim Teter for export compliance, due diligence and the Megaspeed relationship. On Megaspeed he did not recall chip counts, revenue, due diligence or why sales stopped. A committee majority's own framing (@HouseForeignGOP) | **P** (foreignaffairs.house.gov) | VULCAN (follow-up to 012, 019, 030) |
| 2 | Venezuela November oil exports **969,000 bpd**, -10% from October, lowest since February, third straight monthly fall, +2% y/y (Reuters 12/1, shipping data and PDVSA documents). Reason: traders shipped fewer cargoes on 'narrow profit margins' (309,000 vs 506,000 bpd). US 454,000, India 320,000, Europe 46,000 (235,000 in October); Chevron record 325,000. October total not given (about 1.08M by back-calculation, not reported) | **P** (Reuters via boereport.com) | BRENT |
| 3 | Witkoff and Kushner, closed Senate Foreign Relations briefing on Ukraine, Tue 12/1: they said the US 'never stopped intel-sharing with Ukraine'; Shaheen 'snapped'; when Kushner said Putin believes 'NATO is aimed at him', senators of both parties replied 'It is!' (one outlet: 'Exactly!'). **One reporter's X posts** (Punchbowl's Andrew Desiderio) relayed by Raw Story; Punchbowl not read | **P** (Raw Story relay) | OSPREY, YURI |
| 4 | '@Barchart: the Fed has pumped $101 Billion… through overnight repos… largest 4-day injection this year… surpasses the peak of the Dot Com Bubble and the Global Financial Crisis'. The sum checks: standing repo facility day totals 11/27 $23.15B + 11/30 $41.67B + 12/1 $34.01B + 12/2 $2.604B = $101.43B (cards 20261201-028, 20261202-026; image is FRED RPONTTLD, 12/2 = 2.604, opened). **CORRECTED-FRAMING:** it is banks borrowing at the facility, and the 12/2 day fell to $2.6B; the dot-com and GFC comparison is unsupported here (different operations; not checked) | arithmetic from WALTER's NY Fed reads | LIQUID |
| 5 | Treasury buyback 12/2: **repeat** of 031 (BOND's record). @FirstSquawk's '$75.725 billion' disagrees with Treasury's release '$75,775,000,000' (image opened 031): the release governs. @CheddarFlow and @zerohedge 'dealers dump a record $75.8BN' chart (opened): record in dollars offered; **as a multiple of the maximum size, 12.6x is below 18.0x (Mar 26 2026)**, because the maximum rose from $2B to $6B in September 2026 | chart read | BOND |
| 6 | @zerohedge 'net duration supply, 12m rolling' chart (opened): UST net duration supply ($mm/bp, gross issuance minus Fed purchases minus reinvestments) falling from about 1,000 (2025) to about 500 now, with a dashed forecast near 500-600 through 2027; the 10Y fitted yield near 5% at the right edge. Source of the chart not named | chart only | BOND |
| 7 | Cushing -590K (@FirstSquawk 15:32Z) | **repeat of 017** (week to 11/27) | — |

- **Asks.** VULCAN: log 1. BRENT: log 2. OSPREY: log 3. LIQUID: log 4. BOND: log 5-6. YURI, RED info.
