"""Offline test: no network. Run: python3 AGENTS/FALCON/scripts/test_arcgis_query.py"""
import json
import unittest
import urllib.error
from unittest import mock

import _arcgis_query as q
import bypass_watch
import hormuz_transit_watch

FLAKE = {"error": {"code": 400, "message": "Invalid query parameters.", "details": []}}
OK = {"features": []}


def run(bodies, call=lambda: q.query("http://x")):
    """Serve bodies in order (last one repeats); return (requests made, result or exception)."""
    n = {"i": 0}

    def fake(*a, **k):
        b = bodies[min(n["i"], len(bodies) - 1)]
        n["i"] += 1
        if isinstance(b, Exception):
            raise b
        r = mock.MagicMock()
        r.__enter__.return_value.read.return_value = json.dumps(b).encode()
        return r
    with mock.patch("urllib.request.urlopen", fake), mock.patch("time.sleep"):
        try:
            out = call()
        except Exception as e:
            out = e
    return n["i"], out


class T(unittest.TestCase):
    def test_refusals_are_one_request(self):
        for err in ({"code": 499, "message": "Token Required"},
                    {"code": 498, "message": "Invalid token"},
                    {"code": 401, "message": "x"}, {"code": 403, "message": "x"},
                    {"code": 429, "message": "quota"}, {"code": 500, "message": "x"},
                    {"code": 400, "message": "Token Required"},
                    {"code": 400, "message": "Invalid query parameters", "details": ["token required"]},
                    {"code": 400, "message": "Invalid query parameters. Complete the captcha"},
                    {"code": 400, "message": "Invalid query parameters. Not authorized"},
                    {"code": 400, "message": "Invalid query parameters", "details": ["Login required"]},
                    {"code": 400, "message": "Cannot perform query. Invalid query parameters."},
                    {"message": "no code"}, "a string"):
            n, out = run([{"error": err}])
            self.assertEqual(n, 1, err)
            self.assertIsInstance(out, RuntimeError)

    def test_flake_repeats_then_answers(self):
        self.assertEqual(run([FLAKE, FLAKE, OK]), (3, OK))

    def test_flake_is_bounded(self):
        n, out = run([FLAKE])
        self.assertEqual(n, q.MAX_ATTEMPTS)
        self.assertIsInstance(out, RuntimeError)

    def test_refusal_after_flake_stops(self):
        self.assertEqual(run([FLAKE, {"error": {"code": 499, "message": "Token Required"}}])[0], 2)

    def test_http_status_not_repeated(self):
        self.assertEqual(run([urllib.error.HTTPError("u", 429, "x", {}, None)])[0], 1)

    def test_both_scripts_stop_after_one_request_rc2(self):
        refuse = [{"error": {"code": 499, "message": "Token Required"}}]
        for mod in (hormuz_transit_watch, bypass_watch):
            self.assertEqual(run(refuse, mod.main), (1, 2), mod.__name__)


if __name__ == "__main__":
    unittest.main()
