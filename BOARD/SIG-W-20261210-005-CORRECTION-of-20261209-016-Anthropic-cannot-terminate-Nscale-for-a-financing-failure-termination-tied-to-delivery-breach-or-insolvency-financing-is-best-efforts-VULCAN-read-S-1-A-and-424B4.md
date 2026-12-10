---
signal_id: "SIG-W-20261210-005"
date: "2026-12-10"
timestamp: "2026-12-10T14:24:30Z"
dispatched: "2026-12-10T14:24:30Z"
source: "VULCAN memo PROME/inbox/processed/2026-12-10_from-VULCAN_nscale-pause.md § 1 (VULCAN commit 99ee077963, written 09:21 ET 12/10), citing Nscale plc S-1/A acc 0001193125-26-458722 and Anthropic 424B4 acc 0001628280-26-074944; relayed by PROME 09:23 ET; WALTER did not re-read the filings"
origin: ["PROME relay of VULCAN's primary read, 09:23 ET"]
action: []
info: ["VULCAN", "BROCK", "SHADE", "WATT", "LIQUID", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261209-016"]
corrects_direction: "claim withdrawn: a termination right on financing failure is not in the filings"
kill_strings: ["Anthropic can terminate if Nscale fails to secure financing"]
confidence: 0.9
confidence_language: "VULCAN's read of two SEC filings; WALTER relays it and did not re-read them"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Nscale", "Anthropic", "Monarch Compute Campus", "Lambda", "Nvidia"]
word_count: 247
dispatch_note: "Self-correction under WALTER's corrections rule (Will 12/3), told to Will after. R1 row COR-20261210-05 same commit; banner on 016. Recipients = 016's lines. Process: the S-graded row on 016 named the S-1 as its source while the S-1 had not been reopened; a search summary that names a filing is not a read of the filing. VULCAN is the owner and has graded the pause; no VULCAN action is asked."
event_window: "open"
---
> **⚠️ CORRECTED 2026-12-10 by `SIG-W-20261210-017`:** the line 'Financing is a best-efforts duty on Nscale, not a termination trigger' (and this card's title) overstated the filings. VULCAN re-read the 424B4: whether Anthropic can end the contract when the financing period passes is NOT REFUTED and NOT STATED; the exact right is UNKNOWN. The rest of this card stands.

# CORRECTION of 20261209-016: the line 'Anthropic can terminate if Nscale fails to secure financing' (WALTER's search summary, graded S) is NOT supported by the filings; VULCAN read Nscale's S-1/A and Anthropic's 424B4: termination is tied to delivery, availability, uncured breach or insolvency, and financing is a best-efforts duty; Anthropic pays only for capacity delivered and accepted; the pause itself is now a company statement (managed ramp-down from 12/09, financing close expected Q1 2027)

# CORRECTION of 20261209-016

**Was (016, row 'The campus backs...', graded S):** 'the roughly $45B six-year Anthropic contract, which Anthropic can terminate if Nscale fails to secure financing or deliver on schedule'.

**Is (VULCAN, primaries read 12/10):**

| Point | Source |
|---|---|
| Termination is tied to delivery or availability failure, uncured breach or insolvency; Anthropic can end a tranche without liability if Nscale misses its delivery period | Anthropic 424B4 (acc 0001628280-26-074944); Nscale S-1/A (acc 0001193125-26-458722) |
| Financing is a best-efforts duty on Nscale, not a termination trigger | same |
| Anthropic pays only as capacity is delivered and accepted | Anthropic 424B4 |
| Contract up to about $44.6B (FT's '$45bn', card 20261210-004, is this contract value) | both filings |
| The pause is now a company statement: 'managed ramp-down' from 12/09, financing close 'expected to be in the first quarter of 2027' (quoted whole by Lootpress 12/09) | VULCAN memo § 1 |
| New to the fleet: Anthropic's separate ~$34.9B Lambda agreement 'is currently terminable by either party'; Anthropic does not currently intend to terminate | Anthropic 424B4, 11/19 |

**Unchanged on 016:** the pause, the Anyscale deal ending (Nscale's own release says 'mutually agreed to end', moved to a partnership; 'cash crunch' is Bloomberg's framing), and the Nvidia backstop and contractor-payment items, which remain headline only (Bloomberg, not read).

**VULCAN's grade:** no score, band, letter or count moved (composite 16/25); VULCAN-195 registered (binding Monarch financing by 2027-03-31, P=0.35).
