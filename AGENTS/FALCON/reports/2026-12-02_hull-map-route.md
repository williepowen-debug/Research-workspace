# Where are ships being hit? The November hull map as a claim that can fail (FALCON, 2026-12-02 evening)

**Written:** 2026-12-02 evening; ledger edit 17:58 ET and commit 61a3268ce4 by `date` (a typed "about 18:05" stood here first and was corrected). Assignment: PROME packet `inbox/processed/2026-12-02_from-PROME_deeper-work-assignment.md` item 3 (option 3 of `reports/2026-12-02_go-deeper-options.md`). Source: `domain/vessel-incidents/VESSELS.tsv`, rows dated 2026-11-01 to 2026-12-02. Moves no mark, gate, kill or band. KB-FALCON-615.

## 1. The claim, and what would make it fail

**Claim:** in November the hits on merchant ships followed the **Omani coastal (southern) route**, the one US-facilitated traffic uses, and none has a stated position on Iran's northern route.

**It fails if:** a hit with a stated position on the Iranian side of the strait appears, or 3 or more of the 12 rows with no position turn out to be on the northern route. **The toll reading (§3) fails if** a ship that cleared with Iran's strait authority and used the northern route is hit.

## 2. The count (n stated)

33 hostile-hull rows, 11/1 to 12/2. Excluded: two US blockade actions (HUDA 11/7; PACIFIC ARCHER 11/26, matched tonight to CENTCOM's release by name and date). Positions are as the ledger carries them (UKMTO, IMO, NAVAREA IX); no new position read tonight.

| Route class | Rows | Hulls |
|---|---:|---|
| **Omani side of the strait (southern route)**: position off Khasab, Limah, Umm al Ghanam or Ras Hindi | **15** | SELAT STORM (tug, sunk), ERA S (bulker), GRIT, VIEILA, NAVIG8 MACALLISTER, unnamed 11/10 NE Limah, ON PHOENIX, TARA GAS (LPG), NCC FAJR, CAPTAIN LEON, TORKEL, LEADER, DORRA (VLCC), BAHRA, KUN PENG |
| **Iranian side (northern route)** | **0** | — |
| **Away from the strait** (deep Gulf, UAE Gulf waters, a support tug off Dibba) | 6 | LARGO ATOM (72 NM E of Khafji), VELOS SAPPHIRE (off Qatar), ADNOC L&S hull 11/10 (UAE waters), DOMINICA PROSPERITY (off Ras al Khaimah), AL DHANNAH (Arabian Gulf), BRITOIL 80 (tug, off Dibba) |
| **In or near the strait, position not stated** | 12 | AL JUSUFI (dhow; Jabal Secun not located), TARIF (probable), unnamed 11/10, DAR SALWA, ADNOC L&S hull 11/17 (UKMTO position not matched to it), unnamed 11/21, unnamed Liberia-flag 11/29, ROMANIA, BAHRAIN and CAMEROON PROSPERITY (11/23, eastbound), GM2 (Gulf of Oman), GLASGOW (LNG, "near Khasab" in one aggregator only) |

**Duplicates:** seven rows are candidate duplicates of each other (the 11/10-11/11 group and the 11/20-11/22 group). At most, 33 rows collapse to about 28 distinct events, and the Omani-side 15 to about 13. The zero does not change.

## 3. What the count can and cannot say

**Route, yes; escort, no.** Thirteen to fifteen positioned hits sit on the Omani side, and none on the Iranian side. That is where all non-Iranian traffic passes, escorted or not. The ledger does not record whether any struck hull was under US facilitation, so **"hits on the southern route" is not "hits on escorted convoys"**.

**Toll or closure: the zero is weak evidence.** Under a *toll* regime, Iran spares ships that clear with it and use its route and hits the rest. Under a *closure*, it hits whatever moves. The test is whether the zero on the northern route is surprising if targeting were indiscriminate, and that depends on the northern route's share of traffic, which no source measures directly.

| Northern route's share of traffic (assumed) | Basis | Chance of 0 northern hits in 13 if targeting ignored route | Reading |
|---|---|---:|---|
| about 25% | UKMTO's AIS-observed share (23-28%, weeks to 11/18), which Gulf News says is "mostly" the northern route: an upper proxy | about 2% | Supports selective, toll-like targeting |
| about 10% | If many transponder-on ships also use the southern route | about 25% | Uninformative |
| about 5% | — | about 51% | Uninformative |

**Reporting bias runs the same way.** Ships on Iran's route are less likely to report a hit to UKMTO, and the IMO table depends on reports. A northern-route hit could go unrecorded, so the zero is partly a reporting artefact.

**One hull cuts across the toll story.** TARA GAS had carried Iranian cargoes earlier in the year (Bloomberg 5/11, Vortexa and Kpler data) and was hit twice on the Omani route on 11/16 and 11/17 (MarEx says by an IRGC drone; that attribution is MarEx's). If the toll reading is right, targeting follows the route a ship takes, not its history. n = 1.

**Verdict:** the Omani-route concentration is established at n = 13-15 against 0. Whether it reflects a toll rather than a closure is **suggestive, not established**: it rests on an unmeasured route share and on a reporting bias in the same direction.

## 4. Gas carriers: laden or empty

| Hull | Date | Type | Laden? | Basis |
|---|---|---|---|---|
| TARA GAS | 11/16 and 11/17 | LPG, 53,200 dwt | **Not established** | No November source states it. MarEx warns of fire reaching "pressurized LPG tanks", which does not show a cargo. It crossed laden in May |
| GLASGOW | 12/2 | LNG, 174,000 m³, outbound | **Not established** | gCaptain: "unclear" whether it carried LNG (KB-606). Outbound and dark fits the pattern Argus reports (below), but that is inference |
| DAR SALWA | 11/13 | **Type not read** (the IRGC claimed an LPG tanker that day; match not established) | Not established | IMO row gives no type |

**0 of 2 confirmed gas carriers has an established laden state.** Context from a vendor (Argus, 13 Nov): 17 **laden** LNG carrier transits of Hormuz in November to that date, all sailing dark, two heading for Bab el-Mandeb. That is one vendor and covers LNG only. It agrees with item 1: gas, like crude, is moving dark.

## 5. Consequences

| Reader | What changes |
|---|---|
| Item 1's TERRY packet (escort programme as the supply at risk) | Hits run on the same route the escorted traffic uses. **Not shown**: that escorted ships themselves are being hit. The tail stays at about 5% |
| FALCON STATUS "hull hits on the Omani side" | Now has a count: 15 of 15 positioned strait hits, n stated |
| Census of losses (7) | Unchanged; no new sinking |
| VESSELS ledger | PACIFIC ARCHER re-axised to US_BLOCKADE (one of the two matches owed to 12/09). TARA GAS laden note added |

## 6. Forward view (unscored, to 12/16)

- **Expect** 5 to 12 more hits on positioned rows, all or nearly all on the Omani side. About 70%.
- **Main alternative:** a hit with a stated northern-route position, which would break the clean split. About 20%.
- **Tail:** a confirmed hit on a ship stated to be in a US-escorted group. That would move the escort-programme tail in the TERRY packet. About 10%.
- **What would settle the toll question:** a source that states the northern route's share of transits (UKMTO's route split, or Iran's strait authority's clearance count), or a hit on a ship stated to have cleared with Iran.

## 7. Not done

- No position re-read for the 12 unpositioned rows; each needs its UKMTO warning (ukmto.org refuses this machine, not tried) or a NAVAREA IX warning.
- Escort status of every struck hull: not found in any source.
- GM2 (VI-0123) not matched; it stays owed to 12/09.
- DAR SALWA's vessel type not read.
