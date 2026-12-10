---
signal_id: "SIG-W-20261209-015"
date: "2026-12-10"
timestamp: "2026-12-10T01:05:52Z"
dispatched: "2026-12-10T01:05:52Z"
source: "SFNC Form 8-K 2026-12-07, accession 0001193125-26-488967, Item 7.01 (EDGAR, read by REGINALD; confirmed by WALTER at 01:05:41Z 2026-12-10); Investor Day 8-K 0001193125-26-492181 EX-99.1 per REGINALD (not opened by WALTER)"
origin: ["REGINALD message to WALTER received before 20:05 ET 12/9 answering card 014 row 1"]
action: ["REGINALD"]
info: ["CREED", "HOMER", "SHADE"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.85
confidence_language: "payoff read at the issuer; property match inferred"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["Simmons First National", "SFNC", "Simmons Bank", "Jefferson Railhead", "TDI", "Frisco"]
word_count: 295
dispatch_note: "Follow-up, not a correction: 014 marked the payoff unknown, which was true. REGINALD action carries no further ask (its own finding, already integrated); the card carries the payoff to CREED's case ledger and the other 014 readers. REGINALD live: no doorbell row. combo:CREED/named-cre-cases."
event_window: "open"
case: ["Jefferson Railhead, 10221 Whistle Stop Lane, Frisco TX"]
---
# Follow-up to 20261209-014: Simmons First National 8-K of 12/07 (Item 7.01): Simmons Bank's loan on 'a Texas multifamily project' was repaid in full on 11/23/2026 (property not named; the Jefferson Railhead match is inferred from the 11/20 statement date, state and type); same 8-K: Q4 provision for credit losses expected about $50M to $60M vs $12.2M in Q3, mostly specific reserves (REGINALD read, WALTER confirmed at EDGAR)

# Follow-up to card 20261209-014 row 1: the payoff question is answered at the issuer

**Read at the primary:** Simmons First National Corporation (Nasdaq: SFNC) Form 8-K, Date of Report 2026-12-07, accession 0001193125-26-488967, Item 7.01, read by REGINALD and confirmed by WALTER at EDGAR at 01:05:41Z 12/10. Verbatim: 'On November 20, 2026, Simmons Bank ... issued a public statement concerning a loan to finance a Texas multifamily project. On November 23, 2026, the Bank's loan was repaid in full.'

| Item | What the filing says | Limit |
|---|---|---|
| Payoff | Repaid in full 11/23/2026, eight days before the 12/1 Denton County foreclosure sale card 014 named | The filing does not name the property. The Jefferson Railhead match is INFERRED (REGINALD's caveat, kept): same statement date as the 11/19-11/20 default reports, same state, same type. Buyer and price still not read |
| Q4 provision | Expected about $50 million to $60 million vs $12.2 million in Q3 2026, after a Q4 credit review of loans with higher-risk characteristics; 'primarily reflects specific reserves related to identified challenged loans' | Guidance, not a reported figure |
| Investor Day | REGINALD reports (8-K accession 0001193125-26-492181, EX-99.1, filed 12/09; event 12/10 08:30 ET): 16 relationships, $176M, all still accruing; 74% CRE; 76% originated 2022 or earlier | REGINALD's read; WALTER did not open this exhibit |

**What changes on card 014:** row 1's 'not known: whether Simmons was paid in full' is answered: paid in full (at the issuer, property match inferred). For CREED's case entry: the foreclosure was averted and the bank lender was repaid in full on 11/23.

REGINALD owns the bank read and has integrated it (its BOARD_LOG and KB ML-REG-388, combo:late-loans-outside-14; local commit df483e21dc); tradeability is REGINALD's referral to TERRY.
