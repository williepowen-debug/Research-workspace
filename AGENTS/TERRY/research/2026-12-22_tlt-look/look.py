"""TLT: BOND's yield ranges -> TLT -> option payoff. Quotes = saved 14:43 ET chains (vendor screen)."""
import re,sys,math,numpy as np
D=sys.argv[1]; SENS=float(sys.argv[2]); SPOT=79.89; CONV=330.
rng=np.random.default_rng(1222); Z=rng.standard_normal(400000)
N=lambda x:.5*(1+math.erf(x/2**.5))
def chain(e,t):
    o={}
    for l in open(f"{D}/TLT_{e}_{t}.txt"):
        m=re.match(r"\s+(\d+\.\d\d)\s+\S+\s+[PC]\s+(\S+)\s+(\S+)\s+\S+\s+\S+\s+(\S+)",l)
        if m:o[float(m[1])]=(float(m[2]),float(m[3]),float(m[4]))
    return o
# expiry: days, sessions, centre bp, sd bp (BOND; 1/29 interpolated by TERRY), wide sd (BOND's top of historical range), ex-dividend before expiry
E={'2027-01-15':(24,17,1,20,22,0.),'2027-01-29':(38,26,1.5,24.7,27.2,0.),'2027-02-19':(59,40,2,29,34,.31)}
S=[('78P',[('p',78,1)]),('80P',[('p',80,1)]),('78/74P',[('p',78,1),('p',74,-1)]),('80/76P',[('p',80,1),('p',76,-1)]),
   ('82C',[('c',82,1)]),('82/86C',[('c',82,1),('c',86,-1)]),('80/84C',[('c',80,1),('c',84,-1)]),
   ('80 straddle',[('p',80,1),('c',80,1)]),('78/82 strangle',[('p',78,1),('c',82,1)])]
pay=lambda legs,x:sum(q*np.maximum((k-x) if t=='p' else (x-k),0) for t,k,q in legs)
def bs(t,s,k,T,v,r=.04):
    d=(math.log(s/k)+(r+v*v/2)*T)/(v*T**.5);c=s*N(d)-k*math.exp(-r*T)*N(d-v*T**.5)
    return c if t=='c' else c-s+k*math.exp(-r*T)
def tlt(bp,carry): y=np.asarray(bp)/100; return (SPOT)*(1-SENS*y+.5*CONV*(y/100)**2)+carry
for e,(days,n,mu,sd,wide,div) in E.items():
    ch={'p':chain(e,'put'),'c':chain(e,'call')}
    carry=SPOT*.0543*days/365-div
    mid=lambda t,k:sum(ch[t][k][:2])/2
    grid=[-1.2816*sd+mu,-.6745*sd+mu,0,.6745*sd+mu,1.2816*sd+mu]
    print(f"\n### {e} carry {carry:+.2f}, parity forward-spot {mid('c',80)-mid('p',80)+80-SPOT:+.2f}; 80 straddle mid {mid('c',80)+mid('p',80):.2f}; implied sd ~{(mid('c',80)+mid('p',80))/.798/SPOT/SENS*100:.0f}bp vs BOND {sd}")
    print("yield chg bp",[round(g) for g in grid],"TLT",[round(float(tlt(g,carry)),1) for g in grid])
    print("structure|cost$|P/L at 5 points|EV central|EV wide|EV no-carry|P(profit)|P(total loss)")
    for nm,legs in S:
        cost=sum(q*(ch[t][k][1] if q>0 else ch[t][k][0]) for t,k,q in legs)+.0065*len(legs)
        f=lambda s,c:pay(legs,tlt(mu+s*Z,c))
        a=f(sd,carry); row=[round(100*(float(pay(legs,tlt(g,carry)))-cost)) for g in grid]
        print(f"{nm}|{100*cost:.0f}|{row}|{100*(a.mean()-cost):+.0f}|{100*(f(wide,carry).mean()-cost):+.0f}|{100*(f(sd,0).mean()-cost):+.0f}|{(a>cost).mean():.0%}|{(a<=1e-9).mean():.0%}")
    if e=='2027-02-19':
        print("Sale at mid model, 20 sessions in, vol unchanged, $ P/L: bp -20,0,+20,+30")
        for nm,legs in S:
            cost=sum(q*(ch[t][k][1] if q>0 else ch[t][k][0]) for t,k,q in legs)+.0065*len(legs)
            print(nm,[round(100*(sum(q*bs(t,float(tlt(b,0)),k,30/365,ch[t][k][2]/100) for t,k,q in legs)-cost)) for b in(-20,0,20,30)])
