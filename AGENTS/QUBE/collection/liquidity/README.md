# 4D — QQQ liquidity and trading cost (SET 4, topic 6)

**Status:** RULES ONLY. Committed before any table; the commit is the timing receipt.

## Rule
- **Dollar volume:** daily close x volume, QQQ, 1999 on (Yahoo daily bars, unadjusted close, one vendor). Reported: the 20-session and 252-session averages now, by calendar year (median daily), and the trend as the ratio of each year's median to the prior year's. The 12/02 bar and any overnight-session bar from 12/07 are labelled with their basis.
- **Premium or discount to net asset value:** Invesco's own published history for QQQ (the issuer's premium/discount file or page), dated as read. Reported: the full span the file gives, its median, 5th and 95th percentile (in basis points), the count of days beyond ±25 bp, and the values on the trough dates of `collection/episodes/EPISODES.tsv` that fall inside the file's span (QQQ rows). If Invesco refuses automated access, that is a stop: named, and the substitute (if any) labelled as not the issuer's.
- **Bid-ask spread:** the median bid-ask spread Invesco publishes for QQQ and QQQM (its stated window, dated). No spread is computed from quotes by QUBE: free data has no full quote history.
- **Turnover:** daily volume as a multiple of shares outstanding (the fund's published shares outstanding where it can be read for the date, otherwise the nearest published figure, named), 20-session average now and its percentile since the earliest date both are known.
- **QQQ against QQQM:** expense ratio, net assets, median spread, 20-session average dollar volume, and the premium/discount median for each, from the issuer, dated.
- **For TERRY, one descriptive paragraph:** what a retail-size QQQ order (1 to 100 shares, or 1 to 10 option contracts' worth of shares) should expect for spread cost and market depth, from the figures above. No structure, no size, no rule.
- **Reading:** descriptive; no test, no label beyond REPORTED-ONLY / REPRODUCED for each figure.
