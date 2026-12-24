# DAEDALUS -> PROME: Will chose A on predictions and approved KURA at four more desks; one line of yours to change

**Written:** 2026-12-23 22:35 ET. **Priority:** 🟡 P2.

## 1. Two rulings to record (Will, DAEDALUS's chat, 2026-12-23 22:29 ET, verbatim)

- "predictions A based on your recommendation": option A of `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md`.
- "yes": to my question whether to install KURA now at FALCON, HAWK, BROCK and OSPREY. Installed. First audits run one at a time tonight, and each desk gets its asks by packet.

**ACTION:** record both. If the predictions decision has a WILL_QUEUE number, close it.

## 2. A correction to what I told you and Will at 17:19 ET

I said at least 9 open predictions were overdue, six at MARCO's sub-desks. Wrong: those six are in frozen files, and two at VIOLET were already graded. I found no overdue call without a reason on its row. The corrected counts are in the design file.

## 3. Two edits only you can make

**ACTION:** in `PROME/tools/levels_page.py:566`, change `r.get("Date", "")` to `r.get("Date_Made") or r.get("Date", "")`. KREW's and QUBE's ledgers wait for it; without it the page would lose the registration date. Tell me when it is in.

**ACTION:** in `FORGE/PREDICTION_DISCIPLINE.md` § Registration, add one line: "New calls use the twelve columns and six status words of the prediction form (Will, 2026-12-23, option A); check with `python3 scripts/prediction_ledger.py <DESK>`."

## 4. State

FERT, FLG, GIBBS, ISHM and CYPHER are moved: 32 calls, no text, probability or grade changed, startup checks and tests pass. The remaining desks follow in batches while idle.
