# Run 7 (2026-12-09): language tests against a Greek control. Pre-registered in notes/PREREG_GREEK_CONTROL.md.
exec(open('/home/claude/dimino/scripts/nulltest2.py').read().split("def test(")[0])
import csv, re, collections, json, numpy as np
NUM=re.compile(r'^[\d¹²³⁴⁵⁶⁷⁸⁹⁰⁄₀-₉ ≈½]+$')
COMM=re.compile(r'^(GRA|VIN|OLE|OLIV|NI|CYP|FAR|HIDE|AES|CAP|OVIS|SUS|BOS|ARB|LANA|TELA|\*30[4-9]|\*31\d|\*4\d\d|\*5\d\d|\*1\d\d)')
SACRED_SUP=('stone vessel','stone-vessel','metal','stone object','libation','gold','silver','clay vessel','stone','ladle')
def clean(w): return w.strip('[]? ')
def keyA(w):
    sg=w.split('-'); cs=[sign_cons(x) for x in sg]
    return tuple(cs) if 2<=len(sg)<=4 and all(c is not None for c in cs) else None
docs=collections.defaultdict(set); before_num=collections.Counter(); onsacred=collections.Counter()
A={'All words':set(),'Names (hapax list entries)':set(),'Vocabulary (3+ documents)':set(),'Commodity words':set(),'Tablet headings':set()}
for k,r in corpus.items():
    ws=[clean(w) for w in r.get('transliteratedWords',[]) if w not in ('𐄁','\n','')]
    sup=(r.get('support') or '').lower()
    sacred=any(s in sup for s in SACRED_SUP) and 'tablet' not in sup
    for i,w in enumerate(ws):
        if '-' not in w: continue
        nxt=ws[i+1] if i+1<len(ws) else ''
        docs[w].add(k)
        if sacred: onsacred[w]+=1
        if NUM.match(nxt): before_num[w]+=1
        kk=keyA(w)
        if not kk: continue
        A['All words'].add(kk)
        if 'tablet' in sup and not sacred:
            if COMM.match(nxt): A['Commodity words'].add(kk)
            if i==0: A['Tablet headings'].add(kk)
for w,ds in docs.items():
    kk=keyA(w)
    if not kk: continue
    if len(ds)==1 and before_num[w]>=1 and onsacred[w]==0: A['Names (hapax list entries)'].add(kk)
    if len(ds)>=3: A['Vocabulary (3+ documents)'].add(kk)
B={'All':set(),'Names':set(),'Vocabulary':set()}
for r in csv.DictReader(open('/home/claude/dimino/linb/shannon_Linear_B_Lexicon.csv')):
    kk=keyA(r['transcription'].strip().upper().strip('-'))
    if not kk: continue
    d=r['definition'].lower(); B['All'].add(kk)
    if 'anthroponym' in d: B['Names'].add(kk)
    if not any(t in d for t in ('anthroponym','toponym','theonym','ethnic')): B['Vocabulary'].add(kk)
PAIR={'All words':'All','Names (hapax list entries)':'Names','Vocabulary (3+ documents)':'Vocabulary','Commodity words':'Vocabulary','Tablet headings':'Vocabulary'}
LANGS={k.split(' (')[0]:v for k,v in sets.items() if not k.startswith('Random')}
def sks(keys): return [norm(skel(k,None)) for k in keys]
def test(ak,bk,rs,P=2000,seed=20261209):
    a=[s for s in sks(ak) if len(s)>=2]; b=[s for s in sks(bk) if len(s)>=2]
    strata=sorted(set(len(s) for s in a))
    rng=np.random.default_rng(seed); obs=0.0; null=np.zeros(P); nA=len(a); rateA=np.mean([s in rs for s in a]); rateB_w=0.0
    for L in strata:
        ha=np.array([s in rs for s in a if len(s)==L],float); hb=np.array([s in rs for s in b if len(s)==L],float)
        if len(hb)==0: continue
        w=len(ha)/nA; obs+=w*(ha.mean()-hb.mean()); rateB_w+=w*hb.mean()
        pool=np.concatenate([ha,hb])
        for i in range(P):
            p=rng.permutation(pool); null[i]+=w*(p[:len(ha)].mean()-p[len(ha):].mean())
    pval=(np.sum(null>=obs)+1)/(P+1)
    return dict(nA=nA,nB=len(b),A=rateA,B_matched=rateB_w,diff=obs,p=pval)
rows=[]
for g,ak in A.items():
    for lang,rs in LANGS.items():
        r=test(ak,B[PAIR[g]],rs); r.update(group=g,lang=lang,control=PAIR[g]); rows.append(r)
import pandas as pd
df=pd.DataFrame(rows)[['group','control','lang','nA','nB','A','B_matched','diff','p']]
df['verdict']=np.where(df.p<0.002,'FINDING',np.where(df.p<0.05,'hint','none'))
df.to_csv('greek_control_results.csv',index=False)
pd.set_option('display.width',200); print(df.round(3).to_string(index=False))
