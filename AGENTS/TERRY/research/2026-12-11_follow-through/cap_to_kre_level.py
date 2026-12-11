# Saved 2026-12-11 17:4x EST by TERRY (card § 8c, fill-level caveat). IVs from the 12/11 after-close vendor screen (62P 39.01%, 58P 42.92%).
# KRE level at which the 62/58 spread's screen mid equals a cap, Monday 12/14 close-ish, at the 12/11 screen IVs (62P 39.0%, 58P 42.9%)
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
r=0.045
def put(S,K,s,T): 
    d1=(np.log(S/K)+(r+0.5*s*s)*T)/(s*np.sqrt(T)); d2=d1-s*np.sqrt(T)
    return K*np.exp(-r*T)*norm.cdf(-d2)-S*norm.cdf(-d1)
T=22/252
def mid(S): return put(S,62,0.390,T)-put(S,58,0.429,T)
print("mid at 62.54:",round(mid(62.54),3),"at 63.00:",round(mid(63.0),3))
for cap in (1.05,1.25,1.40,1.60):
    print(cap, round(brentq(lambda S: mid(S)-cap,55,75),2))
print("---")
for a,b in ((0.39,0.429),(0.37,0.37),(0.35,0.39),(0.33,0.36)):
    f=lambda S: put(S,62,a,T)-put(S,58,b,T)
    print(a,b,"mid@63:",round(f(63.0),3),"S for 1.05:",round(brentq(lambda S: f(S)-1.05,55,75),2))
