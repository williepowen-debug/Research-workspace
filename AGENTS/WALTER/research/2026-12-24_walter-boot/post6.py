import json,re,subprocess,sys,glob,csv,io
SP=sys.argv[1]
T='AGENTS/WALTER/tools/'
def run(*a):
    r=subprocess.run([sys.executable,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(' '.join(map(str,a))+'\n'+r.stdout+r.stderr)
    return r.stdout
S='SIG-W-20261224-008'; card=glob.glob('BOARD/'+S+'*')[0]
M=[('FOLD',S+' row 3 KRE alert 1a2a832640b6c150'),('NO-ACTION','Bank OZK alert, Belvedere Park loan undated 1a2a83086d1b619b'),('FOLD',S+' rows 1 and 3 western alliance alert 1a2a82c756c94d33'),
('NO-ACTION','Sun Sentinel HOA Q&A, Amtrak, mail ballots 1a2a889a86e86d1e'),('NO-ACTION','Distressed asset alert 1a2a892f573dae22'),('NO-ACTION','Regional Bank alert 1a2a892a518f0167'),
('NO-ACTION','Commercial real estate alert 1a2a874c4ee5e278'),('FOLD',S+' row 5 CRE alert 1a2a874c053b80d4'),('FOLD',S+' row 2 Japanese bond market alert 1a2a874ba6e1566b'),('NO-ACTION','Sun Sentinel high-school sports, subject only 1a2a82383ccfcdf1')]
b=re.search(r'BM-\d+-\d+',run(T+'batch_manifest.py','--open',10,'--source','Gmail listed senders after 2026-12-24T13:00:27Z, 10 threads')).group()
for n,i in enumerate(M,1): run(T+'batch_manifest.py','--item',b,n,*i)
print(run(T+'batch_manifest.py','--close',b)[-120:])
d=json.load(open(SP+'/xr.json')); d['items'][0].update(disposition='FOLD',read_state='fully_read',follow_up=card)
json.dump(d,open('AGENTS/WALTER/research/2026-12-24_walter-boot/x-review2.json','w'),indent=1)
print(run(T+'x_bookmarks_scan.py','--mark','--review','AGENTS/WALTER/research/2026-12-24_walter-boot/x-review2.json')[-300:])
U={'RED':'Owner STATUS S86 12/24 09:42 ET: FT-06 (VIX under 16) RETIRED, WILL_QUEUE 951 A; HOLD 72, net-bear 68, no weight moved',
'AEOLUS':'Owner STATUS 12/24 09:47 ET: floods live, no score consequence; Bruce forecast 19.7 ft 12/27-28; St. Johns easing; Colorado deal unsigned on 1/1 near certain',
'SHADE':'Owner STATUS 12/24 09:39 ET: F-SHADE-01 leg 3 amended (WILL_QUEUE 956 A); no score, band or X1 state moved',
'BROCK':'Owner STATUS 12/24 08:41 ET: KURA asks ruled, Cliffwater fills at primary; no score moved',
'VULCAN':'Owner STATUS 12/24 08:40 ET: countdown script fix, confidence cells; no score, band or letter moved; composite 16/25',
'BOND':'Owner STATUS 12/24 08:42 ET: dealer rule VX-BND-04 reads first-published FR2004, compared with $155.158B this afternoon; composite 18/35',
'CORAL':'Owner STATUS 12/24 08:43 ET: Bruce and Ochlockonee crests added; no colour, gate or score moved',
'DAEDALUS':'Owner STATUS 12/24 09:24 ET, Will window, ACTIVE: prediction forms and KURA installs in place, unproven'}
p='AGENTS/WALTER/REGISTRY.tsv'; raw=open(p,newline='').read(); nl='\r\n' if '\r\n' in raw else '\n'; L=raw.split(nl); n=0
for i,l in enumerate(L):
    c=l.split('\t')
    if c[0] in U: assert len(c)==11; c[9]='2026-12-24'; c[10]=U[c[0]]; L[i]='\t'.join(c); n+=1
assert n==8; open(p,'w',newline='').write(nl.join(L)); print('registry',n)
