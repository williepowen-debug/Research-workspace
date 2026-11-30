---
signal_id: "SIG-W-20261130-023"
date: "2026-11-30"
timestamp: "2026-11-30T14:52:22Z"
dispatched: "2026-11-30T14:52:22Z"
source: "Research-Intake data/2026-11-30/news.json (fingerprint 875c3db8bb4b); helper page reads (Infobae, Marti Noticias, France 24, cyprus-mail Reuters wire); FRED BAMLH0A0HYM2 CSV"
origin: ["Infobae 2026-11-30 07:21 EST and Marti Noticias 11/30, Sanchez resignation (P via helper)", "France 24 2026-11-30 (modified 10:01), Kim Jong Un China visit, KCNA (P via helper)", "FRED BAMLH0A0HYM2 CSV read by WALTER 2026-11-30T14:4xZ (P)", "Research-Intake titles: Investing.com India 11/30 11:44 GMT; Reuters 11/30 05:45; SCMP 11/30 05:35; BBC 11/30 12:22; ABC News, Business Insurance, Munich Re via marketscreener 11/30; Fortune, CNBC, CNN, UPI, WCIA 11/28 to 11/30; Energy News Beat 11/30 (S: titles only)"]
action: ["HANS", "ZHAO", "LIQUID"]
info: ["HAWK", "AEOLUS", "REGINALD", "FALCON"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "two items read at a page by a helper; the rest titles; figures marked by basis"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MISC"
entities: ["Pedro Sanchez", "PSOE", "PP", "Vox", "Kim Jong Un", "KCNA", "ICE BofA HY OAS", "PBOC", "UK energy price cap", "Munich Re", "United Fidelity", "Pakistan", "Fujairah"]
word_count: 524
dispatch_note: "Small-items card (step 10.6); combo tags per row. BOARD searched by subject (grep -i) 11/10 to 11/30: Sanchez resignation, Kim visit, China interbank deposit rate, UK energy advice, 42bp title: not found by my search; United Fidelity and Pakistan troops are repeats with earlier IDs. Batch BM-20261130-03."
event_window: "open"
---
# Small items, Nov 30 lane: Sanchez quits as Socialist leader and will not take his Madrid seat (press seats PP 132, PSOE 116, Vox 52; official count not read); Kim Jong Un's China state visit announced by KCNA (dates only from Yonhap); 'junk spreads widen 42bp' title vs FRED +33 bp (344 [10/30] to 377 [11/25]); Chinese banks to cut interbank demand-deposit rates (Reuters, sources); UK Chancellor to advise fixing energy bills before January; Atlantic season ends with fewest named storms since 2014 and reinsurance prices seen lower; United Fidelity relays are repeats

# Small items, Research-Intake 14:45Z collection (titles unless marked)

| # | combo tag | Item | What I checked | Owner |
|---|---|---|---|---|
| 1 | combo:HANS/spain-election | Sanchez resigns as PSOE leader Mon 11/30 ('Desde hoy soy un militante mas'), will not take his Madrid seat, interim committee runs the party; FT title: coalition talks hinge on Vox immigration demands | Infobae and Marti read (helper, P). Seats PP 132, PSOE 116, Vox 52 are PRESS figures (Vox from one outlet); Interior Ministry 403; percent counted unknown. Consistent with card 20261129-016 (PP plus Vox about 185 of 350) | HANS |
| 2 | combo:ZHAO/china-diplomacy | Kim Jong Un state visit to China 'soon' (KCNA, confirmed by both states Mon 11/30); Yonhap: leaves by train Mon afternoon, back Thu 12/3 | France 24 read (helper, P). Dates are Yonhap's, not state media. No Trump-Kim meeting announced | ZHAO, HAWK |
| 3 | combo:LIQUID/hy-breadth | 'Junk bond spreads widen 42bp despite equity rebound' (Investing.com India, 11:44 GMT) | **Basis of 42 bp not read.** FRED HY OAS: 344 [10/30] to 377 [11/25] = +33 bp; 11/26 holiday bar 377; **the 11/27 first-published cell was not out at 14:41Z** | LIQUID |
| 4 | combo:ZHAO/china-banks | Chinese banks to cut the rate on interbank demand deposits (Reuters, sources); China boosts long-term bank funding and vows to guard against financial 'blow-ups' (SCMP) | titles only | ZHAO |
| 5 | combo:HANS/uk-energy | UK Chancellor to advise households to consider fixing energy prices ahead of a January price-cap increase (BBC) | title only; cap size not read | HANS |
| 6 | combo:AEOLUS/enso | Atlantic hurricane season ends with the fewest named storms since 2014 as El Nino fuels the Pacific (ABC); Munich Re: few hurricane losses; reinsurance pricing to fall further next year (Business Insurance); 'mega El Nino' debate | titles only; not CPC state releases | AEOLUS (CORAL, SHADE by interest) |
| 7 | repeat | United Fidelity failure: CNBC, CNN, UPI, WCIA, Fortune ('affordable-housing bet'), Seeking Alpha relays 11/28 to 11/30 | repeats of 20261127-020, -022 and 20261129-002, -003, -008; Fortune angle not read | REGINALD |
| 8 | combo:REGINALD/bank-failures | 'Seven Bank Failures in 2026, and One $1.83 Billion Hit' (Energy News Beat) | title only; count and cost NOT checked against FDIC; do not relay | REGINALD |
| 9 | repeat | Pakistan sends first troops to Saudi Arabia under the defence pact (FT) | announcement already on card 20261129-015 and the Iran anchor (no size) | FALCON |

- **Killed, not carded:** 'Fujairah Oil Zone Hit by Fire After Drone Attack as UAE Says it Intercepted Iran Missiles' (EnergyNow, dated 11/28) is the Reuters headline of **May 4, 2026**, word for word (cyprus-mail Reuters wire, read by the helper). No Fujairah attack on 11/27 to 11/28 found by my search (not proof of none). Kill log row same commit.
- **So what:** item 1 settles who leads the Spanish left into coalition talks; item 3 is the number most desks wait on today (the 11/27 FRED cell); nothing here moves a registered line.
