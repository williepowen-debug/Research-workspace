import sys, io, contextlib, types, importlib.util
import numpy as np, pandas as pd
modfile, scen = sys.argv[1], sys.argv[2]
extra = sys.argv[3:]
D = ["2026-11-12","2026-11-13","2026-11-16","2026-11-17","2026-11-18","2026-11-19","2026-11-20","2026-11-23","2026-11-24","2026-11-25"]
hy  = dict(zip(D,[330,334,340,342,347,352,376,363,372,377]))
bb  = dict(zip(D,[183,190,196,204,205,210,229,219,225,228]))
ccc = dict(zip(D,[1314,1320,1330,1329,1353,1361,1402,1387,1405,1417]))
px = {t: [50.0]*10 for t in ["CRWV","IREN","APLD","NBIS"]}
px["IREN"] = [15.0,15.0,15.0,15.0,15.0,14.41,11.82,14.64,12.95,12.85]
if scen == "gap1120":
    for s in (hy,bb,ccc): s.pop("2026-11-20")
idx = pd.to_datetime(D)
frame = pd.DataFrame({t: np.array(v,dtype=np.float32).astype(np.float64) for t,v in px.items()}, index=idx)
yf = types.ModuleType("yfinance"); yf.download = lambda *a, **k: {"Close": frame}
ft = types.ModuleType("fetch")
src = {"BAMLH0A0HYM2": hy, "BAMLH0A1HYBB": bb, "BAMLH0A3HYC": ccc}
ft.fred_fetch = lambda sid, limit=30: [{"date": d, "value": f"{v/100:.2f}"} for d,v in sorted(src[sid].items(), reverse=True)][:limit]
ft.fred_fetch_vintage = lambda sid, limit=5, observation_start=None: {"rows": [{"date": d, "value": f"{v/100:.2f}"} for d,v in sorted(src[sid].items(), reverse=True)]}
sys.modules["yfinance"], sys.modules["fetch"] = yf, ft
spec = importlib.util.spec_from_file_location("g", modfile); G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
import datetime as _dt
sys.argv = ["gate069_legs.py"] + extra
G.main()
