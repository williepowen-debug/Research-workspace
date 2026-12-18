import json
C=[]
C.append(dict(slug="BOJ-raises-to-1.50pct-Dec-18-vote-7-2-Asada-and-Sato-dissent-will-continue-to-raise-November-core-CPI-2.6pct-yen-ended-slightly-weaker-161.76-SAM-43",
title="The Bank of Japan raised its rate to 1.50% on Fri 12/18 by a 7-2 vote and said it 'will continue to raise'; November core inflation was 2.6%; the yen firmed to 160.77 and then gave it all back to about 161.76",
body="""# BOJ raises to 1.50% (Fri 12/18)

| Item | Reading | Source |
|---|---|---|
| **Decision** | Overnight call rate 'around 1.5 percent', from 1.25%. Deposit rate 1.5%, basic loan rate 1.75%. Effective **12/21** | [P] BOJ statement, read whole |
| **Vote** | **7-2.** Against: **Asada** (check the lagged effect of past hikes first) and **Sato** (uncertainty both ways has grown) | [P] same |
| **Guidance** | 'the Bank **will continue to raise** the policy interest rate'; timing and pace depend on the Middle East, AI and exchange rates | [P] same |
| **New weight** | Underlying inflation 'generally consistent' with 2%. The stated risk is that it goes **above** 2% | [P] same |
| Bond purchases | Not mentioned in the statement body; two other BOJ papers of 12/18 not read | [P] same |
| **November CPI** | Core (no fresh food) **2.6%** from 2.2%, forecast 2.6%. Headline 2.5%. **Without energy too: 2.2%, unchanged.** Services 1.4%, unchanged. Energy 7.7% from 2.2% as subsidies ended | ActionForex article, page read |
| **Yen** | 161.34 at 03Z, best **160.774** in the 06Z hour, **161.756** at 20:45Z. Weaker than 161.53 a day earlier | vendor hourly bars |

**So what:** a hike that was almost fully expected did not help the yen. It stayed above SAM's 160 line all day, so the intervention question stays open. The inflation jump is the end of an energy subsidy, not broader price pressure.

**Not read:** Governor Ueda's press conference. Three pages refused; search summaries say he called the pace 'not predetermined'. No dollar-yen official close and no Japanese bond yields were pulled here.

**For SAM:** your SAM-43 (a hike by 12/31) is yours to grade; your session already has the statement.""",
source="BOJ k261218a.pdf (boj.or.jp, read whole 2026-12-18T20:47Z); ActionForex 664545 of 12/18 02:51 GMT; Yahoo JPY=X hourly bars pulled 20:50Z",
origin=["WALTER calendar"],action=[],info=["SAM","LIQUID","BOND","HENRY","MIDAS","HANS","BRENT","NEXUS","RED","PROME"],
precedence="PRIORITY",signal_type="data-release",confidence=0.95,confidence_language="confirmed: decision and guidance from the BOJ statement; CPI from one secondary page",
cluster="ASIA_CHINA",domain="JAPAN_BOJ",entities=["Bank of Japan","Ueda","Asada","Sato","USDJPY","SAM-43","Japan CPI"],
dispatch_note="PRIORITY leg 2: registered prediction SAM-43 resolves on this event. SAM is live and reading the same statement, so it is on info with no ask. No safety-net line.",
route_origin="calendar 7i",route_summary="BOJ 1.25 to 1.50, 7-2, will continue to raise; Nov core CPI 2.6; USDJPY 160.77 to 161.76"))
C.append(dict(slug="Carnival-Q4-beat-0.24-vs-0.20-guide-2027-yield-guide-plus-2.8pct-but-first-quarter-minus-0.9pct-EPS-guide-2.50-fuel-per-ton-934-vs-573-cruise-stocks-up-7-to-8pct-CRU-12-CRU-14",
title="Carnival beat its own fourth-quarter guide and expects 2027 net yields up about 2.8%, but its first quarter down 0.9%; fuel cost 63% more per ton than a year ago; cruise stocks rose 7% to 8%",
body="""# Carnival fiscal Q4 (Fri 12/18)

| Item | Reading | Compare |
|---|---|---|
| **Adjusted EPS, Q4** | **$0.24** | own guide $0.20; $0.34 a year ago |
| Net yields, Q4, constant currency | +2.4% | 'over half a point better' than guide |
| **Net yields, 2027 guide** | **about +2.8%** (+3.2% without a loyalty accounting change) | only about +0.7% in current dollars |
| **Net yields, Q1 2027 guide** | **about -0.9%** (flat without the loyalty change) | 'residual impact of last spring's booking disruption' |
| EPS, 2027 guide | about $2.50 | $2.28 in 2026 |
| **Fuel per ton, Q4** | **$934** | $573 a year ago, +63% |
| Fuel assumed, 2027 | $781 a ton; each 10% is $206M of profit | 2026 average $777 |
| Customer deposits | $7,651M, +5.6% | current part alone +4.0% |
| Booked | nearly two-thirds of 2027, at record prices | company claim |
| Debt | $23B; 3.1x EBITDA | 3.4x a year ago |
| Dividend | $0.20 a quarter, from $0.15 | +33% |

**CRUISE has already graded it:** CRU-12 (2027 yield guide at or over +2.5%) and CRU-14 (deposits up 5% or more) both **CONFIRMED**. It notes the guide leans on the last three quarters, which must average about +3.8% to +4.0%, its own estimate.

**Shares, 15:45 ET, not closes:** Carnival $31.69 (+8.0%), Royal Caribbean $327.65 (+6.7%), Norwegian $19.63 (+7.6%).

**So what:** no sign here of consumers cancelling holidays. Two costs show: the first quarter is soft, and the strong dollar takes about two points off 2027 yields. **The fuel assumption is below what Carnival just paid**, so the 2027 guide is exposed if tanker attacks keep fuel high.

**Limits:** company figures. No regional price split is given. The annual report is not filed yet.""",
source="Carnival 8-K acc 0000815097-26-000121, Exhibit 99.1, accepted 2026-12-18 09:16 ET, read at SEC; AGENTS/CRUISE/research/2026-12-18_ccl-q4/RESULT.md; vendor quotes 20:48Z",
origin=["WALTER calendar","RESEARCH-INTAKE"],action=[],info=["CRUISE","CARL","CORAL","MARCO","BRENT","HENRY","RED","PROME"],
precedence="PRIORITY",signal_type="data-release",confidence=0.95,confidence_language="confirmed: 8-K exhibit read at the SEC",
cluster="CONSUMER_STAGFLATION",domain="CONSUMER_CREDIT",entities=["Carnival","CCL","Royal Caribbean","RCL","Norwegian","NCLH","CRU-12","CRU-14"],
dispatch_note="PRIORITY leg 2: registered CRUISE predictions CRU-12 and CRU-14 resolve on this print; CRUISE live and already graded, so info, no ask.",
route_origin="calendar 7i",route_summary="CCL Q4 0.24 vs 0.20 guide; FY27 yield +2.8, Q1 -0.9; EPS 2.50; fuel 934/t; CRU-12 and 14 CONFIRMED",
extra_fm={"consumer_transmission":"discretionary_demand","consumer_lens":"counter"}))
C.append(dict(slug="WSJ-via-TNW-large-US-banks-see-state-actors-behind-many-ARTEX-AI-attacks-some-paused-suspicious-activity-reports-FinCEN-systems-taken-offline-in-November-no-bank-breach-stated-CYPHER",
title="The largest US banks report a wave of AI-run cyberattacks they judge 'with high probability' to be partly state-run, per the Wall Street Journal; some paused suspicious-activity filings after Treasury's FinCEN took systems offline; no bank breach is stated",
body="""# AI cyberattacks on large US banks (WSJ, relayed 12/18)

| Item | What is stated | By whom |
|---|---|---|
| **Claim** | Several megabanks believe China and other states are behind many attacks; 'high probability' that states are behind a significant part | People familiar, WSJ |
| **Tool** | Many use **ARTEX**, the open-source AI attack framework in the FBI's November notice | Same people |
| Aim | Mostly gathering intelligence; 'some may be preparing to disrupt' the system in a conflict | Same people |
| **Breach or customer harm** | **None stated.** No attacked bank is named, no count given | article |
| **New: FinCEN** | Treasury's financial-crimes unit **took systems offline last month** after an incident; the attacker 'is no longer in its systems'; damage still being measured | FinCEN official, Thu 12/17 |
| **New: filings paused** | Some banks **paused suspicious-activity reports** until they knew more | unnamed sources |
| On the record | PNC's chief executive is 'scared to death of this stuff'; JPMorgan's finance chief would spend more if needed | conference, December |
| Other side | Comptroller Gould: banking is 'one of the most heavily fortified' sectors. China's embassy denies it | Senate hearing; embassy |

**Read how:** The Next Web's account of the Journal story, read whole. The Journal article itself was **not** read, and The Next Web did not confirm it. Will's bookmark adds a 'Defcon 1' comparison by executives; that line is not on the page I read.

**So what:** this is a claim about who is attacking, not evidence that a bank was broken into. The FinCEN outage is the harder fact: it is a Treasury system that every bank reports into.

**Action, CYPHER:** is the November FinCEN incident already in your ledger, and does the ARTEX-at-banks claim move a row? Say if any bank or vendor is named.""",
source="thenextweb.com 'US banks suspect China behind AI-fuelled cyberattacks', 2026-12-18 15:42 GMT, read whole; Will X bookmark 2133738102019489893",
origin=["x-bookmark","WALTER sweep"],action=["CYPHER"],info=["GIBBS","REGINALD","LIQUID","KREW","HAWK","NEXUS","RED","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.7,confidence_language="reports: one relay of a Wall Street Journal story on unnamed sources; Journal text not read",
cluster="CYBER",domain="CYBER",entities=["ARTEX","FinCEN","JPMorgan","PNC","China","Comptroller of the Currency","Wall Street Journal"],
dispatch_note="PRIORITY leg 3: new kind of event, a Treasury reporting system taken offline and banks pausing filings. Not IMMEDIATE: no named bank, no breach, no outage. Confidence held under the reports band because the primary is unread.",
route_origin="Will bookmark",route_summary="WSJ via TNW: megabanks see state-linked ARTEX wave; FinCEN systems offline Nov; SAR filings paused; no breach stated"))
for i,c in enumerate(C,1): c["id"]=f"SIG-W-20261218-{i:03d}"
json.dump(C,open('/home/willi/Research-workspace/AGENTS/WALTER/research/2026-12-18_walter-catchup/cards1.json','w'),indent=1,ensure_ascii=False)
