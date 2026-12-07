import numpy as np
from scipy.stats import binom, chi2
print("Basel check 99%%/250: cum P(x<=4)=%.4f P(x<=5)=%.4f P(x<=9)=%.5f P(x<=10)=%.5f" % tuple(binom.cdf(k,250,0.01) for k in (4,5,9,10)))
rng=np.random.default_rng(7)
q0=1-0.6827
def lr_ind(h):
    h=np.asarray(h,int); a,b=h[:-1],h[1:]
    n00=((a==0)&(b==0)).sum(); n01=((a==0)&(b==1)).sum(); n10=((a==1)&(b==0)).sum(); n11=((a==1)&(b==1)).sum()
    def L(p,k1,k0):
        s=0.0
        if k1>0: s+=k1*np.log(p)
        if k0>0: s+=k0*np.log(1-p)
        return s
    p01=n01/max(n00+n01,1); p11=n11/max(n10+n11,1); p=(n01+n11)/max(n00+n01+n10+n11,1)
    if p in (0,1): return 0.0
    return -2*(L(p,n01+n11,n00+n10)-(L(p01,n01,n00)+L(p11,n11,n10)))
def markov(n,p11):
    # stationary OUTSIDE rate held at q0; p01 solves q0=p01/(1-p11+p01)
    p01=q0*(1-p11)/(1-q0)
    h=np.zeros(n,int); h[0]=rng.random()<q0
    for t in range(1,n):
        h[t]=rng.random()<(p11 if h[t-1] else p01)
    return h
crit=chi2.ppf(0.95,1)
print("Christoffersen LR_ind (chi2(1) 5%%) rejection rate; OUTSIDE rate held at %.3f" % q0)
for n in [20,60,250]:
    row=[]
    for p11 in [q0,0.45,0.60]:
        r=np.mean([lr_ind(markov(n,p11))>crit for _ in range(5000)])
        row.append(f"P(out|out)={p11:.2f}: {r:.2f}")
    print(f"n={n}: "+"  ".join(row))
