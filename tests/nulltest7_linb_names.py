# Run 6 (2026-12-09): the Linear B names control, pre-registered in notes/PREREG_LINB_NAMES_CONTROL.md.
# Identical to nulltest4.py's test, applied to Linear B anthroponyms (Chadwick & Ventris tags, Shannon lexicon CSV).
exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])
import csv, random, statistics as st, collections
names=[]
for r in csv.DictReader(open('/home/claude/dimino/linb/shannon_Linear_B_Lexicon.csv')):
    d=r['definition'].lower()
    if 'anthroponym' in d and 'theonym' not in d and '?' not in d.split('anthroponym')[1][:2]:
        names.append(r['transcription'].strip())
def key(w):
    sg=[s for s in w.upper().split('-') if s]; cs=[sign_cons(x) for x in sg]
    return tuple(cs) if 2<=len(sg)<=4 and all(c is not None for c in cs) else None
lb=set(k for k in (key(w) for w in names) if k)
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
zs_,t,n=z(lb,rootset); fz=sorted(z(lb,f)[0] for f in fakes)
print(f'Linear B names n={n} | Semitic z={zs_:+.2f} | fakes >= Semitic {sum(x>=zs_ for x in fz)}/40')
# post-hoc: subsample to the Linear A names' size
lbl=sorted(lb); rr=random.Random(7); v=[z(set(rr.sample(lbl,150)),rootset,N=100)[0] for _ in range(40)]
print('subsampled to n~110: mean z %+.2f'%st.mean(v))
