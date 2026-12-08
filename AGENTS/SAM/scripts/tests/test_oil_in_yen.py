"""Tests for lib/oil_in_yen.py and the Phase 1 excess print in
trade_balance_japan.py (DOCKET line 1400 piece 4, built 2026-12-08).

Fixture-only: no network and no read of the live ledgers, so the tests do not
drift with the data (the test_boot_corrections.py live-coupling defect).

Run: python3 scripts/tests/test_oil_in_yen.py
"""
import contextlib
import importlib.util
import io
import pathlib
import sys
import tempfile

_DIR = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_DIR / "lib"))
import oil_in_yen as o  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location(name, _DIR / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HDR = ("Month\tStage\tExp_B\tExp_YoY\tImp_B\tImp_YoY\tBal_B\tCrude_Vol_kKL\tCrude_Vol_YoY\t"
       "Crude_Val_B\tCrude_Val_YoY\tCrude_USD_bbl\tLNG_Vol_kt\tLNG_Vol_YoY\tLNG_Val_B\t"
       "LNG_Val_YoY\tME_Imp_B\tME_Imp_YoY\tME_Crude_Vol_kKL\tME_Crude_Vol_YoY\t"
       "Brent_avg_lag\tUSDJPY_avg\tRouting\tPulled")


def _row(month, stage, vol, val_b, usd, me, lag, fx, pulled):
    cells = [month, stage, "0", "0", "0", "0", "0", str(vol), "0", str(val_b), "0", str(usd),
             "0", "0", "0", "0", "0", "0", str(me), "0", str(lag), str(fx), "x", pulled]
    return "\t".join(cells)


def _tsv(rows):
    f = tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False, encoding="utf-8")
    f.write(HDR + "\n" + "\n".join(rows) + "\n")
    f.close()
    return pathlib.Path(f.name)


def test_dedupe_highest_stage_then_latest_pull():
    # A later stage pulled LATER but listed after another month (the 2026-09
    # kakuho row sits below 2026-10 in the live file) must still win.
    p = _tsv([
        _row("2026-09", "kakusoku", 11166, 1110.2, 101.0, 6921, 86.3, 156.5, "2026-10-29"),
        _row("2026-10", "sokuho", 11273, 1274.5, 113.8, 8972, 95.2, 157.9, "2026-11-18"),
        _row("2026-10", "kakusoku", 11273, 1275.0, 113.9, 8972, 95.2, 157.9, "2026-11-29"),
        _row("2026-09", "kakuho", 11166, 1110.3, 101.0, 6921, 86.3, 156.5, "2026-11-29"),
        _row("2026-08", "sokuho", 1, 1, 1, 1, 1, 1, "2026-09-30"),
        _row("2026-08", "sokuho", 11594, 1190.5, 102.8, 7255, 84.6, 158.8, "2026-09-18"),
    ])
    tb = o.load_trade_balance(p)
    assert tb["2026-09"]["Stage"] == "kakuho"
    assert tb["2026-10"]["Stage"] == "kakusoku"
    assert tb["2026-08"]["Pulled"] == "2026-09-30", "same stage: latest pull wins"
    assert list(tb) == ["2026-08", "2026-09", "2026-10"]


def test_realized_yen_per_barrel_matches_hand_arithmetic():
    # October 2026 kakusoku: ¥1,275.0B over 11,273 thousand kl.
    z = o.realized({"Crude_Val_B": "1275.0", "Crude_Vol_kKL": "11273",
                    "USDJPY_avg": "157.9", "ME_Crude_Vol_kKL": "8972"})
    hand = 1275.0e9 / (11273 * 1000 * 6.29)
    assert abs(z["yen_bbl"] - hand) < 1e-6
    assert 17980 < z["yen_bbl"] < 17982
    assert abs(z["usd_bbl"] - hand / 157.9) < 1e-9
    assert abs(z["me_share"] - 8972 / 11273) < 1e-12
    assert o.realized({"Crude_Val_B": "", "Crude_Vol_kKL": "11273"}) is None


def test_lag_months_wrap_the_year():
    assert o.lag_months("2026-10") == ["2026-08", "2026-09"]
    assert o.lag_months("2026-02") == ["2025-12", "2026-01"]
    assert o.lag_months("2026-01") == ["2025-11", "2025-12"]
    assert o.lag_avg({"2025-11": 60.0, "2025-12": 70.0}, "2026-01") == 65.0
    assert o.lag_avg({"2025-12": 70.0}, "2026-01") is None, "a missing lag month is not filled"


def test_wti_slate_can_only_raise_the_deviation_when_wti_is_below_brent():
    tb = {"2026-07": {"Month": "2026-07", "Stage": "kakusoku", "Crude_Val_B": "1408.9",
                      "Crude_Vol_kKL": "12106", "USDJPY_avg": "162.5",
                      "ME_Crude_Vol_kKL": "7182"}}
    spot = {"2026-05": 107.0, "2026-06": 85.0}
    wti = {"2026-05": 102.0, "2026-06": 85.0}
    r = o.table(tb, {}, spot, wti)[0]
    assert r["us_share_meti"] == 0.370
    assert r["slate_ref"] < r["spot_lag"]
    assert r["dev_slate"] > r["dev_spot"]
    assert r["regime"] == "LOW_ME"
    # a month without a METI figure gets NO slate (bases never blended)
    tb2 = {"2026-08": dict(tb["2026-07"], Month="2026-08")}
    r2 = o.table(tb2, {}, {"2026-06": 85.0, "2026-07": 84.0}, {"2026-06": 85, "2026-07": 80})[0]
    assert r2["us_share_meti"] is None and r2["slate_ref"] is None and r2["dev_slate"] is None


def test_regime_cut_is_inclusive_at_85_percent():
    tb = {"2026-04": {"Month": "2026-04", "Stage": "kakuho", "Crude_Val_B": "100",
                      "Crude_Vol_kKL": "1000", "USDJPY_avg": "150", "ME_Crude_Vol_kKL": "850"}}
    assert o.table(tb, {}, {}, {})[0]["regime"] == "HIGH_ME"
    tb["2026-04"]["ME_Crude_Vol_kKL"] = "849"
    assert o.table(tb, {}, {}, {})[0]["regime"] == "LOW_ME"


def test_excess_line_excludes_the_month_being_printed():
    devs = [{"month": f"2025-0{i}", "dev": 0.05, "me_share": 0.9, "regime": "HIGH_ME"}
            for i in range(1, 5)]
    devs.append({"month": "2026-10", "dev": 0.80, "me_share": 0.9, "regime": "HIGH_ME"})
    line = o.excess_line(0.80, devs, exclude_month="2026-10")
    assert "+75.0pp" in line and "+5.0%" in line and "n=4" in line, line
    assert "UNATTRIBUTED" in line
    assert o.excess_line(0.2, devs[:2]) is None, "fewer than 3 baseline months prints nothing"


def test_forward_and_bill_arithmetic():
    fw = o.forward(90.0, 160.0, {"w": 0.10, "none": None})
    assert fw["proxy_yen_bbl"] == 14400.0
    assert abs(fw["landed"]["w"] - 15840.0) < 1e-9
    assert "none" not in fw["landed"]
    assert abs(o.bill_b(17981.0, 11273) - 17981.0 * 11273 * 1000 * 6.29 / 1e9) < 1e-9


def test_release_print_carries_the_excess_line_and_keeps_the_gross_band():
    tb_mod = _load("trade_balance_japan")
    rows = [_row(f"2025-0{i}", "kakukakuho", 10000, 700, 70.0, 9400, 65.0, 145.0, "2026-06-10")
            for i in range(4, 8)]
    tb_mod.TSV = _tsv(rows)
    data = {"total": {"bal_M": -480700, "exp_M": 1, "exp_yoy": 0, "imp_M": 1, "imp_yoy": 0},
            "crude": {"vol": 11273, "vol_yoy": -0.7, "val_M": 1275000, "val_yoy": 60.5},
            "kohyoymd": "x"}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        tb_mod.print_report("2026-10", 5, data, 113.9, 95.2, 89.7, 157.9)
    out = buf.getvalue()
    assert "OUTSIDE ±20% gross-error band" not in out  # +19.6% gross: inside, unchanged rule
    assert "Implied unit cost: $114/bbl  vs Brent t−1..t−2 avg $95 (+20%)" in out, out
    # baseline = 70/65-1 = +7.692% over 4 fixture months; excess = 113.9/95.2-1 - 0.07692 = +11.951pp
    assert "excess +12.0pp over the measured high-ME baseline +7.7% (n=4)" in out, out


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as e:
                fails += 1
                print(f"FAIL {name}: {e}")
    print(f"{'ALL PASS' if not fails else f'{fails} FAILED'}")
    sys.exit(1 if fails else 0)
