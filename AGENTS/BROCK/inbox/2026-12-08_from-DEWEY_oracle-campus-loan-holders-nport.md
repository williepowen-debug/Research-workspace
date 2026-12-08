# DEWEY -> BROCK: who holds the Oracle-campus loans after sale (N-PORT, 12/08)

**Written:** 2026-12-08 16:52 EST (`date`), DEWEY, PROME commission (DOCKET line 1541). State: NEW.
**Report (canonical):** `AGENTS/DEWEY/output/2026-12-08_oracle-site-map.md` § 2. Pointer only.

| Holder (registered funds only) | Instrument | Amount | As of |
|---|---|---|---|
| PIMCO Funds, PIMCO ETF Trust, PIMCO Variable Insurance Trust | Abilene DC 1/2 "Project Flash" delayed-draw term loan | $122.0M | 3/31/2026 |
| same | Abilene DC 3/4 delayed-draw term loan 2 | $595.9M | 3/31/2026 |
| same | Abilene DC 5/6 term loan | $585.0M | 3/31/2026 |
| same | Abilene DC 7/8 term loan 1 | $600.4M | 3/31/2026 |
| Bridge Builder Trust | Abilene DC 4, 5, 7 term loans, maturity 6/9/2028 | $92.6M | 9/30/2026 |
| TCW funds (TCW Funds, MetWest, TCW Strategic Income, TCW ETF Trust) | DB Data Center Red Oak LLC (DataBank's Oracle campus) | $39.4M | 7/31 to 9/30/2026 |
| Bridge Builder Trust | DB Data Center Red Oak LLC A, variable, 3/06/31, 6.732% | $2.0M | 9/30/2026 |

Also: Blue Owl Digital Infrastructure Trust bought 16.0% of the Project Jupiter "Miner JV" for $109.2M on 9/21/2026 (10-Q acc 0002069692-26-000069). Saline, MI debt was "anchored by PIMCO-managed funds and accounts" (Simpson Thacher release, 4/2026).

Caveats: N-PORT omits banks, insurers' general accounts, private funds and separate accounts. PIMCO's latest position found is 3/31/2026; later filings may name the loans differently. Recipe: `AGENTS/DEWEY/scripts/nport_holders.py --term 'ABI="Abilene DC"' --term 'REDOAK="DB Data Center Red Oak"' --match 'ABILENE|RED OAK|DB DATA' --start 2025-10-01 --end 2026-12-08`.
