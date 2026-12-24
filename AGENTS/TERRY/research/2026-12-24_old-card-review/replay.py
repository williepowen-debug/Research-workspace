"""Replay TERRY's unfilled and filled new-trade cards: buy at the card's limit on the card date.
HOLD = intrinsic at expiry (official-close proxy: vendor daily close) or live vendor mid/exit-side if unexpired.
RULES = Black-Scholes daily path, one flat vol fitted to the entry debit, card's own harvest / kill / time stop on closes. MODEL, not marks."""
import yfinance as yf, pandas as pd, math, datetime as dt, json
N=lambda x:.5*(1+math.erf(x/math.sqrt(2)))
def bs(S,K,T,v,t,r=.04):
    if T<=0: return max(S-K,0) if t=='C' else max(K-S,0)
    d=(math.log(S/K)+(r+v*v/2)*T)/(v*math.sqrt(T)); e=d-v*math.sqrt(T)
    c=S*N(d)-K*math.exp(-r*T)*N(e)
    return c if t=='C' else c-S+K*math.exp(-r*T)
# id, side, tkr, entry date, expiry, type, long, short, debit, qty, harvest, kill(op,level,ndays), timestop
C=[
('DHI/PHM builder puts','bear','DHI','2026-07-20','2026-09-18','P',145,135,3.40,1,None,None,None),
('VLO diesel calls','bull','VLO','2026-07-30','2027-01-15','C',360,380,4.75,1,None,None,None),
('QQQ 645/620P fade','bear','QQQ','2026-07-30','2026-09-18','P',645,620,4.90,1,None,('>',702.01,1),None),
('QQQ 680/670P V-fade','bear','QQQ','2026-08-03','2026-08-21','P',680,670,2.26,2,4.52,('>',712,1),'2026-08-14'),
('USO 125/130C arm','bull','USO','2026-08-04','2026-10-16','C',125,130,1.50,2,3.00,None,None),
('KRE 65P add','bear','KRE','2026-09-30','2026-12-18','P',65,None,1.34,3,None,('>=',72.74,1),None),
('TLT 77P','bear','TLT','2026-10-02','2026-12-18','P',77,None,2.45,2,6.26,None,'2026-11-18'),
('QQQ 730/710P dated','bear','QQQ','2026-10-02','2026-12-18','P',730,710,4.90,1,9.80,None,None),
('SPY 770/760P pre-CPI','bear','SPY','2026-10-12','2026-12-18','P',770,760,2.62,1,5.27,None,'2026-10-14'),
('CRWV 65/60P rally fade','bear','CRWV','2026-10-20','2027-01-15','P',65,60,2.00,1,3.60,('>=',82,1),'2027-01-08'),
('IEF 90/92C','bull','IEF','2026-10-20','2027-01-15','C',90,92,0.85,3,1.40,None,'2026-12-04'),
('FXY 58/60C','bull','FXY','2026-10-20','2027-01-15','C',58,60,0.90,1,1.40,('<',57.68,1),'2026-12-18'),
('RSP 215/225C','bull','RSP','2026-10-20','2027-01-15','C',215,225,4.90,1,8.00,('<',208.02,1),'2026-12-18'),
('OKTA 220/230C','bull','OKTA','2026-10-22','2026-11-20','C',220,230,3.40,1,6.80,('<',185,1),None),
('USO 170/185C','bull','USO','2026-10-22','2027-01-15','C',170,185,4.60,1,None,('<',150,1),None),
('MRNA 200/220C','bull','MRNA','2026-10-23','2026-10-30','C',200,220,7.70,1,15.0,None,'2026-10-26'),
('HYG 77/74P','bear','HYG','2026-10-23','2027-01-15','P',77,74,1.00,4,2.00,None,'2027-01-08'),
('ORCL 115/100P','bear','ORCL','2026-10-23','2026-12-18','P',115,100,4.40,1,10.0,('>=',145,2),'2026-12-04'),
('UNG 10/12C','bull','UNG','2026-11-05','2027-01-15','C',10,12,0.50,5,1.00,None,'2027-01-08'),
('TLT 82/78P','bear','TLT','2026-11-02','2027-01-15','P',82,78,1.45,2,2.50,None,'2026-11-20'),
('CF 125/135C','bull','CF','2026-11-02','2026-12-18','C',125,135,3.30,1,6.60,('<',115,1),'2026-12-04'),
('HYG 76/73P','bear','HYG','2026-11-06','2027-01-15','P',76,73,0.60,5,1.50,None,'2027-01-08'),
('RSP 220/230C','bull','RSP','2026-11-05','2026-12-18','C',220,230,3.75,1,None,None,None),
('QQQ 670/680C 200day','bull','QQQ','2026-11-05','2026-12-18','C',670,680,4.90,1,7.50,None,'2026-12-11'),
('QQQ 640/650C capitulation','bull','QQQ','2026-11-20','2026-12-18','C',640,650,4.50,1,8.00,None,'2026-12-11'),
('CRWV 40/30P AI financing','bear','CRWV','2026-12-02','2027-02-19','P',40,30,3.25,1,6.00,('>=',60,1),'2027-02-05'),
('USO 145/160C Ghawar','bull','USO','2026-12-07','2027-01-15','C',145,160,3.00,1,9.00,None,'2027-01-08'),
('QQQ 650/635P bounce','bear','QQQ','2026-12-10','2027-01-15','P',650,635,4.85,1,None,('>=',672.16,1),None),
('KRE 62/58P follow','bear','KRE','2026-12-14','2027-01-15','P',62,58,1.45,1,2.50,('>=',65,1),'2027-01-14'),
('SMH 420/400P follow','bear','SMH','2026-12-22','2027-01-15','P',420,400,4.50,1,None,None,None),
('DHI 125/110P follow','bear','DHI','2026-12-23','2027-02-19','P',125,110,3.75,1,None,None,None),
]
T=sorted({c[2] for c in C}|{'SPY','QQQ'})
px=yf.download(T,start='2026-07-01',end='2026-12-25',auto_adjust=False,progress=False)['Close']
px.index=px.index.strftime('%Y-%m-%d'); px.round(3).to_csv(__file__.replace('replay.py','closes.csv'))
last=px.index[-1]; print('run',dt.datetime.now().isoformat(timespec='minutes'),'last bar',last,'QQQ',round(px.QQQ.iloc[-1],2))
ch={}; rows=[]
for n,side,t,e,x,ty,k1,k2,deb,q,hv,kill,ts in C:
    s=px[t].dropna(); s=s[s.index>=e]; S0=s.iloc[0]; yr=lambda d:(dt.date.fromisoformat(x)-dt.date.fromisoformat(d)).days/365
    val=lambda S,d,v:bs(S,k1,yr(d),v,ty)-(bs(S,k2,yr(d),v,ty) if k2 else 0)
    if x<=last:
        Sx=s[s.index<=x].iloc[-1]; i=lambda K:max(Sx-K,0) if ty=='C' else max(K-Sx,0)
        h=i(k1)-(i(k2) if k2 else 0); hx=h; how='expiry %.2f'%Sx
    else:
        if (t,x) not in ch: ch[(t,x)]=yf.Ticker(t).option_chain(x)
        df=ch[(t,x)].calls if ty=='C' else ch[(t,x)].puts
        g=lambda K:[float(df[df.strike==K][c].iloc[0]) for c in('bid','ask')]
        try:
            a=g(k1); b=g(k2) if k2 else [0,0]; h=(sum(a)-sum(b))/2; hx=a[0]-b[1]; how='live %.2f'%s.iloc[-1]
        except IndexError: h=hx=float('nan'); how='strike missing'
    v=min((abs(val(S0,s.index[0],u/100)-deb),u/100) for u in range(8,200))
    fit='' if v[0]<.25 else ' FIT-MISS %.2f'%v[0]
    ex=None; run=0; peak=0
    for d,S in list(s.items())[1:]:
        if d>=x: break
        m=val(S,d,v[1]); peak=max(peak,m)
        if hv and m>=hv: ex=('harvest',d,m); break
        if kill:
            ok={'>':S>kill[1],'>=':S>=kill[1],'<':S<kill[1]}[kill[0]]; run=run+1 if ok else 0
            if run>=kill[2]: ex=('kill',d,m); break
        if ts and d>=ts: ex=('time',d,m); break
    r=(ex[2]-deb)*100*q if ex else (h-deb)*100*q
    rows.append(dict(card=n,side=side,entry=e,S0=round(S0,2),risk=round(deb*100*q),end=how,hold=round((h-deb)*100*q),hold_exit=round((hx-deb)*100*q),rules=round(r),rule_exit=(ex[0]+' '+ex[1]) if ex else 'hold',peak=round((peak-deb)*100*q),note=fit))
# Recorded evidence replaces the model where a dated quote or earlier review exists (midpoint of its range).
OV={'ORCL 115/100P':(586,'12/04 time stop; 12/11 audit +555 to +618'),'UNG 10/12C':(33,'12/04 exit, 0.565 mid PB-0010'),
'TLT 82/78P':(8,'11/26 review -15 to +30'),'CF 125/135C':(-258,'11/26 review -205 to -310'),'RSP 220/230C':(-143,'11/26 review -130 to -155'),
'QQQ 670/680C 200day':(10,'11/26 review -25 to +45'),'OKTA 220/230C':(-250,'11/26 review -200 to -300'),'USO 170/185C':(-268,'11/26 review -255 to -280'),
'MRNA 200/220C':(-535,'11/26 review -300 to -770'),'QQQ 640/650C capitulation':(78,'12/11 screen +74 to +82 (credit exit may have fired about 11/27)'),
'QQQ 650/635P bounce':(-268,'12/18 after-close worst side 2.17')}
for z in rows:
    if z['card'] in OV: z['rules'],z['rule_exit']=OV[z['card']][0],'REC '+OV[z['card']][1]
R=pd.DataFrame(rows); R.to_csv(__file__.replace('replay.py','replay.tsv'),sep='\t',index=False)
pd.set_option('display.width',250,'display.max_columns',20,'display.max_rows',99); print(R.to_string(index=False))
for s in('bear','bull'):
    z=R[R.side==s]; print(s,len(z),'hold',z.hold.sum(),'exit-side',z.hold_exit.sum(),'rules',z.rules.sum(),'risk',z.risk.sum(),'winners hold',(z.hold>0).sum(),'rules',(z.rules>0).sum())
print(px[['SPY','QQQ','KRE','CRWV','ORCL','HYG','USO']].loc[['2026-07-20','2026-09-30','2026-10-23','2026-11-20','2026-12-10','2026-12-18',last]].round(2))

print('KRE max 10/01-12/18',px.KRE['2026-10-01':'2026-12-18'].max(),px.KRE['2026-10-01':'2026-12-18'].idxmax(),'CRWV max since 12/02',px.CRWV['2026-12-02':].max())
w=R.hold.sort_values(); print('hold top3',w.tail(3).tolist(),'total',R.hold.sum(),'| rules top3',R.rules.sort_values().tail(3).tolist(),'total',R.rules.sum(),'risk',R.risk.sum())
O=R[R.entry>='2026-09-01']; print('since 9/1 n',len(O),'hold',O.hold.sum(),'rules',O.rules.sum())
G={'evidence':['KRE 65P add','QQQ 730/710P dated','OKTA 220/230C','HYG 77/74P','ORCL 115/100P','TLT 82/78P','CF 125/135C','CRWV 40/30P AI financing']}
g=R[R.card.isin(G['evidence'])]; print('waited for proof',len(g),'hold',g.hold.sum(),'rules',g.rules.sum()); print(g[['card','hold','rules']])
