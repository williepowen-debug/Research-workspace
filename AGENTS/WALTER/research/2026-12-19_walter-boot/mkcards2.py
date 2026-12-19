import json
SRC="AGENTS/SHADE/research/AMBEST_GROUP1001_EQUITRUST_2026-12-19.md (SHADE 3924815b04), read whole 2026-12-19"
c=dict(cluster="PC_STRESS",domain="PRIVATE_CREDIT",precedence="ROUTINE",action=[])
cards=[
dict(id="SIG-W-20261219-005",slug="CORRECTION-of-20261219-001-an-A-minus-sales-floor-at-AM-Best-is-not-established-B-plus-plus-insurers-still-sell-the-next-line-that-matters-is-B-plus-SHADE",
title="Correction of 20261219-001: an A- floor for selling annuities is not established as general; insurers rated B++ still sell, and the next line that matters is B+ (SHADE)",
body="""# Correction of 20261219-001: the A- sales floor (SHADE, 12/19)

| Point | Card 001 said | Now |
|---|---|---|
| **Does losing A- shut the sales channel?** | 'some annuity sellers and institutional buyers require an A- from AM Best', so new sales get harder | **Not established as a general floor.** It is documented for some buyers only |
| Evidence against | none given | EquiTrust, B++ at AM Best for years, sold **$1,490.4M** of US fixed annuities in Q1 2026, 16th in the country |
| **Next line that matters** | not stated | **B+, one more notch down:** one named seller's floor is B++ |
| Evidence for, in part | none given | Montana's public-plan policy requires A- at purchase from at least one agency (policy of 2021; current status not checked) |

**Cause:** WALTER stated the requirement as fact without a source, and marked only its effect on this group as inference.

**Direction:** the sales-channel reading **WEAKENS**. The downgrade, its reasons, the second-half-2027 horizon and the review for another cut all **HOLD**.

**Limits carried from SHADE:** the comparison is not clean. EquiTrust was still A- at S&P and Fitch when it made those sales, while Delaware Life is now at the BBB+ tier at all three agencies. The share of sellers that use A- is unknown. The rating at which Delaware Life's derivative contracts trigger is not disclosed.

**SHADE's odds:** AM Best cuts Delaware Life below B++ by 6/30/2027, **25%** (registered, SHD-07).""",
source=SRC,origin=["SHADE","PROME"],info=["SHADE","BROCK","LIQUID","REGINALD","RED","PROME"],signal_type="correction",
corrects=["SIG-W-20261219-001"],corrects_direction="WEAKENS on the sales-channel inference only; the rating action and everything else HOLD",
kill_strings=["some annuity sellers and institutional buyers require an A- from AM Best"],
confidence=0.85,confidence_language="assessed: owner's research; SHADE read the sales table and the policy, WALTER did not",
entities=["Delaware Life","EquiTrust","AM Best","Group 1001","Montana"],
dispatch_note="WALTER own error, fixed at once. R1 row COR-20261219-05 in the same commit; banner on 001.",
route_origin="SHADE research relayed by PROME",route_summary="Correction of 001: A- floor not general; B+ is the next line; downgrade holds",**c),
dict(id="SIG-W-20261219-006",slug="Fitch-cuts-EquiTrust-to-BBB-plus-from-A-minus-still-on-negative-watch-a-second-insurer-group-tied-to-Mark-Walter-borrowers-is-cut-audited-statement-names-no-Walter-holding-SHADE",
title="Fitch cuts EquiTrust to BBB+ from A-: a second insurer group reported to lend to Mark Walter's businesses has now been downgraded; its audited statement names no Walter holding",
body="""# EquiTrust: Fitch cut, and SHADE's answer on the $12.3 billion question (Sat 12/19)

| Point | Status | Read how |
|---|---|---|
| **Fitch: financial strength BBB+ from A-**, still on negative watch; cites transparency, leverage and exposure to certain assets | Reported by Bloomberg 12/18 only; the action is dated 12/17 or 12/18 | search excerpt (reported, page not read); Fitch's site is closed to us |
| AM Best | B++, stable, as of 8/20/2026 | SHADE |
| **The $12.3B claim** (a third of assets in Walter-linked businesses, WSJ relayed by Fortune) | **Neither shown nor ruled out** by the audited 2025 statement | SHADE read the SEC filing |
| What the statement does show | No affiliated bonds and no Walter, TWG or Guggenheim investment disclosed. It lists only the ten largest borrowers | SHADE |
| Hard-to-price bonds | $12.4B of $25.1B, **49.5%** | SHADE, at 12/31/2025 |
| Capital and surplus | $3.06B; the $12.3B claim would be about 4 times that (dates differ) | SHADE, inferred |

**So what:** SHADE now reads this as one borrower network reaching at least two insurer groups, each with rating cuts, not a single company. It is still not sector-wide, and no realized loss is shown at either. The two are not independent evidence, because they share the borrower.

**Why the filing can be silent:** Walter does not own EquiTrust, so loans to his companies would count as unaffiliated.

**Next:** the 2026 audited statement; SHADE reads it 2027-05-03. SHADE's unscored odds that S&P or AM Best cuts EquiTrust or puts it on negative watch by 3/31/2027: 50%.

**Answers card 20261216-015, part 1.** No ask.""",
source=SRC+"; Bloomberg 2026-12-18, search excerpt only",origin=["SHADE","PROME","WALTER check"],info=["BROCK","LIQUID","REGINALD","RED","PROME"],signal_type="event",
confidence=0.75,confidence_language="reports: Fitch action by one outlet's excerpt; statement figures read by SHADE at the SEC filing",
entities=["EquiTrust","Fitch","Amistad Financial","Mark Walter","TWG Global","Delaware Life"],
dispatch_note="ROUTINE: SHADE already holds and graded it; no registered line met. SHADE omitted as recipient because it authored the read.",
route_origin="SHADE research relayed by PROME",route_summary="Fitch cut EquiTrust to BBB+ from A-, negative watch; audited 2025 statement neither shows nor rules out the $12.3B Walter exposure",**c)]
json.dump(cards,open('AGENTS/WALTER/research/2026-12-19_walter-boot/cards2.json','w'),indent=1)
