"""Expected payoff of DHI Feb-19-2027 125/110 put spread under TERRY's subjective branches. Run with .venv/bin/python."""
import numpy as np
rng=np.random.default_rng(1); z=rng.standard_normal(400000); T=65/365
def run(S,p,dn,up,v,debit):
    b=rng.random(z.size)<p; m=np.where(b,1+dn,1+up); X=S*m*np.exp(v*T**.5*z-.5*v*v*T)
    pay=np.clip(125-X,0,15); return pay.mean(),(X<=125-debit).mean(),(X<=120.70).mean()
for S in (129.87,132.73,135):
    for p,dn,up,v in ((.4,-.08,.03,.36),(.3,-.08,.03,.36),(.5,-.10,.03,.36),(.4,-.05,.02,.36),(.4,-.08,.05,.36),(.4,-.08,.03,.414)):
        e,be,c=run(S,p,dn,up,v,4.30); print(f"S={S} p_bad={p} bad={dn:+.0%} good={up:+.0%} vol={v}: payoff {e:.2f}  EV vs 4.30 natural {100*(e-4.30):+.0f}  vs 3.58 mid {100*(e-3.575):+.0f}  P(<=120.70) {c:.2f}")
