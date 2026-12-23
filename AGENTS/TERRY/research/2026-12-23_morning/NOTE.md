# TERRY morning wake, Wed 2026-12-23 (D:L1835)

**1. Horton (WQ-958).** Card § 0a holds the re-price. Files here: `dhi_reprice.py`, runs 1 and 2, `DHI_chain_run2.txt`, `base_DHI.txt` (STALE FEED, not used). **The percentages in the two run files are wrong as day changes** (WALTER caught it too): the "prior" column is the 12/21 close ($128.23, hence +1.77% and +1.74%) because the vendor lacks the 12/22 daily bar. DHI's true change was +0.4%. The run files stay as raw output; the day's changes on the card use the vendor's previous-close field ($129.98). One web search found no December analyst estimate for Horton's orders, so the consensus is UNKNOWN.

**2. February VIX row.** Re-price condition retired; CAL-0015 untouched.

**3. Inbox, ten packets (six in the brief, plus ISHM, CORAL, VULCAN and CARL, which arrived this morning)**

| Packet | Read |
|---|---|
| HOMER new-home sales; HOMER KB Home call | Used on the Horton card. KB's margin and community count are NOT carried to Horton (HOMER's limit) |
| VIOLET | Adopted, item 2 |
| BOND rate split | NO CARD. IHRT $0.44, FLL $0.25: the fall came first, and the listed puts show no usable two-sided market near the money (vendor, about 10:42 ET). BOND claims no edge |
| FALCON Basra | NO CARD. A 6% stop is a tail, a denied headline is not a payoff, and energy is STAND DOWN. Logged to `COMBO-GULF-ESCALATION`. Reopens on a sourced stop of a day or more, or a second source for loadings near 2.2 mb/d |
| HOMER Freddie first-loss | NO CARD. NREF $10.16; Feb-19-2027 10 put 0.50/0.90, open interest 7: about 57% wide, no dated event, HOMER finds no clean short. Reopens on a dated downside call |
| ISHM core orders | NO CARD. ISHM sees no investment implication: the headline is 91% aircraft and backlog rose. Reopens on ISM orders and production both under 50 on 1/05 |
| CORAL Florida | NO CARD. No bank, insurer or bond loss. Reopens on a rating action citing Amendment 3 or large insured Panhandle losses |
| VULCAN Nvidia cut and bill clock | NO CARD. No filed contract term is triggered by AA-, and the cut came after most of SMH's 12/22 fall. Export bill: a material hit is still CANNOT SAY YET, so my reopen line for chips is not met; the SMH card stays DEAD |
| CARL vacation plans | NO CARD; Disney stays WAIT. 40.3% is under CARL's 42% line, but it is one preliminary month and none of the row's three evidence legs. Noted on the row. CARL's file, staged by CARL, was committed inside TERRY's aacfec6a7c by accident; content unchanged |

Nothing added to WORTH_A_LOOK: none had an interesting shape. BOND's weak-debt names (LILA, MPT, LDI, JELD, XRX, HTZ, TROX) stay NOT ASSESSED.
