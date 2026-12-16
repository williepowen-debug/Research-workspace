#!/usr/bin/env python3
"""Arithmetic behind NOTE.md (2026-12-16 pre-close drain). Inputs are typed from the screens named in NOTE.md.
Black-Scholes values and scenario weights are a yardstick, not a forecast."""
from math import log, sqrt, exp, erf
N=lambda x:0.5*(1+erf(x/sqrt(2)))
def bs(S,K,T,v,cp,r=0.04,q=0.0):
    if T<=0: return max(0,(S-K) if cp=='c' else (K-S))
    d1=(log(S/K)+(r-q+v*v/2)*T)/(v*sqrt(T)); d2=d1-v*sqrt(T)
    c=S*exp(-q*T)*N(d1)-K*exp(-r*T)*N(d2)
    return c if cp=='c' else c-S*exp(-q*T)+K*exp(-r*T)
def p_below(S,K,T,v,r=0.04,q=0.0): return N((log(K/S)-(r-q-v*v/2)*T)/(v*sqrt(T)))

print("== FXY (spot 56.47, 14:26 ET) : yen operation, SAM unscored odds")
op=0.10+0.83*0.20+0.07*0.65
print(f"P(operation by about 2 weeks after the decision) = .10+.83*.20+.07*.65 = {op:.3f}")
S=56.47
for mv in (0.0239,0.0258,0.035):   # 4/30 and 7/30 close-to-close FXY moves; 3.5% = the 5.2-5.8 yen first-day range
    S1=S*(1+mv); print(f" op-day move {mv:+.2%} -> FXY {S1:.2f}")
    for K,ask in ((57,0.50),(58,0.20)):
        for days,v in ((21,0.11),):
            val=bs(S1,K,days/365,v,'c')
            rest=bs(S*0.997,K,14/365,0.07,'c')
            ev=op*val+(1-op)*rest
            be=(ask-rest)/(val-rest)
            print(f"   {K}C ask {ask:.2f}: worth {val:.2f} on the day, {rest:.2f} otherwise; EV {ev:.2f} (net {ev-ask:+.2f}); breakeven odds {be:.0%}")
val57,val59=(bs(S*1.0248,k,21/365,0.11,'c') for k in (57,59))
print(f"   57/59C natural {0.50-0.05:.2f}: op-day value {val57-val59:.2f}")

print("\n== HYG (spot 76.01, 14:26 ET)")
q=0.0585
for name,Klo,deb,T,v in (("Jan-15 76/75P natural .55-.20",75.65,0.35,30/365,0.068),("Mar-19 76/73P natural 1.17-.35",75.18,0.82,93/365,0.080)):
    print(f" {name} = {deb:.2f}; breakeven {Klo}; option-implied P(below breakeven at expiry) {p_below(76.01,Klo,T,v,q=q):.2f}")
dur=3.0
for s in (395,400,405,425):
    print(f" HY 391 -> {s}: HYG about {76.01*(1-dur*(s-391)/1e4):.2f} at duration {dur}, Treasury yields unchanged, before dividends")
be_bp=lambda be:(1-be/76.01)/dur*1e4
print(f" spread widening needed to reach 75.65: {be_bp(75.65):.0f} bp; 75.18: {be_bp(75.18):.0f} bp (no Treasury rally)")

print("\n== LEN (spot 69.48, 14:26 ET), Dec-18 70 straddle")
mid=(1.70+1.85)/2+(2.20+2.35)/2
print(f" mid {mid:.2f} = {mid/69.48:.1%} of spot;  natural {1.85+2.35:.2f} = {(1.85+2.35)/69.48:.1%}")
print(f" Feb-19 70/60P: natural {5.80-1.70:.2f}, mid {5.65-1.775:.2f}; breakeven natural {70-4.10:.2f} ({(70-4.10)/69.48-1:+.1%}); implied P(below) {p_below(69.48,65.90,65/365,0.475,q=0.029):.2f}")

print("\n== KRE Jan-15 62/58P, CAL-0022 read 14:26:17 ET")
print(f" natural 3.00-1.13 = {3.00-1.13:.2f}; mid {(2.91+3.00)/2-(1.13+1.25)/2:.2f}; line 1.45")

print("\n== FXY, what the call screen already pays for, and the re-open cases")
T=30/365
for v in (0.08,0.11):
    d=log(57.82/56.47); s=v*sqrt(T)
    print(f" reflection odds of a close at or above 57.82 by 1/15 at IV {v:.0%}: about {2*(1-N(d/s)):.2f} (no drift)")
for lab,p,S0,ask in (("timing word or rate check, SAM op about 40%, FXY unchanged",0.40,56.47,0.20),("hold Friday, SAM op about 65%, FXY down 1.0% (assumed), 58C ask 0.12 (assumed)",0.65,55.91,0.12)):
    val=bs(S0*1.0248,58,21/365,0.11,'c'); rest=bs(S0*0.997,58,14/365,0.07,'c')
    print(f" {lab}: 58C worth {val:.2f} on an operation day; EV {p*val+(1-p)*rest:.2f} against {ask:.2f}")
