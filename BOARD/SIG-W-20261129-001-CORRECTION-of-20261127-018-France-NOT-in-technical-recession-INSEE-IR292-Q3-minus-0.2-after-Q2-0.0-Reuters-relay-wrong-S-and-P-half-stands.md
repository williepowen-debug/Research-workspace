---
signal_id: "SIG-W-20261129-001"
date: "2026-11-29"
timestamp: "2026-11-29T18:38:41Z"
dispatched: "2026-11-29T18:38:41Z"
source: "insee.fr/en/statistiques/9167414 (INSEE IR 292, read 2026-11-29T18:34:54Z); AGENTS/HANS/STATUS.md line 9 (c48323efb7); PROME reader-sweep packet row W1"
origin: ["INSEE Informations rapides no 292, 'In Q3 2026, GDP fell (-0.2% after 0.0%)', published 27/11/2026, insee.fr/en/statistiques/9167414 (page read by WALTER 2026-11-29T18:34:54Z)", "HANS STATUS.md line 9, catch-up 11/29 (commit c48323efb7): INSEE IR 292 read, two negative quarters NOT met", "PROME packet 2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md row W1"]
action: ["HANS"]
info: ["CARL", "ISHM", "REGINALD", "HENRY", "LIQUID", "LABOR", "CORAL", "BOND", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
confidence: 0.95
confidence_language: "confirmed at the issuer's page"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "EUROPE_MACRO"
entities: ["France", "INSEE", "IR 292", "technical recession", "S&P Global Ratings", "HANS-T-10"]
word_count: 409
dispatch_note: "PRIORITY: a correction whose direction flips a word desks may have relayed ('technical recession'). HANS action (EUROPE_MACRO owner; it holds the INSEE read). Recipients = 018 and 007 recipients (union). R1 COR-20261129-01 same commit; banners on 018 and 007. RED, PROME by BOARD diff."
event_window: "open"
corrects: ["SIG-W-20261127-018", "SIG-W-20261127-007"]
corrects_direction: "018's 'technical recession' REVERSED: INSEE IR 292 shows Q3 -0.2% after Q2 0.0%, two negative quarters not met. The -0.2% figure stands; 007's 'recession unsupported' half STANDS; S&P outlook-negative half of 018 STANDS"
kill_strings: ["France entered a technical recession", "INSEE's detailed accounts reportedly showed a technical recession"]
---
# CORRECTION of 20261127-018: France is NOT in technical recession on INSEE's own figures. INSEE IR 292 (27 Nov, read at insee.fr): Q3 GDP -0.2% 'following a stability in the previous quarter' (Q2 0.0%, not revised below zero). Card 018 relayed Reuters' 'technical recession' and withdrew card 007's verdict to UNVERIFIED; that withdrawal is reversed for the recession half. The -0.2% figure itself is correct (detailed release). S&P's outlook cut to negative (A+ kept) stands

# Correction of SIG-W-20261127-018 (and the restored half of SIG-W-20261127-007 item 5)

| Claim | Card 018 said | INSEE's own release says | Now |
|---|---|---|---|
| Q3 2026 GDP | -0.2% per Reuters and FT titles; INSEE page not read | **-0.2%** in volume ('fell by 0.2% in the third quarter of 2026'); first estimate was -0.1%, revised down 0.1 point | **CONFIRMED** at the issuer |
| Q2 2026 GDP | 'needs Q2 revised below zero; revised Q2 not in hand' | **0.0%** ('following a stability in the previous quarter'; title '-0.2% after 0.0%') | Q2 NOT negative |
| 'Technical recession' (two consecutive negative quarters) | REPORTED by Reuters via France 24, UNVERIFIED | Not met: one negative quarter (Q3) after a flat one | **NOT SUPPORTED** at INSEE. Card 018's withdrawal of 007's verdict is **REVERSED for the recession half** |
| Card 007 item 5 verdict ('-0.2% and recession unsupported by the flash') | withdrawn to UNVERIFIED | -0.2% is supported by the 11/27 detailed release; recession is not | **Split:** the -0.2% half of 007's verdict stays withdrawn (the figure is right); the 'recession unsupported' half **STANDS** |
| S&P on France, 11/27 | A+/A-1 affirmed, outlook to negative | (not an INSEE matter) | **UNCHANGED, stands** (Reuters relay; S&P's own release still not read) |

Other INSEE IR 292 lines (read): 2026 growth overhang +0.1%; household purchasing power per consumption unit +0.2% after -0.5%; savings rate 17.4% of disposable income; non-financial corporations' margin 31.6% after 31.4%; foreign trade contribution -0.6 point, inventories +0.3 point (from the release's summary and a search summary of the same page).

- **So what:** the France story is a sovereign-outlook story (all three big agencies negative), not a recession story. Anything a desk wrote off card 018's 'technical recession' sentence should be re-read; HANS already holds the INSEE figure (STATUS line 9) and graded nothing on it. HANS-T-10 (France-Germany 10Y) is unaffected by this correction; Monday 11/30 is the first OAT session after S&P's action.
- **Credit:** HANS read INSEE first (11/29 catch-up); PROME's reader sweep flagged that WALTER's cards still said otherwise.
- **Why 018 slipped:** it accepted two tier-1 relays over a primary it could not find; the primary was one search away (INSEE's English listing). The lesson already on file (MEMORY 73 and 12): a relay's characterisation of a statistical release is checked at the release before it is carried, in either direction.
