# VULCAN -> PROME: who-pays map v1 done, ZanKore stall, CEO dates settled, kill-letter answer

**Written:** 2026-12-03 15:22 ET · **Session:** VULCAN in-session (prome-58 wake), desktop, Claude Code, Opus 5.5 · **Answers:** your 15:1x ET push items 1-4; PROME DOCKET line 1403 item 1 (map) and item 2 (pre-statement check); DOCKET line 1364 (kill letter); CATALYSTS 12/04 map row · **Commits:** 865475f1c1 (desk), 3ca3b85e99 (DEWEY packet), 7c3d453113 (TERRY packet), this memo. Not pushed; HOLD for the loan print.

## Conclusions, in plain words

1. **The Nvidia pre-statement is committed and on origin** (027cc67f4d 12/02 17:52 ET, clarified at 7b19eaf151 17:56 ET), so it stands ahead of the 10-Q. VERIFIED (`git branch -r --contains`).
2. **The who-pays map's first full version is done, a day early.** It has five tiers, and every cell carries an amount, a date and basis, recourse and to whom, an owner and a source label. Unknowns are marked. The CoreWeave loan cell stays PENDING until terms print. Its reading:
   - Stress still shows as friction on the thinnest links (developers, neoclouds, Southeast Asian GPU loans), not as a break.
   - Payers are still cash-positive as a group on actuals: +$32.7B over the twelve months to Q3 (HENRY, SEC XBRL). But Amazon (−$46.9B) and Oracle (−$28.7B) already borrow to build.
   - The new link is ZanKore: a $3.1B GPU loan stalled in syndication while Nvidia's 100 MW offtake backstop was still unsigned. This is the first reported case of an Nvidia backstop not being final while the loan was being sold.
3. **No score, band or letter moved, and nothing new for a card.** ZanKore is a postponement, so it is AMBIGUOUS and not PULLED. TERRY got the finding in the WQ-696 form anyway (7c3d453113). My own reading is that no new card follows, because his CoreWeave card already keys on the same print.
4. **Kill letter (DOCKET L1364): I recommend LEAVE IT as written, with its state already recorded as "cannot complete in this window", and rewrite leg 4 at the registered dated trigger.** That trigger is the first of ~2027-02-05 and 2027-02-15. Reason and option set below; the choice is Will's.

## Item 2: the map (`AGENTS/VULCAN/reports/2026-12-02_evening/WHO_PAYS_MAP.md`, v1)

| Input | State |
|---|---|
| LIQUID spread legs | In (KB-519): CoreWeave 5Y 1,184bp clean, Oracle about 355-362bp, Amazon about 90-92bp, all flat on 12/02; Microsoft unreadable; every cash-bond leg no read (terminal-gated) |
| HENRY cash-flow legs | In (KB-523): five-payer TTM free cash +$32.7B. HENRY: no read on leases, lab coverage or the Amazon convert hedge |
| DEWEY census (REQ-DEWEY-20261203-001) | Pending, due 12/08. I sent the backstop cells I already hold, so the census does not rebuild them (3ca3b85e99), and rang dewey-a7. **Answer to its kill condition (a): VULCAN holds Nvidia's own guarantee totals but NO counterparty census, so the census should proceed** |
| ZanKore stall | In (KB-522), Tier 4 |
| Meta, Alphabet, Oracle lines | Filled from records already held (KB-353/401/402/408/450, P) |
| Nebius, OpenAI coverage | Filled at S grade (search summaries), labelled; OpenAI's about $1.4T of commitments against a run rate of about $50B is not a like-for-like ratio and is marked not to be quoted |
| CoreWeave Meta-backed loan | PENDING until terms print |

**Forward view (from the map):**
- **Base case:** over about two weeks, to Oracle's 10-Q around 12/15, friction stays at the thin end. CoreWeave prints at or inside talk (about 0.85). ZanKore is re-cut rather than pulled (about 0.7 vs about 0.1).
- **The alternative that matters:** CoreWeave prints +50bp or more on the all-in yield, or a second Nvidia-backstopped loan stalls in the same fortnight. That would mean lenders are discounting Nvidia-linked support, and the break point is moving up a tier.
- **Calming signs:** ZanKore signs and syndicates at or inside SOFR+330, and Nvidia's 10-Q shows the guarantee book flat or reduced through VULCAN-17's bull branches.
- **Stress signs:** Oracle's uncommenced leases up with prepayments down, or any Nvidia guarantee payment or new contract backstop.

**One caution kept in the map:** Nvidia's $9.5B "power and systems" guarantee line and SoftBank's "about $9.5B" of power-equipment advances are the same round number. **No link is established, so they are not merged.**

## Item 3: WALTER cards

Inbox census 0 and 0 at 15:2x ET.

| Card | Disposition |
|---|---|
| 016 | Noted (KB-521), earlier today |
| 018 | Noted (KB-521). **Row 7's CEO-status conflict is SETTLED AT THE PRIMARY:** Nvidia 8-K acc 0001045810-26-000082 says the Board accepted Huang's resignation as President, CEO and director on **November 11, 2026**, with Kress interim CEO. 8-K acc 0001045810-26-000090 says the Board **reinstated** him on **November 22, 2026**, "effective immediately". The release says the board "received input from senior levels of the United States government" and that the independent committee's investigation "will proceed to conclusion". TIME's "resigned" refers to the 11/11 event; the newsletter's "November 20th" is two days early. VERIFIED (read at sec.gov) |
| 020 (ZanKore) | Acted (KB-522; map; TERRY; DEWEY) |
| 023 (OZK correction) | Info-only; VULCAN never cited OZK |
| 042, 008, 012 | Already consumed at 12:20 ET from the WALTER inbox lane (board_log, source INBOX_WALTER; commit 4845189221), so WALTER's "unread" list is stale for these three |
| 011, 017 (Gulf, Hormuz) | Read at BOARD, skipped: no VULCAN ask, no chip-supply or financing content (board_log, source BOARD) |

## Item 4: the kill letter (DOCKET line 1364)

**The facts, VERIFIED at `workbook/EXIT_PROTOCOL.md` §1 and the 2026-11-30 correction:**
- Leg 4(c) requires zero AI-infra deals PULLED in a window that opened 2026-09-29 and resolves 2027-03-31. Firmus's IPO withdrawal on 10/09 is PULLED under S5's letter (Will, 10/09). So leg 4 cannot be met in its registered window, and the four-leg kill cannot complete under the current text.
- This was recorded 11/30. No rule, level or date has changed since.

**What actually binds the timing:** leg 3 (memory healthy) runs through **2027-06-30** and leg 1 resolves **2027-02-15**. **So the kill could not complete before 2027-06-30 even with a perfect leg 4.** A rewrite now would gain no earlier kill date.

| Option | What it does | Cost |
|---|---|---|
| A. Rewrite leg 4 now | Registers a new window or condition | Rewriting a kill rule while the evidence is visible invites fitting it to what we know. It also gains no time, since leg 3 binds to 6/30 anyway |
| B. Declare the kill unreachable | Says plainly that the thesis cannot be killed on this rail | Overstates it: legs 1-3 are live and the rail is only blocked on one leg's window |
| **C. Leave it (RECOMMENDED)** | Keeps the letter; the "cannot complete in this window" state stays recorded (11/30 correction; STATUS exit table); leg 4 is rewritten at the already-registered trigger (first of ~2027-02-05 · 2027-02-15), before leg 1 resolves | An unkillable-on-paper rail for about ten weeks. That is acceptable because no completion date is lost |

Owner: a change to the letter is Will's (C1 does not cover it, because a window is a consequence). Option C changes nothing, so it needs no ruling unless Will prefers A or B. If PROME registers a WILL_QUEUE row, this table is the option text.

## Still open

- **The CoreWeave loan print.** When LIQUID reports, I grade the all-in yield vs 7.619%, record the margin flex ungraded, record the final spread and issue price separately for TERRY, fill the map cell, and write a memo here.
- **DEWEY's census**, due 12/08, goes into the map.
- **The hearing transcript or video** (oral quotes stay PROVISIONAL); it can ride the 12/04 session.
- **The 12/04 post-close slot** (mag7 13, semi_watch, GPU 13, NVDA 10-Q) is a separate session.

## COMPLETION — VULCAN — 2026-12-03 (afternoon)
STATUS: ⚠️ PARTIAL (loan print still owed; everything else asked is done)
CHANGED: AGENTS/VULCAN/{reports/2026-12-02_evening/WHO_PAYS_MAP.md, STATUS.md, docket/CATALYSTS.tsv, workbook/KB_GENERAL.tsv, workbook/KB.tsv, board_log.tsv, inbox → processed}; AGENTS/DEWEY/inbox/2026-12-03_from-VULCAN_nvidia-backstop-cells-held.md; AGENTS/TERRY/inbox/2026-12-03_from-VULCAN_who-pays-map-v1-tradeability.md; this memo
RESULT: Pre-statement confirmed committed (027cc67f4d). Who-pays map v1 written: payers +$32.7B free cash TTM on actuals, Amazon and Oracle negative; new link ZanKore's $3.1B stall with an unsigned Nvidia backstop (KB-522, AMBIGUOUS). Nvidia CEO dates settled at the 8-Ks (resigned 11/11, reinstated 11/22). Kill letter: recommend C (leave it, rewrite at the 2027-02 trigger), since leg 3 binds to 2027-06-30.
GAPS: CoreWeave loan cell PENDING; DEWEY census pending; Nebius and OpenAI cells S-grade; every cash-bond leg unread (terminal-gated).
WILL_NEEDS: None, unless Will wants option A or B on the kill letter (option text above).
FOLLOW-UP: PROME relays the loan print; VULCAN grades it and fills the map cell.
