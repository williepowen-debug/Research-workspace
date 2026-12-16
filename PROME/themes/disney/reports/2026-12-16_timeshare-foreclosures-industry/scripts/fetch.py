import sys, os, time, datetime as dt, subprocess
# usage: fetch.py <outdir> <start YYYY-MM-DD> <end YYYY-MM-DD> [pause_s]
# Sequential, one request per Friday issue, browser-style client name, logs every request; STOPS on any challenge/refusal.
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
out, a, b = sys.argv[1], dt.date.fromisoformat(sys.argv[2]), dt.date.fromisoformat(sys.argv[3])
pause = float(sys.argv[4]) if len(sys.argv) > 4 else 3.0
log = open(os.path.join(out, 'contacts.log'), 'a')
d = a
while d <= b:
    if d.weekday() == 4:
        name = f"legals2{d:%m%d%y}.pdf"; dst = os.path.join(out, f"l{d:%m%d%y}.pdf")
        if not os.path.exists(dst):
            url = f"https://lagacetanewspaper.com/legalads/{name}"
            r = subprocess.run(['curl', '-s', '-o', dst + '.part', '-w', '%{http_code} %{content_type} %{size_download}', '-A', UA, '--max-time', '90', url], capture_output=True, text=True)
            code = r.stdout.split(' ')[0] if r.stdout else 'ERR'
            stamp = subprocess.run(['date', '+%Y-%m-%d %H:%M:%S %Z'], capture_output=True, text=True).stdout.strip()
            head = open(dst + '.part', 'rb').read(5) if os.path.exists(dst + '.part') else b''
            log.write(f"{stamp}\t{url}\t{r.stdout}\tmagic={head!r}\n"); log.flush()
            print(stamp, name, r.stdout, head)
            if code == '200' and head == b'%PDF-':
                os.rename(dst + '.part', dst)
            elif code == '404':
                os.rename(dst + '.part', dst + '.404')
            else:
                print('STOP: non-PDF or refusal; no further requests'); sys.exit(2)
            time.sleep(pause)
    d += dt.timedelta(days=1)
