"""USO Feb-19-2027 140/150 call spread, from chain_USO_2027-02-19_calls.txt (vendor session-end quotes, no timestamp)."""
from math import log, sqrt, erf
N=lambda x:.5*(1+erf(x/sqrt(2)))
S=132.34; T=65/365
b1,a1,b2,a2=5.25,5.60,2.90,3.15
nat=round(a1-b2,2); mid=round((b1+a1)/2-(b2+a2)/2,2)
be=140+nat
print(f"natural {nat:.2f} mid {mid:.2f}; max loss ${nat*100:.0f} max gain ${(10-nat)*100:.0f}; debit/width {nat*10:.1f}%; payoff {(10-nat)/nat:.2f}:1")
print(f"break-even {be:.2f} = {100*(be/S-1):+.1f}% from {S}; max gain at 150 = {100*(150/S-1):+.1f}%")
def above(K,iv): s=iv*sqrt(T); return N(log(S/K)/s-s/2)
for K,iv in((140,.386),(be,.388),(150,.397)): print(f"lognormal, no drift: P(USO >= {K:.2f} on 2/19) {above(K,iv):.2f} at IV {iv:.1%}")
print(f"win rate at which a full-win/full-loss bet breaks even: {nat/10:.2f}")
for n,old in(("LOOK-USO-ESCALATION-DEC03",141.16),("LOOK-USO-GHAWAR-DEC04",136.39),("PB-0012",128.85)): print(f"USO since {n}: {old} -> {S} = {100*(S/old-1):+.1f}%")
