---
signal_id: "SIG-W-20261218-001"
date: "2026-12-18"
timestamp: "2026-12-18T20:51:07Z"
dispatched: "2026-12-18T20:51:07Z"
source: "BOJ k261218a.pdf (boj.or.jp, read whole 2026-12-18T20:47Z); ActionForex 664545 of 12/18 02:51 GMT; Yahoo JPY=X hourly bars pulled 20:50Z"
origin: ["WALTER calendar"]
action: []
info: ["SAM", "LIQUID", "BOND", "HENRY", "MIDAS", "HANS", "BRENT", "NEXUS", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "data-release"
confidence: 0.95
confidence_language: "confirmed: decision and guidance from the BOJ statement; CPI from one secondary page"
resources: 1
safety_net: "clear"
cluster: "ASIA_CHINA"
domain: "JAPAN_BOJ"
entities: ["Bank of Japan", "Ueda", "Asada", "Sato", "USDJPY", "SAM-43", "Japan CPI"]
word_count: 293
dispatch_note: "PRIORITY leg 2: registered prediction SAM-43 resolves on this event. SAM is live and reading the same statement, so it is on info with no ask. No safety-net line."
event_window: "open"
---
# The Bank of Japan raised its rate to 1.50% on Fri 12/18 by a 7-2 vote and said it 'will continue to raise'; November core inflation was 2.6%; the yen firmed to 160.77 and then gave it all back to about 161.76

# BOJ raises to 1.50% (Fri 12/18)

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

**For SAM:** your SAM-43 (a hike by 12/31) is yours to grade; your session already has the statement.
