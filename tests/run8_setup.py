# Shared setup for Runs 7-8: loads Linear A (Di Mino corpus), Linear B lexicon (Greek control),
# Eteocretan inscriptions, pre-Greek glosses and Greek cognates, in consonant-vowel form.
import os, csv, json, re, random, collections, unicodedata, statistics as st
import numpy as np, pandas as pd
exec(open('/home/claude/linear-a/tests/nulltest8_greek_control.py').read().split("def zperm")[0])
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
def parse(word):
    out=[]
    for s in word.split('-'):
        s=s.translate(SUB).upper().strip('[]?⸤⸥ ')
        s=re.sub(r'\d+$','',s)
        m=re.fullmatch(r'([BCDGHJKLMNPQRSTWZ]*)([AEIOU])',s)
        if not m: return None
        out.append((m.group(1).replace('L','R'),m.group(2)))
    return tuple(out) if len(out)>=2 else None
LAw=set()
for r in corpus.values():
    for w in r.get('transliteratedWords',[]):
        w=w.strip('[]? ')
        if '-' in w:
            p=parse(w)
            if p: LAw.add(p)
LBw={}
for r in csv.DictReader(open('/home/claude/dimino/linb/shannon_Linear_B_Lexicon.csv')):
    p=parse(r['transcription'].strip())
    if p: LBw.setdefault(p,r['definition'])
LA=sorted(LAw); LB=sorted(LBw); V='AEIOU'
def vowel_profile(ws,pos=None):
    c=collections.Counter()
    for w in ws:
        sy=w if pos is None else ([w[-1]] if pos=='final' else ([w[0]] if pos=='initial' else w[1:-1]))
        for _,v in sy: c[v]+=1
    t=sum(c.values()); return {v:c[v]/t for v in V}
def strip(s): return ''.join(ch for ch in unicodedata.normalize('NFD',s) if not unicodedata.combining(ch)).lower()
VM={'α':'A','ε':'E','η':'E','ι':'I','ο':'O','ω':'O','υ':'U'}
E=json.load(open('/home/claude/dimino/repo/kaphtor/data/linear-a/eteocretan_inscriptions.json'))['inscriptions']
E_keep=[e for e in E if e['status']!='PROVEN_FAKE' and e['relationship_to_linear_a']!='eteocypriote_control_only']
pg_words=[k.split(':',1)[1] for k in G]
pgw_set=set(strip(w) for w in pg_words)
gk_words=[w for w in re.findall(r'[Ͱ-Ͽἀ-῿]+',' '.join(LBw.values())) if len(w)>=3 and strip(w) not in pgw_set]
END=re.compile(r'(ιον|οσ|ον|ισ|ασ|ησ|υσ|ια|ευσ|ων|ω|η|α|ο|ι|σ|ν)$')
fmt=lambda w:'-'.join(c.lower()+v.lower() for c,v in w)
