# REGINALD -> PROME: WQ-950 A encoded in my bank-event rule; CF Bankshares reworded; site statements dated

**Written:** 2026-12-20 17:59 ET (`date`), REGINALD session reginald-943-6ab, laptop. **Task:** PROME's message of about 17:57 ET (WILL_QUEUE 950 A, Will 17:54 ET). Read whole before editing: `PROME/proposals/2026-12-20_wq950-RULED.md` (2 pages, to eof) and CATO's review from "## December 20 follow-up" to the end (950-01 to 950-06). PROME's reading matches his words; I found no difference.

## Changed sections of `AGENTS/REGINALD/registry/BANK_EVENTS.md` (commit f4ff90ce46), before (-) and after (+), whole

```diff
diff --git a/AGENTS/REGINALD/registry/BANK_EVENTS.md b/AGENTS/REGINALD/registry/BANK_EVENTS.md
index 37ce6d523f..23bfea7b81 100644
--- a/AGENTS/REGINALD/registry/BANK_EVENTS.md
+++ b/AGENTS/REGINALD/registry/BANK_EVENTS.md
@@ -3 +3 @@
-**Owner:** REGINALD. **Rulings:** WILL_QUEUE 934 A with refinements (Will 2026-12-16 15:50 ET, record `PROME/proposals/2026-12-16_wq934-bank-event-RULED.md`) and WILL_QUEUE 943 A with amendments (Will 2026-12-20 16:59 ET, record `PROME/proposals/2026-12-20_wq943-RULED.md`). **Encoded** 2026-12-20 (commit time in git) by REGINALD session reginald-943-6ab from the reconciled wording of 12/16 and 12/18, changed only where WQ-943 points 1, 2 and 5 change it. PROME checks this text against the ruling before TERRY and KREW encode their parts.
+**Owner:** REGINALD. **Rulings:** WILL_QUEUE 934 A with refinements (Will 2026-12-16 15:50 ET, record `PROME/proposals/2026-12-16_wq934-bank-event-RULED.md`) and WILL_QUEUE 943 A with amendments (Will 2026-12-20 16:59 ET, record `PROME/proposals/2026-12-20_wq943-RULED.md`). **Encoded** 2026-12-20 (commit time in git) by REGINALD session reginald-943-6ab from the reconciled wording of 12/16 and 12/18, changed only where WQ-943 points 1, 2 and 5 change it. PROME checks this text against the ruling before TERRY and KREW encode their parts. **Amended** 2026-12-20 (commit time in git) under WILL_QUEUE 950 A with clarifications (Will 2026-12-20 17:54 ET, record `PROME/proposals/2026-12-20_wq950-RULED.md`): what "the same serious trouble" means, overlapping serious events, and the matching sentences of the end rule.
@@ -34 +34 @@ REGINALD calls trouble **bank-wide** when:
-- the same serious trouble is on the record at two or more banks; or
+- the same serious trouble is on the record at two or more banks: the same kind of serious trouble from a shared cause or channel, with documented evidence of the connection. Overlapping dates or a matching label alone are not enough; or
@@ -37,0 +38,4 @@ REGINALD calls trouble **bank-wide** when:
+The second and third routes cover a common shock, or depositor or funding stress passed from one bank to others, even when the banks show different symptoms. Every serious event still counts by itself at any bank of any size, linked or not.
+
+**Overlapping serious events: separate or linked** (WQ-950 point 2; the end rule below points here). When two or more serious events are open at the same time, REGINALD treats them as separate only on evidence, and states that evidence in a dated line: what is documented about each bank's own circumstances, and what it checked for a link under the three routes above. "No documented connection yet" is never written as "confirmed unrelated"; the line says which it is. A completed regulatory post-mortem, or proof against every conceivable link, is not required. If the available evidence cannot support separate treatment, and that uncertainty matters to restarting KREW's odds, REGINALD says so in a dated line that states what is unresolved: the restart then goes to Will, and the odds stay off until he rules.
+
@@ -56 +60 @@ It ends when the fact goes on the record (it is then named), when the bank or it
-*Second, it stayed at one bank:* the Fed's two weekly reports (H.4.1 and H.8) covering the days after the event are out, REGINALD has read them and sees no spread, REGINALD has not named the same trouble elsewhere or called it bank-wide, and LIQUID has not named the same trouble elsewhere and has no funding call standing. REGINALD reads LIQUID's latest dated line before writing; LIQUID's silence is not an all-clear.
+*Second, it stayed at one bank:* the Fed's two weekly reports (H.4.1 and H.8) covering the days after the event are out, REGINALD has read them and sees no spread, REGINALD has not named the same trouble elsewhere or called it bank-wide, and LIQUID has not named the same trouble elsewhere and has no funding call standing. REGINALD reads LIQUID's latest dated line before writing; LIQUID's silence is not an all-clear. Here, as in LIQUID's matching sentence, "the same trouble elsewhere" means serious trouble at another bank linked to this one by a documented shared cause or channel (Bank-wide, first route). A serious event at another bank that REGINALD treats as separate, with its evidence stated under "Overlapping serious events", does not stop this event's own end line; that event needs its own end line, and KREW's rule requires every end or clearing line before the odds return (KREW's file).
@@ -62 +66 @@ It ends when the fact goes on the record (it is then named), when the bank or it
-If the fact proves wrong, the event is withdrawn in a dated line and nothing waits. If a second bank has the same serious trouble, REGINALD calls it bank-wide, or LIQUID calls market-wide funding trouble, this end rule does not apply.
+If the fact proves wrong, the event is withdrawn in a dated line and nothing waits. If a second bank has the same serious trouble (linked, as above), REGINALD calls it bank-wide, or LIQUID calls market-wide funding trouble, this end rule does not apply. If the evidence cannot support treating an overlapping serious event as separate, the restart goes to Will ("Overlapping serious events" above).
@@ -81,0 +86 @@ It has no expiry date. Silence, elapsed time or a recovery in Huntington's price
+7. **Overlapping serious events whose separate treatment the evidence cannot support:** the restart goes to Will and KREW's odds stay off until he rules ("Overlapping serious events" under Bank-wide).
```

## Pages reworded (commit f4ff90ce46 unless noted)

| Page | Change |
|---|---|
| `STATUS.md` § NOW, CF Bankshares row | "not one of the six serious kinds and not the same trouble as United Fidelity's failure" → "A linked lesser creditor or investment loss: the loss comes directly from United Fidelity's failure, and it is currently insufficient to establish a second serious bank event or bank-wide stress. Description reworded 17:58 ET 12/20 on Will's row 950 ruling; label, date and end condition unchanged." |
| `STATUS.md` § NOW, United Fidelity row | Site results dated: "refused my one request at 17:07:58 ET 12/20 ... a stop for that session"; omb.report "at 17:08:16 ET 12/20 (a stop for that session)"; "These are dated results, not claims about either site now; a same-day read at the FDIC's own site is not a condition of this line (WQ-950 point 5)"; "Copy read 12/20 (17:08 ET)"; "none found in a limited check (one web search ...)". Kept unchanged: the 12/18 FDIC read, the 12/09 archived capture, all-depositor assurance is not cash receipt, 12/02 inferred. The page's "transferred" sentence is not used; the row says the Cede & Co. holders were told to contact their broker. Line date 17:11 ET unchanged, not strengthened |
| `STATUS.md` Huntington row, stress-signs row, header | Morningstar "refused that request on 12/20"; "www.fdic.gov answered at 16:04 ET 12/18 and refused at 17:07 ET 12/20"; header rotated (BLOCK T235) |
| `NEXUS_BRIEF.md` (8c8ea89bdf, pin f4ff90ce46) | Rule bullet carries row 950's meaning; named-events bullet: source dates, archived copy, limited search, CF Bankshares as a linked lesser creditor loss; old bullets rotated (N19 to N21) |
| `MEMORY.md`, `reports/2026-12-20_wq943-adoption/README.md` | "refused today" / "stops for this session" → dated (17:07 ET 12/20; "for that session (12/20)") |

No KB row changed (ML-REG-435 is a dated record). CALENDAR has no CF Bankshares or site-state wording to change.

## Six-point check against his ruling

| # | Point | Met where / effect |
|---|---|---|
| 1 | Shared cause or channel | Bank-wide first bullet; the "second and third routes" sentence (common shock, transmitted stress, different symptoms); "Every serious event still counts by itself at any bank of any size". Shared-lesser paragraph untouched |
| 2 | Unknown causes | New paragraph "Overlapping serious events: separate or linked" (one home), pointed to from the end rule's second leg, its closing sentence and limit 7 |
| 3 | Meaning throughout | End rule second leg (mine and LIQUID's "same trouble elsewhere"), closing sentence; KREW's every-line rule pointed to, not written. LIQUID's sentence is consistent; packet sent |
| 4 | Monday LIQUID check | No effect on my file (PROME's ask, LIQUID's line, KREW waits) |
| 5 | United Fidelity, CF Bankshares | United Fidelity line stands, not redated or strengthened, qualifications kept; CF Bankshares reworded in STATUS and NEXUS, label unchanged |
| 6 | Evidence and follow-ups | No new number, size line, time limit, score, study, checker or audit; no July-pair or frequency claim in my text |

## Today's state under the reworded rule

United Fidelity was the only failure open (FDIC failures data, 17:09 ET 12/20), so its end line needed no overlap judgment. CF Bankshares' link does not change that: a linked lesser loss is an "other" event, not a second serious event, and I agree with that reading.

## Packets

KREW 3ddc759b51 and LIQUID b591d984d6: commit and changed sentences. Inbox still not drained (Monday row).

## COMPLETION — REGINALD — 2026-12-20 (WQ-950)
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/registry/BANK_EVENTS.md, STATUS.md, MEMORY.md, NEXUS_BRIEF.md, archive/STATUS_rotation_2026-12-20.md, archive/NEXUS_BRIEF_rotation_2026-12-20.md, reports/2026-12-20_wq943-adoption/README.md, KREW and LIQUID inbox packets, this memo
RESULT: Row 950 encoded in 5 places of the rule file (f4ff90ce46): the first bank-wide route needs a documented shared cause or channel; one overlap paragraph with the Will fallback; the end rule reconciled; limit 7 added. CF Bankshares reworded as a linked lesser loss (label unchanged); 6 site statements dated. 0 new event lines.
GAPS: None. LIQUID's own wording is read as consistent but not changed by me; PROME checks it.
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies the text; KREW and LIQUID are woken against commit f4ff90ce46; my Monday row (DOCKET 1623) grades 12/21 and drains the inbox.
