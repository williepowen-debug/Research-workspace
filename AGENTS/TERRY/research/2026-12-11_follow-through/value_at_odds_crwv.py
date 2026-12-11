# Saved 2026-12-11 17:5x EST by TERRY: CRWV row 901 version of value_at_odds.py (memo only, not on the CRWV card). CRWV 40.75 (12/11 close), 46 sessions to 2027-02-19.
# Value of KRE Jan-15-2027 62/58 put spread at stated odds of KRE <= 60.95 on 1/15.
# Method: lognormal terminal price, volatility fixed, drift solved so P(S_T <= 60.95) = p.
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
S0=40.75; K1=40.0; K2=30.0; BE=36.75; T=46/252  # CRWV Feb-19-2027 40/30, 46 sessions 12/14..2/19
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
for sig in (0.60,1.00,1.30):
    print(f"sigma {sig:.2f}: zero-drift p={p_be(0,sig):.3f} value={val(0,sig):.3f}")
for p in (0.30,0.40,0.50,0.60):
    row=[]
    for sig in (0.60,1.00,1.30):
        m=mu_for(p,sig); row.append(val(m,sig))
    m20=mu_for(p,0.60); med=S0*np.exp(m20*T-0.5*0.36*T)
    print(f"p={p:.2f}  value@60%={row[0]:.3f}  @100%={row[1]:.3f}  @130%={row[2]:.3f}  median CRWV 2/19 @60%={med:.2f}")
for v in (3.25,4.00,4.14):
    print(f"debit {v}: odds needed @60%={p_for_value(v,0.60)[0]:.3f} @100%={p_for_value(v,1.00)[0]:.3f} @130%={p_for_value(v,1.30)[0]:.3f}")
