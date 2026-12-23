"""FXY Jan-15-2027 58 call: worth on the first day of a Tokyo operation of 3 to 5 yen (SAM), 5 to 20 calendar days before expiry. Black-Scholes, no rate, no fund income. Model, not a quote."""
from math import log,sqrt,erf
N=lambda x:.5*(1+erf(x/sqrt(2)))
def c(S,v,days,K=58):
    s=v*sqrt(days/365);d=(log(S/K)+s*s/2)/s;return 100*(S*N(d)-K*N(d-s))
S0=56.59;U=161.693
for y in(3,4,5):
    S=S0*U/(U-y)
    print(f"{y} yen: FXY {S:.2f} ({100*(S/S0-1):+.2f}%):",' '.join(f"vol {v:.0%} {d}d ${c(S,v,d):.0f}" for v in(.08,.11) for d in(5,12,20)))
for p in(.20,.25,.30): print(f"operation odds {p:.0%}: a day worth $20 / $40 / $60 / $80 gives", ' / '.join(f"${p*w:.0f}" for w in(20,40,60,80)))
print('no operation, today: ',' '.join(f"vol {v:.0%} ${c(S0,v,23):.0f}" for v in(.05,.08,.11)))
