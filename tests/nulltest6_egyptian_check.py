exec(open('/home/claude/linear-a/tests/nulltest6.py').read().split("FK={l:fakes_for")[0])
import json
L='/home/claude/dimino/repo/kaphtor/data/linear-a/'
d=json.load(open(L+'egyptian_roots.json'))
def eg2(raw,yod):
    s=unicodedata.normalize('NFC',raw.lower());out=[]
    for ch in s:
        if ch in 'ꜣꜥhḥḫẖ': continue
        if ch in ('i','j','y'):
            if yod: out.append('J')
            continue
        if ch in MAP and MAP[ch]: out.append(MAP[ch])
    return ''.join(out)
variants={'Egyptian, yod kept':set(x for x in (eg2(e.get('Consonantal_Root') or '',1) for e in d) if 2<=len(x)<=4),
          'Egyptian, yod dropped':set(x for x in (eg2(e.get('Consonantal_Root') or '',0) for e in d) if 2<=len(x)<=4),
          'Egyptian, 3+ consonants only':set(x for x in (eg2(e.get('Consonantal_Root') or '',1) for e in d) if 3<=len(x)<=4)}
for name,rs in variants.items():
    fk=fakes_for(rs); print('\n',name,len(rs))
    for f in ['Commodity words (before a goods sign)','Tablet headings','Ritual (libation tables, votives)','List entries (before a number: people, places)']:
        zt,t,n=z(F[f],rs); fz=[z(F[f],x)[0] for x in fk]; print(f'   {f[:30]:30s} excess {(zt-st.mean(fz))/(st.pstdev(fz) or 1):+.2f}  fakes>=real {sum(q>=zt for q in fz)}/30  match {t:.2f}')
