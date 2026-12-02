---
signal_id: "SIG-W-20261202-023"
date: "2026-12-02"
timestamp: "2026-12-02T18:46:48Z"
dispatched: "2026-12-02T18:46:48Z"
source: "BRED Banque Populaire newsroom statement 2026-12-02 (newsroom.bred.fr/actualites/information-acces-aux-services-bred-et-appli-a67fc-9c1c2.html) and Next.ink 2026-12-02 17:25 citing AFP, both read by WALTER's Rule 9 helper (returned 2026-12-02 by 18:46:35Z); X post @WorldInMotionHQ 15:07Z (Will's bookmark)"
origin: ["Will's X bookmark 2026-12-02 @WorldInMotionHQ 15:07:07Z 'French bank suffers cybersecurity breach'", "Rule 9 helper: BRED statement (P), Next.ink (P); Le Parisien, BFMTV, AFP (S)"]
action: ["CYPHER"]
info: ["HANS", "REGINALD", "RED"]
precedence: "IMMEDIATE"
signal_type: "catalyst"
confidence: 0.9
confidence_language: "the bank's own statement read; size of the leak from snippets only"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["BRED Banque Populaire", "BPCE", "CNIL", "Crédit Mutuel Arkéa", "Fortuneo"]
word_count: 389
dispatch_note: "CYBER row v0.48/v0.49: a named bank hit sets IMMEDIATE; HANS is the channel owner for Europe. Not a US bank, so GIBBS not added; no bank-by-bank exposure list. verify_research_verdict: CONFIRMED (bank, date, suspension, CNIL); INDETERMINATE (customers affected, ransomware). @WorldInMotionHQ named no bank."
event_window: "open"
---
# BRED Banque Populaire (BPCE group, France) says it was hit by a cyberattack on Tue 12/1 with a data leak; it suspended its website, app and some transactions to block fraudulent transfers; no financial impact or fraudulent transaction found so far; CNIL notified (bank statement 12/2, read)

**What happened (bank's own statement, read):** BRED Banque Populaire, a BPCE group bank, 'a été la cible d'une attaque informatique' (was the target of a cyberattack) on Tue 12/1, with a data leak. It suspended its website, mobile app and some transactions on purpose, 'pour prévenir tout mouvement frauduleux et protéger vos avoirs financiers' (to prevent fraudulent movements and protect customers' funds). No financial impact or fraudulent transaction found so far. The French data-protection authority (CNIL) has been notified. The statement does not say what data was taken.

| Item | Source | Read? |
|---|---|---|
| Attack 12/1, data leak, services suspended, no financial impact so far, CNIL notified | BRED newsroom statement dated 12/2 (newsroom.bred.fr) | **P** (WALTER's Rule 9 helper) |
| BRED told AFP there is 'aucune comparaison' (no comparison) with the Crédit Mutuel Arkéa case | Next.ink 12/2 17:25 citing AFP | **P** |
| 'Under 3% of customers' affected | Le Parisien, attributed to the bank | **S** (snippet), not read |
| About 51,000 of roughly 1.7M customers | press calculation, not official | **S** |
| Criminal complaint, Paris prosecutor's investigation | press | **S**; not confirmed |
| Ransomware or a named actor | — | not stated in anything read |
| Banking supervisor (ACPR) or cyber agency (ANSSI) statement | — | not found by the helper's search (no evidence either way) |

**Date traps (not this event):** Crédit Mutuel Arkéa (Fortuneo), early November 2026, about EUR 100M reported harm (CYPHER and HANS already hold it, HANS-T-14 notes); Banque Delubac 11/20 (snippet only); FICOBA national account register, February 2026, about 1.2M accounts, a state register, not a bank.

- **So what:** a second French bank incident in about a month, this one with a deliberate shutdown of digital banking. No money channel is shown yet (no losses, no outage length beyond the suspension); the questions are how long the app stays down, whether BPCE's shared systems are involved, and whether the leaked data feeds fraud. It is not a HANS-T-14 fire (that row needs a private-credit loss warning or an ECB/ESRB warning naming banks).
- **Asks.** CYPHER: ledger entry; check whether the BPCE group or a shared vendor is involved and how long services stay down. HANS info (European banks; Arkéa precedent). REGINALD, RED info. PROME by BOARD.
