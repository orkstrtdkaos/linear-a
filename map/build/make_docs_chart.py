import re,sys,shutil,os
src=open('/home/claude/linear-a/map/index.html').read()
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
s=src
# --- content fixes ---
s=rep(s,'["ki-ro","owed, deficit","strong","Hagia Triada tablets"]','["ki-ro","a debt: owed; which way it runs is open","strong that it is a debt; direction open","Hagia Triada tablets"]')
s=rep(s,'In the totals, <i>ki-ro</i> behaves like "owed" or "short": what is still due.</p>','In the totals, <i>ki-ro</i> behaves like a debt: something still owed. Which way it runs, whether the house owed these men or they owed the house, the tablets alone don\'t say.</p>')
s=rep(s,"and the tablet doesn't say what the six owed.</p>","and the tablet doesn't say who owed whom, or what.</p>")
# --- header ---
s=rep(s,'<h1>Linear A: a sea chart of Minoan Crete</h1>\n<p>Nobody can read Linear A yet, but its tablets, its digs and our simulations still tell stories. Pick one, or drag the years along the bottom and explore.</p>\n<nav class="chips" id="chips" aria-label="Stories"></nav>',
'''<div class="topnav"><a href="../">← Linear A atlas</a><a href="./" data-m="chart">Sea chart</a><a href="notes.html" data-m="notes">Field notes</a><a href="model.html" data-m="model">Centuries model</a></div>
<h1 class="t-chart">Linear A: a sea chart of Minoan Crete</h1><h1 class="t-notes">Linear A: field notes</h1><h1 class="t-model">Linear A: the centuries model</h1>
<p class="t-chart">Nobody can read Linear A yet, but its tablets and digs still tell stories. Pick a chapter, or tap anything on the map.</p>
<p class="t-notes">The reference shelf behind the stories: our working lexicon, the ledgers' patterns, trade, the neighbours, and what our tests of the newest decipherment found.</p>
<p class="t-model">A simple model of Crete against the mainland, 2100 to 1300 BC, tied to the dated events. Change the settings and drag the years; if the palaces fall far from about 1450 BC, the settings disagree with history.</p>''')
s=rep(s,'<section class="stage" aria-label="Map and story">\n<div class="mapcol">','<section class="stage" aria-label="Map and story">\n<nav class="toc" id="chips" aria-label="Chapters"></nav>\n<div class="mapcol">')
s=rep(s,'<div class="layers" id="layers" role="group" aria-label="Map layers"></div></div>','<details class="laymenu"><summary>Layers</summary><div class="layers" id="layers" role="group" aria-label="Map layers"></div></details></div>')
s=rep(s,'<aside class="log" aria-live="polite"><div class="logscroll" id="logscroll">','<aside class="log" aria-live="polite"><label class="chsel"><span>Chapter</span><select id="chsel" aria-label="Choose a chapter"></select></label><div class="logscroll" id="logscroll">')
# --- CSS ---
css='''
/* atlas rebuild 2026-12-10: chapter list, layers menu, modes */
.topnav{display:flex;gap:16px;flex-wrap:wrap;font:500 14px Inter,sans-serif;margin-bottom:10px}
.topnav a{color:#cfdde4;text-decoration:none;border-bottom:1px solid transparent}.topnav a:hover{border-color:#cfdde4}
.topnav a.cur{color:#fff;border-color:var(--saff)}
.top{padding-block:16px 12px}.top h1{font-size:clamp(24px,2.6vw,34px)}.top p{margin:6px 0 4px;font-size:15px}
.t-notes,.t-model{display:none}
body.mode-notes .t-chart,body.mode-model .t-chart{display:none}
body.mode-notes h1.t-notes,body.mode-model h1.t-model{display:block}
body.mode-notes p.t-notes,body.mode-model p.t-model{display:block}
body.mode-notes .stage,body.mode-notes .timeband{display:none}
body.mode-chart .notes,body.mode-model .notes{display:none}
.stage{grid-template-columns:230px minmax(0,1fr) minmax(300px,380px)}
body.mode-model .stage{grid-template-columns:minmax(0,1fr) minmax(300px,400px)}
body.mode-model .toc,body.mode-model .chsel,body.mode-model .nav{display:none}
.toc{background:var(--sea2);display:flex;flex-direction:column;gap:2px;padding:10px 8px;overflow-y:auto;max-height:calc(min(64vh,640px) + 52px);counter-reset:ch}
.toc .chip{counter-increment:ch;display:block;width:100%;text-align:left;border:0;border-radius:6px;background:transparent;color:#dfe9ee;font:500 14px/1.3 Inter,sans-serif;padding:9px 10px 9px 34px;min-height:0;position:relative;white-space:normal}
.toc .chip::before{content:counter(ch);position:absolute;left:10px;top:9px;font:600 12px Inter,sans-serif;color:#8fb4c6}
.toc .chip:hover{background:#ffffff14}.toc .chip.on{background:var(--saff);color:#1b1407}.toc .chip.on::before{color:#1b1407}
.chsel{display:none;gap:8px;align-items:center;padding:10px 16px;border-bottom:1px solid var(--rule);font:600 13px Inter,sans-serif;color:var(--mut)}
.chsel select{flex:1;font:500 15px Inter,sans-serif;padding:8px;border-radius:6px;border:1px solid var(--rule);background:var(--panel);color:var(--ink)}
.mapcol{position:relative}
.laymenu{position:absolute;top:10px;left:10px;z-index:3;background:rgba(9,36,51,.9);border:1px solid #2f5d74;border-radius:8px;color:#dfe9ee;font:500 13px Inter,sans-serif;max-width:min(260px,70vw)}
.laymenu summary{cursor:pointer;padding:8px 12px;list-style:none}.laymenu summary::before{content:"☰  "}
.laymenu[open] summary{border-bottom:1px solid #2f5d74}
.laymenu .layers{display:flex;flex-direction:column;gap:4px;padding:8px;background:none;border:0}
.laymenu .lay{text-align:left;width:100%}
body.mode-chart .tbfig{height:62px}body.mode-chart .tkey{display:none}
body.mode-chart .tbnote{font-size:13px}
.storylink{display:block;margin:14px 0 6px;padding:12px 14px;border-radius:8px;background:var(--panel);border-left:4px solid var(--saff);font:600 15px Inter,sans-serif;text-decoration:none}
.storylink small{display:block;font-weight:400;color:var(--mut);margin-top:2px}
@media(max-width:860px){.stage{grid-template-columns:1fr}.toc{display:none}.chsel{display:flex}.mapwrap{min-height:52vh}
 body.mode-model .stage{grid-template-columns:1fr}}
'''
s=rep(s,'@media (prefers-reduced-motion:reduce)','\n'+css+'\n@media (prefers-reduced-motion:reduce)')
s=rep(s,'t:"What Kupanu owed"','t:"Kupanu and ki-ro"')
s=rep(s,'and on one from Phaistos.</p>','and on one catalogued as from Phaistos, PH(?) 31, though even its findspot is in doubt.</p>')
s=rep(s,'.t-notes,.t-model{display:none}','.t-notes,.t-model{display:none}\nbody.mode-notes .notes>h2,body.mode-notes .notes>p{display:none}')
# --- JS ---
s=rep(s,"{id:\"yours\",t:\"Your turn\"","{id:\"yours\",t:\"Your turn\"")
s=rep(s,"/* ---------- map ---------- */","""const MODE=document.body.dataset.mode||'chart';document.body.classList.add('mode-'+MODE);
for(const a of document.querySelectorAll('.topnav a[data-m]'))a.classList.toggle('cur',a.dataset.m===MODE);
if(MODE==='chart'){const k=CH.findIndex(c=>c.id==='yours');if(k>=0)CH.splice(k,1);}
if(MODE==='model'){const keep=CH.filter(c=>c.id==='yours');CH.length=0;CH.push(...keep);}
const STORY={kupanu:['../kupanu/','Kupanu, counted in clay','The full story, told from his seven tablets'],madi:['../kupanu/','Kupanu, counted in clay','Ma-di and Kupanu, told from the tablets'],thera:['../akrotiri/','The West House','A family in the town the volcano buried'],scepter:['../iouktas/','The rod and the mountain','The ivory sceptre and the words on Iouktas']};
/* ---------- map ---------- */""")
s=rep(s,"el.innerHTML=`<div class=\"era\">${esc(c.era)}</div><h2>${esc(c.t)}</h2>${c.body}${widget(c.widget)}${c.after||''}${tabsHTML(c.tabs)}${figs(c.figs)}`;",
"const sl=STORY[c.id];el.innerHTML=`<div class=\"era\">${esc(c.era)}</div><h2>${esc(c.t)}</h2>${c.body}${widget(c.widget)}${c.after||''}${sl?`<a class=\"storylink\" href=\"${sl[0]}\">Read the story: ${sl[1]} →<small>${sl[2]}</small></a>`:''}${tabsHTML(c.tabs)}${figs(c.figs)}`;")
s=rep(s,"for(const[j,b]of[...$('chips').children].entries()){b.classList.toggle('on',j===st.ch);b.setAttribute('aria-current',j===st.ch?'true':'false');}",
"for(const[j,b]of[...$('chips').children].entries()){b.classList.toggle('on',j===st.ch);b.setAttribute('aria-current',j===st.ch?'true':'false');}$('chsel').value=String(st.ch);")
s=rep(s,"for(const b of $('chips').children)b.onclick=()=>setChapter(+b.dataset.i);",
"for(const b of $('chips').children)b.onclick=()=>setChapter(+b.dataset.i);\n$('chsel').innerHTML=CH.map((c,i)=>`<option value=\"${i}\">${i+1}. ${esc(c.t)}</option>`).join('');$('chsel').onchange=e=>setChapter(+e.target.value);")
s=rep(s,"h+=`<path d=\"${area('C')}\"","if(MODE!=='chart')h+=`<path d=\"${area('C')}\"")
s=rep(s,"const start=Math.max(0,CH.findIndex(c=>'#'+c.id===location.hash));\nsetChapter(start);",
"const start=Math.max(0,CH.findIndex(c=>'#'+c.id===location.hash));\nif(MODE!=='notes')setChapter(start);")
s=rep(s,"const ro=new ResizeObserver(()=>{baseKey='';draw();drawBand();});ro.observe(svg);ro.observe(tb);","const ro=new ResizeObserver(()=>{if(MODE==='notes')return;baseKey='';draw();drawBand();});ro.observe(svg);ro.observe(tb);")
s=rep(s,"fetch('land-50m.json')","if(MODE!=='notes')fetch('land-50m.json')")
for mode,fn,title in [('chart','index.html','Linear A sea chart'),('notes','notes.html','Linear A field notes'),('model','model.html','Linear A: the centuries model')]:
    t=s.replace('<title>Linear A sea chart</title>',f'<title>{title}</title>').replace('<body>',f'<body data-mode="{mode}">',1)
    open(f'/home/claude/linear-a/docs/chart/{fn}','w').write(t)
print('ok')
