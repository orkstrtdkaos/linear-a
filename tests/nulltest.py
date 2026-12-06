import json, re, random, collections, sys, unicodedata
D='/home/claude/dimino/data/'
corpus=json.load(open(D+'kaphtor_corpus.json'))
roots=json.load(open(D+'kaphtor_semitic_roots.json'))['roots']

# --- Semitic consonant -> Linear A series (lenient merges, as Linear A spelling would force)
SEM={'p':'P','b':'P','f':'P','ṗ':'P',
     't':'T','ṭ':'T','ṯ':'T','θ':'T','ṣ':'T',   # Di Mino writes emphatic ṣ with the T-series
     'd':'D','ḏ':'D','ð':'D','δ':'D','ḍ':'D',
     'k':'K','g':'K','q':'K','ḳ':'K',
     'm':'M','n':'N','r':'R','l':'R','y':'J','w':'W',
     's':'S','š':'S','ś':'S','z':'S','ŝ':'S','ṡ':'S','ẓ':'S','ź':'S','c':'S','č':'S','ǯ':'S','ṯ̣':'S'}
LAR=set("ʾʿhḥḫġʔʕħxɣ'")
def root_skel(ps):
    s=unicodedata.normalize('NFC',ps.lower())
    s=s.split('/')[0].split(',')[0]
    out=[]; i=0
    vowels=set('aeiouāēīōūăĕĭŏŭâêîôûə')
    for ch in s:
        if ch in vowels or ch in '*-()?. ̆̄': continue
        if ch in LAR: continue
        if ch in SEM: out.append(SEM[ch])
    return ''.join(out)
RS=collections.Counter()
for r in roots:
    sk=root_skel(r.get('ps',''))
    if 2<=len(sk)<=4: RS[sk]+=1
rootset=set(RS)
print('Proto-Semitic roots',len(roots),'distinct skeletons used',len(rootset))

# --- Linear A words -> sign series
SER={'D','J','K','M','N','P','Q','R','S','T','W','Z'}
def sign_cons(s):
    s=re.sub(r'[₀-₉\d]','',s).upper()
    if s in ('A','E','I','O','U'): return ''
    if re.fullmatch(r'[A-Z]{1,3}',s) and s[-1] in 'AEIOU':
        c=s[:-1]
        if c in ('NW','TW','DW','PT','RJ'): c=c[0]
        if c in SER: return c
    return None   # unknown / logogram
words=set()
for k,r in corpus.items():
    for w in r.get('transliteratedWords',[]):
        w=w.strip('[]? ')
        if '-' not in w or '*' in w or '+' in w or '[' in w or ']' in w: continue
        sg=w.split('-')
        if not 2<=len(sg)<=4: continue
        cs=[sign_cons(x) for x in sg]
        if any(c is None for c in cs): continue
        words.add(tuple(cs))
words=sorted(words)
print('distinct Linear A sign groups (2-4 signs, all values known)',len(words))

def skel(cs,perm=None):
    return ''.join((perm[c] if perm else c) for c in cs if c)
def norm(sk):  # Q merges into K (Semitic k/g/q all land on K above); Z into S
    return sk.replace('Q','K').replace('Z','S')
def rate(perm=None):
    strict=len_=0
    for cs in words:
        sk=norm(skel(cs,perm))
        if len(sk)<2: continue
        len_+=1
        hit = sk in rootset or any(rt.startswith(sk) and len(rt)==len(sk)+1 for rt in ())
        if sk in rootset: strict+=1
    return strict/len_, len_
def rate_lenient(perm=None):
    # final consonant may go unwritten (KA-PA = kapar)
    n=h=0
    pref=set(r[:-1] for r in rootset if len(r)>=3)
    for cs in words:
        sk=norm(skel(cs,perm))
        if len(sk)<2: continue
        n+=1
        if sk in rootset or sk in pref: h+=1
    return h/n
true_s,n=rate(); true_l=rate_lenient()
print(f'TRUE values: strict match {true_s:.3f}, lenient {true_l:.3f}  (n={n} words with >=2 consonants)')
random.seed(20261206)
ser=sorted(SER)
S=[];L=[]
for i in range(int(sys.argv[1]) if len(sys.argv)>1 else 1000):
    p=ser[:]; random.shuffle(p); perm=dict(zip(ser,p))
    S.append(rate(perm)[0]); L.append(rate_lenient(perm))
import statistics as st
def rep(name,t,xs):
    ge=sum(1 for x in xs if x>=t)
    print(f'{name}: true {t:.3f} | shuffled mean {st.mean(xs):.3f} sd {st.pstdev(xs):.3f} max {max(xs):.3f} | shuffles >= true: {ge}/{len(xs)} (p≈{(ge+1)/(len(xs)+1):.3f})')
rep('strict',true_s,S); rep('lenient',true_l,L)
