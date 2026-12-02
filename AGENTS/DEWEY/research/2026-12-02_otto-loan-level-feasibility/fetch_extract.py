"""Stream every monthly ABS-EE Exhibit 102 for the study's trusts and keep a compact extract.

Study: DESIGN_DRAFT.md (v2, fixed on Will's word 2026-12-02 00:45 ET).
Usage:  python3 fetch_extract.py OUTDIR [TAG ...]
Output: OUTDIR/<tag>/<filingDate>_<accession>.tsv.gz (one row per loan), and
        OUTDIR/manifest.tsv (one row per file: tag, cik, accession, filing date,
        reporting period, loans, bytes, sha256). Files already extracted are skipped,
        so a re-run resumes. Raw XML is never stored.
"""
import sys, os, gzip, json, time, hashlib, pathlib, urllib.request
import xml.etree.ElementTree as ET

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "scripts" / "sec_contact.py").is_file())
sys.path.insert(0, str(ROOT / "scripts"))
from sec_contact import sec_ua

H = {"User-Agent": sec_ua("Research DEWEY {}")}
NS = "{http://www.sec.gov/edgar/document/absee/autoloan/assetdata}"
TRUSTS = {  # tag: trust CIK (resolved 2026-12-02 by EDGAR full-text search display names)
    "EART2022-2": 1920761, "EART2022-3": 1931330, "EART2023-1": 1964225, "EART2024-1": 2005087,
    "SDART2022-6": 1943670, "SDART2023-1": 1959826, "SDART2024-1": 2004812,
    "BLAST2023-1": 1993328, "BLAST2024-1": 2006743,
    "AMCAR2023-1": 1963240,
}
COLS = ["assetNumber", "reportingPeriodBeginningDate", "reportingPeriodEndingDate", "originationDate",
        "obligorGeographicLocation", "obligorCreditScore", "zeroBalanceCode", "zeroBalanceEffectiveDate",
        "repossessedIndicator", "chargedoffPrincipalAmount", "recoveredAmount", "repossessedProceedsAmount",
        "currentDelinquencyStatus", "reportingPeriodBeginningLoanBalanceAmount",
        "reportingPeriodActualEndBalanceAmount", "paymentExtendedNumber", "modificationTypeCode"]


def get(url, timeout=120, tries=4):
    for i in range(tries):
        try:
            time.sleep(0.25)
            return urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=timeout)
        except Exception as e:
            if i == tries - 1:
                raise
            print(f"  retry {i+1} {url}: {e}", flush=True)
            time.sleep(5 * (i + 1))


class Hashing:
    def __init__(self, f):
        self.f, self.h, self.n = f, hashlib.sha256(), 0
    def read(self, k=-1):
        b = self.f.read(k)
        self.h.update(b); self.n += len(b)
        return b


def extract(url, dest):
    tmp = dest + ".part"
    resp = get(url, timeout=600)
    hs = Hashing(resp)
    n, rp = 0, ("", "")
    with gzip.open(tmp, "wt") as out:
        out.write("\t".join(COLS) + "\n")
        for _, el in ET.iterparse(hs, events=("end",)):
            if el.tag == NS + "assets":
                r = {c.tag.replace(NS, ""): (c.text or "").strip() for c in el}
                out.write("\t".join(r.get(c, "") for c in COLS) + "\n")
                if n == 0:
                    rp = (r.get("reportingPeriodBeginningDate", ""), r.get("reportingPeriodEndingDate", ""))
                n += 1
                el.clear()
    os.replace(tmp, dest)
    return n, rp, hs.n, hs.h.hexdigest()


def main():
    outdir = pathlib.Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
    tags = sys.argv[2:] or list(TRUSTS)
    man = outdir / "manifest.tsv"
    if not man.exists():
        man.write_text("tag\tcik\taccession\tfiling_date\tform\tperiod_begin\tperiod_end\tloans\tbytes\tsha256\tfile\n")
    for tag in tags:
        cik = TRUSTS[tag]
        sub = json.load(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))
        r = sub["filings"]["recent"]
        if sub["filings"].get("files"):
            print(f"WARN {tag}: older filings in extra pages not read: {sub['filings']['files']}", flush=True)
        fl = [(r["filingDate"][i], r["accessionNumber"][i], r["form"][i]) for i, f in enumerate(r["form"]) if f.startswith("ABS-EE")]
        print(f"{tag} cik {cik}: {len(fl)} ABS-EE filings", flush=True)
        (outdir / tag).mkdir(exist_ok=True)
        for fd, acc, form in sorted(fl):
            dest = str(outdir / tag / f"{fd}_{acc}.tsv.gz")
            if os.path.exists(dest):
                continue
            a = acc.replace("-", "")
            idx = json.load(get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{a}/index.json"))
            xs = [it["name"] for it in idx["directory"]["item"] if "102" in it["name"] and it["name"].lower().endswith(".xml")]
            if len(xs) != 1:
                print(f"  SKIP {tag} {fd} {acc}: ex102 candidates {xs}", flush=True)
                continue
            lock = dest + ".lock"
            try:
                os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
            except FileExistsError:
                continue  # another worker has this file
            t0 = time.time()
            ok = False
            try:
                for attempt in range(3):
                    try:
                        n, rp, nb, sha = extract(f"https://www.sec.gov/Archives/edgar/data/{cik}/{a}/{xs[0]}", dest)
                        ok = True
                        break
                    except Exception as e:
                        print(f"  RETRY {attempt+1} {tag} {fd} {acc}: {e}", flush=True)
                        time.sleep(10 * (attempt + 1))
            finally:
                os.remove(lock)
            if not ok:
                print(f"  FAIL {tag} {fd} {acc}", flush=True)
                continue
            with open(man, "a") as m:
                m.write(f"{tag}\t{cik}\t{acc}\t{fd}\t{form}\t{rp[0]}\t{rp[1]}\t{n}\t{nb}\t{sha}\t{xs[0]}\n")
            print(f"  {tag} {fd} {rp[1]} loans={n} {nb/1e6:.0f}MB {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
