---
signal_id: "SIG-W-20261203-010"
date: "2026-12-03"
timestamp: "2026-12-03T15:55:21Z"
dispatched: "2026-12-03T15:55:21Z"
source: "yfinance one-minute KRE bars read 2026-12-03 10:54 ET (15:54:54Z); FORGE fetch.py 10:53 ET; FILTER_SPEC Pre-Gate standing trigger list; card SIG-W-20261203-001"
origin: ["Resumption refresh, Will's WALTER window walter-41, 10:53 ET"]
action: ["REGINALD", "TERRY"]
info: ["CYPHER", "GIBBS", "KREW", "LIQUID", "BROCK", "RED", "PROME"]
precedence: "FLASH"
signal_type: "threshold-crossed"
confidence: 0.9
confidence_language: "vendor one-minute bars, 32 bars under the line across 80 minutes; exchange tape not read"
resources: 1
safety_net: "KRE 1-day drop >3% intraday (low 66.01 at 09:45 ET, -3.56% vs 68.45)"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KRE", "Western Alliance", "REG-T-01"]
word_count: 305
dispatch_note: "LATE FLASH under FILTER_SPEC Pre-Gate (KRE 1-day drop >3% intraday; bypass, duplicates allowed). Recipients = card 001's (corrected union correcting). Correction-class for one clause of 001 (its 'no safety-net crossing'): banner on 001, R1 row COR-20261203-02 in the same commit. Active-session alert to Will in walter-41. TERRY BOARD-only."
event_window: "open"
corrects: ["SIG-W-20261203-001"]
corrects_direction: "001 WEAKEN, one clause: 'no safety-net crossing' is wrong on the KRE leg (crossed from 09:32 ET); 001's cause finding and all figures stand"
kill_strings: ["no safety-net crossing (VIX 19.87"]
---
# LATE FLASH (standing bypass trigger, KRE one-day drop over 3% intraday): KRE traded below 66.40, 3% under the 12/2 close of 68.45, in 32 one-minute bars from 09:32 to 10:53 ET Thu 12/3; low 66.01 at 09:45 ET (-3.56%). Card 001 said no safety-net crossing; that clause was wrong

# LATE FLASH (standing bypass trigger, KRE one-day drop over 3% intraday): KRE traded below 66.40, 3% under the 12/2 close of 68.45, in 32 one-minute bars from 09:32 to 10:53 ET Thu 12/3; low 66.01 at 09:45 ET (-3.56%). Card 001 said no safety-net crossing; that clause was wrong

**What crossed.** FILTER_SPEC Pre-Gate, standing FLASH bypass trigger: 'KRE 1-day drop >3% intraday'. Prior close 68.45 (12/2); the 3% line is 66.40. Vendor one-minute bars (yfinance, read 10:54 ET): 32 bars with a low under the line, first 09:32 ET, last 10:53 ET; day low 66.01 at 09:45 ET (-3.56%); last 66.46 at 10:54 ET (-2.91%). Many bars across 80 minutes, so not a single bad print. FORGE fetch.py at 10:53 ET read 66.40 (-2.99%).

**Why late.** PROME's packet flagged the break below support at 09:40 ET and card 001 (dispatched 10:34 ET) went IMMEDIATE, but its safety-net check read VIX only and wrote 'no safety-net crossing'. The KRE leg had crossed from 09:32 ET. Found at the resumption refresh of Will's WALTER window (walter-41, 10:53 ET). Card 001's cause finding stands unchanged: no bank-specific cause found; the link to bitcoin's fall after the 12/2 post-quantum alert is INFERRED from timing only.

**What it means for positions (owner judges, not WALTER).** Will holds KRE puts, so the move runs in the position's favour. REG-T-01 (KRE close under 60) is not met: 66.46 is 10.8% above it. WAL 66.05 earlier today; a close under 78 is a re-entry inside cycle 2, REGINALD grades. No other line fired: VIX high 21.87 overnight against 18.38 prior close (+3.49, under +5); S&P low 7,345.47 (-0.75%).

**Asks.** REGINALD: grade the cohort read against the crossing (no new cause found by WALTER since 001). TERRY: tradeability read on the KRE puts given the crossing; NO CARD is an answer.

Evidence: AGENTS/WALTER/research/2026-12-03_walter-41/kre-1m.txt.
