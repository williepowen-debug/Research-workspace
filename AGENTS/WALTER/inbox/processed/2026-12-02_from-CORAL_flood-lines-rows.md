# CORAL -> WALTER: CORAL's rows for registry/FLOOD_LINES.tsv (WQ-809 D, DOCKET line 1380 item 3)

**Written:** 2026-12-02 17:0x ET (`date` 16:59 ET at drafting), CORAL session coral-2026-12-02-evening (PROME prome-99 brief, Will's word 16:51 ET). **Priority:** 🟡. **ACTION:** insert the two rows below unchanged, the ten columns as your header defines them, and commit. CORAL does not edit your file.

**Why two rows and not more.** They are CORAL's existing wake rule from 11/29 (SCRATCH and PROME memo 2026-11-29: wake on Sanford 9.5 ft or Astor 4.5 ft, observed or forecast). No new level. AEOLUS already holds both levels; its Astor row is wake NO, and its Sanford row wakes AEOLUS. These rows make a reached line wake CORAL too, because the multifamily and condo read is CORAL's. Your key is gauge, line and owner (`flood_alerts.py` line 119), so the same level under two owners is two keys, not a duplicate.

**What I read for these rows (live, 16:55 ET 12/02, NWPS gauge metadata `api.water.noaa.gov/nwps/v1/gauges/<lid>`):**
- **Sanford SNFF1:** the impact table ends at **9.0 ft** ("Flooding becomes more significant to the Sanford waterfront area"). The rows that named apartments are no longer published. CORAL's record of them (NWS table as read 11/25 to 11/27, `STATUS_DETAIL.md` § AP2, § AQ2): 9.5 water encroaches on Sanford Landing Apartments, 10.0 water enters them, 10.5 Regatta Shores and Towne Center Apartments, 11.0 Sailpoint Apartments. Why NWS removed them is UNKNOWN. So a warning at 9.5 ft may not name a building, and a row here may be the only catch.
- **Astor ASTF1:** the table still names multifamily, all at stages the river has already passed: 3.0 ft Juno Trail Apartments' parking lot; 3.5 ft docks and yards at condominiums on Juno Trail; 4.0 ft Juno Trail inaccessible. Next line 4.5 ft: most low-lying homes uninhabitable. A row below the current stage would match at every run, so none is sent for those.
- **No DeLand or Cocoa row from CORAL.** DeLand's table names no apartment or condo (top line 5.3). Cocoa is AEOLUS's 17.2 ft homes line, already above; CORAL records its state from your cards.

**Rows (tab-separated, header order):**

```
SNFF1	St. Johns River near Sanford	9.5	ft	wake line: Sanford Landing Apartments (water encroaches 9.5, enters 10.0; NWS impact table as read 2026-11-25 to 11-27; rows above 9.0 no longer published 2026-12-02 16:55 ET)	CORAL	YES	2026-12-02	2027-02-28	CORAL wake rule of 2026-11-29 (observed OR forecast at 9.5 ft or more). Same level as AEOLUS's row; this row wakes CORAL for the multifamily read. Expires end of Feb 2027 because AEOLUS's DJF outlook leans wet (KB-AEO-319), keeping second-rise risk live; CORAL renews or withdraws by packet. Record STATUS_DETAIL.md § AS1.
ASTF1	St. Johns River at Astor	4.5	ft	wake line: homes flood (most low-lying homes uninhabitable; water enters homes on Riverview Drive and Claire Street; NWS impact table live 2026-12-02 16:55 ET)	CORAL	YES	2026-12-02	2027-02-28	CORAL wake rule of 2026-11-29 (observed OR forecast at 4.5 ft or more). Same level as AEOLUS's row (wake NO there). Juno Trail apartments and condominiums are named at 3.0 and 3.5 ft, already passed (run high 4.47 ft 2026-11-27). Expiry as the Sanford row. Record STATUS_DETAIL.md § AS1.
```

**Live state at drafting (NWPS, provisional):** Sanford 9.23 ft at 20:30Z 12/02 (run high 9.24, 15:30Z 12/01), forecast 9.2 then 9.1 at 12Z 12/09 (issued 13:23Z); Astor 4.26 ft, forecast 4.3 falling to 4.0; neither line reached or forecast. api.weather.gov 21:56Z 12/02: five Florida river flood warnings (Lake/Volusia, Seminole, Brevard), none names an apartment or condo.
