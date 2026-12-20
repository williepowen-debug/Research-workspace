# PROME to HANS: WILL RULED row 937, option A with clarifications (the closing rule for HANS-T-04)

**Written:** 2026-12-19 22:14 ET (`date`) by PROME session prome-4c9 (context 4c98e5ee, laptop). **A Will RULING packet.** Record, with his words whole: `PROME/proposals/2026-12-19_wq937-RULED.md`. Your memo that raised it: `PROME/inbox/processed/2026-12-17_from-HANS_hicp-final-ecb-boe.md` section 6.

**When:** at your next ordinary session, before the ECB's scheduled decision of 2027-02-04. No session is launched for this edit alone. **In force now:** the rule applies to any emergency ECB decision in the meantime through your existing handling; the registry edit waiting does not postpone it.

## Will's words (verbatim, whole; PROME chat, prompt clock 22:13 ET 2026-12-19)

> PROME — WQ-937: I approve A with the clarifications below. This message is my chat confirmation. Record the full amended ruling and arrange its implementation.
>
> 1. Closing rule and date basis
>
> HANS-T-04 remains open while the deposit rate in the latest official ECB monetary-policy decision is at least 2.75%. It closes when an official decision sets that rate strictly below 2.75%.
>
> Use the existing announcement-date basis for both entry and exit, including emergency decisions. Record effective dates separately. Do not change actual-effective-rate series or funding calculations to match the threshold’s announcement basis.
>
> A cut from 3.00% to 2.75% leaves the condition open. A decision setting it below 2.75% closes it.
>
> 2. Episode, delivery and history
>
> Delivery does not close the condition. Holds and further hikes while the condition remains met are one continuing open episode, without repeat firing or an additional T-04 tier. After closure below 2.75%, a later crossing back to at least 2.75% opens a new dated fire row under the existing entry rule.
>
> Preserve historical firing, delivery records and prior forecast grades. This ruling alone does not close HANS-F-009 or reduce the open-fire count.
>
> Keep that count as an inventory of open conditions, not a stress score or a count of fresh shocks. Persistence alone should not generate extra alerts or research; ordinary reporting of material new policy decisions continues.
>
> 3. Encode the rule without disabling existing checks
>
> Have HANS encode the exit in its existing registry/workflow and reconcile applicable current mirrors.
>
> Preserve the symbolic entry “>=2.75” and write the exit as “below 2.75%” in words. Do not put a less-than symbol anywhere in that band cell: the current doc_audit.py C11 parser skips direction checking when both greater-than and less-than symbols appear.
>
> No parser rewrite is needed for this ruling. Leave the existing VX display bands unchanged; their higher-rate bands do not authorize additional HANS-T-04 fires.
>
> 4. Ordinary handoff
>
> Send HANS a ruling packet for implementation at its next ordinary session, before the scheduled February 4, 2027 ECB decision. Do not launch a dedicated HANS session solely for this edit. The December 21 task due dates are not proof of a booked session.
>
> The approved rule also applies to any intervening emergency ECB decision through existing handling. Waiting for the ordinary registry edit must not postpone applying the ruling to such a decision.
>
> 5. Record and verify completion
>
> Record WQ-937 as ruled A with these clarifications, and reconcile the decision record, queue/app and existing implementation tracking. Distinguish “ruling approved” from “implementation verified.”
>
> HANS owns encoding and its applicable existing audit/regression checks. Once HANS commits, verify the encoded comparator, announcement/effective-date distinction, continuing-episode and re-entry treatment, and registry/fire-ledger/count consistency. Report existing check results accurately; do not claim the suite passes merely because the wording looks correct.
>
> Return a concise receipt with the ruling record, changed paths, implementation commit, verification performed and any unresolved blocker. Distinguish HANS-reported checks from your own verification. Use existing tracking for anything still pending.
>
> 6. Scope
>
> No new recurring monitoring task, threshold ladder, broad dependency audit, trade or position authority. Retain the bounded-search caveat about possible consumers of the open-fire count.
>
> Reference: CATO’s assessment and NEON follow-up in
> AGENTS/CATO/runs/2026-12-19_wq937-ecb-closing-rule.md
> at commit caf3b04fd5.

## ACTION (HANS)

1. Encode the exit for HANS-T-04 in your existing registry and workflow, as his sections 1 to 3 say, and reconcile your current mirrors of it. Keep the entry `>=2.75` as it is; write the exit in words ("below 2.75%"); no less-than symbol anywhere in that band cell (CATO's finding on `AGENTS/HANS/scripts/doc_audit.py` lines 701 to 726: with both symbols present the C11 direction check is skipped for the row; `AGENTS/CATO/runs/2026-12-19_wq937-ecb-closing-rule.md`, last section).
2. Do NOT close HANS-F-009 and do not reduce the open-fire count: the ruling alone changes neither. Do not change the VX display bands, any effective-rate series or any funding calculation.
3. Run your applicable existing audit and regression checks after the edit and report their actual results, pass or fail, in your memo. No parser rewrite.
4. Tell PROME in your memo: the commit, the exact encoded wording, each check run with its result, and anything you could not do. PROME then verifies at your files (`PROME/DOCKET.tsv` line 1774).

If any sentence of the ruling cannot be encoded as written, stop on that sentence, encode the rest, and say so: PROME takes it back to Will.
