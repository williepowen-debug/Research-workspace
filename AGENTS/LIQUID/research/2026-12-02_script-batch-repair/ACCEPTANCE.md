# Acceptance conditions: script batch repair (WQ-817 item 2): sweep items 9 and 11 to 20

**Written before any edit:** 2026-12-02 14:4x ET, LIQUID (Will's own window, desktop, Claude Code / Opus 5.5).
**Authority:** WILL_QUEUE 817 Decision 1 item 2, Will 2026-12-02 14:30 ET verbatim *"give me drafted responses to each agent with our decisions.  I agree with the recs"*; ruling packet `inbox/processed/2026-12-02_from-PROME_wq817-RULED-sweep-decisions-1-and-2.md`. One acceptance file, one independent read; LIQUID proceeds through the read without returning to Will.
**Limit (from the ruling):** no gate letter, level, threshold or kill rule changes. A repair that would change one returns to Will before it is made. Every numeric line below keeps its value and its operator; only what the label SAYS about it changes.
**Sequencing:** `boot.py` stayed byte-stable until the item 1 read (diff `c35b6d054d..43edc4143d`) returned (14:37 ET, 0 blocking); `dtcc_cds_probe.py` and `cftc_tff_rates.py` may be edited first.
**Defects:** `audits/2026-12-02_file-sweep/LEDGER_C_scripts.md` C2, C3 (item 9), C4 to C7, C8, C11, C16 (items 11 to 17), C17 (18), C9 (19), C10 (20).

## Part A: the label class (items 11 to 17), defined by search, not by memory

**The class:** every `boot.py` row whose note states a typed-in historical extreme or a judgment the code does not compute. Found by grepping every marker assignment (14:4x ET): IG OAS (`:338-340`), HY−IG basis (`:347-349`), CCC−BB gap (`:326-328`), SOFR−IORB (`:457-458`), 10Y (`:545`), 30Y (`:553-555`), Reserves (`:565-567`), RRP (`:575`), APO (`:590`), BIZD (`:591`), VIX (`:592`), USD/JPY (`:595`). **Out of the class:** the HY ladder rows (`:250-290`), the CCC row (`:308-310`), the 079 row (`:514-516`), the Euro−US row and the 076 rows: they already print computed counts or distances tied to their letters.

| # | Condition |
|---|---|
| A1 | Every class row prints: the value, the observation date of that value, and the signed distance to each registered line it is graded against, in the line's unit (bp, %, $). |
| A2 | No class row prints a typed-in high, low or range. Where a row cites a 2026 extreme, the high and low and their dates are computed from the fetched series at run time; if that pull fails the row says "range unavailable", never a stale number. |
| A3 | No class row prints a judgment word the code does not compute (examples to remove: "DEEPENING", "alts-crack", "PC→public transmission", "leading-indicator inflection candidate", "junk-specific DECOMPRESSION", "complacency extreme", "duration regime re-establishing", "UNWIND test firing", "buffer re-activating?", "structural zero", "calm", "awaiting flow confirm", "re-open KB-LIQ-051"). A line's registered NAME may stay ("072 leg 2 line", "NEXUS R3 falsifier", "X1 co-trigger", "079 ARM"), with its owner where another desk owns it. |
| A4 | Every threshold value, operator and marker colour per band is unchanged, with one exception that needs evidence: BIZD (A5). Tested by a selftest table that feeds each class classifier values on both sides of every line and compares markers to the pre-repair code. |
| A5 | **BIZD $12.50:** the marker direction is changed only if BROCK (owner of the BDC wrapper read) confirms below $12.50 is the stress side; otherwise the marker stays as is and the note says "direction unregistered". The question goes to BROCK by packet. |
| A6 | **30Y:** the "≥5 closes" phrase is replaced by a count computed from the fetched trend ("N of the last M closes above 5.00"). |
| A7 | **Reserves:** the series stays WRESBAL (the registered basis, STATUS §6); the row is labelled "week average, week ending Wed <date>", not "as-of Wed". STATUS §1 is corrected to quote the same basis next to the Wednesday level. |
| A8 | **SOFR−IORB:** the >0 band and its marker stay (a threshold change would return to Will); the note adds the computed base rate ("above 0 on N of the last M sessions") and the registered funding lines instead of the KB-LIQ-051 instruction. Whether to retire the band is a proposal to Will, not part of this repair. |

## Part B: other items

| # | Item | Condition |
|---|---|---|
| B1 | 9 (`dtcc_cds_probe.py`, cancels) | Every row of every file read is loaded as one list; NEWT trades for the name are matched in the name OR the reference fields used by `crwv_cds_grade` where present; corrections (the FIX action types) replace their root trade and cancels or errors (the KILL types) remove it, matched by Original Dissemination Identifier across ALL rows (name-less cancels included), built to a fixpoint as in `crwv_cds_grade.crwv_rows`. `crwv_cds_grade.py` is NOT edited (it is a gate input; an edit opens its own episode): the logic is copied with a pointer. |
| B2 | 9 (short-dated crash) | A contract with less than 0.125 years to maturity, or already matured, prints "SHORT-DATED, not converted" (or "MATURED") instead of a spread; a conversion error on one row is caught and labelled, and the rest of the list still prints. Live: `dtcc_cds_probe.py ORACLE 2026-11-06` exits rc 0. |
| B3 | 9 (selftest) | New selftest cases: a name-less cancel kills a named trade; a correction replaces it; a cancel in a later file kills an earlier trade; T < 0.125 and a matured contract print the label, not a number. Falsification: disable the cancel step and a case fails. |
| B4 | 18 (facility total) | The facility total is read from RPONTTLD (all legs); the Treasury and MBS legs, and the agency leg, are shown as components; the same-date guard covers every leg shown. The >$50B line is unchanged. `test_alert_srf_repair.py` still passes, or a test is changed only where it asserted the two-leg sum, with the reason written. |
| B5 | 19 (CFTC year) | The history file URL is built from the year(s) the requested window spans (current year and the prior year at minimum), so the as-of 1/5/2027 row is found after mid-January 2027. Selftest or a dated dry check proves the 2027 URL is formed and the 2026 file is still read. |
| B6 | 20 (CFTC default) | `DEFAULT_CONTRACTS` and the usage example carry the full CME name for SOFR-3M; a default run prints the CME row, not FMX. |
| B7 | All | Every existing selftest still passes (`boot.py`, `dtcc_cds_probe.py`, `test_alert_srf_repair.py`, `cftc_tff_rates.py` where it has one); a live `boot.py` run shows 0 fetch errors and no class row carrying a phrase from the A3 list. |

## Part C: carried from the item 1 read (added 2026-12-02 14:38 EST, before any `boot.py` edit)

| # | Condition |
|---|---|
| C1 | `_today_ny()` fails closed: if the America/New_York date cannot be established, no machine-date fallback; the W3 leg records the fault "cannot establish today's America/New_York date (<reason>)" and the gate is UNGRADEABLE. Selftest: a forced zoneinfo failure yields the fault, not a date. |
| C2 | The yfinance frame-to-pairs step and the completed-session filter become one pure function called by `build_gate076`; a selftest feeds it a small frame with a today-dated MET-shaped bar and asserts that bar is absent from the kept pairs. Falsification: remove the filter from that function and the check fails. |

## Out of scope

Gate letters and thresholds (Will's); the item 1 W3 lines (under their own read); the facility and EFFR 99th addition (item 3, its own change after this batch); `crwv_cds_grade.py` (C22, a gate input); the relative-path crash in `gate069_legs.py` and `t3_decoupling.py` (C13) and the other LOW script items, which ride later closeouts.
