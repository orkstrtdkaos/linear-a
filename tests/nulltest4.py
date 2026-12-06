# Names vs vocabulary: does the Semitic signal live in the names (trade contact) or in the vocabulary?
exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])
import random, statistics as st, re, collections
# --- classify each word by how it is used, from the corpus alone (no meanings)
NUM=re.compile(r'^[\d¹²³⁴⁵⁶⁷⁸⁹⁰⁄₀-₉ ]+$')
docs=collections.defaultdict(set); before_num=collections.Counter(); onsacred=collections.Counter(); uses=collections.Counter()
SACRED_SUP=('Stone vessel','Stone-vessel','Metal','Stone object','libation','Gold','Silver','Clay vessel','Stone')
for k,r in corpus.items():
    ws=[w.strip('[]? ') for w in r.get('transliteratedWords',[]) if w not in ('𐄁','\n','')]
    sacred=any(s.lower() in (r.get('support') or '').lower() for s in SACRED_SUP) and 'Tablet' not in (r.get('support') or '')
    for i,w in enumerate(ws):
        docs[w].add(k); uses[w]+=1
        if sacred: onsacred[w]+=1
        if i+1<len(ws) and NUM.match(ws[i+1]): before_num[w]+=1
def key(w):
    sg=w.split('-'); cs=[sign_cons(x) for x in sg]
    return tuple(cs) if 2<=len(sg)<=4 and all(c is not None for c in cs) else None
groups={'Hapax list entries (likely personal names)':set(),'Recurrent words (3+ documents)':set(),'Words on religious objects':set()}
for w in docs:
    kk=key(w)
    if not kk: continue
    if len(docs[w])==1 and before_num[w]>=1 and onsacred[w]==0: groups['Hapax list entries (likely personal names)'].add(kk)
    if len(docs[w])>=3: groups['Recurrent words (3+ documents)'].add(kk)
    if onsacred[w]>=1: groups['Words on religious objects'].add(kk)
cons=collections.Counter(c for r in rootset for c in r)
pool=[c for c,n in cons.items() for _ in range(n)]; lens=[len(r) for r in rootset]
fakes=[]
for seed in range(40):
    rr=random.Random(1000+seed); rnd=set()
    while len(rnd)<len(rootset): rnd.add(''.join(rr.choice(pool) for _ in range(rr.choice(lens))))
    fakes.append(rnd)
def z(ws,rs,N=200,minlen=3):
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
for g,ws in groups.items():
    zs_,t,n=z(ws,rootset)
    fz=sorted(z(ws,f)[0] for f in fakes)
    ge=sum(x>=zs_ for x in fz)
    print(f'{g:44s} n={n:3d} | Semitic match {t:.3f}, z={zs_:+.2f} | 40 fakes: mean z {st.mean(fz):+.2f}, max {fz[-1]:+.2f}, fakes >= Semitic {ge}/40')
