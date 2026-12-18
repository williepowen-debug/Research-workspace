"""How much of the CCC and HY cells is CSC, from its own price fall 12/15 to 12/17 (XCCC prices; BondBloxx), and how big is the 12/31 exit across assumptions."""
import json,re,datetime as dt,sys
sys.argv=['x']; src=open('AGENTS/LIQUID/research/2026-12-18_due-row/cap_test.py').read().split("x=json.load")[0]; exec(src)
L=lambda f:{r[1]:r for r in json.load(open(f))}
a=L('AGENTS/LIQUID/research/2026-12-16_due-row/xccc_rows_2026-12-15.json'); b=L(D+'xccc_rows_latest.json')
R=[r for r in openpyxl.load_workbook(D+'sphy_holdings.xlsx',read_only=True).active.iter_rows(values_only=True)][6:]
tot=sum(r[3] for r in R if isinstance(r[3],(int,float)) and 'MONEY MARKET' not in r[0] and r[7]=='USD')
c15=c17=w15=w17=0; rows=[]
for r in R:
    if r[0] and str(r[0]).startswith('CSC HOLD'):
        cu=str(r[1])[2:11]; m=dt.datetime.strptime(r[8],'%m/%d/%Y').date(); p17=r[6]/r[5]*100; w=r[3]/tot
        p15=a[cu][2] if cu in a else None
        s17=(ytm(p17,r[4],m,dt.date(2026,12,17))-TSY)*100; s15=(ytm(p15,r[4],m,dt.date(2026,12,15))-TSY)*100 if p15 else None
        rows.append((r[0][-12:],w,p15,p17,s15,s17))
g=[r for r in rows if r[2]]; d=sum(r[1]*(r[2]/r[3])*r[4] for r in g),sum(r[1]*r[5] for r in g)
print('7 guaranteed lines: weight 12/17 %.3f%%; contribution to HY 12/15 %.1f bp -> 12/17 %.1f bp (uncapped)'%(sum(r[1] for r in g)*100,*d))
W=sum(r[1] for r in rows); CC=0.071
for cap in (1e9,10000,5000,3500,2500):
    s=sum(r[1]*min(r[5],cap) for r in rows)/W; hy=-W*(s-371)/(1-W); f=W/CC; cc=-f*(s-1354)/(1-f)
    print('cap %s: CSC spread %.0f | HY exit %.1f bp | CCC exit %.0f bp'%('none' if cap>1e8 else int(cap),s,hy,cc))
# Brightspeed first-out notes, only IF they are ICE members
p=b['20753PAD3'][2]; s=(ytm(p,10.5,dt.date(2031,4,3),dt.date(2026,12,17))-TSY)*100
par=2225; csc=[r for r in R if r[0] and str(r[0]).startswith('CSC HOLD') and '11.75' in r[0]][0]; k=csc[5]/2050e6  # SPHY holds this share of CSC 11.75% par (2,050M outstanding)
tv=sum(r[6] for r in R if isinstance(r[3],(int,float)) and 'MONEY MARKET' not in r[0] and r[7]=='USD')
w=par*1e6*k*p/100/tv; print('Brightspeed px %.2f spread %.0f, would-be weight %.3f%% (SPHY holds %.2f%% of CSC 11.75s): HY %.1f bp, CCC %.0f bp'%(p,s,w*100,k*100,-w*(s-371)/(1-w),-(w/CC)*(s-1354)/(1-w/CC)))
