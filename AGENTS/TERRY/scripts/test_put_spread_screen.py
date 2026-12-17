"""Run: .venv/bin/python -m unittest AGENTS/TERRY/scripts/test_put_spread_screen.py  (synthetic data, no network)"""
import os, sys, unittest, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import put_spread_screen as P

def series(n, vol, seed=1, start='2005-01-03'):
    r = np.random.default_rng(seed).normal(0, 1, n) * (np.asarray(vol) / 252 ** .5)
    return pd.Series(100 * np.exp(np.cumsum(r)), index=pd.bdate_range(start, periods=n))
def row(t='X', exp='2027-01-15', S=100., L=98., K=93.): return dict(t=t, S=S, mv=0., exp=exp, L=L, K=K, Lb=2.0, La=2.1, Qb=.9, Qa=1.0, time='x')
def scored(t, n_vm, pv, pa, exp='a'): return dict(t=t, exp=exp, n_vm=n_vm, pay_vm=pv, pay_all=pa)

class T(unittest.TestCase):
    def test_jump_in_volatility_leaves_matched_set_small_and_bases_apart(self):
        h = P.history(series(3000, [.15] * 2970 + [.9] * 30), 19, 0.); self.assertLess(len(h['vm']), 250); self.assertGreater(len(h['all']), 2900)
        s = P.score(row(), h, 29 / 365); self.assertEqual(s['n_vm'], len(h['vm'])); self.assertNotIn('val', s)
        self.assertAlmostEqual(s['pay_all'], round(P.payback(h['all'], 100, 98, 93, 121.3), 2))
    def test_thin_name_is_never_ranked_even_with_the_best_number(self):
        r, thin, chk = P.tables(pd.DataFrame([scored('GOOD', 900, .8, .7), scored('THIN', 249, 9., 9.)]), 250)['a']
        self.assertEqual(list(r.t), ['GOOD']); self.assertEqual(list(thin.t), ['THIN']); self.assertEqual(set(chk.t), {'GOOD', 'THIN'})
    def test_rank_uses_matched_days_only(self):
        r, _, chk = P.tables(pd.DataFrame([scored('A', 300, .9, .1), scored('B', 300, .5, .99)]), 250)['a']
        self.assertEqual(list(r.t), ['A', 'B']); self.assertEqual(list(chk.t), ['B', 'A'])
    def test_overlap_name_comparable_at_one_expiry_only(self):
        o = P.tables(pd.DataFrame([scored('C', 254, .9, .8, 'jan'), scored('C', 231, .9, .8, 'feb')]), 250)
        self.assertEqual((len(o['jan'][0]), len(o['jan'][1]), len(o['feb'][0]), len(o['feb'][1])), (1, 0, 0, 1))
    def test_empty_matched_set_is_blank_not_filled(self):
        h = P.history(series(3000, .2), 19, 0.); h['vm'] = np.array([]); s = P.score(row(), h, 29 / 365)
        self.assertTrue(np.isnan(s['pay_vm'])); self.assertFalse(np.isnan(s['pay_all']))
        r, thin, _ = P.tables(pd.DataFrame([s]), 250)['2027-01-15']; self.assertEqual((len(r), len(thin)), (0, 1))
    def test_short_history_and_unsolvable_iv(self):
        self.assertIsNone(P.history(series(70, .2), 19, 0.)); self.assertTrue(np.isnan(P.put_iv(60, 100, 98, .1))); self.assertTrue(np.isnan(P.put_iv(0, 100, 98, .1)))
        self.assertAlmostEqual(P.put_iv(P.put_price(100, 98, .1, .35), 100, 98, .1), .35, 4)
    def test_payback_by_hand(self): self.assertAlmostEqual(P.payback(np.array([0., -.05, -.2]), 100, 98, 93, 200), (0 + 3 + 5) / 3 * 100 / 200)
    def test_sessions(self):
        d = pd.Timestamp('2026-12-17'); self.assertEqual([P.sessions(d, e) for e in ('2027-01-15', '2027-02-19', '2027-03-19')], [19, 42, 62])
if __name__ == '__main__': unittest.main()
