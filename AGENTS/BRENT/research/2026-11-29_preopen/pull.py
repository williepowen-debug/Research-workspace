# 11/29 night pre-open capture (session brent-preopen-2026-11-29, PROME prome-54 on Will's 21:13 ET word).
# Same vendor method as research/2026-11-27_ras-tanura/pull.py: yfinance one-minute (5d) + daily (15d) bars, raw saved per symbol.
import json, sys, datetime, yfinance as yf
OUT='AGENTS/BRENT/research/2026-11-29_preopen/'
TAG=sys.argv[1] if len(sys.argv)>1 else 'p1'
syms=['BZF27.NYM','BZG27.NYM','BZH27.NYM','BZJ27.NYM','CLF27.NYM','CLG27.NYM','CLH27.NYM','HOF27.NYM','HOG27.NYM','RBF27.NYM','BZ=F','CL=F','USO']
print('CAPTURE',TAG,datetime.datetime.now().astimezone().isoformat())
for s in syms:
    try:
        t=yf.Ticker(s)
        h=t.history(period='5d',interval='1m',prepost=True)
        rows=[dict(label=i.tz_convert('America/New_York').isoformat(),close=float(r.Close),volume=int(r.Volume)) for i,r in h.iterrows()]
        d=t.history(period='15d',interval='1d')
        daily=[dict(date=str(i.date()),close=float(r.Close),volume=int(r.Volume)) for i,r in d.iterrows()]
        try: exp=t.info.get('expireDate')
        except Exception: exp=None
    except Exception as e:
        print(s,'ERR',e); rows=[]; daily=[]; exp=None
    json.dump(dict(m1=rows,daily=daily,expireDate=exp),open(OUT+f'raw/{TAG}_{s}.json','w'))
    lastv=[r for r in rows if r['volume']>0]
    print('LAST',s,lastv[-1] if lastv else None,'EXP',exp,'DAILY',[(x['date'],round(x['close'],2)) for x in daily[-5:]])
