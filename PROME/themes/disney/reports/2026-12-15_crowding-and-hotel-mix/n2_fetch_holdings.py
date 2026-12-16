"""N2: download public ETF holdings files (issuer sites, no account). Writes into ./dl/ ."""
import urllib.request, sys
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
urls = dict(a.split("=", 1) for a in sys.argv[1:])
for name, url in urls.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
            print(name, r.status, len(data), r.headers.get("Content-Type"))
            open(f"dl/{name}", "wb").write(data)
    except Exception as e:
        print(name, "ERROR", repr(e)[:300])
