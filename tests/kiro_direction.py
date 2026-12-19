import json,re,collections
d=json.load(open('/home/claude/dimino/repo/kaphtor/data/linear-a/corpus.json'))
NUM=re.compile(r'^[0-9]+$|^[¹²³⁴⁵⁶⁷⁸⁹⁰/]+$|^[0-9]+ ?[¹/]')
def is_num(w): return bool(re.match(r'^\d+$',w)) or w in ('¹⁄₂','¹⁄₄','J','E','F','K','L')
def lines(t):
    W=t.get('transliteratedWords') or []
    out=[[]]
    for w in W:
        if w=='\n': out.append([])
        else: out[-1].append(w)
    return [l for l in out if l]
def entries(t):
    """flat (word, number) pairs in reading order, plus raw tokens"""
    toks=[w for w in (t.get('transliteratedWords') or []) if w!='\n' and w!='𐄁']
    pairs=[];i=0
    while i<len(toks):
        w=toks[i]
        if re.search(r'[A-Z]',w) and i+1<len(toks) and re.match(r'^\d+$',toks[i+1]):
            pairs.append((w,int(toks[i+1]),i)); i+=2
        else: i+=1
    return toks,pairs
kiro_names=collections.defaultdict(list)  # name -> [(tablet, n)]
for k,t in d.items():
    toks,_=entries(t)
    if 'KI-RO' not in toks: continue
    i=toks.index('KI-RO')+1
    while i<len(toks) and toks[i] not in ('KU-RO','PO-TO-KU-RO'):
        w=toks[i]
        if re.search(r'[A-Z]',w) and '+' not in w and w==w.upper() and '-' in w and i+1<len(toks) and re.match(r'^\d+$',toks[i+1]):
            kiro_names[w].append((k,int(toks[i+1])))
        i+=1
print("tablets with KI-RO:", sum(1 for t in d.values() if 'KI-RO' in (t.get('transliteratedWords') or [])))
print("names listed under KI-RO:", len(kiro_names))
# other appearances
hits=[]
for name,occ in sorted(kiro_names.items()):
    kt={a for a,_ in occ}
    for k,t in d.items():
        if k in kt: continue
        toks,pairs=entries(t)
        if name in toks:
            amt=[n for w,n,_ in pairs if w==name]
            head=' '.join(toks[:2])
            hits.append((name,occ,k,amt,head,'KI-RO' in toks,t.get('scribe','')))
for h in hits: print(h[0],'| under KI-RO:',h[1],'| also on',h[2],'amt',h[3],'| opens:',h[4],'| that tablet has KI-RO:',h[5],'|',h[6])
print("names with another appearance:", len({h[0] for h in hits}))
# base rate: how often a name entry on an HT tablet carries 1
c=collections.Counter()
for k,t in d.items():
    if not k.startswith('HT'): continue
    _,pairs=entries(t)
    for w,n,_ in pairs:
        if '-' in w and '+' not in w: c[n==1]+=1
print("HT name-like entries:", sum(c.values()), "share with amount 1:", round(c[True]/sum(c.values()),3))
for k in ('HT122a','HT8b','HT95b','HT1','HT117a'):
    t=d[k]; print(k, '|', ' '.join(w for w in t['transliteratedWords'] if w!='\n')[:300])
