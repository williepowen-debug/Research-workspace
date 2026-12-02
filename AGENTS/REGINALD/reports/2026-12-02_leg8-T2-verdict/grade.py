import json, sys, statistics as st
d = json.load(open(sys.argv[1]))
B = ["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
days = ["2026-11-27","2026-11-30","2026-12-01","2026-12-02"]
print("pulled", d["pulled"])
px, tr = [], []
for t in B:
    r = d["rows"][t]
    c = [r[k]["close"] if k in r else None for k in days]
    divs = sum(r[k]["div"] for k in days[1:] if k in r)
    exd = [(k, r[k]["div"]) for k in days[1:] if k in r and r[k]["div"]]
    p = (c[3]/c[0]-1)*100; q = ((c[3]+divs)/c[0]-1)*100
    vols = [r[k]["vol"] for k in days[1:] if k in r]
    px.append(p); tr.append(q)
    print(f"{t:7s} {c} price {p:+.2f}% withdiv {q:+.2f}% ex {exd} vols {vols}")
print(f"BASKET mean price {st.mean(px):+.3f}% median {st.median(px):+.3f}% | with ex-div mean {st.mean(tr):+.3f}% median {st.median(tr):+.3f}%")
print("worst", min(zip(px,B)), "best", max(zip(px,B)))
# daily path of basket mean (price)
for i in range(1,4):
    m = st.mean([(d["rows"][t][days[i]]["close"]/d["rows"][t][days[0]]["close"]-1)*100 for t in B])
    print("cum to", days[i], f"{m:+.3f}%")
for t in ["KRE","SPY","IWM","KBWB","PFF","HYG","WAL","OZK","FLG","SBCF","VLY","EGBN","BKU","AMTB","ZION","MTB","FCNCA","^VIX","^TNX"]:
    r = d["rows"][t]; c=[r[k]["close"] for k in days]
    print(f"{t:6s} {c} 3sess {(c[3]/c[0]-1)*100:+.2f}% day3 {(c[3]/c[2]-1)*100:+.2f}%")
