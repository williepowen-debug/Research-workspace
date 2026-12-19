import re,statistics as s
R=[]
for l in open("payout_cuts.out"):
    m=re.match(r"\d+\s+([A-Z]+)\s+(\d{4})-(\d\d)-\d\d\s+(-\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)",l)
    if m: R.append((m[1],int(m[2]),(int(m[3])-1)//3,int(m[4]),*map(float,m.groups()[4:])))
def show(n,X):
    print(f"{n}: n={len(X)}, separate quarters {len({(x[1],x[2]) for x in X})}; around the cut median {s.median(x[4] for x in X):+.1f}%; next 6m median {s.median(x[6] for x in X):+.1f}%, positive {sum(x[6]>0 for x in X)/len(X):.0%}, worst {min(x[6] for x in X):+.1f}%; next 6m minus HYG price change, median {s.median(x[6]-x[7] for x in X):+.1f}%")
show("all",R); show("without 2020",[x for x in R if x[1]!=2020]); show("2021 on",[x for x in R if x[1]>2020]); show("cuts of 30%+",[x for x in R if x[3]<=-30]); show("cuts of 30%+, without 2020",[x for x in R if x[3]<=-30 and x[1]!=2020])
