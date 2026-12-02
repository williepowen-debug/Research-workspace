# Exact old -> new pairs for WQ-802 second edit (PROME read 2 of ef08c2771b). Used to render the draft and, on Will's word, to apply it.
CEN='`python3 "$(git rev-parse --show-toplevel)/PROME/tools/inbox_census.py" OTTO`'
OLDCEN='`python3 PROME/tools/inbox_census.py OTTO`'
LANES_OLD="both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from "+OLDCEN+" (never `ls`)"
LANES_NEW="both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from "+CEN+" (never `ls`)"
PAIRS=[
("B2 completion + read-only exemption (INBOX paragraph)",
 "**INBOX:** At every startup, whoever opened the session, list "+LANES_OLD+" (boot step 5b), and process every packet in both under the protocol below. **Order:** a session opened for a specific task does that task first, then drains the inbox, and its hand-off names any packet it left undrained.",
 "**INBOX:** At every startup, whoever opened the session, list "+LANES_NEW+" (boot step 5b), and process every packet in both under the protocol below. **Order:** a session opened for a specific task does that task first, then drains the inbox; any packet it could not drain before the session ended is listed under LAST_COMPLETION FOLLOW-UP (closeout step 6). **A spawned instance that cannot write OTTO's state reads packets but never marks them consumed** (WALTER `design/BOARD_CONSUMPTION_SPEC.md` §3.5.2); it names them in its return."),
("Boot step 5b (git-root census; listing always at startup)",
 "5b. **Inbox:** list "+LANES_OLD+"; name the count and senders in the report; process each packet per § INBOX Processing Protocol, after the session's task if it has one (WQ-802 A).",
 "5b. **Inbox:** list "+LANES_NEW+" at every startup, a specific-task session included; name the count and senders in the report; process each packet per § INBOX Processing Protocol, after the session's task if it has one (WQ-802 A)."),
("Specific-task shortcut (list at startup always, drain after the task)",
 "STATUS.md) and skip the rest of the sweep for now; the inbox drain (step 5b) still runs after the task, and the hand-off names any packet left undrained.",
 "STATUS.md) and the inbox listing (step 5b, count only); skip the rest of the sweep for now. The drain runs after the task, and closeout step 6 lists any packet left undrained."),
("B1 lane: both processed/ destinations; real column name",
 "6. **Mark consumed:** write one row per packet to `board_log.tsv` (timestamp, signal id, disposition, source, notes), then move the file from `inbox/` to `inbox/processed/`.",
 "6. **Mark consumed:** write one row per packet to `board_log.tsv` (timestamp_read, signal_id, disposition, source, notes), then move the file to the `processed/` folder of its own lane: `inbox/processed/` for the top level, `inbox/WALTER/processed/` for WALTER cards."),
("Closeout step 6: the inbox completion half",
 "   WILL_NEEDS / FOLLOW-UP (terse, one line per field). This is the hand-off the next boot reads\n   right after STATUS.",
 "   WILL_NEEDS / FOLLOW-UP (terse, one line per field). This is the hand-off the next boot reads\n   right after STATUS. **Inbox (WQ-802 A):** finish the drain (boot step 5b), or list each undrained packet, with its lane, under FOLLOW-UP."),
("Footer stamp",
 "s052: DAEDALUS plumbing changelist items 7, 8, 9, 13 and 15 on Will's word; inbox rule changed;",
 "s052: DAEDALUS plumbing changelist items 7, 8, 9, 13 and 15 on Will's word, then WQ-802 A (inbox drained at every startup after the task, board_log consumption restored); inbox rule changed;"),
]
PULL_OLD=" Do NOT pull if other desks have uncommitted work outside `AGENTS/OTTO/`. **If the pull is blocked or skipped, proceed on local state and note it in the\n   boot report** — a blocked pull must not stall the sequence."
PULL_DEFAULT=" **If Git refuses the pull because of another desk's files, follow root's route (continue on the current checkout, `git fetch origin`, read from `origin/master`, pull again after they commit) and note it in the\n   boot report** — a blocked pull must not stall the sequence."
PULL_ALT=" Do NOT pull if other desks have uncommitted work outside `AGENTS/OTTO/`; in that case, and whenever Git refuses the pull, **continue on the current checkout, `git fetch origin`, read from `origin/master`, pull again after they commit, and note it in the\n   boot report** — a blocked pull must not stall the sequence."
