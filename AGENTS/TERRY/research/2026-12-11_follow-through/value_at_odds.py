# Saved 2026-12-11 17:4x EST by TERRY for the row 900 value-at-odds addendum (card § 8c). Inputs: KRE 62.54 (12/11 close), 23 sessions to 2027-01-15. Output beside it.
# Value of KRE Jan-15-2027 62/58 put spread at stated odds of KRE <= 60.95 on 1/15.
# Method: lognormal terminal price, volatility fixed, drift solved so P(S_T <= 60.95) = p.
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
S0=62.54; K1=62.0; K2=58.0; BE=60.95; T=23/252  # 23 sessions 12/14..1/15
z=np.linspace(-8,8,200001); w=norm.pdf(z); dz=z[1]-z[0]
def val(mu,sig):
    ST=S0*np.exp(mu*T - 0.5*sig**2*T + sig*np.sqrt(T)*z)
    pay=np.clip(K1-ST,0,K1-K2)
    return float((pay*w).sum()*dz)
def p_be(mu,sig):
    return float(norm.cdf((np.log(BE/S0)-(mu*T-0.5*sig**2*T))/(sig*np.sqrt(T))))
def mu_for(p,sig): return brentq(lambda m: p_be(m,sig)-p,-20,20)
def p_for_value(v,sig):
    m=brentq(lambda m: val(m,sig)-v,-20,20); return p_be(m,sig), m
for sig in (0.20,0.30,0.37):
    print(f"sigma {sig:.2f}: zero-drift p={p_be(0,sig):.3f} value={val(0,sig):.3f}")
for p in (0.25,0.30,0.33,0.40,0.45,0.50,0.60):
    row=[]
    for sig in (0.20,0.30,0.37):
        m=mu_for(p,sig); row.append(val(m,sig))
    m20=mu_for(p,0.20); med=S0*np.exp(m20*T-0.5*0.04*T)
    print(f"p={p:.2f}  value@20%={row[0]:.3f}  @30%={row[1]:.3f}  @37%={row[2]:.3f}  median KRE 1/15 @20%={med:.2f}")
for v in (1.05,1.31,1.71):
    print(f"debit {v}: odds needed @20%={p_for_value(v,0.20)[0]:.3f} @30%={p_for_value(v,0.30)[0]:.3f} @37%={p_for_value(v,0.37)[0]:.3f}")
# KREW consistency: P(any daily close < 60 within 13 sessions to 12/31), zero drift, 20% vol, and the drift that gives 30%
rng=np.random.default_rng(7); N=400000
def touch(mu,sig,n=13,lvl=60.0):
    dt=1/252; Z=rng.standard_normal((N,n))
    paths=S0*np.exp(np.cumsum((mu-0.5*sig**2)*dt+sig*np.sqrt(dt)*Z,axis=1))
    return (paths.min(axis=1)<lvl).mean()
print("touch<60 by 12/31, zero drift 20%:",round(touch(0,0.2),3))
mk=brentq(lambda m: touch(m,0.2)-0.30,-3,3,xtol=1e-3); print("drift for KREW 30%:",round(mk,3),"-> p(<=60.95 on 1/15)",round(p_be(mk,0.2),3),"value",round(val(mk,0.2),3))
mr=brentq(lambda m: touch(m,0.2)-0.25,-3,3,xtol=1e-3); print("drift for REGINALD 25%:",round(mr,3),"-> p",round(p_be(mr,0.2),3),"value",round(val(mr,0.2),3))
print("---extra")
for p in (0.276,0.355):
    print(p, [round(val(mu_for(p,s),s),3) for s in (0.20,0.30,0.37)])
