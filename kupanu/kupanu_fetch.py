import re, json, urllib.parse, subprocess, html
def get(url):
    return subprocess.run(['curl','-s',url],capture_output=True,text=True).stdout
def parse(doc):
    q=urllib.parse.quote(doc)
    base=f'https://sigla.phis.me/document/{q}/'
    sv=get(base); wv=get(base+'index-word.html')
    vb=re.search(r'viewBox="0 0 (\d+) (\d+)"',sv)
    W,H=(int(vb.group(1)),int(vb.group(2))) if vb else (None,None)
    signs=[]
    for m in re.finditer(r'href="[^"]*index-(\d+)\.html"><rect[^>]*class="sign ([a-z]+)[^"]*"[^>]*x="(-?\d+)" y="(-?\d+)" width="(\d+)" height="(\d+)"',sv):
        signs.append(dict(i=int(m.group(1)),cls=m.group(2),x=int(m.group(3)),y=int(m.group(4)),w=int(m.group(5)),h=int(m.group(6))))
    labels={}
    for m in re.finditer(r'id="occ-(\d+)"[^>]*>(.*?)</div>',sv,re.S):
        labels[int(m.group(1))]=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m.group(2)))).strip()[:60]
    for s in signs: s['label']=labels.get(s['i'],'')
    words=[]
    for m in re.finditer(r'<a class="(?:even|odd) word" href="[^"]*index-word-(\d+)\.html">(.*?)</a>',wv,re.S):
        rs=[tuple(map(int,r)) for r in re.findall(r'x="(-?\d+)" y="(-?\d+)" width="(\d+)" height="(\d+)"',m.group(2))]
        words.append(dict(i=int(m.group(1)),rects=rs))
    for m in re.finditer(r'id="word-(\d+)"[^>]*>(.*?)</div>',wv,re.S):
        t=re.sub(r'<[^>]+>',' ',m.group(2)); t=re.search(r':\s*(.*?)\s*\(',t)
        for w in words:
            if w['i']==int(m.group(1)) and t: w['text']=re.sub(r'\s+','',t.group(1))
    return dict(doc=doc,W=W,H=H,signs=signs,words=words)
docs=['HT 1','HT 3','HT 49a','HT 88','HT 117a','HT 122a','PH 31a','HT 13','HT 94b','HT 118','HT 85a','HT 97a']
out={d:parse(d) for d in docs}
json.dump(out,open('/home/claude/kupanu/sigla_boxes.json','w'))
for d,v in out.items():
    print(d, v['W'],v['H'], len(v['signs']),'signs', [w.get('text') for w in v['words']])
