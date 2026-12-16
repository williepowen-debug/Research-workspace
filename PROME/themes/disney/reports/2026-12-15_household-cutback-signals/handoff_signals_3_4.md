# Handoff: what the signal 1-2 reader had gathered on signals 3, 4 and 5 before the scope change

**Written:** 2026-12-15 22:38 ET (`date`), by the household-cutback reader, on PROME's scope change (signals 3, 4 and 5 moved to the reader writing `reports/2026-12-15_optional-spend-and-vacation-club/`). Saved as-is; not worked further here.

## Signal 3 (optional purchases)
Nothing gathered. No site contacted for it.

## Signal 4 (Disney Vacation Club): what the FY2026 10-K on disk says
Source: `reports/2026-12-15_first-pass/raw_fy26_10k.txt` (Disney 10-K for the year ended 2026-10-03), read 2026-12-15 about 22:30 ET with grep.

| Item | What the 10-K says (quoted or line-cited) | Line in raw file |
|---|---|---|
| Size | "DVC had a total of approximately 4,700 (two-bedroom equivalent) vacation club units as of fiscal year end 2026." | 1220 |
| New supply | "Development is underway at Disney's Lakeshore Lodge, which is projected to open in 2027, and will include approximately 430 vacation club units." | 1220-1222 |
| Properties | "DVC offers ownership interests in 17 resort properties ... Available units are offered for sale under vacation ownership plans and are operated as hotel rooms when not occupied by DVC members." | 1211-1214 |
| Revenue recognition | "Sales of vacation club properties are recognized as revenue upon the later of when title transfers to the customer or when construction activity is deemed complete." | 10088-10089 |
| Where DVC revenue sits | inside "Resorts and vacations - Sales of room nights at hotels, sales of cruise and other vacations and sales and rentals of vacation club properties". No separate DVC revenue figure found. | 947 |
| Inventory | "Inventory primarily includes vacation timeshare units, merchandise, food, materials and supplies." No separate timeshare inventory figure found in the text extraction. | 10262 |
| Receivables (all Disney, not DVC alone) | Accounts receivable, current $10,756M (2026-10-03) vs $10,544M (2025-09-27); non-current $1,088M vs $985M; allowance for credit losses $(136)M vs $(126)M. The text extraction lost the table layout; column order reconstructed from the raw sequence, so re-check at the filing. | 11320-11345 |
| Credit risk note | "The Company's trade receivables and financial investments do not represent a significant concentration of credit risk" | 17146 |
| Searches that found NOTHING (SEARCH-NOT-FOUND, not VERIFIED absence) | "financing receivable", "delinquen" (only the Section 16 caption), "mortgage" (only investment securities), "loans receivable", "installment" (only the dividend). The FY2026 10-K text does not appear to break out DVC member loans, their delinquency or a DVC-specific allowance. | grep |

Also noted: the Q4 FY2026 call transcript on disk has no Vacation Club remark found by grep ("vacation" hits are about "a Disney vacation", lines 350, 911).

## Signal 5
Nothing gathered. One remark from the Q4 FY2026 call (raw_q4fy26_call_transcript.txt, about line 840) may help whoever picks it: "we're being really smart with targeted promotions and programs for Florida residents or our Annual Passholder base. We're even doing that with Disney+ members."

## Added 22:49 ET (`date`) while working signal 2 (found, not worked)
Disney's FY2024 10-K (annual report PDF, `thewaltdisneycompany.com/app/uploads/2025/01/2024-Annual-Report.pdf`, read 2026-12-15 about 22:48 ET), Experiences segment, fiscal 2024 against 2023: "Growth in resorts and vacations revenue was primarily attributable to increases of 3% from higher average ticket prices for cruise line sailings, 1% from an increase in average daily hotel room rates and 1% from higher occupied hotel room nights, partially offset by a decrease of 1% from lower unit sales at Disney Vacation Club." So Disney does name Vacation Club unit sales as a revenue driver when it moves; the FY2026 10-K's equivalent sentence (raw_fy26_10k.txt line 4263) names cruise days, room rates and the extra week, and no Vacation Club effect.
