#!/usr/bin/env python3
"""Offline regression for mag7.py's layer membership flags (L-126, slot 12; 2026-11-29).

No download, no write. Acceptance conditions: reports/2026-11-29_sunday-night/
INSTRUMENT_REPAIRS.md R2. Run from the repo root:
    .venv/bin/python AGENTS/VULCAN/tools/test_mag7_layer.py
"""
from __future__ import annotations

import os
import sys

os.environ["_MAG7_REEXEC"] = "1"      # never re-exec the tool from a test
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mag7 as m                       # noqa: E402

ALL = sorted(set(m.LAYER_T3 + m.LAYER_PLATFORM + m.LAYER_LEGACY))
FAILS = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        FAILS.append(name)


def holdings(absent=()):
    return {t: (1.0, 100.0) for t in ALL if t not in absent}


# B4 ordinary: everything held and priced
h = holdings()
note, tiers = m._layer_membership(h, set(h))
check("B4 all priced: empty note", note == "", note)
check("B4 all priced: no tier flagged", tiers == set(), tiers)
check("B4 share numeric when gradeable", m._layer_share(-3.0, -6.0, True, False) == "50.0")
check("B4 share UNGRADEABLE under floor (unchanged rule)", m._layer_share(-0.3, -0.6, False, False) == "UNGRADEABLE")

# overlap: AVGO held but unpriced (the 11/27 written run) -> T1, T2, T3 flagged, platform not
h = holdings()
priced = set(h) - {"AVGO"}
note, tiers = m._layer_membership(h, priced)
check("B1 AVGO unpriced flags T1 T2 T3", tiers == {"T1", "T2", "T3"}, tiers)
check("B2 note says unpriced, not missing", "T1-unpriced:AVGO" in note and "T1-missing" not in note, note)
check("B1 T1 share UNGRADEABLE even on a big move", m._layer_share(-3.0, -6.0, True, "T1" in tiers) == "UNGRADEABLE")
check("B1 platform share still numeric", m._layer_share(-1.0, -6.0, True, "PLATFORM" in tiers) != "UNGRADEABLE")

# B3 / missing information: QRVO absent from holdings (real index event) + MSFT unpriced
h = holdings(absent=("QRVO",))
priced = set(h) - {"MSFT"}
note, tiers = m._layer_membership(h, priced)
check("B3 absent QRVO keeps the SCHEMA word", "LEGACY-missing:QRVO" in note, note)
check("B3 absent QRVO flags no tier", "LEGACY" not in tiers, tiers)
check("M MSFT unpriced flags PLATFORM only", tiers == {"PLATFORM"}, tiers)
check("M note names MSFT unpriced", "PLATFORM-unpriced:MSFT" in note, note)

# both kinds in one tier: SNDK absent, MU unpriced -> T2 flagged, both words present
h = holdings(absent=("SNDK",))
priced = set(h) - {"MU"}
note, tiers = m._layer_membership(h, priced)
check("both kinds: T2-missing:SNDK and T2-unpriced:MU", "T2-missing:SNDK" in note and "T2-unpriced:MU" in note, note)
check("both kinds: T1 not flagged", "T1" not in tiers, tiers)

# pre-repair behaviour on the 11/27 case, for the record (must differ: it printed a share)
pre_path = os.environ.get("MAG7_PRE")
if pre_path and os.path.exists(pre_path):
    src = open(pre_path, encoding="utf-8").read()
    check("pre-repair code had no unpriced distinction", "unpriced" not in src)

print(f"\n{len(FAILS)} failure(s)")
sys.exit(1 if FAILS else 0)
