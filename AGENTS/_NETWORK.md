# AGENTS Network Map

**Purpose:** canonical topology for agent transmission, synthesis, and routing.

**Status:** live map source. Historical visual maps live in `PROME/archive/agent_network.*`. Do not maintain separate live topologies. Dormant agents with historically-wired edges (BARON; OZK was revived — see ROSTER) remain as reference nodes; retired / archive-source agents are omitted — full roster + tiers → [`_INDEX.md`](./_INDEX.md) + [`../PROME/ROSTER.md`](../PROME/ROSTER.md).

## Core model

Prome is the chief-of-staff/orchestration layer. Domain agents own source-detail. NEXUS/RED/VIOLET/TERRY convert domain work into synthesis, challenge, vol/tape timing, and trade construction.

```mermaid
flowchart LR
    PROME[[PROME<br/>Chief of staff / orchestration]]
    WALTER[[WALTER<br/>Signal/news routing]]
    NEXUS[[NEXUS<br/>Cross-agent synthesis]]
    RED[[RED<br/>Adversarial review]]
    VIOLET[[VIOLET<br/>Credit → vol lag]]
    TERRY[[TERRY<br/>Trade construction]]
    ORACLE[[ORACLE<br/>Prediction markets]]

    subgraph CREDIT[Credit / consumer / banks]
        LABOR[LABOR<br/>Employment / claims]
        CARL[CARL<br/>Consumer credit / consumer transmission]
        OTTO[OTTO<br/>Auto / consumer DQ]
        REGINALD[REGINALD<br/>Regional banks]
        FLG[FLG<br/>Flagstar single-name]
        GIBBS[GIBBS<br/>Large banks — Fed Cat I–III]
        ISHM[ISHM<br/>US industrial / manufacturing cycle]
        OZK[OZK<br/>Bank OZK]
        WAL[WAL<br/>Western Alliance]
        CORAL[CORAL<br/>Florida convergence]
        CREED[CREED<br/>National CRE / CMBS / REIT tape]
        HOMER[HOMER<br/>Housing asset market]
        KREW[KREW<br/>KRE instrument desk]
    end

    subgraph PC[Private credit / insurance]
        BROCK[BROCK<br/>BDCs / private credit / CLOs]
        SHADE[SHADE<br/>PE-insurance wrappers]
    end

    subgraph ENERGY[Energy / geopolitics / commodities / climate]
        HAWK[HAWK<br/>Geopol synthesis + dormant book]
        OSPREY[OSPREY<br/>Russia-Ukraine war theater]
        YURI["YURI<br/>Russia state decisions (actor-keyed)"]
        FALCON[FALCON<br/>Iran-Gulf war theater]
        BRENT[BRENT<br/>Oil / energy markets]
        MARCO[MARCO<br/>Migration / labor supply]
        AEOLUS[AEOLUS<br/>Climate → economy]
        BARON[BARON<br/>Policy network]
        WATT[WATT<br/>Grid stress / power price]
        MIDAS[MIDAS<br/>Metals: monetary + industrial]
        FERT[FERT<br/>Fertilizer: N + P → food CPI]
        CRUISE[CRUISE<br/>Cruise: operator dispersion / NCLH credit · consumer-demand read · FL-Gulf ports]
    end

    subgraph MACRO[Funding / macro / market structure]
        LIQUID[LIQUID<br/>Funding / Treasury plumbing]
        BOND[BOND<br/>Bond market structure]
        HENRY[HENRY<br/>Market structure / econ tape]
        SAM[SAM<br/>Japan / BOJ / carry]
        ZHAO[ZHAO<br/>China / TIC / capital flows]
        HANS[HANS<br/>Europe / UST demand]
        VULCAN[VULCAN<br/>AI-capex / semis / memory]
        QUBE[QUBE<br/>QQQ instrument desk]
    end

    subgraph RESEARCH[Research / ops]
        DEWEY[DEWEY<br/>Deep research executor]
    end

    %% Primary transmission chains
    LABOR -->|labor stress| CARL
    OTTO -->|auto DQ| CARL
    REGINALD -->|single-name depth| FLG
    FLG -->|print reads| REGINALD
    FLG -->|funding/CRE reads| LIQUID
    FLG -->|construction inputs| TERRY
    GIBBS -->|large-bank comparison reads, tagged| REGINALD
    GIBBS -->|NDFI figure, one number| BROCK
    BROCK -->|BRK-31 figure JPM/WFC/C| GIBBS
    GIBBS -->|custody / brokerage deposit flows| LIQUID
    HANS -->|European PMI lead| ISHM
    ISHM -->|ISM / PMI read; ISM Mfg <47 trigger| HENRY
    ISHM -->|consumer read of the same prints, one figure| CARL
    ISHM -->|ISM employment sub-index| LABOR
    ISHM -->|C&I channel| REGINALD
    ISHM -->|C&I channel| GIBBS
    WATT -->|grid-equipment demand figure, one number| ISHM
    ISHM -->|J1 core capex orders vs AI-capex thesis| VULCAN
    ISHM -->|J2 freight volumes vs credit bear| LIQUID
    ISHM -->|J2 freight volumes vs credit bear| RED
    CARL -->|consumer/housing losses| REGINALD
    CORAL -->|FL bank/real estate convergence| REGINALD
    CREED -->|CRE / CMBS / public REIT tape bank bridge| REGINALD
    CREED -->|maturity wall / refi pressure| LIQUID
    CREED -->|Trepp CMBS-MF row, one-owner handoff 7/12| HOMER
    CREED -->|non-MF household / consumer spillover| CARL
    CREED -->|CRE assets migrating onto insurance balance sheets| SHADE
    CREED -->|Florida overlap only| CORAL
    CREED -->|CRE migrating onto pension balance sheets, info-only| SHADE
    CREED -->|CRE migrating onto pension balance sheets, info-only| PROME
    OZK -->|single-name print / credit reads| REGINALD
    WAL -->|single-name print / credit reads| REGINALD
    KREW -->|KRE record brief| REGINALD
    KREW -->|KRE instrument view| TERRY
    QUBE -->|QQQ instrument view| TERRY

    BROCK -->|private-credit vehicle stress| SHADE
    SHADE -->|insurer/funding wrapper stress| LIQUID
    SHADE -->|insurer / FHLB / NDFI bank exposure| REGINALD
    BROCK -->|NDFI / BDC bank bridge| REGINALD
    BROCK -->|credit market stress| BOND

    OSPREY -->|Russia theater read| HAWK
    FALCON -->|Iran-Gulf theater read| HAWK
    OSPREY -.->|acute 🔴 direct, HAWK cc| BRENT
    FALCON -.->|acute 🔴 direct, HAWK cc| BRENT
    HAWK -->|reconciled geopol oil-risk read| BRENT
    %% YURI (built 9/24, WQ-267) — chain DECISION → OBJECT → TARGET → REACTION (YURI · OSPREY · OSPREY · HAWK)
    YURI -->|decision instrument| OSPREY
    YURI -->|decision + its NULL reaction| HAWK
    YURI -.->|expropriation of listed EU parents| HANS
    YURI -.->|export/energy coercion decree| BRENT
    HOMER -->|consumer-stress transmission| CARL
    HOMER -->|Path C bank collateral| REGINALD
    HOMER -->|wealth effect / HPI| HENRY
    BRENT -->|inflation / demand destruction| HENRY
    BRENT -->|energy credit / funding shock| LIQUID
    BRENT -->|gas pump / consumer pressure| CARL
    MARCO -->|labor supply / migration| LABOR
    MARCO -->|tourism / migration bridge| CORAL
    MARCO -->|trade policy / tariff impact on energy flows| BRENT
    BARON -->|policy vector| HAWK
    AEOLUS -->|energy demand| BRENT
    AEOLUS -->|FL insurance / property| CORAL
    AEOLUS -->|food and goods prices| CARL
    AEOLUS -->|migration| MARCO
    AEOLUS -->|river levels and freight| HENRY

    %% Power (WATT), AI-capex (VULCAN), Metals (MIDAS) — DAEDALUS build 2026-07-10/11
    AEOLUS -->|grid-stress detection| WATT
    WATT -->|power cost / FCF input| HENRY
    WATT -->|retail pass-through| CARL
    BRENT -->|gas → power| WATT
    VULCAN -->|AI-capex concentration| VIOLET
    VULCAN -->|capex / FCF| HENRY
    VULCAN -->|compute → power demand| WATT
    ZHAO -->|China export controls| VULCAN
    HAWK -->|Taiwan chip chokepoint| VULCAN
    MIDAS -->|gold ↔ real-rate tell| BOND
    BOND -->|real-yield level (DFII10, one figure)| MIDAS
    ZHAO -->|China macro / demand read| MIDAS
    MIDAS -->|safe-haven flow| LIQUID

    %% Fertilizer (FERT) — re-chartered EVENT-DRIVEN 2026-08-16 (Will-ruled; potash = TRIAGE-ONLY at FERT, rule in FERT/CLAUDE.md §POTASH)
    BRENT -->|gas / feedstock cost| FERT
    BRENT -->|fuel cost → CCL| CRUISE
    OSPREY -.->|Black-Sea / RU supply shocks| FERT
    FALCON -.->|Hormuz / Gulf ammonia-urea shocks| FERT
    FALCON -.->|Gulf theater; info-only| CRUISE
    FERT -->|food-CPI transmission| CARL
    FERT -->|ag-input cost tape| HENRY
    MIDAS -->|copper ↔ China demand| ZHAO
    MIDAS -->|copper / PGM growth tell| HENRY
    HAWK -->|PGM supply SA/Russia| MIDAS

    SAM -->|carry unwind / JGB stress| LIQUID
    SAM -->|carry volatility| HENRY
    ZHAO -->|foreign UST demand / capital flows| LIQUID
    ZHAO -->|Asia flow feedback| SAM
    HANS -->|Europe / UST demand| LIQUID
    BOND -->|auctions / issuance / CDX-cash| LIQUID
    BOND -->|credit-equity lead| HENRY
    LIQUID -->|funding amplification| REGINALD
    LIQUID -->|market plumbing regime| HENRY
    HENRY -->|velocity / tape read| NEXUS

    %% Synthesis and decision loop
    WALTER -->|routed signals| LABOR
    WALTER -->|routed signals| CARL
    WALTER -->|routed signals| REGINALD
    WALTER -->|routed signals| BROCK
    WALTER -->|routed signals| HAWK
    WALTER -->|routed signals| BRENT
    WALTER -->|routed signals| LIQUID
    WALTER -->|routed signals| NEXUS
    WALTER -->|INFO only: items about the KRE fund itself| KREW
    WALTER -->|INFO only: items about QQQ or the Nasdaq-100 itself| QUBE

    LABOR --> NEXUS
    CARL --> NEXUS
    REGINALD --> NEXUS
    BROCK --> NEXUS
    SHADE --> NEXUS
    HAWK --> NEXUS
    BRENT --> NEXUS
    LIQUID --> NEXUS
    BOND --> NEXUS
    SAM --> NEXUS
    VIOLET --> NEXUS
    ORACLE --> NEXUS

    BOND -->|credit → vol lead| VIOLET
    BROCK -->|credit stress / vol lag| VIOLET
    REGINALD -->|bank stress / vol lag| VIOLET
    VIOLET --> HENRY
    VIOLET -->|vol-regime / funding stress| LIQUID
    VIOLET -->|vol-regime for adversarial review| RED

    NEXUS --> RED
    RED --> NEXUS
    NEXUS --> TERRY
    VIOLET --> TERRY
    HENRY --> TERRY
    LIQUID --> TERRY
    TERRY -->|trade cards / rails| PROME
    NEXUS -->|decision synthesis| PROME
    PROME -->|tasking / priorities| WALTER
    PROME -->|research execution| DEWEY
```

## Chain summary

| Chain | Primary path | What confirms stress |
|---|---|---|
| Credit | LABOR → CARL → REGINALD → HENRY/LIQUID, with CREED feeding CRE/CMBS and public REIT tape bank-bridge stress, non-MF household spillover → CARL, insurance-balance-sheet migration → SHADE; separate pension-balance-sheet migration → SHADE / PROME (info-only); GIBBS supplies the large-bank comparison group (industry-wide vs regional) | Claims/payroll composition, consumer DQ (housing asset-market feed via HOMER — see Housing chain), CRE maturity/default recognition, REIT equity/NAV/dividend stress, bank loss recognition, market repricing |
| Private credit | BROCK → SHADE → LIQUID / REGINALD | Gates, PIK/NAV stress, insurer wrapper funding, NDFI bank bridge |
| Energy shock / war | {OSPREY, FALCON} → HAWK → BRENT → HENRY/LIQUID/CARL (acute theater signals → BRENT direct, HAWK cc) | Theater kinetic/chokepoint events, cross-war reconciliation, Brent/storage/insurance, inflation/demand destruction |
| Housing | HOMER → CARL / REGINALD / HENRY | Foreclosure pipeline, GSE-vs-CMBS multifamily divergence, builder margins, HPI, mortgage-rate surface |
| Climate → economy | AEOLUS → BRENT / CORAL / CARL / MARCO / HENRY | Insurance losses, ag/food supply shifts, energy-demand swings on a weather/structural horizon |
| Power | AEOLUS → WATT → HENRY / CARL; BRENT → WATT | Grid emergencies (PJM EEA), LMP spikes, capacity-auction clears at cap, data-center load |
| AI-capex | VULCAN → VIOLET / HENRY / WATT; ZHAO / HAWK → VULCAN | Hyperscaler capex guides, Mag-7 concentration, memory cycle, export controls, Taiwan chokepoint |
| Industrial cycle | HANS → ISHM → HENRY / CARL / LABOR / REGINALD-GIBBS / WATT; ISHM → VULCAN (J1), → LIQUID / RED (J2) — added 2026-10-23 (WQ-507 A; desk built under WQ-506) | ISM/PMI new orders vs inventories, core capex orders, IP/CU, freight volumes (Cass, rail carloads, Class 8), the eight bellwethers' guides; ISM Mfg <47 = the recession trigger (ISHM owns, HENRY informed) |
| Metals | {BOND, ZHAO} ↔ MIDAS → LIQUID / HENRY; HAWK → MIDAS | Gold real-rate divergence (debasement), copper/China demand, GSR, PGM supply |
| Energy → consumer discretionary | BRENT → CRUISE (fuel cost; event-driven, re-classed ACTIVE 2026-08-21), FALCON → CRUISE info-only (Gulf theater) — CRUISE re-scoped 2026-10-15 (WQ-435) to operator dispersion / NCLH credit, a consumer-demand read for CARL and MARCO, and FL/Gulf ports; node and row updated 2026-10-29 (WQ-504 A) | Operator dispersion, NCLH credit/demand, fuel-cost pass-through, one Big-3 cancellation (VX-CRU-04), port disruption |
| Japan/carry | SAM → LIQUID/HENRY | JGB/BOJ/carry unwind, USDJPY/FXY, global funding volatility |
| Credit-to-vol | BOND/BROCK/REGINALD → VIOLET → HENRY/LIQUID/RED | Credit spreads or bank stress widen before VIX/vol catches up |

## Ownership rules

- `AGENTS.md` owns launch/authority rules and the sources-of-truth pointer block (its per-agent roster table retired 2026-08-29, WQ-128; its chain table retired 2026-11-07, WQ-651; chains live here).
- `AGENTS/_INDEX.md` owns grouped directory navigation.
- This file owns the live topology map — **specifically the MARKET-TRANSMISSION topology** (who moves what to whom as a thesis propagates).

> **⚠️ Two topologies, one repo — do not read this map as an org chart.** *(Phase 1 taxonomy pass, 2026-08-05.)* Market-transmission topology (this file) and **governance/review topology** (who owns, reviews, corrects and escalates) are **different graphs over the same agents**, and an agent's position in one says nothing about its position in the other. Worked example: **HAWK** is a synthesis *hub* here — `{OSPREY, FALCON} → HAWK → BRENT` — yet it is `DOMAIN ACTIVE`, not organizing, because that synthesis is **inside** its domain and carries no fleet-coordination authority. Conversely **NEXUS** does cross-agent synthesis as a *service* and barely appears in the transmission chains below.
>
> **Responsibility class is owned by `PROME/ROSTER.md`** (five descriptive classes as of 2026-08-05: ORGANIZING / SERVICE · REVIEW / QC · DOMAIN ACTIVE · PROVISIONAL ACTIVE · EVENT-DRIVEN SPECIALIST). Read it there — **do not mirror per-agent classes into this file.** The explicit governance/review map is **Phase 2** work owned by DAEDALUS / WALTER / NEXUS in their own surfaces, not by this file. Classes are descriptive only and change no routing here.
- Runtime architecture / operating model → root `CLAUDE.md` ("How The System Works") + `PROME/SYSTEM.md`. *(`AGENTS_DIRECTORY.md` retired → `archive/` 2026-06-30.)*
