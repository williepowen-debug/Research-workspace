"""Shared ArcGIS query for hormuz_transit_watch.py and bypass_watch.py.

Repeats a request ONLY on the server-side flake seen since 2026-10-29: error
code 400 whose whole message is "Invalid query parameters" with no details, on a
byte-identical query that answers on the next try. Every other error body (any
other code, any added wording, any details) is a refusal: one request, then
raise. An HTTP error status raises out of urlopen and is never repeated either.
Root CLAUDE.md, Data Hygiene, Blocked sites: never a retry loop.
Built 2026-12-16 (DOCKET line 1660; PROME finding of 2026-12-15). Tightened from
a word denylist to an exact match 2026-12-16 evening (DOCKET line 1700).
"""
import json
import time
import urllib.request

FLAKE_CODE = 400
FLAKE_TEXT = "invalid query parameters"
MAX_ATTEMPTS = 6


def is_flake(error):
    """True only for the known 400 flake; anything unclear is a refusal."""
    if not isinstance(error, dict) or error.get("code") != FLAKE_CODE:
        return False
    message = str(error.get("message", "")).lower().strip(" .\r\n\t")
    return message == FLAKE_TEXT and not error.get("details")


def query(request, label="", timeout=30):
    """Return the parsed body. Raise RuntimeError on any error body."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        with urllib.request.urlopen(request, timeout=timeout) as resp:
            body = json.loads(resp.read())
        if "error" not in body:
            return body
        if not is_flake(body["error"]):
            raise RuntimeError(f"ArcGIS REFUSED {label} on request {attempt}, "
                               f"not repeated: {body['error']}")
        if attempt < MAX_ATTEMPTS:
            time.sleep(2)
    raise RuntimeError(f"ArcGIS 400 flake {label} on all {MAX_ATTEMPTS} "
                       f"requests: {body['error']}")
