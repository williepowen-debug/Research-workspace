# Independent read: grade_l4 change in commit 6992937897 (WQ-834 A, missing name)

Reader: independent reviewer, 2026-12-05. Read-only against the repo. Scripts: `probe.py` (pure-function cases + 4,000 random cases diffed against the parent commit's `grade_l4` and against a rule oracle), `cli_probe.py` (main() with yfinance and FRED stubbed, no network). Raw outputs: `probe.out`, `cli.out` in this directory.

## Verdict

**CLEAN WITH MINORS: 0 blocking, 3 minor. All 3 minors were already there before this commit (the parent behaves the same way), and none can be reached through the CLI's normal read path.**

`grade_l4` does what the ruling says. A fire on an observed name stands when another name is missing. When a name is missing and nothing fires, the result is INSTRUMENT-FAULT, never NOT FIRED. HY-input faults return early, before any equity is read, so they can never produce FIRED. Thresholds are unchanged (EQ_LINE -15.0, CRED_UNDER_BP 5, CCC_FLAT_BP 15, BB_LINE 220, TICK unchanged), and `grade_l1` and `grade_since` were not touched (checked in the diff). None of the live consumers (`boot.py`, `hy_oas_watch.py`, `transmission_check.py`) calls `grade_l4`; they only import the calendar helpers.

## Findings

| # | Inputs | Call | Observed | Expected | Class |
|---|---|---|---|---|---|
| M1 | HY {10/14: 300, 10/15: NaN}; all four names observed, CRWV 100 -> 80 | `grade_l4` | NOT FIRED, faults [] | UNGRADEABLE (an HY fault) | MINOR. Already in the parent. It is not FIRED, so it does not break this ruling. It cannot be reached from the CLI because `bp()` raises on NaN. |
| M2 | A non-firing name with a NaN close, None close, string close or zero previous close, while CRWV is at -20% and HY +5 | `grade_l4` | Crashes (InvalidOperation / TypeError / ZeroDivisionError) | Named as an unobserved fault, with FIRED standing | MINOR. Already in the parent. The crash fails closed (no grade comes out). NaN cannot be reached from the CLI because `vendor_closes` drops NaN. A zero previous close could only arrive from a vendor zero. |
| M3 | CRWV 100 -> 0.0 (vendor zero close), HY +5 | `grade_l4` | FIRED (-100%) | Arguably INSTRUMENT-FAULT | MINOR. Already in the parent and not part of this ruling. |
| Obs | IREN missing, CRWV -20%, HY +4 (cases C5e, K7) | `grade_l4` / CLI | INSTRUMENT-FAULT | The letter allows this. Logically the leg is already decided NOT FIRED, because HY fails its half of the AND. | Not a defect. This is the author's deliberate literal reading (their A3), and it errs toward caution. Flagged so the owner knows UNGRADEABLE is reported where NOT FIRED could be proven. |

## Cases that held (56 named + 4,000 random)

Pure `grade_l4` (45 named):
- Fires while another name is missing (C1 to C1e): bar missing on the session, previous bar missing, three names absent, an empty dict, a None series. All gave FIRED, and every missing name was listed in `faults`.
- Missing name with no observed fire (C2 to C2c): -14.99% with HY +5, -5% with HY +50, -5% with HY 0. All gave INSTRUMENT-FAULT.
- All names missing (C3 to C3c): no series, no session bar, or only bars newer than the session. All gave INSTRUMENT-FAULT.
- Exact boundaries (C4 to C4d): 100 -> 85, 2.40 -> 2.04 and 128.40 -> 109.14 (each exactly -15%) with HY at exactly +5, including HY entered as FRED strings "2.50"/"2.55" passed through `bp()`, and with 0, 1 or 2 names missing. All gave FIRED.
- Just short (C5 to C5e): -14.99% and 2.40 -> 2.0400001 gave NOT FIRED with all names observed and INSTRUMENT-FAULT with a name missing. -20% with HY +4 gave NOT FIRED.
- HY missing or faulty with a name at -20% (C6 to C6k), never FIRED: HY empty; previous HY observation missing (with or without a missing name); a carry row on Columbus Day; the session after Veterans Day; HY's latest date on a weekend; a date outside the 2028 calendar; HY NaN (see M1); HY None (crash); HY a session staler than the equities (it grades the HY session and the newer equity bar does not leak in).
- Mismatched or stale session for the name that would fire (C7 to C7c): change measured against a bar two sessions back, latest bar one session stale, bars only on or after the session. All gave INSTRUMENT-FAULT, never FIRED. C7d: an extra bar on an NYSE holiday is ignored and the leg grades hprev -> last (same as the parent).
- Unexpected types (C8 to C8j): NaN, None, zero and string values (see M2 and M3). A non-cohort ticker at -50% is ignored. A lowercase "crwv" key does not stand in for CRWV.

Random regression (4,000 cases, mixed HY moves, missing names and price paths):
- 0 differences in any field except `state`.
- Every change in `state` from the parent was INSTRUMENT-FAULT to FIRED, and only where an observed name hit, HY was at or above +5, and every fault was a name fault.
- 0 disagreements with an independent oracle (FIRED if an observed name hit and HY ≥ +5; otherwise INSTRUMENT-FAULT if any name was missing; otherwise NOT FIRED).
- No FIRED without an HY change.

CLI with stubs (11 cases):
- K1 to K3: a missing column, an all-NaN column, or a NaN on the session (a halt). Each printed FIRED plus an "unobserved: IREN ..." line.
- K4 and K5: an unrequested ticker (the KB-LIQ-117 identity check), with and without a missing name. Both printed INSTRUMENT-FAULT.
- K6 and K7: a missing name with no fire, and a missing name with HY +4. Both printed INSTRUMENT-FAULT.
- K8: all names present. Unchanged FIRED.
- K9: `--since` row for 11/03 printed "L4 FIRED ... [unobserved: IREN bar missing for 2026-11-03]".
- K10: `--since` with an identity mismatch. Every L4 row printed INSTRUMENT-FAULT: pull failed (EQ).
- K11: `--since` with the first-published HY cell for the previous session missing. The 11/03 row printed INSTRUMENT-FAULT.

No path printed FIRED without naming the unobserved names.

The author's `--selftest`: PASS, 0 failures. It was invoked twice by accident; the second run was only a failure count.
