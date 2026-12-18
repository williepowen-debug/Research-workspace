"""Grade COT-FUEL-35B from CFTC Socrata rows with cot_grade.py's own leg functions (www.cftc.gov challenged this session)."""
import json,sys,importlib.util as u,os
H=os.path.dirname(os.path.abspath(__file__)); s=u.spec_from_file_location("cg",os.path.join(H,"..","..","scripts","cot_grade.py")); g=u.module_from_spec(s); s.loader.exec_module(g)
led=g.read_ledger(g.LEDGER_DEFAULT); prev=None
for d in sorted(json.load(open(os.path.join(H,"socrata_pull2.json"))),key=lambda d:d["report_date_as_yyyy_mm_dd"]):
    rd=d["report_date_as_yyyy_mm_dd"][:10]; sh,lo,oi=(int(d[k]) for k in("m_money_positions_short_all","m_money_positions_long_all","open_interest_all"))
    a,b=g.leg_a(sh),g.leg_b(sh,oi)
    print(rd,d["market_and_exchange_names"],"| shorts",sh,"longs",lo,"net",lo-sh,"OI",oi,f"share {sh/oi*100:.10f}%","| A",a,"B",b,"JOINT",g.joint(a,b),"| chg shorts",None if prev is None else sh-prev[0],"| above floor 118326:",sh-118326,"| ledger match:",(led.get(rd)==(sh,lo,oi)) if rd in led else "not in ledger"); prev=(sh,)
