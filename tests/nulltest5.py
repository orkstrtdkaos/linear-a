# Competition test: do Semitic roots beat Luwian, Egyptian, Hurrian and Hattic on the core vocabulary,
# each language judged against its own size-matched fake languages?
exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])

import random, statistics as st, re, collections
NUM=re.compile(r'^[\d¹²³⁴⁵⁶⁷⁸⁹⁰⁄₀-₉ ]+$')
docs=collections.defaultdict(set); before_num=collections.Counter(); onsacred=collections.Counter()
SACRED=('stone vessel','stone-vessel','metal','stone object','gold','silver','clay vessel','stone')
for k,r in corpus.items():
    ws=[w.strip('[]? ') for w in r.get('transliteratedWords',[]) if w not in ('𐄁','\n','')]
    sup=(r.get('support') or '').lower(); sacred=any(s in sup for s in SACRED) and 'tablet' not in sup
    for i,w in enumerate(ws):
        docs[w].add(k)
        if sacred: onsacred[w]+=1
        if i+1<len(ws) and NUM.match(ws[i+1]): before_num[w]+=1
def key(w):
    sg=w.split('-'); cs=[sign_cons(x) for x in sg]
    return tuple(cs) if 2<=len(sg)<=4 and all(c is not None for c in cs) else None
G={'Names (hapax list entries)':set(),'Core vocabulary (in 2+ documents, not religious-only)':set(),'Religious words':set()}
for w in docs:
    kk=key(w)
    if not kk: continue
    if len(docs[w])==1 and before_num[w]>=1 and onsacred[w]==0: G['Names (hapax list entries)'].add(kk)
    if len(docs[w])>=2 and onsacred[w]<len(docs[w]): G['Core vocabulary (in 2+ documents, not religious-only)'].add(kk)
    if onsacred[w]>=1: G['Religious words'].add(kk)
def fakes_for(rs,n=40):
    cons=collections.Counter(c for r in rs for c in r); pool=[c for c,m in cons.items() for _ in range(m)]; lens=[len(r) for r in rs]
    out=[]
    for seed in range(n):
        rr=random.Random(5000+seed); f=set(); tries=0
        while len(f)<len(rs) and tries<len(rs)*50: f.add(''.join(rr.choice(pool) for _ in range(rr.choice(lens)))); tries+=1
        out.append(f)
    return out
def z(ws,rs,N=150,minlen=2):
    def r_(perm=None):
        n=h=0
        for cs in ws:
            sk=norm(skel(cs,perm))
            if len(sk)<minlen: continue
            n+=1; h+= sk in rs
        return (h/n if n else 0),n
    t,n=r_(); rr=random.Random(99); ser=sorted(SER); xs=[]
    for i in range(N):
        p=ser[:]; rr.shuffle(p); xs.append(r_(dict(zip(ser,p)))[0])
    sd=st.pstdev(xs); return ((t-st.mean(xs))/sd if sd else 0),t,n
LANGS={k.split(' (')[0]:v for k,v in sets.items() if not k.startswith('Random')}
FK={l:fakes_for(rs) for l,rs in LANGS.items()}
print('minimum 2 written consonants; each language vs 40 fake languages built to its own size and consonant mix')
for g,ws in G.items():
    print(f'\n== {g}')
    for l,rs in LANGS.items():
        zt,t,n=z(ws,rs); fz=[z(ws,f)[0] for f in FK[l]]
        beat=sum(x>=zt for x in fz)
        print(f'  {l:9s} skeletons {len(rs):4d} | n={n:3d} match {t:.2f}  z={zt:+.2f} | fakes mean {st.mean(fz):+.2f} sd {st.pstdev(fz):.2f} | fakes >= real {beat:2d}/40  -> excess {(zt-st.mean(fz))/st.pstdev(fz):+.2f} sd')
