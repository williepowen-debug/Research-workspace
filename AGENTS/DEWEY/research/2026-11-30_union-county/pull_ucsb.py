"""Pull FDIC BankFind financials for one certificate across quarters (DEWEY 2026-11-30).
Usage: python3 -I pull_ucsb.py <cert> <outdir>
Writes <outdir>/fin-<cert>.json (raw API payload) and fin-<cert>-meta.json (url, time, sha256).
Plain client string research-bot/1.0; one request per field chunk; no retries beyond one."""
import sys, json, hashlib, urllib.request, urllib.parse, datetime, os
FIELDS = ("CERT,NAME,REPDTE,ASSET,LNLSGR,LNLSNET,LNATRES,SC,SCAF,SCHA,SCHF,SCAA,SCUST,SCMTGBK,SCMUNI,SCCMOS,"
 "SCPLEDGE,SC1LES,CHBAL,LNRERES,LNREMULT,LNRENRES,LNRECONS,LNCI,LNCON,DEP,DEPINS,DEPUNINS,BRO,BROINS,DEPLSNB,"
 "NTRTIME,NTRTMLGJ,NTRSMMDA,NTRSOTH,DDT,TRN,OTHBRF,OBOR,EQ,EQCCOMPI,RBC1AAJ,RBCRWAJ,RBC1RWAJ,IDT1CER,RBC,RBCT1J,"
 "NIMY,NIMYQ,INTINCY,INTINCYQ,INTEXPY,INTEXPYQ,INTINC,INTINQ,EINTEXP,EINTXQ,EDEP,NIM,NIMQ,NONII,NONIX,NETINC,NETINCQ,"
 "ROA,ROAQ,IGLSEC,IGLSECQ,ISC,NALNLS,NCLNLS,P3ASSET,P9ASSET,NAASSET,ORE,INVSUORE,INVSUB,LNEXAMT,NAREMULT,P3REMULT,"
 "P9REMULT,NARERES,P3RERES,P9RERES,NARENRES,NARECONS,CD3LESS,CD3T12S,CD3LES,CD3T12,ELNATR,EQV,ERNAST")
def main():
    cert, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    q = {"filters": f"CERT:{cert} AND REPDTE:[20180331 TO 20260930]", "fields": FIELDS,
         "limit": "100", "format": "json", "sort_by": "REPDTE", "sort_order": "ASC"}
    url = "https://api.fdic.gov/banks/financials?" + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, headers={"User-Agent": "research-bot/1.0"})
    body = urllib.request.urlopen(req, timeout=60).read()
    p = os.path.join(out, f"fin-{cert}.json"); open(p, "wb").write(body)
    d = json.loads(body)
    meta = {"url": url, "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "rows": len(d.get("data", [])), "total": d.get("meta", {}).get("total"),
            "sha256_payload": hashlib.sha256(body).hexdigest()}
    json.dump(meta, open(os.path.join(out, f"fin-{cert}-meta.json"), "w"), indent=1)
    print(json.dumps(meta))
if __name__ == "__main__":
    main()
