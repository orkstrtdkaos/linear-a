# Calibration on Linear B (known to be Greek) and Erik's town-by-town split of Linear A.
exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])
import random, statistics as st, re, collections, csv, json, unicodedata
exec(open('/home/claude/linear-a/tests/nulltest6.py').read().split("LANGS={k.split")[0].split("NUM=re.compile")[0])  # nothing heavy
# Pre-Greek list again
G=json.load(open('/home/claude/dimino/repo/kaphtor/data/pre-greek/pregreek_wiktionary_glosses.json'))['glosses']
GM={'β':'P','π':'P','φ':'P','γ':'K','κ':'K','χ':'K','δ':'D','τ':'T','θ':'T','λ':'R','ρ':'R','μ':'M','ν':'N','σ':'S','ς':'S','ζ':'S','ξ':'KS','ψ':'PS'}
pg=set()
for k in G:
    w=unicodedata.normalize('NFD',k.split(':',1)[1]); w=''.join(ch for ch in w if not unicodedata.combining(ch)).lower()
    w=re.sub(r'(οσ|ον|ισ|ασ|ησ|υσ|ια|ιον|η|α|ο|ι|σ|ν)$','',w); sk=''.join(GM.get(ch,'') for ch in w)
    if 2<=len(sk)<=4: pg.add(sk)
LANGS={k.split(' (')[0]:v for k,v in sets.items() if not k.startswith('Random')}; LANGS['Pre-Greek']=pg
def fakes_for(rs,n=30):
    cons=collections.Counter(c for r in rs for c in r); pool=[c for c,m in cons.items() for _ in range(m)]; lens=[len(r) for r in rs]; out=[]
    for seed in range(n):
        rr=random.Random(7000+seed); f=set(); t=0
        while len(f)<len(rs) and t<len(rs)*50: f.add(''.join(rr.choice(pool) for _ in range(rr.choice(lens)))); t+=1
        out.append(f)
    return out
FK={l:fakes_for(rs) for l,rs in LANGS.items()}
def z(ws,rs,N=120):
    def r_(perm=None):
        n=h=0
        for cs in ws:
            sk=norm(skel(cs,perm))
            if len(sk)<2: continue
            n+=1; h+= sk in rs
        return (h/n if n else 0),n
    t,n=r_(); rr=random.Random(99); ser=sorted(SER); xs=[]
    for i in range(N):
        p=ser[:]; rr.shuffle(p); xs.append(r_(dict(zip(ser,p)))[0])
    sd=st.pstdev(xs); return ((t-st.mean(xs))/sd if sd else 0),t,n
def score(label,ws):
    out={}
    for l,rs in LANGS.items():
        zt,t,n=z(ws,rs); fz=[z(ws,f)[0] for f in FK[l]]; out[l]=((zt-st.mean(fz))/(st.pstdev(fz) or 1),sum(q>=zt for q in fz),n)
    n=list(out.values())[0][2]
    print(f'{label:46s} n={n:3d} | '+'  '.join(f'{l[:8]} {v[0]:+.2f}({v[1]})' for l,v in out.items()),flush=True)
    return out
def key(w):
    sg=w.split('-'); cs=[sign_cons(x) for x in sg]
    return tuple(cs) if 2<=len(sg)<=4 and all(c is not None for c in cs) else None
res={}
# ---- 1. calibration on Linear B
LB=list(csv.DictReader(open('/home/claude/dimino/linb/shannon_Linear_B_Lexicon.csv')))
lbn,lbt,lbv=set(),set(),set()
for r in LB:
    k=key(r['transcription'].strip()); d=r['definition'].lower()
    if not k: continue
    if 'anthroponym' in d: lbn.add(k)
    elif 'toponym' in d or 'ethnic' in d: lbt.add(k)
    else: lbv.add(k)
print('CALIBRATION: Linear B (Greek). No list here is Greek, so every language should sit near zero except real loans.')
res['LB names']=score('Linear B personal names',lbn)
res['LB places']=score('Linear B places and ethnics',lbt)
res['LB vocab']=score('Linear B other words (vocabulary)',lbv)
# ---- 2. Linear A by site
print('\nLINEAR A BY TOWN (all words of 2-4 signs found there)')
SITE={}
for k,r in corpus.items():
    s=r.get('site') or '?'
    for w in r.get('transliteratedWords',[]):
        w=w.strip('[]? ')
        kk=key(w) if '-' in w else None
        if kk: SITE.setdefault(s,set()).add(kk)
groups={'Hagia Triada (Mesara estate)':SITE.get('Haghia Triada',set()),'Khania (west, faces the mainland)':SITE.get('Khania',set()),
 'Zakros (east port, faces Egypt and the Levant)':SITE.get('Zakros',set()),
 'Knossos + Archanes (the centre)':SITE.get('Knossos',set())|SITE.get('Arkhanes',set())|SITE.get('Archanes',set()),
 'Phaistos (south, early)':SITE.get('Phaistos',set()),
 'Peak sanctuaries and caves':set().union(*[v for s,v in SITE.items() if s in ('Iouktas','Palaikastro','Kophinas','Syme','Troullos','Petsophas','Vrysinas','Apodoulou','Skoteino Cave','Psykhro','Arkalokhori','Kato Symi')])}
for g,ws in groups.items(): res[g]=score(g,ws)
print('\nsites present:',sorted((s,len(v)) for s,v in SITE.items() if len(v)>=8))
json.dump({k:{l:list(v) for l,v in r.items()} for k,r in res.items()},open('/home/claude/linear-a/tests/nulltest7_results.json','w'),ensure_ascii=False,indent=1)
