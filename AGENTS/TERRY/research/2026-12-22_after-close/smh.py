import numpy as np
from math import log,exp,erf
N=lambda x:.5*(1+erf(x/2**.5))
Z=np.random.default_rng(5).standard_normal(1_000_000);S=443.85
for lab,T,q in(('Jan-15',24/365,[(440,425,7.25,5.83),(425,410,4.90,3.80),(425,405,5.75,4.62),(420,400,5.00,4.35),(410,390,3.95,3.12)]),('Feb-19',59/365,[(425,410,6.25,4.78),(410,395,5.60,4.18),(400,385,4.85,3.38)])):
  for v in(.45,.60):
    x=S*np.exp((.04-v*v/2)*T+v*T**.5*Z)
    for a,b,n,m in q:
      p=np.clip(a-x,0,a-b);print(lab,v,f'{a}/{b} natural {n:.2f} mid {m:.2f} worth {p.mean():.2f} BE {a-n:.2f} P(BE) {(x<=a-n).mean():.2f} P(max) {(x<=b).mean():.2f} P(zero) {(x>=a).mean():.2f}')
