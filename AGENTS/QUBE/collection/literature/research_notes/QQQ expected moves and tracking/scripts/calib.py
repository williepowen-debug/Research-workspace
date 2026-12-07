import numpy as np
from scipy import stats
from scipy.stats import binom, norm, chi2

p0 = 0.6827
print("=== 1. Acceptance regions under true p=0.6827 (exact binomial) ===")
for n in [12, 20, 26, 52, 60, 100, 250]:
    for alpha in [0.10, 0.05]:
        # equal-tailed: smallest k_lo with P(X<k_lo)<=a/2 etc
        lo = int(binom.ppf(alpha/2, n, p0))
        # ensure P(X<lo) <= a/2
        while binom.cdf(lo-1, n, p0) > alpha/2: lo -= 1
        while lo+1 <= n and binom.cdf(lo, n, p0) <= alpha/2: lo += 1
        hi = int(binom.isf(alpha/2, n, p0))
        while binom.sf(hi, n, p0) > alpha/2: hi += 1
        while hi-1 >= 0 and binom.sf(hi-1, n, p0) <= alpha/2: hi -= 1
        cov = binom.cdf(hi, n, p0) - binom.cdf(lo-1, n, p0)
        print(f"n={n:4d} alpha={alpha:.2f}: INSIDE count {lo}..{hi} ({lo/n:.1%}..{hi/n:.1%}), actual coverage {cov:.3f}")
print("Expected INSIDE count:", {n: round(n*p0,1) for n in [12,20,60,250]})

print("\n=== 2. Clopper-Pearson & Wilson 95% CI for observed shares ===")
def cp(k,n,a=0.05):
    lo = 0 if k==0 else stats.beta.ppf(a/2,k,n-k+1)
    hi = 1 if k==n else stats.beta.ppf(1-a/2,k+1,n-k)
    return lo,hi
def wilson(k,n,a=0.05):
    z=norm.ppf(1-a/2); ph=k/n
    c=(ph+z*z/(2*n))/(1+z*z/n); h=z*np.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/(1+z*z/n)
    return c-h,c+h
for n,k in [(20,14),(20,10),(20,18),(12,8),(60,41),(60,50),(60,33),(250,171)]:
    a,b=cp(k,n); c,d=wilson(k,n)
    print(f"n={n} k={k} ({k/n:.1%}): CP 95% [{a:.1%},{b:.1%}]  Wilson [{c:.1%},{d:.1%}]")

print("\n=== 3. Power of exact two-sided binomial test (alpha=0.05, equal tails) vs alternatives ===")
def accept_region(n,alpha=0.05):
    lo=0
    while binom.cdf(lo, n, p0) <= alpha/2: lo+=1
    hi=n
    while binom.sf(hi-1, n, p0) <= alpha/2: hi-=1
    return lo,hi
for n in [12,20,26,40,52,60,100,150,200,250,500]:
    lo,hi=accept_region(n)
    size = 1-(binom.cdf(hi,n,p0)-binom.cdf(lo-1,n,p0))
    out=[]
    for p1 in [0.50,0.55,0.60,0.75,0.80,0.85,0.90]:
        pw=1-(binom.cdf(hi,n,p1)-binom.cdf(lo-1,n,p1))
        out.append(f"{p1:.2f}:{pw:.2f}")
    print(f"n={n:4d} accept {lo}..{hi} size={size:.3f} power " + " ".join(out))

print("\n=== 4. n for 80% power (exact, alpha .05 two-sided) ===")
for p1 in [0.50,0.55,0.60,0.75,0.80,0.85]:
    for n in range(5,3000):
        lo,hi=accept_region(n)
        pw=1-(binom.cdf(hi,n,p1)-binom.cdf(lo-1,n,p1))
        if pw>=0.8:
            # require it stay >=0.8 for next 10 n (sawtooth)
            ok=all(1-(binom.cdf(accept_region(m)[1],m,p1)-binom.cdf(accept_region(m)[0]-1,m,p1))>=0.8 for m in range(n,n+10))
            if ok:
                print(f"true p={p1:.2f}: n>={n} for >=80% power (stable)"); break
# normal approx formula check
def napprox(p1,a=0.05,b=0.2):
    za=norm.ppf(1-a/2); zb=norm.ppf(1-b)
    return ((za*np.sqrt(p0*(1-p0))+zb*np.sqrt(p1*(1-p1)))/(p1-p0))**2
print("normal approx n:", {p1: round(napprox(p1)) for p1 in [0.5,0.55,0.6,0.75,0.8,0.85]})

print("\n=== 5. Kupiec LR_uc at small n: exact size of chi2(1) test at 5% ===")
def lr_uc(k,n):
    # k = inside count; 'failure' = outside with prob q0=1-p0
    x=n-k; q0=1-p0; qh=x/n
    def ll(q):
        a = x*np.log(q) if x>0 else 0.0
        b = (n-x)*np.log(1-q) if n-x>0 else 0.0
        return a+b
    return -2*(ll(q0)-ll(qh))
for n in [12,20,60,250]:
    crit=chi2.ppf(0.95,1)
    rej=[k for k in range(n+1) if lr_uc(k,n)>crit]
    size=sum(binom.pmf(k,n,p0) for k in rej)
    acc=[k for k in range(n+1) if k not in rej]
    print(f"n={n}: Kupiec accepts INSIDE {min(acc)}..{max(acc)}; exact size {size:.3f}; power vs .80 {sum(binom.pmf(k,n,0.80) for k in rej):.2f}, vs .55 {sum(binom.pmf(k,n,0.55) for k in rej):.2f}")

print("\n=== 6. Basel-style traffic light analog for 68.27% band (cum prob of OUTSIDE count) ===")
for n in [20,60,250]:
    q0=1-p0
    rows=[]
    for x in range(n+1):
        c=binom.cdf(x,n,q0)
        rows.append((x,c))
    g=max(x for x,c in rows if c<0.95); y=max(x for x,c in rows if c<0.9999)
    print(f"n={n}: OUTSIDE count green up to {g} (cum<95%), yellow {g+1}..{y} (cum<99.99%), red >= {y+1}; expected OUTSIDE {n*q0:.1f}")
# Basel check: n=250, q=0.01
q=0.01;n=250
print("Basel check (99% VaR, 250 days): cum P(x<=4)=%.4f, P(x<=9)=%.4f"%(binom.cdf(4,n,q),binom.cdf(9,n,q)))
