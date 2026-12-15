"""What issue price is consistent with CoreWeave's 'implied yield of 7.4%' on DDTL 4.5?
Source: EX-99.1 to the 8-K filed 2026-12-14 (accession 0001769628-26-000496), footnote 1:
'Based on current 1-month SOFR; includes impact of OID.' Margin 3.00%. The release states neither
the 1-month SOFR used, the rounding, nor the life convention, so each is a stated assumption here.
7.4% is read as 7.35 to 7.45. Funded in full at once (a simplification: it is a delayed draw).
"""
def pv(cf, y):  # monthly cash flows, nominal annual yield compounded monthly
    return sum(c/(1+y/12)**(i+1) for i, c in enumerate(cf))
def flows(cpn, start, end):  # level principal from month start to end
    bal, out, n = 100.0, [], end-start+1
    for m in range(1, end+1):
        i = bal*cpn/12; p = 100/n if m >= start else 0
        out.append(i+p); bal -= p
    return out
print("Line: the issue-price leg is met at 98.50 or higher.\n")
print(f"{'1M SOFR':>8} {'yield':>6} | {'3-yr conv':>9} {'4-yr conv':>9} {'amortising':>10} {'6-yr bullet':>11}")
for s in (4.05, 4.10, 4.14, 4.20):
    for y in (7.35, 7.40, 7.45):
        c = s+3.0
        a = pv(flows(c/100, 10, 72), y/100)     # level monthly principal from Oct 2027 to Dec 2032
        b = pv(flows(c/100, 72, 72), y/100)
        print(f"{s:8.2f} {y:6.2f} | {100-3*(y-c):9.2f} {100-4*(y-c):9.2f} {a:10.2f} {b:11.2f}")
