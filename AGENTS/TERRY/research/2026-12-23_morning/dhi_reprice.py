"""DHI Feb-19-2027 put-spread re-price. Vendor (Yahoo) quotes, no broker. Values are MODEL estimates
(Black-Scholes legs / lognormal finish, r=4%, no dividend), quotes are vendor screen marks."""
import math,datetime as dt,yfinance as yf
N=lambda x:.5*(1+math.erf(x/2**.5))
now=dt.datetime.now().astimezone();T=(dt.date(2027,2,19)-now.date()).days/365
k=yf.Ticker('DHI')
print('run',now.isoformat(timespec='seconds'),'T days',round(T*365))
for t in('DHI','KBH','LEN','PHM','XHB','SPY','^TNX','IWM'):
    d=yf.Ticker(t).history(period='10d');m=yf.Ticker(t).history(period='1d',interval='5m')
    c=d.Close.iloc[-2];p=m.Close.iloc[-1]
    def at(h,mi):
        s=m[(m.index.hour*60+m.index.minute)<h*60+mi];return s.Close.iloc[-1] if len(s) else float('nan')
    print(f"{t:5} prior {d.index[-2].date()} {c:.2f} | open {m.Open.iloc[0]:.2f} | 09:55 bar {at(10,0):.2f} | 10:10 {at(10,15):.2f} | last {m.index[-1]:%H:%M} {p:.2f} ({(p/c-1)*100:+.2f}%) | day hi {m.High.max():.2f} lo {m.Low.min():.2f}")
h=k.history(period='1y').Close;r=h.pct_change().dropna()
print('rv21 to prior close %.1f%%'%(r.iloc[-22:-1].std()*252**.5*100))
S=k.history(period='1d',interval='1m').Close.iloc[-1]
P=k.option_chain('2027-02-19').puts.set_index('strike')
q={}
for K in(105,110,115,120,125,130):
    if K in P.index:
        x=P.loc[K];q[K]=(x.bid,x.ask,(x.bid+x.ask)/2);print(f'{K}P bid {x.bid:.2f} ask {x.ask:.2f} mid {q[K][2]:.3f} OI {x.openInterest} vol {x.volume} last trade {x.lastTradeDate}')
def bs(S,K,v,r=.04):
    d=(math.log(S/K)+(r+v*v/2)*T)/(v*T**.5);return K*math.exp(-r*T)*N(v*T**.5-d)-S*N(-d)
def iv(S,K,px):
    a,b=.05,2
    for _ in range(60):
        m=(a+b)/2
        if bs(S,K,m)<px:a=m
        else:b=m
    return m
V={K:iv(S,K,q[K][2]) for K in q};print('spot',round(S,2),'mid IV',{K:round(v,3) for K,v in V.items()})
def cdf(K,v,mu=0,r=.04):return N((math.log(K/S)-mu-(r-v*v/2)*T)/(v*T**.5))
for a,b in((125,110),(125,115),(120,110),(130,115)):
    nat=q[a][1]-q[b][0];mid=q[a][2]-q[b][2];print(f'{a}/{b} natural {nat:.2f} mid {mid:.2f} | P(<= {a-nat:.2f}) {cdf(a-nat,V[a]):.3f}')
v=(V[125]+V[120])/2
for deb in(3.75,q[125][1]-q[110][0]):
    be=125-deb;print(f'debit {deb:.2f}: BE {be:.2f} ({(be/S-1)*100:+.1f}%), option-implied P(close<=BE 2/19) {cdf(be,v):.3f}, P(<=110) {cdf(110,V[110]):.3f}, max loss ${deb*100+1.30:.2f}, max gain ${(15-deb)*100-1.30:.2f}')
def val(mu,v,n=4000):
    s=0
    for i in range(n):
        z=-6+12*(i+.5)/n;x=S*math.exp(mu+(.04-v*v/2)*T+v*T**.5*z);s+=math.exp(-z*z/2)/(2*math.pi)**.5*12/n*(max(125-x,0)-max(110-x,0))
    return s*math.exp(-.04*T)
print('spread expected value, $/contract, by average-outcome shift and vol')
for vv in(.34,.40):print(vv,{f'{int(m*100)}%':round(val(m,vv)*100) for m in(0,-.01,-.02,-.03,-.04)}, 'P(<=121.25)',{f'{int(m*100)}%':round(cdf(121.25,vv,m),3) for m in(0,-.01,-.02,-.03,-.04)})
for s2 in (128,130,132,134,136):print('model spread (mid IVs) at DHI',s2,round(bs(s2,125,V[125])-bs(s2,110,V[110]),2))
