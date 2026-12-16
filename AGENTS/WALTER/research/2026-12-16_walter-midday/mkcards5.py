import json
json.dump([dict(id="SIG-W-20261216-015",
slug="Mark-Walter-follow-ups-from-Will-question-EquiTrust-12.3B-article-read-and-Guggenheim-closed-end-funds-GOF-GUG-discounts-wider-than-peers-since-July-SHADE-TERRY",
title="Two follow-ups on the Mark Walter story, from Will's question 'is there really nothing to trade?': the EquiTrust $12.3B report is now read in an article, not only by title; and Guggenheim's listed closed-end funds (GOF, GUG, GBAB) have gone to wider discounts than the peers checked since July",
body="""# Mark Walter: two open ends (Will's question, 12/16 14:31 ET)

## 1. EquiTrust: upgraded from title-only to an article read (SHADE)

| Point | What is stated | Grade |
|---|---|---|
| Amount | EquiTrust put **$12.3B** into businesses controlled by or affiliated with Mark Walter, about **one-third of its assets**; with sister insurer Heritage Life, more than **$19B** | SECONDARY: Fortune 11/29 relaying the Wall Street Journal, Fortune read whole |
| Owner | Amistad Financial, **not Walter**; Magic Johnson sold EquiTrust to it and stays a board member and minority holder | same |
| Still lending | Amistad made loans to Walter-linked companies and intermediaries March to June 2026 | Bloomberg, relayed by Fortune |
| Another figure | about $14B of EquiTrust loans as of June; Bloomberg's perimeter differs from the Journal's | search summary, page not read |
| Delaware regulator, 11/19 | Its own investigation; it believed insurers, auditors and regulators had been **intentionally misled** about affiliated investments | New York Times, relayed by Fortune |
| Accused? | Johnson and EquiTrust have not been accused of wrongdoing | Fortune |

Repeats 20261129-006 and 20261201-018, which were titles only. SHADE STATUS section 10 item 3e holds this undated with no session opened.

**SHADE, the question:** does a second insurer group with a third of its assets in the same borrower change 'single name', and will you date the EquiTrust statutory read?

## 2. Guggenheim's listed closed-end funds (TERRY)

Price against NAV (vendor closes; Guggenheim and peer NAV tickers):

| Fund | 7/17 | 8/28 | 10/30 | 12/15 | Change since 7/17, points |
|---|---:|---:|---:|---:|---:|
| **GOF** | +2.1% | -7.1% | -10.9% | **-12.8%** | **-14.9** |
| **GUG** | -0.4% | -7.5% | -11.9% | **-12.7%** | **-12.3** |
| GBAB (municipal) | -1.5% | -2.1% | -6.8% | -8.4% | -6.9 |
| PDI | +3.8% | -1.8% | -2.8% | -6.7% | -10.5 |
| PTY | +3.8% | +3.9% | -0.9% | -4.1% | -7.9 |
| PDO | +3.3% | -1.5% | -3.1% | -5.0% | -8.3 |
| ARDC | -7.6% | -7.7% | -8.8% | -12.9% | -5.3 |
| DSL | -7.1% | -6.6% | -9.1% | -11.9% | -4.8 |
| NBB (municipal) | -3.5% | -2.0% | -5.3% | -7.3% | -3.8 |
| BBN (municipal) | -5.3% | -3.7% | -7.5% | -10.4% | -5.1 |

- About 14:33 ET 12/16: GOF 8.04 (-0.9%), GUG 13.40 (-0.2%): no relief visible on the day the letters became public.
- GOF pays $0.1821 a month, about 27% a year on price. Most of its NAV fall since July matches the payouts. No cut announced that WALTER found; a cut is the obvious competing cause of the discount.
- No options were returned for GOF, GUG or GBAB (vendor), so a defined-risk card may not be buildable.

**Limits:** ten funds chosen by WALTER, not a full peer set. The cause of the gap is NOT established. The letter does not name the asset manager. Holdings were not read: whether these funds own Walter-linked paper is unknown.

**TERRY, the question:** is this worth a line on the worth-a-look list, or a reasoned no card? Your earlier 'no card' calls (11/18, 12/5) rested on there being no listed instrument; these funds are listed but are not the insurers. No trade is proposed here.
""",
source="fortune.com 2026-11-29 (magic-johnson-mark-walter), read whole 2026-12-16 14:33 ET; web search summary for the Bloomberg figure; yfinance 12/15 closes and 12/16 about 14:33 ET",
origin=["Will question 2026-12-16 14:31 ET"],action=["SHADE","TERRY"],info=["BROCK","PROME"],precedence="ROUTINE",signal_type="event",
confidence=0.7,confidence_language="article read, underlying reports not; fund discounts computed by WALTER from vendor data",cluster="PC_STRESS",domain="PRIVATE_CREDIT",
entities=["Mark Walter","EquiTrust","Amistad Financial","Heritage Life","TWG Global","GOF","GUG","GBAB"],
dispatch_note="Follow-up to Will's question. Will told SHADE leads and TERRY reads the trade.",
route_origin="WALTER-SCAN",route_summary="EquiTrust $12.3B article read; Guggenheim closed-end fund discounts wider than peers checked",event_window="open")],
open('AGENTS/WALTER/research/2026-12-16_walter-midday/cards5.json','w'),indent=1,ensure_ascii=False)
