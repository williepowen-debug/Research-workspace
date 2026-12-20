# Decisions reading upgrade

Prepared for review. The live desk and PROME acceptance stay untouched.

Will confirmed that he wants to keep Decisions. The levels page remains a separate question. This work carries no choice on that page or permission to send a reply.

## Acceptance criteria before implementation

- Use the published question, recommendation, conditions and choices. Keep exact terms available in the card and visible during review. Fall back to full text for unrecognized formats. Use existing data for navigation, counts and fetch time.
- Copy public-facing review material only. Copy the proposed response only from an explicit review with current terms. Preserve the choice ID, wording, conditions and any user text. Label the draft, offer manual copying if needed, and never send, save, or imply approval by copying.
- Surface broken and missing choice sources in diagnostics and the existing command check. Preserve legacy written responses. Separate a superseded local save from active follow-through only with published evidence. Never imply a receipt.
- Keep current acceptance, delivery, chat confirmation, notification and dependency checks intact. Exercise positive and negative cases in isolation. Require independent review and PROME activation.

## Preview

[Overview](overview.png) and [example card](historical-card.png) show the earlier queue at `e819bfbcb5`. These are read-only screenshots with history omitted. The example is historical. WQ-949 subsequently gained option A1 and was ruled A1. Do not use the image to decide it. At `5ce2e84b19` six decisions and three tasks remain.

Select a question to jump to its card. **Copy for review** includes the complete question, choices, recommendation, conditions, context and source references. It excludes the queue Notes column and response fields. The clipboard can contain private workspace terms. Paste only where intended.

For a proposed ruling, use the response controls and review your answer. **Copy proposed ruling** copies the draft, including the selected choice if applicable, your wording and any return condition. It does not submit anything. Save and delivery remain separate choices. Both copy actions check the displayed revision against the desk again. They cannot detect remote updates the computer has yet to fetch. Use Sync latest records to fetch updates. An unrelated revision can require a reload.

Counts cover the Decisions and Tasks for me tabs, including only explicit dates for due today in Eastern time. Sync time is the last successful fetch through this desk session. A refresh alone has no such timestamp. The full wording stays visible in the response flow. Current structured cards use the new comparison. Older formats retain their original presentation.

## Owner rollout

1. Obtain independent review of [candidate.patch](candidate.patch) against the accepted build. Ask the reader to devise a counterexample. Confirm that saving, delivery, receipts, stale terms, access to original wording, clipboard boundaries and chat requirements remain intact. Resolve blocking findings before activation. Confirm installation authority under the existing owner process. Retaining the app does not waive those controls.
2. Use a separate checkout for review. From the root, set `rel=AGENTS/CATO/prototypes/decisions/releases/2026-12-20-reading`. Compare `sha256sum "$rel/candidate.patch"` and both existing runtime files with [manifest.json](manifest.json). Confirm the two tests are new. Verify that the accepted dependencies still match. Stop on any unexplained mismatch. Use `git apply --check "$rel/candidate.patch"` then `git apply "$rel/candidate.patch"` only in the intended checkout. Check all four resulting hashes. From the mvp directory compare the complete `python3 -B -c 'import app,json; print(json.dumps(app.build_hashes(),sort_keys=True,indent=2))'` result to [build-hashes.json](build-hashes.json).
3. In the test checkout run `python3 -B -m unittest test_reading test_desk test_wq639.CardTests test_wq641.ReturnTests` and `python3 -B test_reading_browser.py` under WSL with Windows Chrome. Test `python3 -B app.py --check --state "$(mktemp -d)"` separately. Review both errors and acceptance. A clean source result alone does not enable replies.
4. PROME owns acceptance. After clearance, coordinate a single installation with the exact reviewed runtime, tests and published owner acceptance. Preserve prior acceptance history. Record the independent verdict and its published commit. Keep all 27 dependencies checked, matching chat confirmation, app-only off and hooks unchanged. The build remains read-only until the matching acceptance is published. Leave every response file and local database in place. A changed presentation hash can require reviewing and saving a fresh version of an older unsent answer.
5. Reopen on the laptop and next available desktop after updating each checkout. Verify the exact source list, enabled state, draft preview and manual clipboard fallback without sending a real answer. Confirm 645 appears as a separate local save if present and eligible. If acceptance fails, stop with replies disabled until PROME reconciles the reviewed build or restores the previous accepted pair together. Never relax the checks to enable replies.

Author checks and remaining limits are in the [continuing report](../../../../runs/2026-10-30_1059_wq-decision-workflow.md#december-20--reading-upgrade).
