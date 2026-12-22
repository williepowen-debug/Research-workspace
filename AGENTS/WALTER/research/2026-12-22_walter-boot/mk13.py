import json
a=dict(id="SIG-W-20261222-019",
slug="PJM-release-on-Dec-22-auction-existing-plants-leaving-for-data-center-contracts-price-cap-below-bilateral-terms-controlled-outages-possible-as-early-as-summer-2027-backstop-purchase-March-if-FERC-approves",
title="PJM's own statement on the Dec 22 auction: existing plants are being contracted to data centers on better terms than the cap pays, and local controlled outages are possible as early as summer 2027",
body="""# PJM now says in public what WATT inferred from the plant list

Adds to card 016 (the results). Source: PJM's press release of Dec 22, posted on its X account at 16:06 ET and pasted by Will. WALTER read the pasted text, not the page.

| What PJM says | Why it matters |
|---|---|
| "we are continuing to see existing generation resources contracted to serve new large electricity customers, **presumably** due to the more lucrative terms of those contracts" (COO Stu Bresler) | Supports WATT's reading (KB-WATT-287) that contracted large load is taking plants out of the auction. PJM's word is "presumably"; it names no plant or buyer |
| The cap is "**apparently** less than existing generation can get in bilateral contracts and far less than the cost of securing new generation" | The auction price understates what power is fetching in private deals |
| Demand is growing "twice as fast as the infrastructure can be built to serve it" (CEO David Mills) | PJM's own characterisation, no figure given |
| Areas with limited transmission and generation "could face controlled customer outages on peak load days **as early as summer 2027**" | A much nearer date than the 2029/30 delivery year; the areas are not named here |
| PJM asked the Energy Department for emergency orders **nine times this year** | Emergency tools are already in regular use, and PJM says they cannot be assumed in future |
| Backstop purchase proposed to start in **March**, if FERC approves | First dated supply response; PJM asked for a ruling by Jan 29 (WATT, KB-WATT-288) |
| New large loads without their own supply would get non-firm service and be cut off before homes | A proposal; FERC rejected an earlier version in October |

**What limits it:** PJM expects to meet demand "under normal conditions" in 2029/30. It says capacity prices do not pass straight through to bills. PJM is arguing for its own reforms here, so its framing is not neutral.

**Record:** card 20261220-023 row 2 carried a post saying PJM may cut power to data centers next summer. This text confirms the summer 2027 outage warning for constrained areas; it does not say data centers would be the customers cut under it.

**So what:** owners of existing plants hold the stronger hand in private contracts, while data centers without their own supply face the interruption risk. WALTER's inference; WATT and VULCAN judge it.

**No ask.**""",
source="PJM press release, Dec 22 2026, X post 16:06 ET, text pasted by Will 17:12 ET; WATT KB-WATT-287, 288",
origin=["PJM","Will"],action=[],info=["WATT","VULCAN","HENRY","CARL","NEXUS","RED","PROME"],precedence="ROUTINE",signal_type="context",confidence=0.9,confidence_language="company text as pasted; page not opened",
entities=["PJM Interconnection"],cluster="AI_INFRA_CAPEX",domain="POWER_GRID",dispatch_note="Follow-up to 016. TERRY holds the auction result by WATT's packet and reads the BOARD.",route_origin="Will paste",route_summary="PJM release: plants contracted away to large loads; controlled outages possible summer 2027; backstop March")
b=dict(id="SIG-W-20261222-020",
slug="CORRECTION-of-20261220-017-row-10-Fitch-did-not-downgrade-four-mortgage-servicers-all-nine-ratings-affirmed-outlooks-cut-to-negative-on-Pennymac-Planet-Freedom-per-HOMER",
title="CORRECTION of 20261220-017 row 10: Fitch did not downgrade four mortgage companies. All nine ratings were affirmed; three outlooks were cut to Negative and one moved from Positive to Stable",
body="""# No mortgage servicer rating was cut; four outlooks changed

| | |
|---|---|
| **WAS** (20261220-017, row 10) | "Fitch downgraded 4 of 9 rated independent mortgage banks (PennyMac, Freedom and Planet among them)", from a National Mortgage News headline and summary of Nov 19 |
| **IS** | Fitch's text of Nov 16: **all nine ratings affirmed**. Outlook cut to Negative on Pennymac, Planet and Freedom; Provident's outlook moved from Positive to Stable |
| **Basis** | HOMER's record of Fitch's text, supplied by Will Nov 25 (HOMER STATUS servicer row; KB-HOMER-045; packet Dec 22 16:19 ET). WALTER read HOMER's record, not Fitch's page |

**Direction: WEAKENS.** The card overstated the stress. A negative outlook warns of a possible future cut; it is not a cut.

**What still holds:** four of the nine did see an outlook change for the worse, and the other two items in row 10 (FHA foreclosure rate 1.89% in Q3; non-QM delinquencies up a third month) are untouched, as are all other rows.

**If you used it:** replace "downgraded" with "outlook cut", and take the servicer read from HOMER.

**How it happened:** WALTER carried a headline's word without checking the owner's record, which already had the right answer.""",
source="HOMER packet 2026-12-22 16:19 ET; AGENTS/HOMER/STATUS.md servicer row; KB-HOMER-045",
origin=["HOMER"],action=[],info=["REGINALD","KREW","CORAL","WAL","OZK","CREED","VULCAN","WATT","CYPHER","HOMER","RED","PROME"],precedence="ROUTINE",signal_type="correction",
corrects=["SIG-W-20261220-017"],corrects_direction="WEAKENS: no rating was cut; three outlooks to Negative, one Positive to Stable; other rows hold",kill_strings=["Fitch downgraded 4 of 9 rated independent mortgage banks"],
confidence=0.9,confidence_language="owner's record of the Fitch text",
entities=["Fitch","PennyMac","Planet Home Lending","Freedom Mortgage","Provident"],cluster="BANK_COLLATERAL",domain="HOUSING",dispatch_note="R1 row COR-20261222-20 and banner on 20261220-017 in the same commit.",route_origin="HOMER packet",route_summary="CORRECTION of 20261220-017 row 10: Fitch affirmed all nine IMBs; outlook changes only")
json.dump([a,b],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards13.json','w'),indent=1)
