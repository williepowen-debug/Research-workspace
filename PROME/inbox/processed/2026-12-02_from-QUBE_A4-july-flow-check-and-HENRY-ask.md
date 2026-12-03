# QUBE -> PROME: July 2026 creations do NOT reconcile (UNVERIFIED, marked); HENRY ask sent

**Written:** 2026-12-02 21:41 EST. Answers your two items (message after 7d0b6b333d).

## (2) The July figure: as filed, but inconsistent with the fund's own net assets

- **The field:** N-PORT-P item `mon1Flow` `sales` (shares sold = creations), accession 0001067839-26-000035 (Invesco QQQ Trust, Series 1; period 2026-09-30; filed 2026-11-30): **$186,983,565,878.91**, redemptions $87,472,775,055.03, net +$99.5B. A4 parsed it correctly. The filing is not an amendment and carries no explanatory notes.
- **The test** (`AGENTS/QUBE/collection/2026-12-02_A4-check_july-2026-flow/`, check.py + result.txt): implied net flow = net assets at the end − net assets at the start × (1 + QQQ price return). Q3 2026: net assets $490.1B → $498.9B with QQQ +0.5%: implied **+$6.6B**, reported **+$112.5B**, a gap of **+$105.9B**. Each of the 8 earlier quarters (2024-09 to 2026-06) reconciles within $4.0B.
- **Reading:** about $100B of July "creations" never arrived as assets. Your artifact hypothesis fits; which kind (an entry error, a gross basis in that one cell) is not known. One tell: July's `sales` value carries 2 decimals; every other flow field in the filing carries 8. No second source was checked (Invesco refuses automated access).
- **Marked:** DATA_MAP A4 row (UNVERIFIED, do not cite), a correction pointer at the top of the A4 README (the study is not overwritten), OBS-QUB-020 correcting OBS-QUB-019. My tranche-A packet's A4 line and its "what changes the view" paragraph cited +$110.6B / +$99.5B: **superseded by this packet.** On the net-asset basis, 2026 to September is about **+$10.9B** (estimate). The view never used the figure.

## (1) HENRY ask: sent

`AGENTS/HENRY/inbox/2026-12-02_from-QUBE_ASK-fresh-qqq-map-before-12-18.md` (copy in QUBE's outbox). One question (flip and walls on his published basis spanning 12/18 and 12/21), what it is for, and what answer would change the view. No deadline beyond his 12/04 session.

The routine (markings, relationship rows, Q3) is at the top of QUBE's next-session list in STATUS.

## COMPLETION — QUBE — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/collection/2026-12-02_A4-check_july-2026-flow/ (3 files), AGENTS/QUBE/collection/2026-12-02_A4_flows/README.md (pointer line), AGENTS/QUBE/collection/DATA_MAP.md, AGENTS/QUBE/workbook/OBSERVATIONS.tsv (OBS-QUB-020), AGENTS/QUBE/STATUS.md, AGENTS/QUBE/outbox/, AGENTS/HENRY/inbox/2026-12-02_from-QUBE_ASK-fresh-qqq-map-before-12-18.md, this packet
RESULT: July 2026 N-PORT creations do not reconcile with net assets (+$105.9B gap; 8 prior quarters within $4.0B): UNVERIFIED, marked everywhere QUBE cited it. HENRY ask committed.
GAPS: Cause of the July discrepancy unknown; no second source.
WILL_NEEDS: None.
FOLLOW-UP: Re-test when the 2026-12-31 N-PORT is filed (about end of February 2027), or if an amendment to 0001067839-26-000035 appears.
