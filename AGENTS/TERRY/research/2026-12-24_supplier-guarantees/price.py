"""AVGO/ORCL/NVDA put spreads: natural debit, payoff, history. Vendor (yfinance) quotes after the 12/24 13:00 ET close."""
import yfinance as yf, csv, sys
D=sys.argv[1]
W=[('AVGO','2027-06-17',300,290),('AVGO','2027-09-17',300,290),('AVGO','2027-09-17',330,320),('AVGO','2028-01-21',300,290),('AVGO','2028-01-21',250,240),('AVGO','2028-06-16',300,290),('AVGO','2028-06-16',250,240),('ORCL','2027-02-19',115,105)]
q=[];H={}
for t,e,a,b in W:
    T=yf.Ticker(t); s=T.fast_info['last_price']; p=T.option_chain(e).puts.set_index('strike')
    A,B=p.loc[a],p.loc[b]
    d=A.ask-B.bid; m=(A.bid+A.ask-B.bid-B.ask)/2; be=a-d
    if t not in H: H[t]=T.history(period='10y',auto_adjust=False)['Close'].dropna()
    import datetime as dt
    n=round((dt.date.fromisoformat(e)-dt.date(2026,12,24)).days*252/365)
    c=H[t].values; r=[c[i+n]/c[i]-1 for i in range(len(c)-n)]
    f=sum(x<=be/s-1 for x in r)/len(r)
    q.append([t,e,f'{a}/{b}P',round(s,2),A.bid,A.ask,B.bid,B.ask,round(d*100),round(m*100),round((a-b-d)*100),round(be,2),f'{be/s-1:.1%}',round(m/(a-b),2),f'{f:.0%}',len(r),round(len(c)/n,1)])
h='ticker expiry spread spot long_bid long_ask short_bid short_ask natural_cost mid_cost max_gain breakeven be_move mid_over_width hist_freq_at_or_below_be overlapping_windows separate_periods'.split()
w=csv.writer(open(D+'/quotes.tsv','w',newline=''),delimiter='\t',lineterminator='\n'); w.writerow(h); w.writerows(q)
for x in q: print(x)
