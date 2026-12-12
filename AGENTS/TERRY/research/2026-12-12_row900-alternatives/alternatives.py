# Saved 2026-12-12 by TERRY (session for PROME prome-ce6) for WILL_QUEUE row 900 alternatives memo.
# Inputs: KRE 62.54 (12/11 regular-session close, Yahoo); option marks = vendor screen read 12/12 ~14:30 EST,
# i.e. the 12/11 after-close screen (no quote timestamp; screening marks, durable finding 5b).
# Method = card 8c: lognormal KRE, fixed vol, zero drift unless stated; KREW-consistent drift -0.016/yr at 20% vol
# (value_at_odds_OUTPUT.txt). Black-Scholes, r=0, no dividends (small effect over 23 sessions).
import numpy as np
from scipy.stats import norm
S0=62.54; D=252
def bs_put(S,K,T,s):
    if T<=0: return max(K-S,0.0)
    d1=(np.log(S/K)+0.5*s*s*T)/(s*np.sqrt(T)); d2=d1-s*np.sqrt(T)
    return K*norm.cdf(-d2)-S*norm.cdf(-d1)
def bs_call(S,K,T,s): return bs_put(S,K,T,s)+S-K
z=np.linspace(-8,8,100001); w=norm.pdf(z); dz=z[1]-z[0]
def ST(S,n,sig,mu=0.0): T=n/D; return S*np.exp(mu*T-0.5*sig*sig*T+sig*np.sqrt(T)*z)
def E(f): return float((f*w).sum()*dz)
def P(mask): return float((mask*w).sum()*dz)
VIEWS=[("zero drift 20% (KRE's own recent movement)",0.20,0.0),("KREW-consistent 20% (30% under $60 by 12/31)",0.20,-0.016),("options' own pricing, zero drift 37%",0.37,0.0)]
n=23
def report(name,payoff,cost,good):
    print(f"\n== {name}  cost/credit basis={cost}")
    for lab,sig,mu in VIEWS:
        s=ST(S0,n,sig,mu); pay=payoff(s)
        print(f"  {lab}: fair value={E(pay):.3f}  P(win: {good})={P(eval(good)):.3f}")
# A. card 62/58 put debit
report("A card Jan15 62/58P debit (pay at expiry)",lambda s:np.clip(62-s,0,4),"cap 1.05; mid 1.31; worst 1.71","s<=60.95")
# B2. bear call spread 65/68: seller owes clip(s-65,0,3); fair = credit needed for zero EV
report("B2 Jan15 65/68 call spread (seller's liability)",lambda s:np.clip(s-65,0,3),"credit mid 0.77, worst 0.35","s<=65.70")
report("B2' Jan15 68/65P debit (parity sibling)",lambda s:np.clip(68-s,0,3),"mid 1.95, worst 2.75","s<=66.05")
# B5. ITM 65/61 put debit
report("B5 Jan15 65/61P debit",lambda s:np.clip(65-s,0,4),"mid 1.98, worst 2.48","s<=63.02")
# screen BS check of mids
T=23/D
print("\nBS at screen IVs, KRE 62.54: 62/58P",round(bs_put(S0,62,T,.3958)-bs_put(S0,58,T,.4351),3),
      " 65/61P",round(bs_put(S0,65,T,.3623)-bs_put(S0,61,T,.3904),3)," 65/68C",round(bs_call(S0,65,T,.3230)-bs_call(S0,68,T,.3169),3))
# B1 breakdown: after a close under 61.99, KRE ~61.50, ~20 sessions left
for Sb in (61.50,60.75):
    Tb=20/D
    for dv in (0.0,0.04):
        m=bs_put(Sb,62,Tb,.3958+dv)-bs_put(Sb,58,Tb,.4351+dv)
        print(f"B1 62/58P at KRE {Sb} 20 sessions left, screen IV +{dv:.2f}: mid {m:.3f}")
    for lab,sig,mu in VIEWS:
        s=ST(Sb,20,sig,mu); print(f"   fair from {Sb} [{lab}]: {E(np.clip(62-s,0,4)):.3f}  P(<=BE at cap 1.45 -> 60.55)={P(s<=60.55):.3f}")
# B3 evidence: Mar19 60/55 at KRE 60 on 12/18 (61 sessions), IV screen +5
for Se in (62.54,60.0):
    for dv in (0.0,0.05):
        Te=(64 if Se==62.54 else 61)/D
        print(f"B3 Mar19 60/55P at KRE {Se}, IV +{dv:.2f}: {bs_put(Se,60,Te,.3767+dv)-bs_put(Se,55,Te,.3879+dv):.3f}")
# B4 held lines (card header): Dec18 60P x5, Dec31 65P x2, RH Mar19 60P x1, Jan15 25P x1
for K in (60.0,58.0):
    d18=5*100*max(60-K,0); d31=2*100*max(65-K,0); m19=100*bs_put(K,60,(79-12)/D,.3767); j25=0
    print(f"B4 KRE {K}: Dec18 60Px5 at expiry ${d18:.0f}; Dec31 65Px2 at expiry ${d31:.0f}; Mar19 60P valued 12/31 (IV 37.7%) ${m19:.0f}; Jan15 25P ~$0 -> total ${d18+d31+m19:.0f}")
    print(f"   card spread x1 at 1/15 expiry: value ${100*min(max(62-K,0),4):.0f}, P/L vs 1.05 cap ${100*min(max(62-K,0),4)-105:.0f}")
# fill-odds sim for card order and breakdown order (closes only; subjective model)
rng=np.random.default_rng(12); N=200000; nd=13; dt=1/D
for lab,sig,mu in VIEWS[:2]:
    Z=rng.standard_normal((N,nd)); paths=S0*np.exp(np.cumsum((mu-0.5*sig*sig)*dt+sig*np.sqrt(dt)*Z,axis=1))
    prev=np.concatenate([np.full((N,1),S0),paths[:,:-1]],axis=1); green=paths>prev
    for ivd in (0.0,-0.04):
        for cap in (1.05,1.25):
            # spread mid at each close, IV shifted on green days by ivd; execution cost +0.10 over mid; intraday high ~ close*1.006
            Tleft=(23-np.arange(1,nd+1))/D
            hi=paths*1.006
            mid=np.vectorize(lambda S,t:bs_put(S,62,t,.3958+ivd)-bs_put(S,58,t,.4351+ivd))(hi[:2000],np.broadcast_to(Tleft,(2000,nd)))
            ok=(green[:2000])&(mid+0.10<=cap)&(paths[:2000]>=61)&(paths[:2000]<=64.5)
            print(f"FILL card order [{lab}] greenIVshift {ivd:+.2f} cap {cap}: P(fill by 12/31)={ok.any(axis=1).mean():.3f}")
    brk=(paths<61.99).any(axis=1).mean()
    print(f"P(a close under 61.99 by 12/31) [{lab}] = {brk:.3f};  P(a close under 60 by 12/31) = {(paths<60).any(axis=1).mean():.3f}")
# --- appended: B3 fair value at movement-based vol, and B1 breakdown-order fill model
print("\n--- appended")
for lab,sig,mu in VIEWS:
    s=ST(60.0,61,sig,mu); print(f"B3 Mar19 60/55P from KRE 60 on 12/18 [{lab}]: fair {E(np.clip(60-s,0,5)):.3f}  P(<=57.80)={P(s<=57.80):.3f}")
rng=np.random.default_rng(13); N=4000; nd=13; dt=1/D
for lab,sig,mu in VIEWS[:2]:
    Z=rng.standard_normal((N,nd)); paths=S0*np.exp(np.cumsum((mu-0.5*sig*sig)*dt+sig*np.sqrt(dt)*Z,axis=1))
    prev=np.concatenate([np.full((N,1),S0),paths[:,:-1]],axis=1); green=paths>prev
    broke=np.maximum.accumulate(paths<61.99,axis=1); broke_before=np.concatenate([np.zeros((N,1),bool),broke[:,:-1]],axis=1)
    Tleft=(23-np.arange(1,nd+1))/D; hi=paths*1.006
    for cap in (1.45,1.60):
        mid=np.vectorize(lambda S,t:bs_put(S,62,t,.3958)-bs_put(S,58,t,.4351))(hi,np.broadcast_to(Tleft,(N,nd)))
        ok=broke_before&green&(mid+0.10<=cap)&(paths>=60)&(paths<61.99*1.01)
        print(f"FILL breakdown order [{lab}] cap {cap}: P(fill by 12/31)={ok.any(axis=1).mean():.3f}")
# --- appended 2: same paths, card order vs higher cap vs card + breakdown order (union), screen IVs, zero drift 20%
print("\n--- appended 2 (same paths)")
rng=np.random.default_rng(21); N=4000; nd=13
for lab,sig,mu in VIEWS[:2]:
    Z=rng.standard_normal((N,nd)); paths=S0*np.exp(np.cumsum((mu-0.5*sig*sig)*dt+sig*np.sqrt(dt)*Z,axis=1))
    prev=np.concatenate([np.full((N,1),S0),paths[:,:-1]],axis=1); green=paths>prev
    broke=np.maximum.accumulate(paths<61.99,axis=1); bb=np.concatenate([np.zeros((N,1),bool),broke[:,:-1]],axis=1)
    Tleft=(23-np.arange(1,nd+1))/D; hi=paths*1.006
    mid=np.vectorize(lambda S,t:bs_put(S,62,t,.3958)-bs_put(S,58,t,.4351))(hi,np.broadcast_to(Tleft,(N,nd)))
    card=(green&(mid+0.10<=1.05)&(paths>=61)&(paths<=64.5)).any(axis=1)
    card125=(green&(mid+0.10<=1.25)&(paths>=61)&(paths<=64.5)).any(axis=1)
    brk=(bb&green&(mid+0.10<=1.45)&(paths>=60)&(paths<61.99*1.01)).any(axis=1)
    straight=(paths.min(axis=1)<60)&~card&~brk
    print(f"[{lab}] card 1.05: {card.mean():.3f} | card 1.25: {card125.mean():.3f} | breakdown 1.45: {brk.mean():.3f} | card OR breakdown: {(card|brk).mean():.3f} | both: {(card&brk).mean():.3f} | KRE under 60 with neither filled: {straight.mean():.3f} | under 60 with card125 unfilled: {((paths.min(axis=1)<60)&~card125).mean():.3f}")
