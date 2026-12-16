import math, datetime as dt
from statistics import NormalDist
N=NormalDist().cdf
S0=125.2; r=0.041; today=dt.date(2026,12,16)
def T(d): return (d-today).days/365.0
def bsput(S,K,t,v):
    if t<=0: return max(K-S,0)
    d1=(math.log(S/K)+(r+v*v/2)*t)/(v*math.sqrt(t)); d2=d1-v*math.sqrt(t)
    return K*math.exp(-r*t)*N(-d2)-S*N(-d1)
def pbelow(K,t,v,S=S0):
    d2=(math.log(S/K)+(r-v*v/2)*t)/(v*math.sqrt(t)); return N(-d2)
jun=dt.date(2027,6,17); sep=dt.date(2027,9,17); feb=dt.date(2027,2,19)
ivs={("jun",125):.2761,("jun",120):.3035,("jun",115):.3063,("jun",110):.328,("jun",105):.3435,
     ("sep",125):.2721,("sep",120):.2819,("sep",115):.2942,("sep",110):.3021,("sep",105):.3095,
     ("feb",125):.2821,("feb",120):.3032,("feb",115):.3164,("feb",110):.3377}
exp={"jun":jun,"sep":sep,"feb":feb}
# structures: (name, expiry, long K, short K or None, natural debit, mid debit)
S=[("Jun 125/110 PS","jun",125,110,9.70-4.15,9.52-4.55),
   ("Jun 120/105 PS","jun",120,105,8.15-2.89,7.72-3.37),
   ("Jun 125/115 PS","jun",125,115,9.70-5.50,9.52-5.80),
   ("Jun 120/110 PS","jun",120,110,8.15-4.15,7.72-4.55),
   ("Jun 110 P","jun",110,None,4.95,4.55),
   ("Sep 120/110 PS","sep",120,110,9.55-5.65,9.28-5.90),
   ("Sep 120/105 PS","sep",120,105,9.55-4.35,9.28-4.55),
   ("Feb 120/110 PS","feb",120,110,4.05-1.44,3.92-1.56),
   ("Feb 115 P","feb",115,None,2.59,2.51)]
# TERRY's real-world mixture for DIS at expiry:
# Jun: P(parks or sports guide cut / damage visible by the May report)=0.12 -> median -15%, sd 14%; else median +1%, sd ann 25%
def mix(t,pcut,cutmed,cutsd):
    import random
    random.seed(7); out=[]
    for i in range(200000):
        if random.random()<pcut:
            x=math.log(1+cutmed)+random.gauss(0,cutsd)
        else:
            x=math.log(1.01)*t/0.5+random.gauss(0,0.25*math.sqrt(t))
        out.append(S0*math.exp(x))
    return out
sims={"jun":mix(T(jun),0.12,-0.15,0.12),"sep":mix(T(sep),0.17,-0.15,0.12),"feb":mix(T(feb),0.04,-0.10,0.10)}
print(f"spot {S0}  r {r}")
for name,e,K1,K2,nat,mid in S:
    t=T(exp[e]); be=K1-nat
    v=ivs[(e,K1)]
    pbe_rn=pbelow(be,t,v)
    pay=lambda x:(max(K1-x,0)-(max(K2-x,0) if K2 else 0))
    sim=sims[e]; ev=sum(pay(x) for x in sim)/len(sim); pw=sum(1 for x in sim if pay(x)>nat)/len(sim)
    maxg=(K1-K2-nat) if K2 else None
    print(f"{name:16s} T={t:.3f} nat ${nat*100:.0f} mid ${mid*100:.0f} BE {be:.2f} ({100*(be/S0-1):+.1f}%) maxgain {'' if maxg is None else f'${maxg*100:.0f}'} | RN P(<BE) {pbe_rn:.2f} | TERRY P(profit) {pw:.2f} EV payoff ${ev*100:.0f} vs cost ${nat*100:.0f} -> EV/fill ${100*(ev-nat):+.0f}")
# decay: value of Jun 120/110 and 125/115 spread on given dates, DIS flat at 125.2 and at -5%, constant IV
for name,e,K1,K2 in [("Jun 120/110","jun",120,110),("Jun 125/115","jun",125,115),("Sep 120/110","sep",120,110)]:
    for d in [dt.date(2026,12,28),dt.date(2027,2,2),dt.date(2027,5,12)]:
        t=(exp[e]-d).days/365
        row=[]
        for sp in (S0,S0*0.95,S0*1.05):
            row.append(bsput(sp,K1,t,ivs[(e,K1)])-bsput(sp,K2,t,ivs[(e,K2)]))
        print(f"{name} on {d}: flat {row[0]:.2f}  -5% {row[1]:.2f}  +5% {row[2]:.2f}")
# model-check today
for name,e,K1,K2 in [("Jun 120/110","jun",120,110),("Jun 125/115","jun",125,115)]:
    t=T(exp[e]); print(name,"BS today",round(bsput(S0,K1,t,ivs[(e,K1)])-bsput(S0,K2,t,ivs[(e,K2)]),2))
