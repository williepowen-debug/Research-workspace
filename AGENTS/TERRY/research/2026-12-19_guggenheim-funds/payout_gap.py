# GOF payout arithmetic. Inputs typed from the sources named in NOTE.md.
sh=227_240_135; pay=.1821; nav=9.39; debt=853_911_592; tma=2_987_696_460; inc=.05425
net=tma-debt; ann=sh*pay*12; ni=sh*inc*12; gap=ann-ni
print(f"net assets {net/1e6:,.0f}M (shares x NAV {sh*nav/1e6:,.0f}M)")
print(f"payout/yr {ann/1e6:,.0f}M; income/yr at the Nov notice rate {ni/1e6:,.0f}M; gap {gap/1e6:,.0f}M = {gap/net*100:.1f}% of net assets")
print(f"asset coverage {tma/debt*100:.1f}%; 300% is reached when net assets fall {(net-2*debt)/1e6:,.0f}M ({(net-2*debt)/net*100:.0f}%) at unchanged debt = {(net-2*debt)/gap*12:.0f} months of the gap at flat asset prices")
print(f"debt 5/31 616.3M -> 12/18 {debt/1e6:,.1f}M = +{debt/1e6-616.277:,.1f}M")
print(f"FY26: payout 437.4M, net investment income 146.0M ({146.031/437.354*100:.0f}%), all earnings 219.3M ({219.323/437.354*100:.0f}%), new shares sold 562.9M")
print(f"FY26 GUG: payout 47.0M, net investment income 33.3M ({33.287/46.997*100:.0f}%), all earnings 54.5M ({54.467/46.997*100:.0f}%), shares sold 0")
print(f"500 dollars: GOF {int(500//8.20)} sh = {int(500//8.20)*8.20:.2f}; GUG {int(500//13.54)} sh = {int(500//13.54)*13.54:.2f}")
