import math,yfinance as yf
N=lambda x:.5*(1+math.erf(x/2**.5));T=59/365
def p(S,K,v,r=.04):return N(-(math.log(S/K)+(r-v*v/2)*T)/(v*T**.5))
def put(S,K,T,v,r=.04):
    d=(math.log(S/K)+(r+v*v/2)*T)/(v*T**.5);return K*math.exp(-r*T)*N(v*T**.5-d)-S*N(-d)
for S in(129.98,132.49):
    for a,b in((125,110),(130,115),(125,115)):
        va,vb={125:.396,130:.385}[a],{110:.428,115:.412}[b]
        c=put(S,a,T,va)-put(S,b,T,vb);print(S,f'{a}/{b} model {c:.2f}',end=' ')
        for deb in(3.75,4.45):print(f'BE {a-deb:.2f} P {p(S,a-deb,.40):.2f}',end=' ')
        print(f'P<={b} {p(S,b,.42):.2f}')
k=yf.Ticker('DHI');h=k.history(period='6y');r=h.Close.pct_change()*100
e=k.get_earnings_dates(limit=20);out=[]
for t in e.index:
    d=t.tz_localize(None).normalize();ix=[i for i,x in enumerate(h.index) if x.tz_localize(None).normalize()==d]
    if ix:out.append((str(d.date()),round(r.iloc[ix[0]],1)))
print('DHI report-day moves (premarket reporter)',out)
print('rv21 %.0f%%'%(h.Close.pct_change().tail(21).std()*252**.5*100))
