from harness import *
d=dt.date
def show(n,a,now,want,**k):
    r,o=run(new,a,now,**k); print(f"{'ok      ' if r==want else 'MISMATCH'} want {want} new {r} old {run(old,a,now,**k)[0]} | {n}")
show("C33 default, next session run Mon 12/28/2026, Yahoo lacks 12/11 (oldest of the 10 sessions pulled)",["KRE"],(2026,12,28,8,30),2,ydrop=[d(2026,12,11)])
show("C34 control: same run, clean",["KRE"],(2026,12,28,8,30),0)
show("C35 default 12/28, Yahoo lacks 12/14 (second oldest)",["KRE"],(2026,12,28,8,30),2,ydrop=[d(2026,12,14)])
show("C36 default 12/24 (13 pulled), Yahoo lacks 12/10, the oldest of the last 10",["KRE"],(2026,12,24,8,30),2,ydrop=[d(2026,12,10)])
for n in range(60,90):
    if run(new,["KRE","--days",str(n)],(2026,12,24,8,30))[0]!=0: print("smallest --days alarming on clean data if Nasdaq honours limit=60:",n);break
# every single-day Yahoo gap in the last-10 span, every weekday run date 12/01..1/29
bad=[];tot=0;t=d(2026,12,1)
while t<d(2027,1,30):
    if t.weekday()<5 and t not in HOL:
        for g in sess(t-dt.timedelta(17),t)[-10:]:
            tot+=1
            if run(new,["KRE"],(t.year,t.month,t.day,8,30),ydrop=[g])[0]==0: bad.append(f"run {t} gap {g}")
    t+=dt.timedelta(1)
print(f"single Yahoo gap sweep, default --days 10: {tot} runs, {len(bad)} exit 0:",*bad,sep="\n   ")
# neighbour: thresholds.py, single route, Yahoo-wide drop
sys.path.insert(0,R.rsplit("/",1)[0]); import thresholds as T
def feed(sym,start):
    ds=[d(2026,12,18),d(2026,12,21)]; v={"SPY":[727.39,731.48],"KRE":[61.19,60.70],"WAL":[62.5,62.88]}[sym]
    return pd.Series(v,index=pd.DatetimeIndex([pd.Timestamp(x) for x in ds],tz="America/New_York"))
T.yf_closes=feed
print("thresholds.get_settled at 12/23 08:30, 12/22 dropped for SPY, KRE and WAL:",T.get_settled(dt.datetime(2026,12,23,8,30,tzinfo=T.ET)))
