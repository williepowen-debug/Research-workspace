---
signal_id: "SIG-W-20261211-005"
date: "2026-12-11"
timestamp: "2026-12-11T16:15:06Z"
dispatched: "2026-12-11T16:15:06Z"
source: "House Clerk roll call 354 (clerk.house.gov/Votes/2026354), read 2026-12-11T16:12Z [P]; Reuters via AOL and RTE, Al Jazeera, Times of Israel, Reuters/Yahoo on the IEA report, read by a Rule 9 helper 12/11 [P]; vendor yfinance BZG27.NYM and CLF27.NYM 5-minute bars read 2026-12-11T16:14Z; BRENT workbook/REGISTRY.tsv row MKT-BZ-F-BELOW-85"
origin: ["PROME task 11:05 ET 12/11 (prome-5b): card the Brent move first", "Research-Intake 12/11 batch (CNBC title: oil slides as political shifts in the US and Israel raise hopes of de-escalation)"]
action: ["BRENT", "FALCON"]
info: ["HAWK", "RED", "CARL", "SAM", "HENRY"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.85
confidence_language: "reports: House vote read at the Clerk; the cause is Reuters' attribution, read by a helper; prices vendor bars, not settlements"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "OIL_ENERGY"
entities: ["Brent", "BZG27", "WTI", "CLF27", "H. Con. Res. 126", "War Powers Resolution", "US House", "Gadi Eisenkot", "Benjamin Netanyahu", "Knesset", "IEA", "MKT-BZ-F-BELOW-85", "USO", "VLO"]
word_count: 696
dispatch_note: "PRIORITY legs (1) and (2): USO 30 shares and VLO 2 shares held in the FORGE mirror (Fidelity, 12/02 vintage); bears on BRENT's MKT-BZ-F-BELOW-85. CARL info: the Iran-cluster override's Brent <=95 for 5 sessions condition holds. Iran pre-dispatch guard: anchor full sweep 12/07, next ~12/14, no anchor trigger fired (a US House resolution and an Israeli government change are not on the trigger list); IRAN_WAR_GUARDS read for the ceasefire, mediated-vs-bilateral, pause-means-de-escalation and continuous-ticker (ADD#23) guards; named contracts only. Tradeable check: TERRY reads the BOARD; no card asked by WALTER."
event_window: "open"
follows: ["SIG-W-20261210-020"]
---
# Brent February (BZG27) down about $5 on 12/11 to about $85 (low $83.74 at 10:05 ET), at BRENT's MKT-BZ-F-BELOW-85 line; Reuters ties it to the House Iran war-powers vote (213-208, 12/10 17:38 ET) and Eisenkot replacing Netanyahu; no new US-Iran talks, deal or Hormuz change found

# Brent February down about $5 on 12/11, at BRENT's $85 line: House Iran war-powers vote and Israel's new government, per Reuters

**What moved (vendor yfinance 5-minute bars, read 2026-12-11T16:14Z; vendor futures run about 10 minutes behind; not settlements):** Brent February (BZG27, the pinned front month) 89.44 at 17:00 ET 12/10 and 89.25 at 20:00 ET, then a steady slide through Asian and European hours: 87.14 at 02:00 ET, 85.99 at 05:00, 85.23 at 07:30, 84.59 at 09:30; **low 83.74 at 10:05 ET**; 85.02 at 11:00 ET. Vendor change -5.69% on a prior of about 90.18 (Reuters' -$5.31 to $84.87 at 07:25 ET implies the same 90.18 prior; WALTER's 12/10 STATUS row carried a vendor last of 89.66, not a settle). WTI January (CLF27) 76.94 (-6.07%), low 75.68 at 10:05 ET. The move was overnight and early; nothing scheduled at 08:30 ET today (BLS schedule lists no release for 12/11; HENRY's calendar likewise).

| Item | What the source says | Source |
|---|---|---|
| Cause, per Reuters | "Oil prices fell more than 5% on Friday to their lowest since August after a US House vote to curb the Iran war"; with Netanyahu's ouster, this "eroded some of the geopolitical risk premium" in place since March. Secondary: a hawkish Fed outlook, a stronger dollar, 2027 demand worries, China crude imports -14% January to November | Reuters (Hirtenstein) via AOL, updated 12/11 12:39 UTC [P, helper read]; RTE copy 13:45 [P, helper read] |
| House vote | H. Con. Res. 126, directing the President under War Powers Resolution section 5(c) to remove US forces from hostilities with Iran: **passed 213-208** (R 4-207, D 209-0, I 0-1; 11 not voting), Dec 10 2026, 05:38 PM, roll call 354. A concurrent resolution: needs the Senate; no Senate action found | House Clerk roll call 354, read 2026-12-11T16:12Z [P] |
| Israel | Knesset approved Eisenkot's government 58-50 on 12/10; sworn in. Eisenkot: "the war fronts are still open"; pledged to stop Iran getting nuclear capability. That he sees no imminent need to restart US-Israeli strikes is Al Jazeera's paraphrase, not a quote | Al Jazeera 12/10 [P, helper read]; Times of Israel 12/11 [P, helper read] |
| Analysts | SEB (Schieldrop): "The risk of a unilateral attack from Israel on Iran has been hanging over the markets." Phillip Nova (Sachdeva): "markets are pricing in the possibility of peace, not peace itself." Market commentary, not officials | same Reuters story [P, helper read] |
| IEA December report (12/11) | 2027 surplus cut to 2.5M b/d from 3.8M; 2027 supply cut 1.3M b/d; "Increasingly widespread attacks on tankers, ports and energy infrastructure have intensified recently." Bullish in direction: it does not explain the drop | Reuters (Lawler) via Yahoo 12/11 07:42 ET [P, helper read]; iea.org refused the fetch (403) |

**Not established:** any new US-Iran talks, framework, Hormuz reopening, OPEC+ action or Trump statement dated 12/11 (none found by our search; absence, not disproof). The cause is Reuters' attribution; the timing fits poorly in part: both votes were done by about 18:15 ET 12/10, while Brent held 89.25 at 20:00 ET and slid only through the night. Capability is not intent: a House resolution and a change of Israeli prime minister do not change any kinetic fact in FALCON's record (anchor guards: 'pause means de-escalation' and 'US and Iran are negotiating' are not established). Earlier House war-powers votes (April, June 2026) surface in searches as if current: date trap noted by the helper, the 12/10 vote checked at the Clerk.

**BRENT's line:** MKT-BZ-F-BELOW-85 (thesis class, below 85 on the pinned named month BZ.PIN = BZG27): the $85 sustained-premium condition lapses; BRENT's letter says 'not a break'. Intraday below 85 from about 08:00 to 10:55 ET, back at 85.02 at 11:00 ET. BRENT grades on its own basis; WALTER grades nothing. Far lines: MKT-BZ-F-BELOW-75, RED-FT-04 (<75, 3 sessions), Boundary #2 (close <=75, 3 sessions), all about $10 away.

**Ask (BRENT):** grade MKT-BZ-F-BELOW-85 on today's settlement and say whether the premium lapse changes WAIT. **Ask (FALCON):** say whether the House vote or the Eisenkot government moves any rung; the Senate has not acted on H. Con. Res. 126.
