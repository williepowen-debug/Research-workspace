import yfinance as yf,pandas as pd,numpy as np
h=yf.download(['BZG27.NYM','ES=F','ZN=F','ZT=F'],start='2026-11-25',interval='1h',progress=False,auto_adjust=False)['Close']
h.index=h.index.tz_convert('America/New_York')
h=h.dropna()
r=pd.DataFrame({'brent':np.log(h['BZG27.NYM']).diff()*100,'es':np.log(h['ES=F']).diff()*100,'zn_dn':-h['ZN=F'].diff(),'zt_dn':-h['ZT=F'].diff()}).dropna()
def reg(q,y):
    X=np.column_stack([np.ones(len(q)),q.brent,q.es]);b,res,_,_=np.linalg.lstsq(X,q[y],rcond=None)
    e=q[y]-X@b;s2=e@e/(len(q)-3);se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)));return [(round(b[i],4),round(b[i]/se[i],1)) for i in (1,2)]
for a,b in [('2026-11-27','2026-12-15'),('2026-12-16','2026-12-21'),('2026-11-27','2026-12-21'),('2026-12-17','2026-12-17'),('2026-12-22','2026-12-22')]:
    q=r.loc[a:b]
    print(a,b,len(q),q.corr().round(2).loc['zn_dn',['brent','es']].to_dict(),'brent-es',round(q.corr().loc['brent','es'],2),'ZN reg brent,es',reg(q,'zn_dn') if len(q)>8 else '')
# 4h blocks
b4=h.resample('4h').last().dropna();r4=pd.DataFrame({'brent':np.log(b4['BZG27.NYM']).diff()*100,'es':np.log(b4['ES=F']).diff()*100,'zn_dn':-b4['ZN=F'].diff()}).dropna()
for a,b in [('2026-11-27','2026-12-15'),('2026-12-16','2026-12-21')]:
    q=r4.loc[a:b];print('4h',a,b,len(q),q.corr().round(2).to_dict()['zn_dn'],reg(q,'zn_dn'))
print(h.tail(8).round(3).to_string())
