import json, re, random, collections, unicodedata, statistics as st, sys
exec(open('/home/claude/dimino/scripts/nulltest.py').read().split("true_s,n=rate()")[0].replace("print(","(lambda *a,**k:None)("))
L='/home/claude/dimino/repo/kaphtor/data/linear-a/'
MAP={'p':'P','b':'P','f':'P','t':'T','ṭ':'T','ṯ':'T','d':'D','ḏ':'D','k':'K','g':'K','q':'K','m':'M','n':'N','r':'R','l':'R',
     'j':'J','y':'J','i':'','w':'W','s':'S','š':'S','z':'S','c':'S'}
def gen_skel(raw):
    s=unicodedata.normalize('NFC',raw.lower()).replace('sh','š')
    out=[]
    for ch in s:
        if ch in 'aeouāēīōū': continue
        if ch in MAP and MAP[ch]: out.append(MAP[ch])
    return ''.join(out)
def eg_skel(raw):  # Egyptian: i/j/y are consonants (yod)
    s=unicodedata.normalize('NFC',raw.lower())
    out=[]
    for ch in s:
        if ch in 'ꜣꜥhḥḫẖ' : continue
        if ch in ('i','j','y'): out.append('J'); continue
        if ch in MAP and MAP[ch]: out.append(MAP[ch])
    return ''.join(out)
sets={'Semitic (his 5,189 roots)':rootset}
for name,f,fn in [('Luwian','luwian_roots.json',gen_skel),('Egyptian','egyptian_roots.json',eg_skel),('Hurrian','hurrian_roots.json',gen_skel),('Hattic','hattic_roots.json',gen_skel)]:
    d=json.load(open(L+f)); sk=set(x for x in (fn(e.get('Consonantal_Root') or '') for e in d) if 2<=len(x)<=4)
    sets[f'{name} ({len(d)} roots)']=sk
# random control: same size and length mix as Semitic set, consonants drawn by Semitic frequency
cons=collections.Counter(c for r in rootset for c in r)
pool=[c for c,n in cons.items() for _ in range(n)]
random.seed(7); lens=[len(r) for r in rootset]; rnd=set()
while len(rnd)<len(rootset): rnd.add(''.join(random.choice(pool) for _ in range(random.choice(lens))))
sets['Random fake language (same size)']=rnd
def test(rs,N=500,minlen=2):
    def r_(perm=None):
        n=h=0
        for cs in words:
            sk=norm(skel(cs,perm))
            if len(sk)<minlen: continue
            n+=1; h+= sk in rs
        return h/max(n,1),n
    t,n=r_(); random.seed(20261206); ser=sorted(SER); xs=[]
    for i in range(N):
        p=ser[:]; random.shuffle(p); xs.append(r_(dict(zip(ser,p)))[0])
    ge=sum(x>=t for x in xs); return t,st.mean(xs),st.pstdev(xs),(ge+1)/(N+1),n,len(rs)
for minlen in (2,3):
    print(f'\n== words with >= {minlen} written consonants')
    for name,rs in sets.items():
        t,m,sd,p,n,k=test(rs,500,minlen)
        print(f'{name:36s} skeletons {k:4d} | true {t:.3f}  shuffled {m:.3f}±{sd:.3f}  z={(t-m)/sd if sd else 0:+.1f}  p≈{p:.3f}  (n={n})')
