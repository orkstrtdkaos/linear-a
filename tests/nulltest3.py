exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])
import random, statistics as st
def zscore(rs,N=200,minlen=3):
    def r_(perm=None):
        n=h=0
        for cs in words:
            sk=norm(skel(cs,perm))
            if len(sk)<minlen: continue
            n+=1; h+= sk in rs
        return h/n
    t=r_(); rr=random.Random(99); ser=sorted(SER); xs=[]
    for i in range(N):
        p=ser[:]; rr.shuffle(p); xs.append(r_(dict(zip(ser,p))))
    return (t-st.mean(xs))/st.pstdev(xs), t
cons=collections.Counter(c for r in rootset for c in r)
pool=[c for c,n in cons.items() for _ in range(n)]; lens=[len(r) for r in rootset]
zs=[]
for seed in range(40):
    rr=random.Random(1000+seed); rnd=set()
    while len(rnd)<len(rootset): rnd.add(''.join(rr.choice(pool) for _ in range(rr.choice(lens))))
    zs.append(zscore(rnd)[0])
zsem,tsem=zscore(rootset)
zs.sort(); ge=sum(z>=zsem for z in zs)
print(f'Semitic z={zsem:+.2f} (match {tsem:.3f}); 40 frequency-matched fake languages: z mean {st.mean(zs):+.2f}, sd {st.pstdev(zs):.2f}, range {zs[0]:+.2f}..{zs[-1]:+.2f}; fakes with z >= Semitic: {ge}/40')
