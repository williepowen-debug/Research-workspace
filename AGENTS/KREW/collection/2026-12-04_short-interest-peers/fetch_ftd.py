"""SEC fails-to-deliver, half-month files 2025-01 to the latest posted; keeps KRE and KBE rows only.
SEC fair access: declared contact in the User-Agent (scripts/sec_contact.py), one request at a time, 1 s apart."""
import io, sys, time, zipfile, pathlib, urllib.request, datetime
R = pathlib.Path(__file__).resolve().parents[4]; sys.path.insert(0, str(R / "scripts")); import sec_contact as sc
D = pathlib.Path(__file__).resolve().parent / "source" / "sec_ftd"
ua = sc.sec_ua("KREW research {}")
out = ["SETTLEMENT DATE|CUSIP|SYMBOL|QUANTITY (FAILS)|DESCRIPTION|PRICE"]; log = []
for y in (2025, 2026):
    for m in range(1, 13):
        for h in "ab":
            if (y, m) > (2026, 11): break
            u = f"https://www.sec.gov/files/data/fails-deliver-data/cnsfails{y}{m:02d}{h}.zip"
            try:
                b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": ua}), timeout=60).read()
                z = zipfile.ZipFile(io.BytesIO(b)); txt = z.read(z.namelist()[0]).decode("latin-1")
                keep = [l for l in txt.splitlines() if "|KRE|" in l or "|KBE|" in l]; out += keep
                log.append(f"{u}\tOK\t{len(b)}\t{len(keep)} rows\t{datetime.datetime.now():%Y-%m-%d %H:%M:%S}")
            except Exception as e:
                log.append(f"{u}\t{e}\t\t\t{datetime.datetime.now():%Y-%m-%d %H:%M:%S}")
                if "403" in str(e) or "429" in str(e): print("SEC refused; stopping"); break
            time.sleep(1)
(D / "ftd_KRE_KBE.psv").write_text("\n".join(out) + "\n"); (D / "fetch_log.tsv").write_text("\n".join(log) + "\n")
print("\n".join(log[-4:])); print(len(out) - 1, "rows kept;", sum("OK" in l for l in log), "files OK of", len(log))
