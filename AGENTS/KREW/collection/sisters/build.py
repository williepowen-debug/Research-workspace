"""5D: KRE against its sister bank funds. Rules: RULES.md (committed before any table).
Reads only saved files in source/ and the KREW collection; writes CSVs and OUTPUT.txt here.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/sisters/build.py"""
import os, re, html, io
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source")
COL = os.path.dirname(HERE)
LAST = pd.Timestamp("2026-12-02")  # last settled close
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s)

def page_text(fn):
    t = open(os.path.join(SRC, fn), encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S | re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "|", t))
    return re.sub(r"\s*\|[\s|]*", " | ", t)

def raw(fn):
    return html.unescape(open(os.path.join(SRC, fn), encoding="utf-8", errors="replace").read())

def find(pat, text, grp=1):
    m = re.search(pat, text, re.S)
    return m.group(grp).strip() if m else "UNKNOWN"

# ---------- 1. construction ----------
read = pd.read_csv(os.path.join(HERE, "fetch_log.tsv"), sep="\t", dtype=str).fillna("")
when = {(r.fund, r.kind): r.read_at for r in read.itertuples()}
rows = []
for f, fn in (("KRE", "kre_page.html"), ("KBE", "kbe_page.html")):
    t = page_text(fn)
    rows.append(dict(fund=f, issuer="State Street", index=find(r"Benchmark \| ([^|]+?) \| Inception", t),
        weighting=("modified equal weighted" if "modified equal weighted index" in t else "UNKNOWN"),
        holdings=find(r"Number of Holdings \| (\d+)", t), holdings_basis="fund page, Number of Holdings",
        as_of=find(r"Index Characteristics \| as of ([A-Za-z]+ \d+ \d{4})", t), source="source/" + fn, read_at=when[(f, "page")]))
t = page_text("iat_page.html")
rows.append(dict(fund="IAT", issuer="iShares", index=find(r"Benchmark Index \| ([^|]+?) \|", t),
    weighting="UNKNOWN (not stated in the static page)", holdings=find(r"Number of \| Holdings \| (\d+)", t),
    holdings_basis="fund page, Number of Holdings", as_of=find(r"Number of \| Holdings \| \d+ \| as of ([A-Za-z]+ \d+, \d{4})", t),
    source="source/iat_page.html", read_at=when[("IAT", "page")]))
r = raw("kbwb_page.html")
rows.append(dict(fund="KBWB", issuer="Invesco", index=find(r"is based on the (KBW Nasdaq Bank Index)", r),
    weighting=find(r"The Index is a (modified-market capitalization-weighted) index", r),
    holdings="UNKNOWN (field label only; value filled by script, ABSENT from static page)", holdings_basis="",
    as_of="", source="source/kbwb_page.html", read_at=when[("KBWB", "page")]))
r = raw("kbwr_page.html")
note = find(r"(Effective February 23, 2026, the Invesco KBW Regional Banking ETF was renamed[^\"]+?Index\.)", r)
rows.append(dict(fund="KBWR", issuer="Invesco", index="NO LONGER A BANK FUND: " + re.sub(r"\s+", " ", note),
    weighting="not applicable", holdings="not applicable", holdings_basis="", as_of="2026-02-23 (issuer notice)",
    source="source/kbwr_page.html", read_at=when[("KBWR", "page")]))
t = page_text("qaba_page.html")
rows.append(dict(fund="QABA", issuer="First Trust", index=find(r"(Nasdaq OMX® ABA Community Bank\(TM\) Index)", t),
    weighting=find(r"The Index is a (market capitalization-weighted) index that includes the common stock of all Nasdaq", t),
    holdings=find(r"Number of Holdings \(excluding cash\) \| (\d+)", t), holdings_basis="fund page, Number of Holdings (excluding cash)",
    as_of=find(r"Top Holdings \(as of ([\d/]+)\)", t), source="source/qaba_page.html", read_at=when[("QABA", "page")]))
rows.append(dict(fund="DPST", issuer="Direxion", index="UNKNOWN (site REFUSED, HTTP 403)", weighting="UNKNOWN", holdings="UNKNOWN",
    holdings_basis="", as_of="", source="source/dpst_page.html (the 403 body)", read_at=when[("DPST", "page")]))
con = pd.DataFrame(rows); con.to_csv(os.path.join(HERE, "construction.csv"), index=False)
say("== 1. Construction (issuer fund pages, read 2026-12-03)"); say(con[["fund", "index", "weighting", "holdings", "as_of"]].to_string(index=False))

# ---------- 2. overlap ----------
def norm(s): return s.astype(str).str.strip().str.upper()
NONTICKER = re.compile(r"^(-|NAN|CASH.*|USD|.*CASH.*|)$")
kre = pd.read_excel(os.path.join(COL, "rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx"), header=4)
kre = kre.dropna(subset=["Ticker", "Weight"]); kre = kre[pd.to_numeric(kre.Weight, errors="coerce").notna()]
kw = pd.Series(kre.Weight.astype(float).values, norm(kre.Ticker)).groupby(level=0).sum()
sis = {}
k = pd.read_excel(os.path.join(SRC, "kbe_holdings.xlsx"), header=4).dropna(subset=["Ticker", "Weight"])
k = k[pd.to_numeric(k.Weight, errors="coerce").notna()]
sis["KBE"] = (pd.Series(k.Weight.astype(float).values, norm(k.Ticker)).groupby(level=0).sum(), "02-Dec-2026 (file header)", "source/kbe_holdings.xlsx")
txt = open(os.path.join(SRC, "iat_latest-holdings.csv"), encoding="utf-8-sig").read()
iat_asof = find(r'Fund Holdings as of,"([^"]+)"', txt)
body = txt[txt.index("Ticker,Name"):]
i = pd.read_csv(io.StringIO(body), dtype=str, on_bad_lines="skip")
i = i[i["Asset Class"] == "Equity"]
sis["IAT"] = (pd.Series(i["Weight (%)"].str.replace(",", "").astype(float).values, norm(i.Ticker)).groupby(level=0).sum(), iat_asof, "source/iat_latest-holdings.csv")
qt = pd.read_html(io.StringIO(open(os.path.join(SRC, "qaba_holdings.html"), encoding="utf-8", errors="replace").read()), match="Weighting")
q = [d for d in qt if d.shape[1] == 7 and str(d.iloc[0, 6]) == "Weighting"][0]
q.columns = list(q.iloc[0]); q = q.iloc[1:]
q = q[q.Weighting.astype(str).str.endswith("%")]
qasof = find(r"Holdings of the Fund as of ([\d/]+)", page_text("qaba_holdings.html"))
sis["QABA"] = (pd.Series(q.Weighting.str.rstrip("%").astype(float).values, norm(q.Identifier)).groupby(level=0).sum(), qasof, "source/qaba_holdings.html")
kw = kw[~kw.index.str.match(NONTICKER)]
ov = []
for f, (w, asof, src) in sis.items():
    w = w[~w.index.str.match(NONTICKER)]
    common = kw.index.intersection(w.index)
    mins = np.minimum(kw[common], w[common])
    ov.append(dict(fund=f, sister_file_as_of=asof, sister_rows=len(w), sister_weight_sum_pct=round(w.sum(), 2), common_tickers=len(common),
        kre_weight_in_common_pct=round(kw[common].sum(), 2), sister_weight_in_common_pct=round(w[common].sum(), 2),
        overlap_pct=round(mins.sum(), 2), source=src))
ov.append(dict(fund="KBWB", sister_file_as_of="UNKNOWN", overlap_pct="UNKNOWN", source="ABSENT: holdings download URL served a generic HTML page; page holdings filled by script"))
ov.append(dict(fund="KBWR", sister_file_as_of="", overlap_pct="not applicable", source="fund renamed FDIQ, index changed 2026-02-23 (issuer notice)"))
ov.append(dict(fund="DPST", sister_file_as_of="UNKNOWN", overlap_pct="UNKNOWN", source="REFUSED: direxion.com HTTP 403 on the fund page; holdings not tried"))
ovd = pd.DataFrame(ov); ovd.to_csv(os.path.join(HERE, "overlap.csv"), index=False)
say("\n== 2. Overlap with KRE by weight (KRE file as of 02-Dec-2026; KRE rows", len(kw), ", weight sum", round(kw.sum(), 2), "%)")
say(ovd.drop(columns=["source"]).to_string(index=False))

# ---------- 3. relative returns ----------
def load(t):
    p = os.path.join(SRC, "yahoo_%s_daily.csv" % t)
    try:
        d = pd.read_csv(p, comment="#", index_col=0, parse_dates=True)
    except pd.errors.EmptyDataError:
        return None  # vendor returned no data (marker file only)
    d = d.loc[:LAST]
    d["tr"] = (d.Close + d.Dividends) / d.Close.shift(1) - 1
    return d
px = {t: load(t) for t in ["KRE", "KBE", "IAT", "KBWB", "KBWR", "QABA", "DPST"]}
cal = px["KRE"].index
assert cal[-1] == LAST, cal[-1]
rr = []
for t, d in px.items():
    row = dict(fund=t)
    for n in (21, 63, 252):
        if d is None: row["tr_%d" % n] = "UNKNOWN"; continue
        start = cal[-n - 1]
        s = d.tr.reindex(cal).loc[cal[-n]:]
        row["start_close_%d" % n] = start.date()
        row["tr_%d" % n] = round(((1 + s).prod() - 1) * 100, 2) if s.notna().all() else "UNKNOWN (gap)"
    rr.append(row)
rrd = pd.DataFrame(rr)
for n in (21, 63, 252):
    base = rrd.loc[rrd.fund == "KRE", "tr_%d" % n].iloc[0]
    rrd["rel_%d" % n] = [round(v - base, 2) if isinstance(v, float) else "UNKNOWN" for v in rrd["tr_%d" % n]]
rrd.to_csv(os.path.join(HERE, "relative_returns.csv"), index=False)
say("\n== 3. Total return (%, Yahoo daily closes plus dividends) over N sessions to the 2026-12-02 close; rel = fund minus KRE, points")
say(rrd[["fund", "tr_21", "rel_21", "tr_63", "rel_63", "tr_252", "rel_252"]].to_string(index=False))
say("   start closes:", rrd.iloc[0][["start_close_21", "start_close_63", "start_close_252"]].to_dict(), "| KBWR: Yahoo returned no data (ticker changed to FDIQ 2026-02-23)")

# ---------- 4. share counts ----------
def nav(p, hdr):
    d = pd.read_excel(p, header=hdr)
    d = d[pd.to_datetime(d.Date, format="%d-%b-%Y", errors="coerce").notna()].copy()
    d["Date"] = pd.to_datetime(d.Date, format="%d-%b-%Y"); return d.set_index("Date")
sh = []
for f, p in (("KRE", os.path.join(COL, "refresh_2026-12-02/source/kre_navhist.xlsx")), ("KBE", os.path.join(SRC, "kbe_navhist.xlsx"))):
    d = nav(p, 3)
    a, b = float(d.loc["2026-11-13", "Shares Outstanding"]), float(d.loc["2026-11-24", "Shares Outstanding"])
    sh.append(dict(fund=f, shares_2026_11_13=int(a), shares_2026_11_24=int(b), change_shares=int(b - a), change_pct=round((b / a - 1) * 100, 2),
                   source="State Street NAV history workbook"))
for f, why in (("IAT", "iShares publishes current shares only (page 10,800,000 as of Dec 02, 2026; holdings file 10,750,000 as of Dec 01, 2026); no dated history found in the files read"),
               ("KBWB", "not in the static Invesco page; no dated history read"), ("KBWR", "not applicable (renamed FDIQ)"),
               ("QABA", "not in the First Trust pages read"), ("DPST", "site REFUSED (HTTP 403)")):
    sh.append(dict(fund=f, change_pct="UNKNOWN", source=why))
shd = pd.DataFrame(sh); shd.to_csv(os.path.join(HERE, "share_counts.csv"), index=False)
say("\n== 4. Shares outstanding, 2026-11-13 to 2026-11-24 (issuer NAV-history workbooks)"); say(shd.to_string(index=False))

# ---------- 5. graded test ----------
ep = pd.read_csv(os.path.join(COL, "episodes/EPISODES.tsv"), sep="\t", comment="#", dtype=str)
ep = ep[ep.High_Date >= "2011-10-24"]
k_, b_ = px["KRE"], px["KBWB"]
def trret(d, a, b):  # total return from close on a to close on b
    s = d.tr.loc[pd.Timestamp(a):pd.Timestamp(b)].iloc[1:]
    return ((1 + s).prod() - 1) * 100
gt, excl = [], []
for e in ep.itertuples():
    if "OPEN" in str(e.Notes) or not str(e.Fwd63_Trig).strip() or e.Fwd63_Trig == "nan":
        excl.append((e.EP, "open episode")); continue
    if pd.Timestamp(e.High_Date) not in b_.index:
        excl.append((e.EP, "no KBWB close on High_Date %s (first KBWB close %s)" % (e.High_Date, b_.index[0].date()))); continue
    g = trret(k_, e.High_Date, e.Trigger_Date) - trret(b_, e.High_Date, e.Trigger_Date)
    gl = trret(k_, e.High_Date, e.Low_Date) - trret(b_, e.High_Date, e.Low_Date)
    gt.append(dict(EP=e.EP, High_Date=e.High_Date, Trigger_Date=e.Trigger_Date, Low_Date=e.Low_Date, Class=e.Class,
                   KRE_tr_high_to_trig=round(trret(k_, e.High_Date, e.Trigger_Date), 2), KBWB_tr_high_to_trig=round(trret(b_, e.High_Date, e.Trigger_Date), 2),
                   gap_trig=round(g, 2), gap_low_hindsight=round(gl, 2), Fwd63_Trig=float(e.Fwd63_Trig)))
gd = pd.DataFrame(gt); gd.to_csv(os.path.join(HERE, "graded_episodes.csv"), index=False)
say("\n== 5. Graded test: KRE minus KBWB total return, High_Date to Trigger_Date; outcome = ledger Fwd63_Trig (KRE, unadjusted close)")
say("excluded:", excl)
def split(col):
    pos, neg, zero = gd[gd[col] > 0], gd[gd[col] < 0], gd[gd[col] == 0]
    mp, mn = pos.Fwd63_Trig.median(), neg.Fwd63_Trig.median()
    diff = mp - mn
    if len(pos) >= 8 and len(neg) >= 8:
        grade = "TESTED, INFORMATIVE" if abs(diff) >= 5 else "TESTED, NO EDGE"
    else:
        grade = "TOO FEW TO SAY"
    return dict(split=col, n_pos=len(pos), n_neg=len(neg), n_zero=len(zero), median_pos=round(mp, 2), median_neg=round(mn, 2),
                diff_pts=round(diff, 2), mean_pos=round(pos.Fwd63_Trig.mean(), 2), mean_neg=round(neg.Fwd63_Trig.mean(), 2),
                share_up_pos=round((pos.Fwd63_Trig > 0).mean() * 100, 1), share_up_neg=round((neg.Fwd63_Trig > 0).mean() * 100, 1), grade=grade)
res = pd.DataFrame([split("gap_trig"), split("gap_low_hindsight")])
res.loc[1, "grade"] = "HINDSIGHT, NOT GRADED (rule would read: %s)" % res.loc[1, "grade"]
# drift reference: all days from 2011-10-24 with 63 sessions ahead, unadjusted close (ledger basis)
c = k_.Close.loc["2011-10-24":]
f63 = (c.shift(-63) / c - 1).dropna() * 100
res["drift_median_all_days"] = round(f63.median(), 2); res["drift_mean_all_days"] = round(f63.mean(), 2); res["drift_n_days"] = len(f63)
res.to_csv(os.path.join(HERE, "graded_test.csv"), index=False)
say(gd.to_string(index=False)); say(res.T.to_string())
# fragility, descriptive (not a second grade): drop each episode once, recompute the trigger split
lo = []
for i in gd.index:
    g2 = gd.drop(i); pp, nn = g2[g2.gap_trig > 0], g2[g2.gap_trig < 0]
    lo.append((len(pp), len(nn), pp.Fwd63_Trig.median() - nn.Fwd63_Trig.median()))
lo = pd.DataFrame(lo, columns=["n_pos", "n_neg", "diff"])
say("drop-one check (descriptive): difference ranges %.2f to %.2f points; dropping any of the %d gap>0 episodes leaves %d, under the 8 minimum"
    % (lo["diff"].min(), lo["diff"].max(), int((gd.gap_trig > 0).sum()), int((gd.gap_trig > 0).sum()) - 1))
say("gap>0 episodes by year:", gd[gd.gap_trig > 0].High_Date.str[:4].value_counts().sort_index().to_dict(),
    "| |gap| under 1 point in", int((gd[gd.gap_trig > 0].gap_trig < 1).sum()), "of them")
say("readings tested: 1 graded (trigger gap, split at 0); 1 hindsight companion, not graded.")
open(os.path.join(HERE, "OUTPUT.txt"), "w").write("\n".join(OUT) + "\n")
