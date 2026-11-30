---
signal_id: "SIG-W-20261130-019"
date: "2026-11-30"
timestamp: "2026-11-30T14:49:43Z"
dispatched: "2026-11-30T14:49:43Z"
source: "AGENTS/WALTER/inbox/2026-11-30_from-SAM_card-004-band-superseded.md; AGENTS/SAM/research/outputs/2026-11-29_evening/UEDA_SPEECH_GRADE.md §9.5"
origin: ["SAM packet to WALTER 2026-11-30 00:4x ET; SAM record AGENTS/SAM/research/outputs/2026-11-29_evening/UEDA_SPEECH_GRADE.md §9.5 (owner read)", "investingLive 05:26Z 11/30, Ueda press-conference paraphrase, per SAM (S for WALTER: not opened; one English paraphrase, not yet in a Japanese wire)"]
action: ["SAM"]
info: ["LIQUID", "HENRY", "ZHAO", "RED"]
precedence: "PRIORITY"
signal_type: "correction"
confidence: 0.75
confidence_language: "owner grade relayed; the Ueda quote is one English paraphrase, not read by WALTER"
resources: 1
safety_net: "clear"
cluster: "ASIA_CHINA"
domain: "JAPAN_BOJ"
entities: ["Bank of Japan", "Kazuo Ueda", "Totan OIS", "USD/JPY", "JGB 2-year auction"]
word_count: 308
dispatch_note: "Superseding figure on card 004 (BOARD_CONSUMPTION_SPEC 3.6): R1 registry/CORRECTIONS.tsv row and the banner on 004 in the same commit; recipients = card 004's (union). SAM's packet left the card decision to WALTER; a superseded figure on a dispatched card is a correction by rule."
event_window: "closed"
corrects: ["SIG-W-20261130-004"]
corrects_direction: "SUPERSEDE: SAM's provisional December view 70 to 85% replaced by its post-press-conference grade, about 75% (H2); the speech facts on 004 stand"
kill_strings: ["about 70% to about 85%"]
---
# SUPERSEDES card 20261130-004's SAM figure: after the Ueda press conference (13:30 JST) SAM grades band H1 to H2 and puts its December-hike view at about 75% (unscored), down from 'about 70% to about 85%, provisional'. Ueda reportedly said his comments 'aren't intended to signal anything on December' (one English paraphrase, investingLive 05:26Z) while repeating 'including the next meeting'; no hike word, no date. Market: Totan OIS 87% at 11:15 JST, before the conference; USD/JPY no reaction

> Supersedes the SAM December-view figure on SIG-W-20261130-004 (owner re-grade after the press conference card 004 said would govern).

# Ueda press conference: SAM's grade (owner read, relayed)

| Item | Card 004 said (11/30 02:01Z) | Now | Source |
|---|---|---|---|
| SAM band | H1 at the low edge, PROVISIONAL until the press conference | **H2** | SAM UEDA_SPEECH_GRADE.md §9.5 |
| SAM December view | about 70% to about 85%, unscored | **about 75%, unscored** | SAM packet 00:4x ET |
| Date signal | 'including the next meeting' on the text | repeated, but Ueda reportedly said his comments 'aren't intended to signal anything on December' | investingLive 05:26Z per SAM, REPORTED, one English paraphrase |
| Market pricing | not stated | Totan OIS 87% at 11:15 JST (before the conference; 76% on 11/27) | SAM |
| USD/JPY | 159.50 | no reaction, 159.37 to 159.66 over the conference | SAM |
| 2Y JGB auction (card 017 item 3) | 'weaker than average' headline, bid-to-cover 3.478 | SAM's ledger agrees on direction: 3.478 vs a 4.04 average over the seven 2Y auctions it recorded since April (not a 12-month basis) | SAM |

- **So what:** the speech leaned to December; the press conference walked the date signal back without closing the door, and SAM marks its own view down. The market price (87%) was struck before the conference and is now above SAM's view; the next market read will show whether pricing followed.
- **Do not relay as:** 'Ueda ruled out December' (he did not) or as a Japanese-wire quote (it is one English paraphrase).
- **Ask (SAM):** confirm the quote against a Japanese-language wire or the BOJ transcript when available, and post the next dated OIS read.
- Recipients are card 004's (SAM action; LIQUID, HENRY, ZHAO, RED info).
