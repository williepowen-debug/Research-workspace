# TERRY 2026-12-15 re-price of the voided KRE card. Adapted from
# research/2026-12-12_kre-order-corrections/fill_and_exit.py (same term logic, one instant per test).
# Changed inputs only: S0 60.24 (12/15 close), 21 sessions to 1/15 (12/16 first), entry window 11 sessions
# to 12/31, time stop session 20 (1/14) about 15:00 ET; vols solved from the 16:03 ET screen mids
# (62P 3.00, 58P 1.27) in session time, r=0. Model sensitivity, NOT odds and NOT a live price.
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq
S0=60.24; D=252; NS=21; NWIN=11; K=13; TSTOP=19*K+10
def put(S,k,v,T):
    T=np.maximum(T,1e-9); d1=(np.log(S/k)+.5*v*v*T)/(v*np.sqrt(T)); return k*ndtr(-(d1-v*np.sqrt(T)))-S*ndtr(-d1)
def iv(k,p): return brentq(lambda v: put(S0,k,v,NS/D)-p,.05,2)
def run(lab,kl,ks,ivl,ivs,sig,cost,rules,N=20000,seed=31,mu=0.):
    rng=np.random.default_rng(seed); dt=1/(D*K)
    S=S0*np.exp(np.cumsum((mu-.5*sig*sig)*dt+sig*np.sqrt(dt)*rng.standard_normal((N,NS*K)),axis=1)).reshape(N,NS,K)
    cl=S[:,:,-1]; prev=np.concatenate([np.full((N,1),S0),cl[:,:-1]],1)[:,:,None]
    T=np.array([[NS-s-(j+1)/K for j in range(K)] for s in range(NS)])/D
    mid=put(S,kl,ivl,T)-put(S,ks,ivs,T); F=mid.reshape(N,-1)
    vc=np.maximum.accumulate(cl>=65,1); vb=np.concatenate([np.zeros((N,1),bool),vc[:,:-1]],1)[:,:,None]
    win=np.zeros((NS,K),bool); win[:NWIN]=True
    for name,lo,hi,cap,harv in rules:
        e=(win&~vb&(S>prev)&(S>=lo)&(S<=hi)&(mid+cost<=cap)).reshape(N,-1)
        ok=e.any(1); P=np.where(ok)[0]
        if len(P)<50: print(f"[{lab}] {name}: fill {ok.mean():.3f}"); continue
        i0=e.argmax(1)[P]; f=F[P]; fill=f[np.arange(len(P)),i0]+cost; ii=np.arange(NS*K)[None]
        live=(ii>i0[:,None])&(ii<=TSTOP); h=live&(f-cost>=harv)
        ref=np.zeros_like(h)
        for s in range(1,NS): ref[:,s*K]=(cl[P][:,s-1]>=65)&(s*K-1>i0)
        ref&=live; B=10**6
        ih=np.where(h.any(1),h.argmax(1),B); ir=np.where(ref.any(1),ref.argmax(1),B); r=np.arange(len(P))
        t=np.where(ih<=ir,np.minimum(ih,TSTOP),np.minimum(ir,TSTOP)); sale=np.maximum(f[r,t]-cost,0)
        pl=100*(sale-fill); hv=(ih<B)&(ih<=ir)
        print(f"[{lab}] {name}: fill {ok.mean():.2f}, day-one {e[:,:K].any(1).mean():.2f} | avg fill ${fill.mean():.2f} at KRE ${S.reshape(N,-1)[P,i0].mean():.2f} | harvest {hv.mean():.2f} | lose>half {np.mean(pl<-50*fill):.2f} | avg P/L ${pl.mean():.0f}")
if __name__=="__main__":
    v62,v60,v58,v56=iv(62,3.00),iv(60,1.96),iv(58,1.27),iv(56,.765)
    print("vols 62/60/58/56:",[round(100*x,1) for x in(v62,v60,v58,v56)])
    for kl,ks,a,b in((62,58,v62,v58),(60,56,v60,v56)):
        g=np.linspace(57,66,9001)
        for nm,T in(("12/16 mid-session",20.5),("12/31 close",10)):
            m=put(g,kl,a,T/D)-put(g,ks,b,T/D)
            print(f"{kl}/{ks} {nm}: mid $1.45 at KRE {g[m<=1.45].min():.2f}, $1.35 at {g[m<=1.35].min():.2f}, $1.05 at {g[m<=1.05].min():.2f}; mid $2.60 (bid 2.50) at {g[m>=2.60].max() if (m>=2.6).any() else float('nan'):.2f}")
    for lab,sig,c in(("KRE moves 20%",.20,.10),("22% (last 20 sessions)",.221,.10),("22%, cost .05",.221,.05),("30% (options' own)",.30,.10),("30%, cost .05",.30,.05)):
        run(lab,62,58,v62,v58,sig,c,[("order 1 (<=1.05, 61-64.50)",61,64.5,1.05,2.5),("order 2 (<=1.45, 60-61.99)",60,61.99,1.45,2.5),("order 2 wide (<=1.45, 60-64.50)",60,64.5,1.45,2.5)])
        run(lab,60,56,v60,v56,sig,c,[("60/56 alt (<=1.00, 60-64.50)",60,64.5,1.00,2.0)])
