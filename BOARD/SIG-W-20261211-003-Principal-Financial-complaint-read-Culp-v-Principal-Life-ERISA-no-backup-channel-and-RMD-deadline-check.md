---
signal_id: "SIG-W-20261211-003"
date: "2026-12-11"
timestamp: "2026-12-11T03:55:18Z"
dispatched: "2026-12-11T03:55:18Z"
source: "Complaint, Culp v. Principal Life, S.D. Iowa 4:26-cv-00537, ECF 1 (12/9), from CourtListener RECAP, read whole [P], copy at AGENTS/WALTER/research/2026-12-10_walter-night/; CourtListener docket [P]; IRS RMD FAQs (1/29/2026) and RMD topics page (12/8/2026) [P]; IRS Form 5329 instructions (partly read); principal.com/service-update 12/10 [P]"
origin: ["Will request 22:52 ET 12/10"]
action: []
info: ["CYPHER", "SHADE", "HENRY", "LIQUID", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "complaint and IRS pages read; Form 5329 instructions partly read; participant counts unknown"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Principal Life Insurance Company", "Principal Financial Group", "PFG", "CYB-INC-107", "ERISA", "IRS", "required minimum distribution", "Cardinal Health", "Energy Transfer"]
word_count: 769
dispatch_note: "ROUTINE follow-up to 002: replaces 002's search-summary lawsuit row with the filing itself and answers 002's RMD question from IRS pages. No new owner decision; the 002 asks stand."
event_window: "open"
follows: ["SIG-W-20261211-002"]
---
# Principal Financial: complaint read (Culp v. Principal Life, S.D. Iowa 4:26-cv-00537, filed Dec 9): ERISA claims over no backup way to submit transactions, not a data-breach suit; RMD check: Dec 31 deadline stands, 401(k) RMDs cannot be taken from another account, no IRS relief found

# Principal Financial: the complaint, read whole, and the year-end RMD check

Follows SIG-W-20261211-002, whose lawsuit row did not come from the filing; this card reads the filing itself. Will's request 22:52 ET 12/10.

## The complaint (Culp v. Principal Life Insurance Company, S.D. Iowa, No. 4:26-cv-00537-RGE-WPK, filed 12/9; Judge Rebecca Goodgame Ebinger)

| Item | What the complaint says | Source |
|---|---|---|
| Defendant | Principal Life Insurance Company only, as paid recordkeeper and contract administrator; the parent Principal Financial Group is not named | complaint p. 1, para. 5 [P] |
| Plaintiffs | Terrance Culp (Cardinal Health 401(k)) left his job 12/4 and on 12/5 could not withdraw about $6,900 for rent and a move; the phone line played a recorded outage message; he borrowed and paid late fees. Renney Thomas (Energy Transfer 401(k)) could not move savings from a 2035 target-date fund to money market on 12/2 or 12/3, still blocked 12/8 | paras. 11-14 [P] |
| Theory | Not a data-breach case. ERISA fiduciary breach: Principal Life gave no working phone or written way to submit or confirm a transaction while its portal and call centers were down, and did not prepare or test one. Four counts: handling blocked transactions; preparing and testing emergency procedures; communicating; restoring Thomas's plan losses (ERISA 409(a)) | paras. 64-82 [P] |
| Classes | Financial Loss Class and Unresolved Transactions Class, covering distributions, withdrawals, rollovers, loans, contribution postings and investment instructions since 12/2; pleaded as at least dozens of members (para. 57) | paras. 54-57 [P] |
| Relief | Mainly an order to set up a secure phone or written channel, acknowledge and reconcile requests, and say whether to resubmit; plus surcharge for proved losses, plan restoration, fees | prayer a-g [P] |
| Other allegations | Principal told Culp a distribution ordinarily takes 10 to 15 days; TheStreet (12/7) reported outdated or incorrect balances from data feeds; Thomas received a security notice; the complaint names no unauthorized recipient of either plaintiff's records | paras. 12, 36, 48 [P] |
| Counsel | Shindler Anderson Goplerud & Weese (West Des Moines); Federman & Sherwood; Hall Attorneys | p. 23-24 [P] |
| Docket | 1 complaint (12/9), 2 summons issued (12/10); no Principal response yet | CourtListener docket 75489225 [P] |

## The RMD check (IRS pages read 2026-12-11)

| Rule | IRS text | Source |
|---|---|---|
| Deadline | "For each year after your required beginning date, you must withdraw your RMD by Dec. 31"; the first RMD by April 1 after the later of reaching 73 or retiring, if the plan allows | IRS RMD topics page, updated 12/8/2026 [P] |
| Still working | Employer-plan RMDs can wait until retirement "unless they're a 5% owner" | IRS RMD FAQs, updated 1/29/2026 [P] |
| No substitute account | "RMDs required from other types of retirement plans, such as 401(k) and 457(b) plans, must be taken separately from each of those plan accounts"; only IRAs can be pooled | IRS RMD FAQs Q5 [P] |
| Penalty | 25% excise tax on the shortfall, 10% if corrected within two years | IRS RMD FAQs Q8 [P] |
| Waiver | May be waived for "reasonable error" with "reasonable steps" to remedy, on Form 5329 with a letter of explanation; decided case by case, not automatic | IRS RMD FAQs Q9 [P] |
| Responsibility | "the account owner is ultimately responsible for taking the correct RMD amount" | IRS RMD FAQs Q6 [P] |
| Relief for this outage | None found on the IRS pages or announced by Principal; Principal's 12/10 page does not mention RMDs | IRS pages and principal.com [P] |

**So what:** retired Principal 401(k) participants aged 73 or older who have not yet taken their 2026 RMD cannot take it from an IRA or another plan. If Principal does not restore distributions in time to pay by 12/31, they face the 25% tax (for example $2,500 on a $10,000 shortfall), likely waivable but only on application. People who deferred a first RMD to 4/1/2026 owe two this year. Principal's 10-to-15-day processing time is alleged in the complaint, not stated by Principal. **Unknown:** how many participants have an unpaid 2026 RMD (many plans pay RMDs automatically earlier in the year), and whether Principal will pay automatic RMDs on schedule.

**For owners:** the complaint is a small, narrow ERISA case now (dozens of members pleaded, mostly injunctive relief); its weight is as a template if the outage runs into the RMD deadline. No new ask: grade it with 002.
