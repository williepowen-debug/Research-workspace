"""X login with a short local link: run this in place of x_bookmarks_scan.py --authorize.

Runs that tool unmodified and adds: a short link (http://localhost:8724/x) that redirects to the exact X
address, so nothing long is copied out of a terminal; a 30-minute wait in place of 5 (the tool's own text
still says 5); X's own error text on a failed token request; callbacks from older tabs (wrong state) ignored.
Open the link on THIS machine. Written 2026-12-20 after two refused logins with the long link.
"""
from pathlib import Path
import sys, runpy, threading, http.server, urllib.parse, webbrowser, requests
T = str(Path(__file__).resolve().parent / "x_bookmarks_scan.py")
sys.path.insert(0, T.rsplit("/", 1)[0])
cur = {}
_pq = urllib.parse.parse_qs
class Go(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/x":
            self.send_response(404); self.end_headers(); return
        print("SHORT LINK OPENED", flush=True)
        self.send_response(302); self.send_header("Location", cur["url"])
        self.send_header("Cache-Control", "no-store"); self.end_headers()
    def log_message(self, *a): pass
def opened(url, *a, **k):
    cur["url"] = url
    cur["state"] = _pq(urllib.parse.urlparse(url).query)["state"][0]
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8724), Go)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print("SHORT LINK READY http://localhost:8724/x", flush=True)
    return True
webbrowser.open = opened
def pq(qs, *a, **k):
    q = _pq(qs, *a, **k)
    if "code" in q or "error" in q:
        ok = q.get("state", [""])[0] == cur.get("state")
        print(f"CALLBACK keys={sorted(q)} state_match={ok} error={q.get('error')} desc={q.get('error_description')}", flush=True)
        if not ok:
            return {}
    return q
urllib.parse.parse_qs = pq
_wait = threading.Event.wait
threading.Event.wait = lambda self, timeout=None: _wait(self, 1800 if timeout == 300 else timeout)
_post = requests.post
def post(*a, **k):
    r = _post(*a, **k)
    if not r.ok:
        print(f"X_ERROR status={r.status_code} body={r.text[:500]}", flush=True)
    return r
requests.post = post
sys.argv = [T, "--authorize"]
runpy.run_path(T, run_name="__main__")
