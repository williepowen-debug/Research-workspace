# A3 — Nasdaq-100 index mechanics, as facts with sources (2026-12-02)

**Built:** 2026-12-02 21:25 ET by QUBE. **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A3_index-mechanics/scripts/build.py` (reads A2's `holdings_nport.csv`).
**Sources:** `sources/methodology_NDX.pdf` from indexes.nasdaqomx.com/docs/methodology_NDX.pdf (PDF created 2026-04-30; text in `methodology_NDX.txt`); `sources/nasdaqomx_NDX_overview.html` (Nasdaq's index page, data as of 12/02/2026: close 27,367.56). A first try at `.../Methodology_NDX.pdf` (capital M) returned 403 AccessDenied: a wrong path, not a block.

**Rules (methodology, quoted in substance):** annual reconstitution in December, ranked by full market cap at the reference date (top 75 in; members ranked to 100 kept; members ranked 101–125 kept if in the top 100 last time); weights by Modified Market Capitalization. Company-level constraints: if any company's initial weight exceeds 24%, cut to 20%; companies over 4.5% summing to 48% or more are cut to 40% in aggregate. At the annual reconstitution, also security-level: any security over 15% cut to 14%; five largest summing to 40% or more cut to 38.5%, others capped at the lesser of 4.4% or the fifth-largest. Quarterly rebalance March, June, September: share counts updated, members ranked outside 125 removed, top-40 non-members added. **Special rebalance** if, on end-of-day values, any company exceeds 24% or the over-4.5% group exceeds 48%; notice published in advance.

**December 2026 calendar, DERIVED from the methodology's rules (Nasdaq's own announcement IS the 12/11 announcement, not yet published):** reference date Mon 2026-11-30 · announcement after the close Fri 2026-12-11 · effective at the open Mon 2026-12-21 (third Friday 12/18). VULCAN's CATALYSTS row also carries "about 12/11".
**Today's distance to the special-rebalance triggers (A2 drift estimate):** largest company Apple 8.68%, 15.32 points under 24%; over-4.5% group 31.61% (5 companies), 16.39 points under 48%. Neither is close.
**Interpretive only:** on FULL market caps the over-4.5% group would sum to 53.23% (Apple 13.17, Nvidia 9.44, Alphabet 9.26, Microsoft 9.14, Amazon 7.33, SpaceX 4.90). Because the index uses MODIFIED caps and fund weights sit far from full-cap shares, this does not forecast the 12/21 reset; what the reset does is Nasdaq's 12/11 announcement.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `scripts/build.py` | 3,286 | 87f0fc537e59e99bab7c6c55f0e946815c66c1eb95d83dfae69a5ffae9654166 |
| `sources/methodology_NDX.pdf` | 422,314 | 30949663d86e59f3a26422e1e18102edabae347ea315a3a01b9fbb2a0097a70d |
| `sources/methodology_NDX.txt` | 26,853 | c9d8ea3bdd0c24304b5efb7d6499a90c24b9ea6b92bf7515625bc77ade4ba9d2 |
| `sources/nasdaqomx_NDX_overview.html` | 331,114 | b1853044521f10c8956d66f3feabf4fa80a35086b2e3e2788e2be8857d353c2a |
| `summary.txt` | 1,029 | ebb41bca32d97c6e08ecbb8f852a020b3f284f1467618cf832ede91c7324cd2e |
