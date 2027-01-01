"""Does KI-RO's figure being 'the smaller one' mean anything? (Aevi, free block 174, 2027-01-01)
Usage: python3 kiro_chance_check.py corpus.json   (Kaphtor, data/linear-a/corpus.json)
Whole numbers only; fraction signs are ignored."""
import json, re, sys
d = json.load(open(sys.argv[1]))
TOTAL = {'KU-RO', 'PO-TO-KU-RO'}
toks = lambda t: [w for w in (t.get('transliteratedWords') or []) if w != '\n']
whole = lambda w: bool(re.fullmatch(r'\d+', w))
def figures(T):
    out, label, after_total = [], None, False
    for w in T:
        if whole(w): out.append(('KU-RO' if after_total else label, int(w))); after_total = False
        elif re.search(r'[A-Z]|\*', w): label = w; after_total = (w in TOTAL) or (after_total and '-' not in w)
    return out
FIVE = {'HT123+124a': 93, 'HT123+124b': 20, 'HT1': 'sum', 'HT15': 'largest', 'HT34': 'largest'}
joint = 1
for k, how in FIVE.items():
    f = [(l, n) for l, n in figures(toks(d[k])) if l not in TOTAL]
    ki = max(n for l, n in f if l == 'KI-RO'); oth = [n for l, n in f if l != 'KI-RO']
    ok = 0
    for i, n in enumerate(oth):
        rest = oth[:i] + oth[i+1:]
        ok += n < (how if isinstance(how, int) else sum(rest) if how == 'sum' else max(rest))
    joint *= ok / len(oth)
    print(f"{k}: KI-RO {ki}; other lines {oth}; {ok} of {len(oth)} also pass; KI-RO is larger than {sum(n < ki for n in oth)} of {len(oth)}")
print('chance one ordinary line from each tablet passes all five:', round(joint, 2))
n = a = b = 0
for k, t in d.items():
    if not k.startswith('HT') or 'KI-RO' in toks(t): continue
    e = [x for l, x in figures(toks(t)) if l not in TOTAL]
    if len(e) < 3: continue
    for i, x in enumerate(e):
        r = e[:i] + e[i+1:]; n += 1; a += x < sum(r); b += x < max(r)
print(f"Hagia Triada, {n} ordinary lines: {a/n:.0%} smaller than the sum of the rest, {b/n:.0%} smaller than the largest other")
for k in ('HT117a', 'HT88', 'HT94b'):
    T = toks(d[k]); i = T.index('KI-RO'); j = T.index('KU-RO', i)
    print(k, 'under KI-RO:', sum(int(w) for w in T[i:j] if whole(w)), 'KU-RO:', T[j+1])
