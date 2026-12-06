# H1 (fields) and H6 (pre-Greek): where do each language's matches fall?
exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])
import random, statistics as st, re, collections, json, unicodedata
NUM=re.compile(r'^[\d¹²³⁴⁵⁶⁷⁸⁹⁰⁄₀-₉ ≈½]+$')
COMM=re.compile(r'^(GRA|VIN|OLE|OLIV|NI|CYP|FAR|HIDE|AES|CAP|OVIS|SUS|BOS|ARB|LANA|TELA|\*30[4-9]|\*31\d|\*4\d\d|\*5\d\d|\*1\d\d)')
VESSEL=re.compile(r'^\*4\d\d')
def clean(w): return w.strip('[]? ')
fields=collections.defaultdict(set)
for k,r in corpus.items():
    ws=[clean(w) for w in r.get('transliteratedWords',[]) if w not in ('𐄁','\n','')]
    sup=(r.get('support') or '').lower()
    ritual=('libation' in sup or 'stone vessel' in sup or 'stone-vessel' in sup or 'ladle' in sup or 'metal' in sup or 'silver' in sup or 'gold' in sup or 'stone object' in sup) and 'tablet' not in sup
    for i,w in enumerate(ws):
        if '-' not in w: continue
        nxt=ws[i+1] if i+1<len(ws) else ''
        if ritual: fields['Ritual (libation tables, votives)'].add(w); continue
        if 'tablet' not in sup and sup not in ('nodule','roundel','sealing'): fields['Labels on vessels and objects'].add(w); continue
        if VESSEL.match(w) or VESSEL.match(nxt) or '-VS-' in w: fields['Vessel names'].add(w.split('-VS-')[-1]); continue
        if COMM.match(nxt): fields['Commodity words (before a goods sign)'].add(w)
        elif NUM.match(nxt): fields['List entries (before a number: people, places)'].add(w)
        if i==0: fields['Tablet headings'].add(w)
def key(w):
    sg=w.split('-'); cs=[sign_cons(x) for x in sg]
    return tuple(cs) if 2<=len(sg)<=4 and all(c is not None for c in cs) else None
F={f:set(k for k in (key(w) for w in ws) if k) for f,ws in fields.items()}
# pre-Greek list (Greek words) -> skeletons
G=json.load(open('/home/claude/dimino/repo/kaphtor/data/pre-greek/pregreek_wiktionary_glosses.json'))['glosses']
GM={'β':'P','π':'P','φ':'P','γ':'K','κ':'K','χ':'K','δ':'D','τ':'T','θ':'T','λ':'R','ρ':'R','μ':'M','ν':'N','σ':'S','ς':'S','ζ':'S','ξ':'KS','ψ':'PS'}
pg=set()
for k in G:
    w=unicodedata.normalize('NFD',k.split(':',1)[1]); w=''.join(ch for ch in w if not unicodedata.combining(ch)).lower()
    w=re.sub(r'(οσ|ον|ισ|ασ|ησ|υσ|ια|ιον|η|α|ο|ι|σ|ν)$','',w)
    sk=''.join(GM.get(ch,'') for ch in w)
    if 2<=len(sk)<=4: pg.add(sk)
LANGS={k.split(' (')[0]:v for k,v in sets.items() if not k.startswith('Random')}
LANGS['Pre-Greek']=pg
def fakes_for(rs,n=30):
    cons=collections.Counter(c for r in rs for c in r); pool=[c for c,m in cons.items() for _ in range(m)]; lens=[len(r) for r in rs]; out=[]
    for seed in range(n):
        rr=random.Random(7000+seed); f=set(); t=0
        while len(f)<len(rs) and t<len(rs)*50: f.add(''.join(rr.choice(pool) for _ in range(rr.choice(lens)))); t+=1
        out.append(f)
    return out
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
FK={l:fakes_for(rs) for l,rs in LANGS.items()}
print('pre-Greek skeletons:',len(pg))
order=['Vessel names','Commodity words (before a goods sign)','Tablet headings','List entries (before a number: people, places)','Ritual (libation tables, votives)','Labels on vessels and objects']
res={}
for f in order:
    ws=F.get(f,set()); row={}
    for l,rs in LANGS.items():
        zt,t,n=z(ws,rs); fz=[z(ws,x)[0] for x in FK[l]]; ex=(zt-st.mean(fz))/(st.pstdev(fz) or 1); beat=sum(q>=zt for q in fz)
        row[l]=(ex,beat,n)
    res[f]=row
    print(f'\n== {f} (n={row["Semitic"][2]})')
    for l,(ex,beat,n) in row.items(): print(f'   {l:10s} excess {ex:+.2f} sd   fakes >= real {beat:2d}/30')
json.dump({f:{l:list(v) for l,v in r.items()} for f,r in res.items()},open('/home/claude/linear-a/tests/nulltest6_results.json','w'),ensure_ascii=False,indent=1)
