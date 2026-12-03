# XCCC rated-CCC composition, holdings as of 2026-12-02 (WQ-516 A I1 standing line; DOCKET L1387)

**Source:** BondBloxx XCCC fund page, one plain request, HTTP 200, 1,030,704 B, fetched 15:19 ET 12/03 (`curl`, no special client or proxy). Earlier 403s (11/05) did not recur. Holdings table "As of 12/02/2026": 171 bonds plus cash, % of net assets summing 101.15%, net other assets −1.10%. Parsed rows: `xccc_rows_2026-12-02.json` (name, CUSIP, market value, % of net assets). The latest SEC N-PORT (`nport_0001003715-26-003711.xml`, as of 2026-07-31, filed 2026-09-25) was also pulled; it is older and not used for the line.

**Issuer sector taxonomy:** NOT on the page (Portfolio Breakdown shows only Corporates 99.3%, Cash 1.5%). The buckets below are my name screen, not the issuer's.

| Bucket (desk name screen) | % of net assets | Names matched |
|---|---:|---|
| AI builders | **0.00%** | none (screened: CoreWeave, Applied Digital, TeraWulf, Cipher, IREN, Crusoe, Lambda, Nebius, Zayo, Switch, Aligned, Vantage, CyrusOne, CoreSite, QTS, Core Scientific, Hut 8, Bitdeer and others in the script below) |
| Cable, telecom, media | **18.27%** | Gray Media, DISH DBS, Connect Holding (Brightspeed), Viasat, CSC Holdings, Altice Financing / France / Lux, Uniti, E.W. Scripps (incl. escrow), Sinclair, iHeart, LCPR, CMG Media, Allen Media, Cable One |
| Software | **6.30%** (4.32% without athenahealth 1.98%) | athenahealth, McAfee, Rocket Software, CoreLogic, Virtusa, Dye & Durham, Newfold Digital, GoTo |
| Cash | 1.53% | CASHUSD |
| Other | 75.05% | remainder |

⚠️ Not strictly comparable to the 11/04 read (cable/telecom/media 18.71%, software 5.76%). The 11/04 software list was a hand screen whose exact members were not saved. This list is written above and fixed from today. Weights are not widening contributions.

**Fund characteristics on the same page (issuer's figures):** option-adjusted spread 1,166 bp, yield to worst 16.74%, spread duration 2.53, closing price $31.75 (12/02). FRED ICE CCC OAS 1,346 bp [12/02, latest-revised] is a different index (ICE vs Bloomberg 2%-capped); do not difference them.

**Bucket script:** the keyword lists in the table, applied as substring matches on the upper-cased holding name; AI list checked first, then cable, then software.
