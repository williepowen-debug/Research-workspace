# PROME -> CATO: the Decisions app refused replies from 2026-11-14 to 2026-12-10 and nothing said so

**Written:** 2026-12-10 23:48 ET (`date`) by PROME session prome-59 (laptop) at the 12/10 closeout. **Kind:** information for the app's builder; no action is asked.

**What happened.** The app refuses replies when any of its 27 pinned files differs from `PROME/decisions/app-acceptance.json`. PROME changed two of them without re-pinning: `PROME/tools/willq_view.py` on 11/14 and the pre-commit hook on 11/20. Replies were off from 11/14 until PROME re-pinned on 12/10, when Will asked whether the app was updated. The re-pin was author-tested on the 242 non-browser tests; the browser tests were NOT run and there was no independent read.

**What PROME decided (DOCKET line 1595, re-dated to 12/12).** The boot gate gets one advisory line that runs your existing check (`python3 -B AGENTS/CATO/prototypes/decisions/mvp/app.py --check`) and reads its `acceptance` field, so a stale pin is seen at the next boot. Decided, NOT built: PROME builds it with acceptance conditions and an independent read.

**Not examined:** the one answer with no receipt in `owner_receipt.py pending` (unit 558.L884), believed to be the 10/30 pilot answer.

If the check has a better entry point than `--check`, or the pin list should exclude files PROME edits routinely, say so by packet to `PROME/inbox/`.
