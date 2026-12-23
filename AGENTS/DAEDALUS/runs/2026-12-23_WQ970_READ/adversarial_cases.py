import sys,re,json,unittest
sys.path.insert(0,'/tmp/claude-1000/s/299816574157/scratchpad/mirror/AGENTS/WALTER/tools')
import test_dispatch_card as t, dispatch_card as d
class A(t.RowCorrections):
    def show(self,name,got):
        print(name,'rc',got[0],'sent',sorted(self.sent()),(re.search(r'correction list.*',got[1]) or [got[1][-300:]])[0])
    def log(self): return self.root/'AGENTS/WALTER/routed/delivery_log.tsv'
    def test_a_title(self): self.old(title='Small items: one is up 507',body=self.BODY.replace('| one |','| one up 507 |')); self.show('TITLE carries wrong figure',self.fix(['1'],kill_strings=['one up 507']))
    def test_b_intro(self): self.old(body=self.BODY.replace('Intro.','Intro: one up 507.').replace('| one |','| one up 507 |')); self.show('INTRO carries kill string',self.fix(['1'],kill_strings=['one up 507']))
    def test_c_twin(self): self.old(body=self.BODY.replace('| one |','| up 507 |').replace('| three |','| also up 507 |')); self.show('OTHER ROW carries kill string',self.fix(['1'],kill_strings=['up 507']))
    def test_d_whole_then_slice(self):
        self.old(); L=self.log().read_text().splitlines(); g=[x for x in L if '\tGIBBS\t' in x][0]
        i=L.index(g); L.insert(i,g.replace(' Small-items slice.','')); self.log().write_text('\n'.join(L)+'\n'); self.show('GIBBS got whole copy first, slice later (row 1 not its)',self.fix(['1']))
    def test_e_extra(self):
        (self.root/'AGENTS/HENRY').mkdir(exist_ok=True); self.old(); g=[x for x in self.log().read_text().splitlines() if '\tGIBBS\t' in x][0]
        with open(self.log(),'a') as f: f.write(g.replace('GIBBS','HENRY').replace(' Small-items slice.','')+'\n')
        self.show('HENRY logged whole copy, not on card lines',self.fix(['1']))
    def test_f_owner_edit(self):
        self.old(); p=next((self.root/'BOARD').glob('SIG-W-20991231-001-*')); p.write_text(p.read_text().replace('| 1 | one | CYPHER |','| 1 | one | VIOLET |')); self.show('owner cell edited after dispatch CYPHER->VIOLET; CYPHER held it',self.fix(['1']))
    def test_g_note(self):
        self.old(); x=self.log().read_text().replace(' Small-items slice.',' whole copy, NOT a small-items slice.'); self.log().write_text(x); self.show('note says NOT a slice',self.fix(['1']))
    def test_h_banner(self):
        self.old(); p=next((self.root/'BOARD').glob('SIG-W-20991231-001-*')); p.write_text(p.read_text().replace('Intro.','> **CORRECTED** row 3 by X | see Y\n\nIntro.')); self.show('banner already on card',self.fix(['1']))
s=unittest.TestSuite(A(n) for n in dir(A) if re.match('test_[a-h]_',n))
unittest.TextTestRunner(verbosity=0).run(s)
