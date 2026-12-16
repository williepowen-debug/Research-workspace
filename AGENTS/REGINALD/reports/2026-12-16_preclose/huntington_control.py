# Huntington preferreds against a peer control, 11/27 base and 12/14 base; dividends with ex-date inside (base,end] added back
import yfinance as yf,sys,datetime as dt,numpy as np
now=dt.datetime.now(); end=(now.date()+dt.timedelta(days=1)).isoformat()
print("pulled",now.strftime("%Y-%m-%d %H:%M:%S"),"ET")
HB=["HBANL","HBANM","HBANP"]
PE=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","CFG-PH","KEY-PI","KEY-PJ","KEY-PK","KEY-PL","TFC-PR","TFC-PO","RF-PE","RF-PC","RF-PF","FITBI","FITBO","FITBP","MTB-PJ","MTB-PK","USB-PP","USB-PR","USB-PS","WFC-PZ","WFC-PY","BAC-PQ","BAC-PP","JPM-PM","JPM-PL","PFF","HBAN","KRE","^TNX"]
# issuer-declared, ex 2026-12-15, not posted by Yahoo at 16:15 ET (sources in grade_settled.py); used only if Yahoo shows none
MAN={"WAL-PA":0.5225,"VLYPO":0.500132,"VLYPP":0.517321}
H={}
for t in HB+PE:
    try:
        h=yf.Ticker(t).history(start="2026-11-24",end=end,auto_adjust=False); h.index=[x.strftime("%Y-%m-%d") for x in h.index]; H[t]=h
        if t in MAN and "2026-12-15" in h.index and not float(h.loc["2026-12-15","Dividends"]): h.loc["2026-12-15","Dividends"]=MAN[t]
    except Exception as e: print(t,"ERR",e)
E=sys.argv[1]
for base in ("2026-11-27","2026-12-10","2026-12-11","2026-12-14"):
    print("base",base); R={}
    for t in HB+PE:
        h=H.get(t)
        if h is None or base not in h.index or E not in h.index: continue
        d=sum(float(v) for k,v in h.Dividends.items() if base<k<=E); c0,c1=h.Close[base],h.Close[E]
        R[t]=((c1+d)/c0-1)*100
        print(f"  {t:7s}{c0:9.3f}{c1:9.3f} div {d:.3f} {R[t]:+6.2f}% px {((c1/c0)-1)*100:+6.2f}% vol {int(h.Volume[E])}")
    p=[R[t] for t in PE if t in R and t not in("PFF","HBAN","KRE","^TNX")]
    print("  control median %.2f mean %.2f n %d; share at or below -3%%: %d"%(np.median(p),np.mean(p),len(p),sum(x<=-3 for x in p)))

    allr=sorted((R[t],t) for t in R if t not in("PFF","HBAN","KRE","^TNX"))
    print("  six worst of %d issues:"%len(allr),[(t,round(x,2)) for x,t in allr[:6]])
