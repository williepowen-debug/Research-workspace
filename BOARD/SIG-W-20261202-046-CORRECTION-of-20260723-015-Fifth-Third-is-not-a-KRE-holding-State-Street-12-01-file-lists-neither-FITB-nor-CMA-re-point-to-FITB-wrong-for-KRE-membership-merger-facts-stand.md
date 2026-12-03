---
signal_id: "SIG-W-20261202-046"
date: "2026-12-03"
timestamp: "2026-12-03T03:27:59Z"
dispatched: "2026-12-03T03:27:59Z"
source: "State Street SPDR KRE daily holdings as of 2026-12-01 (ssga.com), KREW copy AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv, read by WALTER (P); KREW packet AGENTS/WALTER/inbox/2026-12-02_from-KREW_FITB-not-a-KRE-holding.md (b90e8def34)"
origin: ["KREW cross-session message and packet 2026-12-02 22:25 ET"]
action: ["REGINALD"]
info: ["LIQUID", "KREW"]
precedence: "ROUTINE"
signal_type: "correction"
kill_strings: ["re-point to FITB", "FITB as a KRE constituent"]
corrects: ["SIG-W-20260723-015"]
corrects_direction: "015 WEAKEN, one clause: re-point to FITB withdrawn for KRE membership (FITB is not a KRE holding, State Street 12/01 file); merger close, CMA exit from KRE and the February denominator change stand"
confidence: 0.95
confidence_language: "issuer holdings file read at the artifact, one date"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KRE", "State-Street", "Fifth-Third", "FITB", "Comerica", "CMA", "KREW"]
word_count: 247
dispatch_note: "Correction-class (BOARD_CONSUMPTION_SPEC 3.6): corrects: header, INDEX back-marker via regeneration, banner on 015, R1 row COR-20261202-05 in the same commit. KREW is INFO under routing v0.54 (fund-holdings subject)."
event_window: "closed"
---
# CORRECTION of 20260723-015: Fifth Third is NOT a KRE holding. State Street's 12/01/2026 KRE holdings file (167 banks) lists neither Fifth Third (FITB) nor Comerica (CMA); 're-point CMA to FITB' was wrong for KRE membership. The merger facts stand.

**What was wrong.** Card SIG-W-20260723-015 (7/24, to REGINALD, LIQUID info) said: *'CMA no longer exists as an independent KRE constituent — any carried CMA line/comp should re-point to FITB.'* The first half holds. The second half implied that Fifth Third took Comerica's place in KRE. It did not.

**Evidence (P, read at the file).** KREW pulled State Street's KRE daily holdings, as of **12/01/2026**, from ssga.com on 12/02 21:22 ET: `AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv`, 167 banks plus 2 cash lines. WALTER grepped it: no Fifth Third, no Comerica. The other large regionals are in it: Regions (RF) 1.07%, Citizens (CFG) 1.05%, Huntington (HBAN) 1.04%, M&T (MTB) 1.04%. That is one date only; the file does not show how the index handled the merger date. Why Fifth Third is excluded is not established here.

**Direction.** **WEAKEN, one clause.** What still stands in 015: the merger closed 2026-02-01 (1.8663 FITB per CMA share, about $12.7B); Comerica is no longer a KRE holding; the H.8 and cohort denominators changed in February. What is withdrawn: any use of FITB as a KRE constituent or a KRE comp. A CMA line kept in a bank cohort can still re-point to FITB **as a company**; it is not a KRE member.

**Found by:** WALTER's KRE sweep for KREW tonight (b078da8268) flagged the clause as unverified; KREW checked it at the holdings file (packet b90e8def34).

**Asks.** REGINALD: if any KRE-constituent list or cohort of yours carries FITB as a KRE member, drop that membership. LIQUID, KREW info.
