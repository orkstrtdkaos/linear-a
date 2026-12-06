const $=id=>document.getElementById(id);
SIM.reset();
const esc=_esc;
const VIEWS={east:[[20.2,29.6],[37,41.4]],wide:[[20.5,24],[46.5,41.8]],aegean:[[21.6,34.2],[28.6,38.6]],crete:[[23.45,34.7],[26.4,35.72]],south:[[23.6,34.55],[25.4,35.45]],central:[[24.55,34.95],[25.75,35.42]]};
const LAYERS=[{id:"sites",n:"Tablets and finds",c:"var(--clay)"},{id:"lanes",n:"Sea lanes",c:"var(--route)"},{id:"partners",n:"Trade partners",c:"var(--saff)"},{id:"neigh",n:"Neighbours",c:"var(--vio)"},{id:"fleet",n:"Fleet",c:"var(--blue)"},{id:"rings",n:"Shared rings",c:"var(--ochre)"},{id:"digs",n:"Recent digs",c:"#fff"},{id:"life",n:"Daily life",c:"var(--grn)"}];
const LANE_OPEN={"East to the Levant":-1780,"South to Egypt":-1920,"Straight to Cyprus":-1780,"North to the mainland":-2100,"Up the Cyclades":-1720,"Into the east Aegean":-1650};
const OFFLAB=new Set(['Miletus','Kythera','Thera (Akrotiri)','Samothrace','Kea','Troy','Tel Haror','Melos']);
const LOFF={Knossos:[9,-5,'start'],Phaistos:[9,15,'start'],Archanes:[0,17,'middle'],'Mount Juktas':[-9,4,'end'],Tylissos:[-8,-6,'end'],Kommos:[-9,12,'end'],Petsophas:[0,-10,'middle'],Gournia:[0,-10,'middle']};
const fmt=y=>Math.abs(Math.round(y))+' BC';
let RUN=runLong(O);const at=y=>RUN.series[Math.max(0,Math.min(800,Math.round(y)+2100))];
const st={ch:0,year:-1500,view:'east',box:VIEWS.east,on:new Set(['sites','lanes','partners']),card:null,focus:null,ring:null,sim:false};
let land=null,proj=null;
const svg=$('map'),tb=$('tb');

/* ---------- the stories ---------- */
const CH=[
{id:"start",t:"An island that kept accounts",era:"c. 1800–1450 BC",year:-1500,view:"east",on:["sites","lanes","partners"],
body:`<p>For about 350 years, scribes on Crete wrote in a script we call Linear A. Roughly 1,500 inscriptions survive. Most are a few lines on clay, and most come from one country house at Hagia Triada.</p><p>We can sound the signs out, because the Mycenaean Greeks borrowed them for Linear B. Sounded out, it's a language nobody recognises.</p><p>This chart gathers what the tablets, the digs and our own simulations say. Each story moves the map and the years. Tap anything on the map for its card, or drag the band along the bottom and watch Crete's world change.</p>`,figs:["tablet"]},
{id:"kauda",t:"A jar of wine from Kauda",era:"Tablet HT 13, c. 1450 BC",year:-1460,view:"south",on:["sites","lanes","life"],focus:[24.08,34.84],
body:`<p>HT 13 opens with <i>ka-u-de-ta</i> and the wine sign. Our reading: "from the Kaudans". Kauda (Gavdos) is the small island south of Crete, on the sailing lane to Egypt.</p><p>The tablet lists six entries and a <i>ku-ro</i>, a total, of 130½ units. That's about 3,800 litres by Linear B's measure. One line is damaged. The sum only works if the damaged entry was 5, not 5½. Try it:</p>`,widget:"sum",
after:`<p>Could Kauda fill that jar? A survey of Gavdos found prehistoric loom weights and spindle whorls across the island: herders and weavers. In our year simulation, 300 islanders with a tenth of a hectare of vines each could spare about 155 units a year. A modest island could have paid this tablet.</p>`,figs:["grapes"]},
{id:"fleet",t:"Seven ships in a fresco",era:"Akrotiri, before the eruption",year:-1620,view:"aegean",on:["sites","lanes","fleet"],focus:[25.4,36.35],
body:`<p>On a wall at Akrotiri, on Thera, a painter showed a fleet arriving at a harbour town: fourteen craft, seven of them large oared ships. That is one town's navy, painted from life.</p>`,widget:"fleet",
after:`<p>The tablets know ships too. On HT 94 a ship sign is counted after groups of men, with 20 beside it: a crew. The year simulation sends crews of 20 and feeds them from the palace stores.</p>`,figs:["flotilla2","flotilla"]},
{id:"year",t:"One year at sea",era:"A Neopalatial year, simulated week by week",year:-1500,view:"east",on:["partners"],sim:true,
body:`<p>Crete has almost no copper or tin, so every bronze sickle depends on ships. Watch a year go by: harvests in summer, wine in autumn, ships out from spring to autumn with cloth, oil and wine, home with copper, tin and grain. Every consignment gets sealed, and the seals pile up as paperwork.</p>`,widget:"sim",
after:`<p>What the run says about the finds. Zakros only gets its real share of the paperwork when it works as a gateway, sealing other towns' trade. Knossos and Malia should hold a quarter and an eighth of the island's records, yet the finds give them 6% and 0.3%. Their late archives didn't survive. Hagia Triada burned, so its archive did.</p>`,figs:["ingot"]},
{id:"thera",t:"The mountain that blew",era:"Thera erupts, c. 1610 BC (contested: 1627–1525)",year:-1615,view:"aegean",on:["sites","lanes","fleet"],focus:[25.4,36.4],play:[-1625,-1590],
body:`<p>Thera exploded in one of the largest eruptions humans have seen and buried Akrotiri under ash. Oddly, the ash is why we have Akrotiri's sealed documents: they were never baked, but nothing disturbed them.</p><p>In the long-run model the eruption halves Crete's fleet, cuts the Cyclades lane and ruins harvests for years. Then Crete recovers.</p>`,widget:"thera",
after:`<p>The dates agree with the model: about 150 years separate the eruption from the fires that ended the palaces. The volcano weakened Crete. The mainland's rise decided it.</p>`,figs:["saffron"]},
{id:"rings",t:"Rings that travel",era:"Sealings, c. 1500–1450 BC",year:-1460,view:"crete",on:["sites","rings"],
body:`<p>Minoan officials sealed documents with gold signet rings. The same ring's impression turns up at several sites: one hand, or one office, reaching across the island.</p><p>Hagia Triada sits in every ring we drew, partly because it has the most sealings in which to find a match. Akrotiri's sealings were stamped somewhere else and shipped in. Authority crossed the sea as a lump of clay.</p>`,widget:"rings",
after:`<p>Zakros holds about 555 sealings, and 486 of them are flat-based nodules, the kind that sealed folded documents. That's paperwork arriving: Zakros as a gateway, again. Same-ring impressions are known from about 13 Cretan sites, plus Samothrace and four Mycenaean contexts.</p>`,figs:["harvester"]},
{id:"people",t:"People in the ledgers",era:"Hagia Triada, c. 1450 BC",year:-1460,view:"central",on:["sites","life"],focus:[24.792,35.059],
body:`<p>The tablets count people the way they count wine and figs. On HT 94, groups of men and a ship's crew sit beside figs and wine, then names at one unit each, then a total. A bare 1 after a name is one unit of a resource.</p>`,widget:"people",
after:`<p>Who were they? Linear A has no readable word for slave, so free workers, dependants and the unfree can't be told apart. Klee's note on this chart's stability figure: when we say Crete's palaces ran 450 calm years, that was the palaces' calm. The people counted alongside the goods left no record of how stable their lives were.</p>`,figs:["harvester"]},
{id:"neigh",t:"Neighbours burn, Crete sails on",era:"1800–1450 BC",year:-1761,view:"wide",on:["neigh","lanes","partners"],play:[-1790,-1450],
body:`<p>Around Crete, empires rose and fell. Hammurabi destroyed Mari, whose letters name Crete as Kaptara. Hittite kings sacked Aleppo and Babylon, then murdered each other for decades. Egypt split under the Hyksos, then reunited and marched to the Euphrates.</p><p>Crete traded with every Egyptian regime, the Hyksos included. Press play and watch the circles shift.</p>`,widget:"neigh",figs:["kamares"]},
{id:"fall",t:"Walls, fire and a new script",era:"c. 1490–1375 BC",year:-1455,view:"crete",on:["sites","fleet","digs"],play:[-1480,-1370],
body:`<p>Decades before 1450 BC, Minoan towns started building walls. Then a wave of fires burned every palace except Knossos. Those fires baked the clay tablets hard, which is the only reason we can read the Hagia Triada, Zakros and Khania archives today.</p><p>Mycenaean Greeks ruled from Knossos, writing Linear B. In a Theban tomb, Cretan envoys' breechcloths were painted over with kilts. A 2025 find at Iklaina, on the mainland, suggests Linear B was already in use by about 1480–1470 BC.</p>`,widget:"fall",
after:`<p>Knossos itself fell around 1375 BC. Linear A lingered a little in non-administrative use, then stopped.</p>`,figs:["keftiu","liongate"]},
{id:"scepter",t:"The scepter and the prayer",era:"Found 2024; read 2026?",year:-1500,view:"central",on:["sites","digs"],focus:[25.14,35.26],
body:`<p>Under the modern village of Knossos, a rescue dig found an ivory scepter carrying the longest Linear A text known: about 119 signs. The ring records a feast in the ledger's own vocabulary: animals, jars, grain, olives, cloth, hides. The handle is a separate account by a second scribe.</p><p>On Mount Juktas, a prayer on a libation table now has two opposite 2026 readings: Schümann's, from Indo-European, and Tom di Mino's, from Semitic ("I make myself a dwelling, O Diqqitu").</p>`,widget:"tests",
after:`<p>Our tests of di Mino's work: the Semitic fit is real in the names, which suits a trading island full of foreigners. The scribes' own working words and prayers don't yet favour any language. Crete looks like a melting pot whose scribes' tongue is still unknown.</p>`,figs:["scepter"]},
{id:"yours",t:"Your turn",era:"2100–1300 BC, your settings",year:-1610,view:"aegean",on:["sites","lanes","fleet","neigh"],
body:`<p>Every number in these stories comes from simple models with guessed settings, tied to the dated events. Change the settings and see what breaks. If the palaces fall far from about 1450 BC, the settings disagree with what happened.</p>`,widget:"yours"}];

/* ---------- map ---------- */
const NS='http://www.w3.org/2000/svg';
function boxNow(){return st.box;}
function fit(box,W,H){return d3.geoMercator().fitExtent([[10,10],[W-10,H-10]],{type:"MultiPoint",coordinates:box});}
let baseKey='';
function draw(){
const W=svg.clientWidth,H=svg.clientHeight;if(!W||!H)return;
proj=fit(st.box,W,H);const path=d3.geoPath(proj);const g=d3.select(svg);
const key=JSON.stringify(st.box)+W+'x'+H+(land?1:0);
if(key!==baseKey){baseKey=key;g.select('#base').remove();const b=g.insert('g',':first-child').attr('id','base');
b.append('defs').html('<linearGradient id="seag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#155572"/><stop offset="1" stop-color="#0b2f43"/></linearGradient><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#ffffff" stroke-opacity=".08" stroke-width="2"/></pattern>');
b.append('rect').attr('width',W).attr('height',H).attr('fill','url(#seag)');
b.append('rect').attr('width',W).attr('height',H).attr('fill','url(#hatch)');
if(land)b.append('path').datum(land).attr('d',path).attr('fill','var(--land)').attr('stroke','var(--landedge)').attr('stroke-width',.8);}
g.select('#dyn').remove();const d=g.append('g').attr('id','dyn');
const s=at(st.year),Y=st.year,v=st.view,crete=['crete','south','central'].includes(v);
const inView=([lon,lat])=>{const[x,y]=proj([lon,lat]);return x>-20&&y>-20&&x<W+20&&y<H+20;};
const pick=(el,title,text,imgs)=>{el.attr('tabindex',0).attr('role','button').attr('aria-label',title).style('cursor','pointer').on('click',()=>card(title,text,imgs)).on('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();card(title,text,imgs);}});};
const label=(x,y,t,anchor='middle',cls='')=>d.append('text').attr('x',x).attr('y',y).attr('text-anchor',anchor).attr('class',cls).text(t);
/* neighbours */
if(st.on.has('neigh')){for(const pol of NB)for(const q of regAt(pol,Y)){const c=d3.geoCircle().center(q[4]).radius(q[5])();const gg=d.append('g');gg.append('path').datum(c).attr('d',path).attr('fill',pol.col).attr('fill-opacity',.22).attr('stroke',pol.col).attr('stroke-width',1.4).attr('stroke-dasharray',pol.dash?'4 3':null);pick(gg,pol.n,q[2]+'.');const[cx,cy]=proj(q[4]);if(cx>0&&cx<W)label(cx,cy+4,q[6]||pol.n);}
if(Y>=-1900||s.M>1){const mr=0.5+Math.sqrt(Math.max(0,s.M))*0.11;d.append('path').datum(d3.geoCircle().center([22.6,37.6]).radius(mr)()).attr('d',path).attr('fill','var(--vio)').attr('fill-opacity',.28).attr('stroke','var(--vio)');}}
/* lanes */
if(st.on.has('lanes')&&!crete){const line=d3.line().curve(d3.curveCatmullRom.alpha(.5));for(const r of ROUTES){const open=LANE_OPEN[r.n]??-2100;if(Y<open)continue;const lost=r.n==='Up the Cyclades'&&O.thera&&Y>=O.eruption&&Y<O.eruption+60;const gg=d.append('g');const dd=line(r.c.map(q=>proj(q)));gg.append('path').attr('d',dd).attr('fill','none').attr('stroke','transparent').attr('stroke-width',14);gg.append('path').attr('d',dd).attr('fill','none').attr('stroke',s.take?'var(--vio)':'var(--route)').attr('stroke-width',Math.max(1,(s.R||.3)*3.2)).attr('stroke-opacity',lost?.25:.85).attr('stroke-dasharray',r.n==='South to Egypt'?'7 5':null);pick(gg,r.n,r.d+(lost?' Cut for years after the eruption in the model.':''));}}
if(st.on.has('lanes')&&v==='south'){const k=proj([24.08,34.84]),m=proj([24.76,35.013]);d.append('path').attr('d',`M${k[0]},${k[1]} Q${(k[0]+m[0])/2},${k[1]-30} ${m[0]},${m[1]}`).attr('fill','none').attr('stroke','var(--saff)').attr('stroke-width',2.5).attr('stroke-dasharray','6 5');}
/* rings */
if(st.on.has('rings')&&v!=='east'&&v!=='wide'){RINGS.forEach((r,i)=>{if(st.ring!==null&&st.ring!==i)return;const gg=d.append('g');for(let a=0;a<r.s.length;a++)for(let b=a+1;b<r.s.length;b++){const A=proj(RS[r.s[a]]),Bq=proj(RS[r.s[b]]);const mx=(A[0]+Bq[0])/2,my=(A[1]+Bq[1])/2,dx=Bq[0]-A[0],dy=Bq[1]-A[1],L=Math.hypot(dx,dy)||1,k=(i-2)*0.07*L;const q=`M${A[0]},${A[1]} Q${mx-dy/L*k},${my+dx/L*k} ${Bq[0]},${Bq[1]}`;gg.append('path').attr('d',q).attr('fill','none').attr('stroke','transparent').attr('stroke-width',12);gg.append('path').attr('d',q).attr('fill','none').attr('stroke',RCOL[i].replace('var(--clay)','#ff8a6a').replace('var(--blue)','#7cc4ff')).attr('stroke-width',2.6);}pick(gg,r.n,r.d);});const[sx,sy]=proj([RS.sk[0],RS.sk[1]]);d.append('circle').attr('cx',sx).attr('cy',sy).attr('r',4).attr('fill','var(--ochre)');if(crete)label(sx-8,sy+4,'Sklavokambos','end','on-land');}
/* daily life */
if(st.on.has('life')&&crete){for(const x of FOODPTS){const[px,py]=proj([x.lon,x.lat-.03]);const gg=d.append('g');gg.append('circle').attr('cx',px).attr('cy',py).attr('r',12).attr('fill','transparent');gg.append('circle').attr('cx',px).attr('cy',py).attr('r',5).attr('fill','var(--grn)').attr('stroke','#fff').attr('stroke-width',1.2);pick(gg,x.n,x.d);}
for(const x of CUL){if(!inView([x.lon,x.lat]))continue;const[px,py]=proj([x.lon+.04,x.lat+.03]);const gg=d.append('g');gg.append('circle').attr('cx',px).attr('cy',py).attr('r',12).attr('fill','transparent');gg.append('rect').attr('x',px-4).attr('y',py-4).attr('width',8).attr('height',8).attr('fill','var(--mag)').attr('transform',`rotate(45 ${px} ${py})`);pick(gg,x.n,x.d,IMGFOR[x.n]);}}
/* partners */
if(st.on.has('partners')&&!crete){for(const x of PARTN){if(!inView([x.lon,x.lat]))continue;const t=x.t!=null?TRADE[x.t]:null;const[px,py]=proj([x.lon,x.lat]);const gg=d.append('g');gg.append('circle').attr('cx',px).attr('cy',py).attr('r',12).attr('fill','transparent');gg.append('rect').attr('x',px-5).attr('y',py-5).attr('width',10).attr('height',10).attr('fill','var(--saff)').attr('stroke','#0b2f43');if(x.n.startsWith('Lavrion'))label(px-9,py+4,x.n,'end');else label(px+9,py+4,x.n,'start');pick(gg,x.n,x.d||(t?t[0]+'. Crete got: '+t[1]+'. Crete gave: '+t[2]+'. How we know: '+t[3]+'.':''),IMGFOR[x.n]);}}
/* sites */
if(st.on.has('sites')){const written=Y>=-1800;
for(const x of S){if(!inView([x.lon,x.lat]))continue;if(!crete&&x.c!=='off'&&!x.k)continue;
const[px,py]=proj([x.lon,x.lat]);const pal=PAL.find(p=>x.n.startsWith(p.n));const burned=pal&&((s.take&&!pal.k)||s.end);const buried=x.n.startsWith('Thera')&&O.thera&&Y>=O.eruption;
let r=crete&&x.t?Math.max(5,Math.min(24,Math.sqrt(x.t)*1.8)):5.5;const col=x.c==='off'?'var(--vio)':x.c==='cult'?'var(--teal)':'var(--clay)';
const gg=d.append('g').attr('opacity',written||x.c==='cult'?1:.45);gg.append('circle').attr('cx',px).attr('cy',py).attr('r',r+10).attr('fill','transparent');
gg.append('circle').attr('cx',px).attr('cy',py).attr('r',r).attr('fill',burned||buried?'#3b2a24':col).attr('stroke','#fff').attr('stroke-width',1.3);
if(burned)gg.append('text').attr('x',px).attr('y',py+4).attr('text-anchor','middle').text('×');
if(x.lex)gg.append('circle').attr('cx',px).attr('cy',py).attr('r',r+4).attr('fill','none').attr('stroke','var(--saff)').attr('stroke-width',1.5).attr('stroke-dasharray','3 2');
const nm=x.n+(burned?' (burned)':buried?' (buried)':'');pick(gg,nm,x.d+(burned?' In this year of the model its palace has burned.':''),IMGFOR[x.n]);
const onCrete=x.lat>34.75&&x.lat<35.7&&x.lon>23.4&&x.lon<26.5;const show=crete?(x.t||x.k||x.c==='cult'):(!onCrete&&x.c==='off'&&OFFLAB.has(x.n));
if(show&&!(v==='central'&&x.n==='Kommos')){const o=crete?LOFF[x.n]:null;if(o)label(px+o[0],py+o[1],nm,o[2],'on-land');else label(px,py-r-7,nm,'middle',crete?'on-land':'');}}
if(!crete){const[cx,cy]=proj([24.9,34.72]);if(inView([24.9,34.72]))label(cx,cy+10,'Crete');}
if(!crete&&!st.on.has('neigh'))for(const c of COLN){if(Y<c.from||!inView([c.lon,c.lat]))continue;const[px,py]=proj([c.lon,c.lat]);if(S.some(x=>Math.abs(x.lon-c.lon)<.15&&Math.abs(x.lat-c.lat)<.15))continue;d.append('circle').attr('cx',px).attr('cy',py).attr('r',4).attr('fill','#f4efe2').attr('stroke','var(--clay)');label(px+7,py+4,c.n,'start');}
for(const c of MYC){if(s.M<3||!inView([c.lon,c.lat])||crete)continue;const[px,py]=proj([c.lon,c.lat]);const sz=4+Math.sqrt(s.M)*.8;d.append('rect').attr('x',px-sz/2).attr('y',py-sz/2).attr('width',sz).attr('height',sz).attr('fill','var(--vio)').attr('stroke','#fff');if(c.n==='Mycenae')label(px-sz/2-5,py+4,c.n,'end');}}
/* digs */
if(st.on.has('digs')){for(const x of DIGS){if(!inView([x.lon,x.lat]))continue;if(!crete&&x.lat<35.6&&x.lat>34.8&&!x.n.startsWith('Knossos'))continue;const[px,py]=proj([x.lon,x.lat]);const gg=d.append('g');gg.append('circle').attr('cx',px).attr('cy',py).attr('r',12).attr('fill','transparent');gg.append('rect').attr('x',px-5.5).attr('y',py-5.5).attr('width',11).attr('height',11).attr('fill','#0b2f43').attr('stroke','#fff').attr('stroke-width',2).attr('transform',`rotate(45 ${px} ${py})`);pick(gg,x.n+' — '+x.y,x.d,IMGFOR[x.n]);if(['Zominthos','Knossos (Anetaki)','Iklaina (mainland)'].includes(x.n)&&(crete||x.n.startsWith('Iklaina')))label(px+10,x.n.startsWith('Knossos')?py+18:py-9,x.n,'start',crete?'on-land':'');}}
/* fleet */
if(st.on.has('fleet')&&v!=='wide'&&v!=='central'){const n=Math.round(s.F/5);const a0=crete?[24.1,35.6]:[23.9,35.75],dx=crete?.22:.32,dy=crete?.06:.16;for(let i=0;i<n;i++){const[x0,y0]=proj([a0[0]+(i%10)*dx,a0[1]+Math.floor(i/10)*dy]);d.append('path').attr('d',`M${x0-6},${y0} L${x0+6},${y0} L${x0+3},${y0+4} L${x0-3},${y0+4}Z M${x0},${y0} L${x0},${y0-7} L${x0+4},${y0-2}Z`).attr('fill',s.take?'var(--vio)':'#f4efe2');}
const[lx,ly]=proj(a0);label(lx-8,ly-14,`≈ ${Math.round(s.F)} large ships (each = 5)`,'start');}
/* focus pulse */
if(st.focus&&inView(st.focus)){const[fx,fy]=proj(st.focus);const pc=d.append('circle').attr('cx',fx).attr('cy',fy).attr('r',16).attr('fill','none').attr('stroke','var(--saff)').attr('stroke-width',2.5);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)pc.append('animate').attr('attributeName','r').attr('values','12;26;12').attr('dur','2.4s').attr('repeatCount','indefinite');}
d.append('g').attr('id','boats');if(st.sim)simLayer();}
function card(title,text,imgs){st.card={title,text,imgs:imgs||[]};renderPanel();}

/* ---------- view tween ---------- */
let tweenId=0;
function goView(v){const to=VIEWS[v];st.view=v;const from=st.box;if(matchMedia('(prefers-reduced-motion: reduce)').matches||!land){st.box=to;draw();return;}
const id=++tweenId,t0=performance.now(),D=650;const step=t=>{if(id!==tweenId)return;const k=Math.min(1,(t-t0)/D),e=k<.5?2*k*k:1-(-2*k+2)**2/2;st.box=from.map((p,i)=>p.map((q,j)=>q+(to[i][j]-q)*e));draw();if(k<1)requestAnimationFrame(step);};requestAnimationFrame(step);}

/* ---------- the year simulation on the main map ---------- */
let simAcc=0,simLast=0,simPaths={},simKey='';
function simLayer(){const g=d3.select('#boats');const line=d3.line().curve(d3.curveCatmullRom.alpha(.5));simPaths={};
for(const[k,r]of Object.entries(SIM.R)){const p=g.append('path').attr('d',line(r.map(q=>proj(q)))).attr('fill','none').attr('stroke','var(--route)').attr('stroke-opacity',.3).attr('stroke-width',1.2);simPaths[k]={n:p.node(),L:p.node().getTotalLength()};}
for(const c of SIM.C){const[px,py]=proj([c.lon,c.lat]);g.append('circle').attr('id','tw-'+c.id).attr('cx',px).attr('cy',py).attr('r',6).attr('fill','var(--clay)').attr('stroke','#fff');const o={ht:[0,20,'middle'],kn:[-6,-10,'end'],ma:[6,-10,'start'],za:[0,-11,'middle'],kh:[0,-11,'middle']}[c.id];g.append('text').attr('x',px+o[0]).attr('y',py+o[1]).attr('text-anchor',o[2]).attr('class','on-land').text(c.n);}
g.append('g').attr('id','ships');}
function simRender(frac){const sg=d3.select('#ships');if(sg.empty())return;const pts=SIM.voy.map(v=>{const P=simPaths[v.r];if(!P)return null;let f=Math.min(1,(v.w+frac)/v.dur);if(!SIM.LOOP[v.r]&&!v.kauda)f=f<.5?f*2:2-f*2;const pt=P.n.getPointAtLength(P.L*f);return{x:pt.x,y:pt.y,k:v.kauda,full:Object.keys(v.got).length>0,done:v.done};}).filter(Boolean);
sg.selectAll('circle').data(pts).join('circle').attr('cx',q=>q.x).attr('cy',q=>q.y).attr('r',q=>q.k?4:5).attr('fill',q=>q.k?'var(--saff)':q.full?'var(--teal)':'#f4efe2').attr('stroke','#0b2f43').attr('stroke-width',1.2).attr('opacity',q=>q.done?.3:1);
for(const c of SIM.C)d3.select('#tw-'+c.id).attr('r',5+Math.min(11,Math.sqrt(c.seal)/2.5));}
const MON=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
function simWidget(){const el=$('w-sim');if(!el)return;const w=SIM.week%52,lg=SIM.log;
const src=w<20&&lg.prev?lg.prev.C.map(x=>({...SIM.C.find(c=>c.id===x.id),seal:x.seal})):SIM.C;const ss=src.reduce((a,c)=>a+c.seal,0)||1,rs=SIM.BASE.reduce((a,c)=>a+c.real,0);
$('w-clock').textContent=`Year ${SIM.year}, ${MON[Math.floor(w/52*12)]}`;$('w-season').textContent=w>=13&&w<=43?'Sailing season':'Ships in harbour';
$('w-voy').textContent=String(lg.prev&&w<20?lg.prev.voyages:lg.voyages);
$('w-bars').innerHTML=SIM.BASE.map(b=>{const m=src.find(c=>c.id===b.id).seal/ss*100,r=b.real/rs*100;return`<div><span>${esc(b.n)}</span><span class="tr"><i style="width:${m.toFixed(1)}%;background:var(--teal)"></i><i style="width:${r.toFixed(1)}%;background:var(--clay)"></i></span></div>`;}).join('');}
function simLoop(t){if(!st.sim){simLast=0;return;}const dt=simLast?Math.min(.1,(t-simLast)/1000):0;simLast=t;simAcc+=dt*SIM.P.spd;while(simAcc>=1){simAcc-=1;SIM.weekTick();}simRender(simAcc);if(Math.floor(t/400)!==Math.floor((t-dt*1000)/400))simWidget();requestAnimationFrame(simLoop);}

/* ---------- story panel ---------- */
function figs(keys){return(keys||[]).map(k=>`<div class="fig2">${figHTML(k)}</div>`).join('');}
function widget(kind){
if(kind==='sum')return`<div class="widget"><div class="sumrow" id="w-sum"></div><label class="chk" style="display:flex;gap:8px;align-items:center;margin-top:10px;font-size:14px"><input type="checkbox" id="w-reza"> Read the damaged <i>re-za</i> line as 5½</label></div>`;
if(kind==='fleet'){const pre=at(O.eruption-1);return`<div class="widget"><div class="big">≈ ${Math.round(pre.F)} large ships</div><div class="lbl">Crete's whole fleet just before the eruption, in the long-run model. At Akrotiri's seven, that's about ${Math.round(pre.F/7)} harbour towns of its size.</div></div>`;}
if(kind==='sim')return`<div class="widget" id="w-sim"><div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap"><div><div class="big" id="w-clock">Year 1</div><div class="lbl" id="w-season"></div></div><div><div class="big" id="w-voy">0</div><div class="lbl">voyages this year</div></div></div><div class="lbl" style="margin:10px 0 4px">Share of the island's sealings</div><div class="bars" id="w-bars"></div><div class="key"><span style="--c:var(--teal)">This run</span><span style="--c:var(--clay)">Actually found</span></div><div class="ctl" style="margin-top:10px"><label>Speed <output id="o-spd"></output><input type="range" id="spd" min="1" max="12" step="1" value="${SIM.P.spd}"></label><label>Harvest <output id="o-hv"></output><input type="range" id="hv" min="0.6" max="1.4" step="0.05" value="${SIM.P.hv}"></label><label>Zakros as a gateway <output id="o-gw"></output><input type="range" id="gw" min="0" max="1" step="0.05" value="${SIM.P.gw}"></label></div></div>`;
if(kind==='thera')return`<div class="widget"><div class="big" id="w-th"></div><div class="lbl" id="w-th-t"></div><div class="ctl" style="margin-top:10px"><label>Eruption date <output id="o-lre"></output><input type="range" id="lre" min="-1630" max="-1525" step="5" value="${O.eruption}"></label></div></div>`;
if(kind==='rings')return`<div class="widget"><div class="lbl" style="margin-bottom:6px">Show one ring at a time</div><div style="display:flex;flex-wrap:wrap;gap:6px" id="w-rings">${['All',...RINGS.map(r=>r.n.replace('The ',''))].map((n,i)=>`<button class="btn" data-r="${i-1}" style="min-height:36px;padding:6px 10px;font-weight:500">${esc(n)}</button>`).join('')}</div></div>`;
if(kind==='people')return`<div class="widget"><div class="big">976 units ≈ ${Math.round(976/3.07)} person-years</div><div class="lbl">HT 102 heads a grain account of 976 units with <i>sa-ra₂</i>, which one scholar reads as personnel under the palace. At about 0.6 kg of grain a day, that feeds some 318 people for a year: a workforce's rations, far too much for ships' crews.</div></div>`;
if(kind==='neigh'){const off=runLong({...O,nb:0}),on=runLong({...O,nb:1}),dd=on.take&&off.take?off.take-on.take:0;const L=NB.filter(q=>q.ph.length>1||q.ph[0][1]-q.ph[0][0]<700).map(q=>[q.n,longest(q)]).sort((a,b)=>b[1]-a[1]);const cr=RUN.take?RUN.take+1900:0;
return`<div class="widget"><div class="big">${Math.abs(dd)} year${Math.abs(dd)===1?'':'s'}</div><div class="lbl">How far all the neighbours' wars and collapses move Crete's fall in the model. Crete's lanes bend; they don't break.</div></div><div class="widget"><div class="big">≈ ${cr} years</div><div class="lbl">Crete's palace system ran unbroken, by the model's takeover date. Next door, the longest stretches were ${esc(L.slice(0,3).map(q=>q[0]+' '+q[1]).join(', '))} years. No Minoan king list survives, so some of Crete's calm may be our blindness.</div></div>`;}
if(kind==='fall')return`<div class="widget"><div class="big">${RUN.take?fmt(RUN.take):'Not before 1300 BC'}</div><div class="lbl">The model's takeover year, with Knossos falling in ${RUN.end?fmt(RUN.end):'—'}. The dated fires are about 1490/1470–1450 BC; Knossos about 1375 BC.</div></div>`;
if(kind==='tests')return`<div class="widget"><div class="lbl" style="margin-bottom:6px">Which language's roots fit Linear A better than chance? (how far each real language beats 40 fakes built like it)</div><div class="scroll"><table style="font-size:14px"><thead><tr><th>Words</th><th>Semitic</th><th>Egyptian</th><th>Hattic</th></tr></thead><tbody><tr><td>Names</td><td><b>+2.2</b></td><td>+1.4</td><td>0.0</td></tr><tr><td>Core vocabulary</td><td>+0.5</td><td>+1.6</td><td>+1.6</td></tr><tr><td>Religious words</td><td>+0.4</td><td>+1.2</td><td>−0.2</td></tr></tbody></table></div></div>`;
if(kind==='yours')return`<div class="widget ctl"><label class="chk"><input type="checkbox" id="u-thera" ${O.thera?'checked':''}> Thera erupts</label><label>Eruption date <output id="o-ue"></output><input type="range" id="u-e" min="-1630" max="-1525" step="5" value="${O.eruption}"></label><label class="chk"><input type="checkbox" id="u-quake" ${O.quake?'checked':''}> Earthquakes of about 1700 BC</label><label class="chk"><input type="checkbox" id="u-nb" ${O.nb?'checked':''}> Neighbours' upheavals disturb trade</label><label>Mainland growth <output id="o-ug"></output><input type="range" id="u-g" min="0.010" max="0.020" step="0.0005" value="${O.g}"></label></div><div class="widget"><div class="big" id="u-take"></div><div class="lbl" id="u-take-t"></div></div>`;
return'';}
function renderPanel(){const el=$('story');const c=CH[st.ch];
if(st.card){const k=st.card;el.innerHTML=`<button class="back" id="backbtn">← Back to “${esc(c.t)}”</button><div class="era">Explore</div><h2>${esc(k.title)}</h2><p>${esc(k.text)}</p>${figs(k.imgs)}`;$('backbtn').onclick=()=>{st.card=null;renderPanel();};$('logscroll').scrollTop=0;return;}
el.innerHTML=`<div class="era">${esc(c.era)}</div><h2>${esc(c.t)}</h2>${c.body}${widget(c.widget)}${c.after||''}${figs(c.figs)}`;
$('prev').disabled=st.ch===0;$('next').textContent=st.ch===CH.length-1?'Back to the start':'Next: '+CH[(st.ch+1)%CH.length].t;$('logscroll').scrollTop=0;wire(c.widget);}
function wire(kind){
if(kind==='sum'){const up=()=>{const half=$('w-reza').checked;const rows=[['re-za',half?5.5:5],['te-tu',56],['te-ki',27.5],['ku-zu-ni',18],['da-si-*118',19],['i-du-ne-si',5]];const sum=rows.reduce((a,r)=>a+r[1],0);const f=x=>String(Math.floor(x))+(x%1?'½':'');
$('w-sum').innerHTML=rows.map(r=>`<span><i>${esc(r[0])}</i></span><span>${f(r[1])}</span>`).join('')+`<span class="tot">Sum</span><span class="tot">${f(sum)}</span><span><i>ku-ro</i> on the tablet</span><span>130½ ${sum===130.5?'✓':'✗'}</span>`;};$('w-reza').onchange=up;up();}
if(kind==='sim'){const bind=(id,f)=>{const e=$(id),o=$('o-'+id);const u=()=>{SIM.P[id]=+e.value;o.textContent=f(+e.value);};e.oninput=u;u();};bind('spd',v=>v+' weeks a second');bind('hv',v=>v<.85?'poor':v>1.1?'rich':'normal');bind('gw',v=>v<.1?'off':v>.7?'strong':'partial');simWidget();}
if(kind==='thera'){const up=()=>{O.eruption=+$('lre').value;$('o-lre').textContent=fmt(O.eruption);recompute();const no=runLong({...O,thera:0});const dd=RUN.take&&no.take?no.take-RUN.take:0;$('w-th').textContent=dd===0?'No change':Math.abs(dd)+(Math.abs(dd)===1?' year':' years')+(dd>0?' earlier':' later');$('w-th-t').textContent='How much the eruption moves the palaces\' fall in the model, compared with no eruption at all.';};$('lre').oninput=up;up();}
if(kind==='rings'){for(const b of document.querySelectorAll('#w-rings button'))b.onclick=()=>{const i=+b.dataset.r;st.ring=i<0?null:i;draw();if(i>=0)card(RINGS[i].n,RINGS[i].d);};}
if(kind==='yours'){const up=()=>{O.thera=$('u-thera').checked?1:0;O.quake=$('u-quake').checked?1:0;O.nb=$('u-nb').checked?1:0;O.eruption=+$('u-e').value;O.g=+$('u-g').value;$('o-ue').textContent=fmt(O.eruption);$('o-ug').textContent=O.g<.0135?'slow':O.g>.0165?'fast':'as anchored';recompute();
$('u-take').textContent=RUN.take?'Palaces fall '+fmt(RUN.take):'No takeover before 1300 BC';$('u-take-t').textContent=RUN.take?`Knossos falls ${RUN.end?fmt(RUN.end):'after 1300 BC'}. ${Math.abs(RUN.take+1455)<=25?'Inside the dated destructions.':'Outside the dated destructions: these settings disagree with what happened.'}`:'With these settings the mainland never overtakes Crete, which disagrees with what happened.';};
for(const id of['u-thera','u-quake','u-nb','u-e','u-g'])$(id).oninput=up;up();}}
function recompute(){RUN=runLong(O);drawBand();draw();}

/* ---------- chapters ---------- */
function setChapter(i){st.ch=(i+CH.length)%CH.length;const c=CH[st.ch];st.card=null;st.ring=null;st.focus=c.focus||null;st.on=new Set(c.on);st.sim=!!c.sim;stopPlay();
for(const[j,b]of[...$('chips').children].entries()){b.classList.toggle('on',j===st.ch);b.setAttribute('aria-current',j===st.ch?'true':'false');}
if(st.sim)SIM.reset();syncLayers();setYear(c.year,false);goView(c.view);renderPanel();
if(st.sim){requestAnimationFrame(t=>{simLast=0;requestAnimationFrame(simLoop);});}
if(c.play&&!matchMedia('(prefers-reduced-motion: reduce)').matches){setYear(c.play[0],false);startPlay(c.play[1]);}
try{history.replaceState(null,'','#'+c.id);}catch(e){}}
$('chips').innerHTML=CH.map((c,i)=>`<button class="chip" data-i="${i}">${esc(c.t)}</button>`).join('');
for(const b of $('chips').children)b.onclick=()=>setChapter(+b.dataset.i);
$('prev').onclick=()=>setChapter(st.ch-1);$('next').onclick=()=>setChapter(st.ch+1);

/* ---------- layers ---------- */
$('layers').innerHTML=LAYERS.map(l=>`<button class="lay" data-l="${l.id}" aria-pressed="false"><i style="background:${l.c}"></i>${esc(l.n)}</button>`).join('');
function syncLayers(){for(const b of $('layers').children){const on=st.on.has(b.dataset.l);b.classList.toggle('on',on);b.setAttribute('aria-pressed',String(on));}}
for(const b of $('layers').children)b.onclick=()=>{const l=b.dataset.l;st.on.has(l)?st.on.delete(l):st.on.add(l);syncLayers();draw();};

/* ---------- time band ---------- */
let tbx=null;
function drawBand(){const W=tb.clientWidth,H=tb.clientHeight;if(!W||!H)return;const m={l:8,r:8,t:22,b:20},iw=W-m.l-m.r,ih=H-m.t-m.b;const x=y=>m.l+(y+2100)/800*iw;tbx={x,m,iw,W};
const ser=RUN.series,mx=Math.max(...ser.map(q=>Math.max(q.C,q.M))),fx=Math.max(...ser.map(q=>q.F)),yy=v=>m.t+ih-v/mx*ih,yf=v=>m.t+ih-v/fx*ih*.55;
const take=RUN.take||-1300;const eras=[[-2100,-1900,'Before the palaces'],[-1900,-1700,'First palaces'],[-1700,take,'New palaces'],[take,-1300,'Mycenaean rule']];
let h=eras.map((e,i)=>`<rect x="${x(e[0])}" y="${m.t}" width="${Math.max(0,x(e[1])-x(e[0]))}" height="${ih}" fill="${['#0f3a50','#123f58','#16506e','#2a2c55'][i]}"/>${x(e[1])-x(e[0])>90?`<text x="${x(e[0])+6}" y="${m.t+14}">${e[2]}</text>`:''}`).join('');
const area=k=>'M'+ser.filter((q,i)=>i%2===0).map(q=>`${x(q.y).toFixed(1)},${yy(q[k]).toFixed(1)}`).join('L')+`L${x(-1300)},${m.t+ih}L${x(-2100)},${m.t+ih}Z`;
const ln=(k,f)=>'M'+ser.filter((q,i)=>i%2===0).map(q=>`${x(q.y).toFixed(1)},${f(q[k]).toFixed(1)}`).join('L');
h+=`<path d="${area('C')}" fill="#f4efe2" fill-opacity=".22"/><path d="${ln('C',yy)}" fill="none" stroke="#f4efe2" stroke-width="2"/><path d="${ln('M',yy)}" fill="none" stroke="var(--vio)" stroke-width="2.5"/><path d="${ln('F',yf)}" fill="none" stroke="var(--blue)" stroke-width="1.5"/>`;
if(O.thera)h+=`<line x1="${x(O.eruption)}" x2="${x(O.eruption)}" y1="${m.t}" y2="${m.t+ih}" stroke="var(--saff)" stroke-dasharray="3 3"/>`;
for(const a of ANCH)if(a[0]>=-2100)h+=`<g class="anc" data-y="${a[0]}" style="cursor:pointer"><line x1="${x(a[0])}" x2="${x(a[0])}" y1="${m.t-8}" y2="${m.t+ih}" stroke="var(--saff)" stroke-opacity=".35"/><circle cx="${x(a[0])}" cy="${m.t-8}" r="5" fill="var(--saff)"/><circle cx="${x(a[0])}" cy="${m.t-8}" r="12" fill="transparent"/></g>`;
const step=W<520?200:100;for(let t=-2100;t<=-1300;t+=step)h+=`<text x="${x(t)}" y="${H-5}" text-anchor="${t===-2100?'start':t===-1300?'end':'middle'}">${-t}</text>`;
const cx=x(st.year);h+=`<line x1="${cx}" x2="${cx}" y1="${m.t-14}" y2="${m.t+ih}" stroke="#fff" stroke-width="2"/><rect x="${cx-7}" y="${m.t+ih/2-14}" width="14" height="28" rx="4" fill="#fff"/>`;
tb.innerHTML=h;tb.setAttribute('aria-valuenow',st.year);tb.setAttribute('aria-valuetext',fmt(st.year));
for(const a of tb.querySelectorAll('.anc'))a.addEventListener('pointerdown',e=>{e.stopPropagation();stopPlay();setYear(+a.dataset.y);});}
function setYear(y,redraw=true){st.year=Math.max(-2100,Math.min(-1300,Math.round(y)));$('yr').textContent=fmt(st.year);const near=ANCH.reduce((b,a)=>Math.abs(a[0]-st.year)<Math.abs(b[0]-st.year)?a:b);$('tbnote').textContent=Math.abs(near[0]-st.year)<=15?near[1]+': '+near[2]:'';drawBand();if(redraw)draw();}
const yAt=e=>{const r=tb.getBoundingClientRect();return -2100+(e.clientX-r.left-tbx.m.l)/tbx.iw*800;};
let drag=false;tb.addEventListener('pointerdown',e=>{if(!tbx)return;drag=true;tb.setPointerCapture(e.pointerId);stopPlay();setYear(yAt(e));});
tb.addEventListener('pointermove',e=>{if(drag)setYear(yAt(e));});tb.addEventListener('pointerup',()=>{drag=false;});
tb.addEventListener('keydown',e=>{const k={ArrowLeft:-5,ArrowRight:5,PageDown:-50,PageUp:50}[e.key];if(k){e.preventDefault();stopPlay();setYear(st.year+k);}});
let playId=0,playTo=-1300;
function startPlay(to){playTo=to??-1300;if(st.year>=playTo)setYear(-2100,false);const id=++playId;$('play').textContent='Pause';let last=0;const f=t=>{if(id!==playId)return;if(!last)last=t;if(t-last>=45){last=t;setYear(st.year+4);if(st.year>=playTo){stopPlay();return;}}requestAnimationFrame(f);};requestAnimationFrame(f);}
function stopPlay(){playId++;$('play').textContent='Play the centuries';}
$('play').onclick=()=>{if($('play').textContent==='Pause')stopPlay();else startPlay(-1300);};

/* ---------- field notes ---------- */
const TABS=[["Lexicon",`<div class="scroll"><table class="stack"><thead><tr><th>Word</th><th>Our reading</th><th>Confidence</th><th>Where</th></tr></thead><tbody>${LEX.map(r=>`<tr><td data-l="Word"><i>${esc(r[0])}</i></td><td data-l="Reading">${esc(r[1])}</td><td data-l="Confidence"><span class="tag">${esc(r[2])}</span></td><td data-l="Where">${esc(r[3])}</td></tr>`).join('')}</tbody></table></div>`],
["Ledger patterns",`<div class="cards">${PAT.map(p=>`<div><h3>${esc(p[0])}</h3><p>${esc(p[1])}</p></div>`).join('')}</div><h3 style="margin:26px 0 10px;font-size:20px">Where the evidence disagrees</h3><div class="cards">${CF.map(c=>`<div><h3>${esc(c[0])}</h3><p>${esc(c[1])}</p></div>`).join('')}</div>`],
["Trade and food",`<div class="scroll"><table class="stack"><thead><tr><th>Partner</th><th>Crete got</th><th>Crete gave</th><th>How we know</th></tr></thead><tbody>${TRADE.map(r=>`<tr><td data-l="Partner">${esc(r[0])}</td><td data-l="Got">${esc(r[1])}</td><td data-l="Gave">${esc(r[2])}</td><td data-l="Evidence">${esc(r[3])}</td></tr>`).join('')}</tbody></table></div><div class="cards" style="margin-top:24px">${FOOD.map(p=>`<div><h3>${esc(p[0])}</h3><p>${esc(p[1])}</p></div>`).join('')}</div>`],
["Neighbours",`<div class="scroll"><table class="stack"><thead><tr><th>Neighbour</th><th>What it was</th><th>Changes of rule, 2100–1300 BC</th><th>What it meant for Crete</th></tr></thead><tbody>${NBT.map(r=>`<tr><td data-l="Neighbour">${esc(r[0])}</td><td data-l="What">${esc(r[1])}</td><td data-l="Changes">${esc(r[2])}</td><td data-l="For Crete">${esc(r[3])}</td></tr>`).join('')}</tbody></table></div>`],
["Recent digs",`<div class="cards">${DIGS.map(x=>`<div><h3>${esc(x.n)}</h3><div style="font-size:13px;color:var(--mut);margin-bottom:4px">${esc(x.y)}</div><p>${esc(x.d)}</p></div>`).join('')}</div>`],
["Dated events",`<div class="scroll"><table class="stack"><thead><tr><th>When</th><th>What happened</th></tr></thead><tbody>${ANCH.map(a=>`<tr><td data-l="When" style="white-space:nowrap">${esc(a[1])}</td><td data-l="What">${esc(a[2])}</td></tr>`).join('')}</tbody></table></div>`],
["Testing the decipherment",`<p style="max-width:70ch">Tom di Mino's <i>Ya Diktu</i> (2026) reads Linear A as an archaic Semitic language. We tested his public data (lexicon, corpus and 5,189 Proto-Semitic roots) without his new sign values: do Linear A's consonants fit each language's roots better than scrambled values, and better than 40 fake languages built to the same size and letter mix?</p><div class="scroll"><table><thead><tr><th>Words</th><th>Semitic</th><th>Luwian</th><th>Egyptian</th><th>Hurrian</th><th>Hattic</th></tr></thead><tbody><tr><td>Names (174)</td><td><b>+2.19</b></td><td>−0.72</td><td>+1.39</td><td>−0.71</td><td>+0.01</td></tr><tr><td>Core vocabulary (80)</td><td>+0.52</td><td>+0.27</td><td>+1.64</td><td>+0.63</td><td>+1.63</td></tr><tr><td>Religious words (80)</td><td>+0.43</td><td>+0.91</td><td>+1.20</td><td>−0.33</td><td>−0.16</td></tr></tbody></table></div><p style="max-width:70ch">Standard deviations above each language's own fakes. Semitic clearly fits the names, as a trading island full of foreigners would. No language yet fits the scribes' own working words or prayers. His readings of <i>ka-pa</i> (village) and <i>da-qe-ra</i> (walled town) match what we found from tablet structure alone; two of his translated tablets don't add up to their totals. Full write-up and scripts: the linear-a repository.</p>`]];
$('tabs').innerHTML=TABS.map((t,i)=>`<button class="tab${i?'':' on'}" role="tab" aria-selected="${!i}" data-t="${i}">${esc(t[0])}</button>`).join('');
$('panes').innerHTML=TABS.map((t,i)=>`<div class="pane${i?'':' on'}" role="tabpanel">${t[1]}</div>`).join('');
for(const b of $('tabs').children)b.onclick=()=>{const i=+b.dataset.t;[...$('tabs').children].forEach((x,j)=>{x.classList.toggle('on',i===j);x.setAttribute('aria-selected',String(i===j));});[...$('panes').children].forEach((p,j)=>p.classList.toggle('on',i===j));};
$('foot').innerHTML=FOOT;

/* ---------- start ---------- */
const ro=new ResizeObserver(()=>{baseKey='';draw();drawBand();});ro.observe(svg);ro.observe(tb);
const start=Math.max(0,CH.findIndex(c=>'#'+c.id===location.hash));
setChapter(start);
const t0=performance.now();
fetch('land-50m.json').then(r=>r.json()).then(w=>{land=topojson.feature(w,w.objects.land);baseKey='';draw();}).catch(()=>{card('The coastlines did not load','The sites, lanes and stories still work; only the land outline is missing.');});
