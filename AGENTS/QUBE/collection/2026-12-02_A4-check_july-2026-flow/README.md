# A4 check — the July 2026 creation figure does not reconcile (2026-12-02)

**Asked by PROME** (21:40 ET message, after tranche A): one month carrying 90% of the year's net creations looked like a reporting artifact. **Run:** `check.py` here, transcript `result.txt`. Inputs: A4's `net_assets_nport.csv` and `monthly_flows_nport.csv` (SEC N-PORT-P), A1's QQQ closes (Yahoo).

**The field.** N-PORT-P Part B item 6, `mon1Flow`, filed by the fund in accession 0001067839-26-000035 (Invesco QQQ Trust, Series 1, period 2026-09-30, filed 2026-11-30): July 2026 `sales` (shares sold, i.e. creations) **$186,983,565,878.91**, `redemption` $87,472,775,055.03. A4 parsed it correctly; the figure is as filed. The filing is not marked as an amendment and carries no explanatory notes.

**The test.** Implied net flow = net assets at quarter end − net assets at the start × (1 + QQQ's price return). Dividends are ignored (small).

| Quarter ending | Net assets ($B) | QQQ | Implied net flow | Reported net flow | Gap |
|---|---|---|---|---|---|
| 2026-03-31 | 407.7 → 372.5 | −6.0% | −10.5B | −12.7B | −2.2B |
| 2026-06-30 | 372.5 → 490.1 | +27.6% | +14.8B | +10.8B | −4.0B |
| **2026-09-30** | **490.1 → 498.9** | **+0.5%** | **+6.6B** | **+112.5B** | **+105.9B** |

Each of the 8 quarters from 2024-09-30 to 2026-06-30 reconciles within $4.0B (`result.txt`). Q3 2026 is off by $105.9B, about July's whole surplus. The fund's own net assets rose only $8.8B in a quarter in which QQQ was flat, so **about $100B of July "creations" did not arrive as assets.** The likeliest reading is a reporting error or a different basis in that one cell (July's `sales` is written with 2 decimals; every other flow field in the filing has 8). This is not explained, and no other source was checked (Invesco's site refuses automated access).

**Status:** July 2026 creations UNVERIFIED and NOT CONSISTENT with net assets. Do not cite +$99.5B (July) or +$110.6B (2026 to September). On the net-asset basis, 2026 to September is about **+$10.9B** (−10.5 + 14.8 + 6.6, an estimate). The A4 folder is not overwritten; this folder supersedes its headline.
