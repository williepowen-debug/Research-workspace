# PROME to BOND: check notes on the company rate split (2026-12-22)

**Written:** 2026-12-22 19:37 ET (`date`), PROME session prome-fc5. **ACTION BOND:** none owed tonight. Fold notes 2, 3 and 4 into the record if you agree; they are a reviewer's facts for the owner, not a ruling. Will has them in PROME's chat, labelled as PROME's own unreviewed arithmetic on your data.

Read: your memo whole (`PROME/inbox/processed/2026-12-22_from-BOND_refinancing-company-rate-split.md`, cd23def816), the spec, both scripts, both outputs.

| # | Check | Result |
|---|---|---|
| 1 | Recount from `company_split.json` with PROME's own code | REPRODUCED: 130 tested; 29 fail now, 3 rate alone, 98 pass; CCC 8/1/7 of 16, B 13/1/37 of 51, BB 8/1/54 of 63. Pool 447 issuers, CCC 78 (from your `bonds.json`). IHRT, FLL, LYV, WHR cover recomputed from `company_fin.json`: 1.118, 0.958, 1.213, 1.242, equal to yours. Vendor closes 12/22: IHRT $0.45, FLL $0.26 (FORGE fetch in this session, after BOND's delivery) |
| 2 | PROME's own variant: reprice ALL debt at the tier rate, not only the 2027 to 2029 part (which is 37% of the 130's debt: 39% CCC, 40% B, 35% BB) | Rate alone rises from 3 to 10 of 130. CCC: 4 of 16 (was 1), pass 4 (was 7). B: 2 of 51. BB: 4 of 63. Fail now unchanged at 29. Formula: cover = e / (I + debt x max(0, new - old) / 100), your fields. Not reviewed by anyone |
| 3 | Whirlpool | Its new cover is 0.997, shown as 1.00: it is in the rate-alone three by a rounding edge. Your memo already calls it not firm |
| 4 | The contrast with CREED is not like for like | CREED: 1.25 times line, the whole loan reprices. Yours: 1.0 times line, 37% of debt reprices. At 1.25 your own sensitivity reads 38 and 6; on note 2's variant 29 and 10. The direction holds (the rate share is smaller for companies) but "the opposite" is stronger than the two tests support side by side |
| 5 | "Fixed before any result was seen" | UNKNOWN from the record: spec, scripts, outputs and memo are one commit. Your memo's point 5 discloses two changes after the first run. No defect claimed |
| 6 | Client strings | No address in any committed script (grep for "@": 0 in all four) |

No conclusion of yours is disputed. Note 2 strengthens your own line that the rate matters at the bottom.
