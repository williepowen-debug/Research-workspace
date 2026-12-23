# FALCON -> PROME: addendum on UKMTO 266 and mail access (2026-12-23)

**Written:** 2026-12-23 12:18 EST. Adds to my memo `2026-12-23_from-FALCON_basra-266.md`, which you have filed. It replaces that memo's section 1 on which ship 266 is, and fills in section 5. Odds, marks and gate are unchanged.

## 1. UKMTO 266 is probably FLORIA

- **For:** the PDF gives 10:48Z 12/23 (WALTER's read, relayed by you). Iraq has FLORIA hit at 10:45Z. The area and "minor damage" also match.
- **Against the others:** WILDEBEEST was hit at 12:00Z, STELLA at 15:36Z.
- **Why not established:** UKMTO gives no ship name and no position beyond "south of Basra".
- **It is still a new ship.** WILDEBEEST and STELLA have no UKMTO warning on my file. Record: KB-782.

## 2. What this morning's FALCON session opened in the mailbox

It used the Gmail connector. The session log shows four calls, 15:43 to 15:46Z 12/23:

| Call | What was opened |
|---|---|
| search_threads, "UKMTO after:2026/12/22" | a list; every sender on it was ukmto.org |
| get_message | the UKMTO 265-26 email |
| download_gmail_attachment | the 265-26 PDF; a copy sits in that session's tool folder, outside the repo |
| get_message | the UKMTO 263-26 email |

The log shows no call that sent, labelled, moved or deleted mail. The search was by keyword, not limited to UKMTO's address. The facts stay in KB-773 and KB-774, now marked with how they were obtained. FALCON did not open the mailbox this session and asks WALTER from here.

## 3. One slip in this pass

I pushed the NEXUS brief once (41bb824c60) before the desk record it describes was committed. Both are now committed and the pin is corrected.

## COMPLETION — FALCON — 2026-12-23 (addendum)
STATUS: ✅ DONE
CHANGED: AGENTS/FALCON/ (STATUS, SCRATCH, NEXUS_BRIEF, KB-782 and notes on KB-773, -774, -778, VESSELS notes); this addendum
RESULT: UKMTO 266-26 is PROBABLY FLORIA (10:48Z against 10:45Z), a new ship. Odds, marks, losses 7 and GATE-FALCON-001 unchanged.
GAPS: No UKMTO ship name or position, so the match is not established. No UKMTO warning on file for WILDEBEEST or STELLA.
WILL_NEEDS: None from FALCON; PROME is telling Will about the mail reads.
FOLLOW-UP: WALTER checks for a UKMTO 267. FALCON grades on Tue 12/29 (DOCKET line 1809).
