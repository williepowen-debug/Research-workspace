"""Does a calendar check close the common-lag hole? Scratch test; REGINALD's file is not edited."""
import sys,runpy
from datetime import date,datetime,timedelta
sys.path.insert(0,'/home/willi/Research-workspace/FORGE/tools/market-data'); sys.path.insert(0,'/home/willi/Research-workspace/AGENTS/REGINALD/scripts'); sys.argv=['x']
import base_rate as br, thresholds as T
def last_session_before(today):
    d=today-timedelta(days=1)
    while not br.is_session(d): d-=timedelta(days=1)
    return d
def drop(last,today):
    want=last_session_before(today); ref=last.get('SPY')
    return {k:v for k,v in last.items() if k!='SPY' and ref and ref[0]==want and v[0]==want}
D=date
cases=[('ordinary Tue 12/22, all at 12/21 -> kept',D(2026,12,22),D(2026,12,21),D(2026,12,21),True),
('common lag Tue 12/22, all at 12/18 -> NO DATA',D(2026,12,22),D(2026,12,18),D(2026,12,18),False),
('Mon 12/21 morning, all at 12/18 -> kept',D(2026,12,21),D(2026,12,18),D(2026,12,18),True),
('Sat 12/19, all at 12/18 -> kept',D(2026,12,19),D(2026,12,18),D(2026,12,18),True),
('Mon 12/28 after Christmas Fri, all at 12/24 -> kept',D(2026,12,28),D(2026,12,24),D(2026,12,24),True),
('Sat 12/26, all at 12/24 -> kept',D(2026,12,26),D(2026,12,24),D(2026,12,24),True),
('KRE alone lags -> NO DATA',D(2026,12,22),D(2026,12,21),D(2026,12,18),False),
('SPY alone lags -> NO DATA',D(2026,12,22),D(2026,12,18),D(2026,12,21),False)]
bad=0
for n,today,s,k,keep in cases:
    g='KRE' in drop({'SPY':(s,1.0),'KRE':(k,61.19)},today); bad+=g!=keep
    old='KRE' in T.drop_lagging({'SPY':(s,1.0),'KRE':(k,61.19)})
    print('PASS' if g==keep else 'FAIL',n,'| present code keeps:',old)
print('bad',bad)
