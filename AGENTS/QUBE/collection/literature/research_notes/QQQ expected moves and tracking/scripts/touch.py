import numpy as np
from scipy.stats import norm
rng=np.random.default_rng(12345)
beta=0.5826  # BGK constant = -zeta(1/2)/sqrt(2*pi)

def touch_cont(S,B,sig,T,mu=0.0):
    # P(min_{t<=T} S_t <= B), GBM, log drift nu = mu - sig^2/2
    nu=mu-0.5*sig**2; b=np.log(B/S)  # b<0
    s=sig*np.sqrt(T)
    return norm.cdf((b-nu*T)/s)+np.exp(2*nu*b/sig**2)*norm.cdf((b+nu*T)/s)
def end_below(S,B,sig,T,mu=0.0):
    nu=mu-0.5*sig**2; return norm.cdf((np.log(B/S)-nu*T)/(sig*np.sqrt(T)))

print("=== Touch of a down-barrier: continuous vs BGK-corrected daily-close vs terminal; MC check ===")
S=100.0
cases=[(0.95,0.20,17),(0.95,0.20,28),(0.97,0.20,17),(0.90,0.25,28),(0.95,0.15,17)]
for Bf,sig,m in cases:
    dt=1/252; T=m*dt; B=S*Bf
    pc=touch_cont(S,B,sig,T)
    Badj=B*np.exp(-beta*sig*np.sqrt(dt))  # down barrier shifted further away
    pd=touch_cont(S,Badj,sig,T)
    pe=end_below(S,B,sig,T)
    # MC daily closes, zero mu
    N=400000
    z=rng.standard_normal((N,m))
    lp=np.cumsum(-0.5*sig**2*dt+sig*np.sqrt(dt)*z,axis=1)
    mc=(lp.min(axis=1)<=np.log(Bf)).mean()
    print(f"barrier {Bf:.0%} of spot, vol {sig:.0%}, {m} sessions: terminal {pe:.3f} | 2x terminal {2*pe:.3f} | continuous touch {pc:.3f} | BGK daily-close {pd:.3f} | MC daily-close {mc:.3f}")

print("\n=== Drift effect: mu=+10%/yr vs 0, barrier 95%, vol 20%, 28 sessions ===")
for mu in [0.0,0.10]:
    print(mu, round(touch_cont(S,95,0.2,28/252,mu),3))

print("\n=== Overlapping windows: variance inflation of a touch-rate estimate (MC, iid daily returns) ===")
# 22 years ~ 5540 sessions; window h; indicator = close touches <= -5%*(sig scaled) within next h sessions
T=5540
for h in [17,28]:
    reps=400; ests=[]; ests_nov=[]
    for r in range(reps):
        ret=rng.standard_normal(T+h)*0.20/np.sqrt(252)
        lp=np.concatenate([[0],np.cumsum(ret)])
        # sliding min over next h closes
        from numpy.lib.stride_tricks import sliding_window_view
        w=sliding_window_view(lp[1:],h)[:T]
        ind=(w.min(axis=1)-lp[:T])<=np.log(0.95)
        ests.append(ind.mean()); ests_nov.append(ind[::h].mean())
    ests=np.array(ests); p=ests.mean()
    naive_se=np.sqrt(p*(1-p)/T); true_se=ests.std(ddof=1)
    neff=p*(1-p)/true_se**2
    print(f"h={h}: rate {p:.3f}; naive iid SE {naive_se:.4f}; true SE {true_se:.4f}; inflation x{true_se/naive_se:.2f}; effective n ~{neff:.0f} of {T} (T/h={T/h:.0f}); non-overlap-only SE {np.std(ests_nov,ddof=1):.4f}")

print("\n=== Brier: how many forecasts to tell forecasters apart ===")
# Truth p varies; forecaster A perfectly calibrated (f=p), B = shrunk/biased
def sim(n, reps=20000, bias=0.10):
    p=rng.uniform(0.1,0.6,(reps,n))
    y=rng.random((reps,n))<p
    fA=p; fB=np.clip(p+bias,0,1)
    d=((fB-y)**2-(fA-y)**2)
    m=d.mean(1); s=d.std(1,ddof=1)/np.sqrt(n)
    win=(m>0).mean(); sig=(m/s>1.96).mean()
    return win,sig,d.mean()
for bias in [0.05,0.10,0.20]:
    for n in [6,12,24,50,100,250]:
        w,s,md=sim(n,bias=bias)
        print(f"bias {bias:.2f} n={n:3d}: P(better forecaster has lower Brier) {w:.2f}; P(DM-style t>1.96) {s:.2f}; mean Brier gap {md:.4f}")
# Brier SE of a single forecaster at n=12
p=0.3; n=12
print("Brier of always-0.3 forecast on 0.3 events: mean", p*(1-p), " SD per n=12:", np.sqrt(np.var([(0.3-y)**2 for y in [0]*7+[1]*3])/12))
