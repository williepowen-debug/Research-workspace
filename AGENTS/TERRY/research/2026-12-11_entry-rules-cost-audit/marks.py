import yfinance as yf, datetime
legs = {
 'KREADD KRE Dec18 65P x3 @1.34':('KRE','2026-12-18',[('P',65,1)],1.34,3),
 'QQQ-DATED Dec18 730/710P @4.90':('QQQ','2026-12-18',[('P',730,1),('P',710,-1)],4.90,1),
 'SPY-WQ409 Dec18 770/760P @2.62':('SPY','2026-12-18',[('P',770,1),('P',760,-1)],2.62,1),
 'TLTPUT Dec18 77P x2 @2.45':('TLT','2026-12-18',[('P',77,1)],2.45,2),
 'CRWV-RALLYFADE Jan15 65/60P @2.00':('CRWV','2027-01-15',[('P',65,1),('P',60,-1)],2.00,1),
 'IEF Jan15 90/92C x3 @0.85':('IEF','2027-01-15',[('C',90,1),('C',92,-1)],0.85,3),
 'FXY Jan15 58/60C @0.90':('FXY','2027-01-15',[('C',58,1),('C',60,-1)],0.90,1),
 'RSP-OCT20 Jan15 215/225C @4.90':('RSP','2027-01-15',[('C',215,1),('C',225,-1)],4.90,1),
 'USO-POST Jan15 170/185C @~4.60':('USO','2027-01-15',[('C',170,1),('C',185,-1)],4.60,1),
 'HYG-BDC Jan15 77/74P x4 @1.00':('HYG','2027-01-15',[('P',77,1),('P',74,-1)],1.00,4),
 'ORCL Dec18 115/100P @4.40':('ORCL','2026-12-18',[('P',115,1),('P',100,-1)],4.40,1),
 'UNG Jan15 10/12C x5 @0.50':('UNG','2027-01-15',[('C',10,1),('C',12,-1)],0.50,5),
 'TLT-QRA Jan15 82/78P x2 @1.45':('TLT','2027-01-15',[('P',82,1),('P',78,-1)],1.45,2),
 'CF Dec18 125/135C @3.30':('CF','2026-12-18',[('C',125,1),('C',135,-1)],3.30,1),
 'HYG-FOLLOW Jan15 76/73P x5 @0.60':('HYG','2027-01-15',[('P',76,1),('P',73,-1)],0.60,5),
 'RSP-DEC Dec18 220/230C @3.75':('RSP','2026-12-18',[('C',220,1),('C',230,-1)],3.75,1),
 'QQQ-200D Dec18 670/680C @4.90':('QQQ','2026-12-18',[('C',670,1),('C',680,-1)],4.90,1),
 'QQQ-CAPIT Dec18 640/650C @4.50':('QQQ','2026-12-18',[('C',640,1),('C',650,-1)],4.50,1),
 'CRWV-AIFIN Feb19 40/30P @3.25':('CRWV','2027-02-19',[('P',40,1),('P',30,-1)],3.25,1),
 'USO-GHAWAR Jan15 145/160C @3.00':('USO','2027-01-15',[('C',145,1),('C',160,-1)],3.00,1),
 'QQQ-BOUNCE Jan15 650/635P @4.85':('QQQ','2027-01-15',[('P',650,1),('P',635,-1)],4.85,1),
}
cache={}
print(datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
for name,(t,e,ls,lim,n) in legs.items():
    k=(t,e)
    if k not in cache:
        ch=yf.Ticker(t).option_chain(e); cache[k]=ch
    ch=cache[k]; mid=0; exitv=0; ok=True
    for typ,s,q in ls:
        df=ch.puts if typ=='P' else ch.calls
        row=df[df.strike==s]
        if row.empty: ok=False; break
        b,a=float(row.bid.iloc[0]),float(row.ask.iloc[0])
        mid+=q*(b+a)/2; exitv+= q*(b if q>0 else a)
    if not ok: print(name,'STRIKE MISSING'); continue
    print(f"{name:40s} mid {mid:6.2f} exit {exitv:6.2f}  vs limit {lim:.2f}  x{n}: mid {(mid-lim)*100*n:+8.0f}  exit {(exitv-lim)*100*n:+8.0f}")
