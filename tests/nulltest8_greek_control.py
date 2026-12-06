# Run 6b: score each Linear A set against same-size random samples of Linear B (known Greek).
# Question: does Linear A match language X more than a Greek text of the same size does?
# Run 6a (nulltest7.py) showed that the fake-language null is too easy: Greek itself "matches"
# Semitic, Egyptian and pre-Greek at +2 to +5 sd over fakes. So Greek is the control here.
# Linear B list: Nacryos/ancient-scripts-datasets, data/training/raw/linear_b/shannon_Linear_B_Lexicon.csv (MIT).
import os, csv, json, collections, random, statistics as st
import pandas as pd
src=open('/home/claude/linear-a/tests/nulltest6.py').read().split("def fakes_for")[0]
exec(src)  # corpus, sign_cons, skel, norm, SER, sets, F (fields), LANGS incl. Pre-Greek, key()
SITE=collections.defaultdict(set)
for k,r in corpus.items():
    for w in r.get('transliteratedWords',[]):
        w=w.strip('[]? ')
        kk=key(w) if '-' in w else None
        if kk: SITE[r.get('site') or '?'].add(kk)
lbn,lbt,lbv=set(),set(),set()
for r in csv.DictReader(open('/home/claude/dimino/linb/shannon_Linear_B_Lexicon.csv')):
    kk=key(r['transcription'].strip()); d=r['definition'].lower()
    if not kk: continue
    (lbn if 'anthroponym' in d else lbt if ('toponym' in d or 'ethnic' in d) else lbv).add(kk)

def zperm(ws,rs,N=60,seed=99):
    ws=list(ws)
    def rate(perm=None):
        n=h=0
        for cs in ws:
            sk=norm(skel(cs,perm))
            if len(sk)<2: continue
            n+=1; h+= sk in rs
        return h/n if n else 0
    t=rate(); rr=random.Random(seed); ser=sorted(SER); xs=[]
    for i in range(N):
        p=ser[:]; rr.shuffle(p); xs.append(rate(dict(zip(ser,p))))
    sd=st.pstdev(xs); return (t-st.mean(xs))/sd if sd else 0.0

LBall=lbn|lbt|lbv
groups=[('field','List entries (people, places)',F['List entries (before a number: people, places)'],lbn,'LB names'),
 ('field','Commodity words',F['Commodity words (before a goods sign)'],lbv,'LB vocabulary'),
 ('field','Tablet headings',F['Tablet headings'],lbv,'LB vocabulary'),
 ('field','Ritual words',F['Ritual (libation tables, votives)'],lbv,'LB vocabulary'),
 ('field','Labels on objects',F['Labels on vessels and objects'],lbv,'LB vocabulary'),
 ('site','Hagia Triada',SITE['Haghia Triada'],LBall,'LB all'),
 ('site','Zakros',SITE['Zakros'],LBall,'LB all'),
 ('site','Khania',SITE['Khania'],LBall,'LB all'),
 ('site','Knossos + Arkhanes',SITE['Knossos']|SITE['Arkhanes'],LBall,'LB all'),
 ('site','Phaistos',SITE['Phaistos'],LBall,'LB all'),
 ('site','East Crete (Palaikastro, Petras)',SITE['Palaikastro']|SITE['Petras'],LBall,'LB all'),
 ('site','Sanctuaries (Iouktas, Syme)',SITE['Iouktas']|SITE['Syme'],LBall,'LB all')]
rows=[]; K=25
for kind,name,S,ctrl,cname in groups:
    S=list(S); n=len(S); pool=sorted(ctrl)
    subs=[random.Random(500+j).sample(pool,min(n,len(pool))) for j in range(K)]
    for lang,rs in LANGS.items():
        za=zperm(S,rs); zb=[zperm(s,rs) for s in subs]
        m,sd=st.mean(zb),st.pstdev(zb) or 1
        rows.append(dict(kind=kind,set=name,n=n,control=cname,lang=lang,z_LA=round(za,2),z_Greek_mean=round(m,2),
                         excess_over_Greek=round((za-m)/sd,2),greek_beats_or_ties=sum(q>=za for q in zb)))
R=pd.DataFrame(rows); R.to_csv('linearA_vs_greek_control.csv',index=False)
print(R.pivot_table(index=['kind','set','n'],columns='lang',values='excess_over_Greek',sort=False).round(2).to_string())
