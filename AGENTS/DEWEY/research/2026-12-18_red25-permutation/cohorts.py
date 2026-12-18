"""Cohort labels, copied from section 3 of
AGENTS/DEWEY/output/2026-10-01_carl-dr3-consumer-discretionary-cross-section-anomaly.md. UNCHANGED."""
COHORTS = {
    "PREMIUM": "YETI WSM RH LULU TPR RL DECK ONON ULTA CMG AXP".split(),
    "VALUE": "WMT COST BJ DG DLTR FIVE OLLI TJX ROST BURL AZO ORLY AAP GPC MNRO KR CASY MUSA MCD".split(),
    "LOWINC": "CRMT SYF COF KMX".split(),
    "MID": "TGT BBY HD LOW TSCO SBUX DRI TXRH NKE ELF AN LAD ABG".split(),
}
assert [len(v) for v in COHORTS.values()] == [11, 19, 4, 13]
NAMES = [n for v in COHORTS.values() for n in v]
assert len(set(NAMES)) == 47
ETFS = ["SPY", "^GSPC", "IWM", "IWD", "IWF", "MTUM", "USMV", "QUAL"]
