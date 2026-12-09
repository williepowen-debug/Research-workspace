"""Q37 (QUESTIONS.md, 4dbb137fd1): FINRA-venue short-sale share of KRE volume on the break, against down days of the prior year."""
import pathlib, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]
rows = [l.strip().split("|") for l in (C / "2026-12-02_regsho-daily" / "kre_rows.txt").read_text().splitlines() if l.strip()]
f = pd.DataFrame(rows, columns=["d","sym","short","exempt","total","mkt"])
f["Date"] = pd.to_datetime(f.d, format="%Y%m%d"); f = f.drop_duplicates("Date").set_index("Date").sort_index()
f["ss"] = f.short.astype(float) / f.total.astype(float) * 100; f["fin_total"] = f.total.astype(float)
k = pd.read_csv(C / "prices" / "KRE.csv", parse_dates=["Date"]).set_index("Date")
k["ret"] = ((k.Close + k.Dividends) / k.Close.shift(1) - 1) * 100
d = f.join(k[["ret","Volume"]], how="left"); d["fin_share"] = d.fin_total / d.Volume * 100
yr = d.loc["2025-12-01":"2026-12-02"]; down = yr[yr.ret <= -1.5]
out = []
def say(s=""): print(s); out.append(s)
say(f"Q37 run. Year 2025-12-01..2026-12-02: {len(yr)} days, short share median {yr.ss.median():.1f}% (IQR {yr.ss.quantile(.25):.1f}-{yr.ss.quantile(.75):.1f}); "
    f"down days <= -1.5%: {len(down)}, median {down.ss.median():.1f}% (25th {down.ss.quantile(.25):.1f}, 75th {down.ss.quantile(.75):.1f}); up days >= +1.5% median {yr[yr.ret>=1.5].ss.median():.1f}%")
for dt in ["2026-12-02","2026-12-03","2026-12-04","2026-12-07","2026-12-08"]:
    r = d.loc[dt]
    say(f"  {dt}: KRE {r.ret:+.2f}%, FINRA-venue volume {r.fin_total/1e6:.2f}M ({r.fin_share:.1f}% of Yahoo {r.Volume/1e6:.2f}M), short share {r.ss:.1f}% "
        f"= percentile {(yr.ss < r.ss).mean()*100:.0f} of all days, {(down.ss < r.ss).mean()*100:.0f} of down days")
x = d.loc["2026-12-03","ss"]
lab = "HOLDERS-LEAN" if x < down.ss.quantile(.25) else "SHORTS-LEAN" if x > down.ss.quantile(.75) else "ORDINARY FOR A DOWN DAY"
say(f"LABEL (12/03 vs the year's down days): {lab}")
d.loc["2025-12-01":].to_csv(H / "daily.csv"); (H / "RESULT.txt").write_text("\n".join(out) + "\n")
