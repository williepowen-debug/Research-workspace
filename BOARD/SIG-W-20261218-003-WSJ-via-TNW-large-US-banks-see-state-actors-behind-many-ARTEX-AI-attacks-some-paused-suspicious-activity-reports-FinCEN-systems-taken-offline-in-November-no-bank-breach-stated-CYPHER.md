---
signal_id: "SIG-W-20261218-003"
date: "2026-12-18"
timestamp: "2026-12-18T20:51:07Z"
dispatched: "2026-12-18T20:51:07Z"
source: "thenextweb.com 'US banks suspect China behind AI-fuelled cyberattacks', 2026-12-18 15:42 GMT, read whole; Will X bookmark 2133738102019489893"
origin: ["x-bookmark", "WALTER sweep"]
action: ["CYPHER"]
info: ["GIBBS", "REGINALD", "LIQUID", "KREW", "HAWK", "NEXUS", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.7
confidence_language: "reports: one relay of a Wall Street Journal story on unnamed sources; Journal text not read"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["ARTEX", "FinCEN", "JPMorgan", "PNC", "China", "Comptroller of the Currency", "Wall Street Journal"]
word_count: 318
dispatch_note: "PRIORITY leg 3: new kind of event, a Treasury reporting system taken offline and banks pausing filings. Not IMMEDIATE: no named bank, no breach, no outage. Confidence held under the reports band because the primary is unread."
event_window: "open"
---
# The largest US banks report a wave of AI-run cyberattacks they judge 'with high probability' to be partly state-run, per the Wall Street Journal; some paused suspicious-activity filings after Treasury's FinCEN took systems offline; no bank breach is stated

# AI cyberattacks on large US banks (WSJ, relayed 12/18)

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

**Action, CYPHER:** is the November FinCEN incident already in your ledger, and does the ARTEX-at-banks claim move a row? Say if any bank or vendor is named.
