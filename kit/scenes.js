// Drawing library. Every scene is a function (p) => SVG text on a 960 x 540 canvas.
// Elements with data-k="0,2-" show at step 0 and from step 2 on. data-hot="2" gets a highlight at step 2.
const M=C.accent,G=C.gold,K='#262529',Y='#5b5a60',GR='#2e7d4f',BL='#3b6fb5',RD='#c0392b',PAL=['#ECE0E4','#FBF1D8','#E3E9F4','#E2F0E8','#F3E9F7','#FDE7DC'];
const X=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'),BD='font-weight="700"',MF='font-family="Consolas,Menlo,monospace"';
const T=(x,y,s,z=20,o='')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" ${o}>${X(s)}</text>`;
const TL=(x,y,s,z=20,o='')=>`<text x="${x}" y="${y}" font-size="${z}" ${o}>${X(s)}</text>`;
const B=(x,y,w,h,f='#fff',s=M)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const wrap=(s,w,z)=>{const n=Math.max(4,Math.floor(w/(z*.55))),o=[''];String(s??'').split(/\s+/).forEach(t=>{const c=o[o.length-1];if((c+' '+t).trim().length<=n)o[o.length-1]=(c+' '+t).trim();else o.push(t)});return o.filter(Boolean)};
// text wrapped and centred inside a box; the size shrinks until it fits
const PC=(cx,cy,w,h,s,z=20,o='')=>{let l;for(;z>11;z--){l=wrap(s,w,z);if(l.length*z*1.25<=h&&l.every(t=>t.length*z*.55<=w+2))break}return l.map((t,i)=>T(cx,cy+z*.35+(i-(l.length-1)/2)*z*1.25,t,z,o)).join('')};
const dot=(path,dur,n,col=M,r=8)=>Array.from({length:n},(_,i)=>`<circle r="${r}" fill="${col}"><animateMotion dur="${dur}s" begin="${-i*dur/n}s" repeatCount="indefinite" path="${path}"/></circle>`).join('');
const at=(k,c)=>`<g data-k="${k}">${c}</g>`,item=(i,c)=>`<g data-k="0,${i}-" data-hot="${i}">${c}</g>`;
const head=p=>p.title?PC(480,48,900,60,p.title,28,BD):'';
const foot=(p,y=470)=>(p.notes||[]).map((n,i)=>n?at(String(i),PC(480,y,880,70,n,24,`fill="${M}" ${BD}`)):'').join('');
const col=(c,i)=>({green:GR,blue:BL,red:RD,gold:G,grey:'#888'}[c]||(/^#[0-9a-f]{3,8}$/i.test(c)?c:[GR,BL,RD,M,G][i%5]));
const S={
// boxes left to right with moving dots: p={title,boxes:[[name,sub],...max 5],notes:[text at step 0,1,..]}
flow:p=>{const n=p.boxes.length,gp=46,w=Math.min(230,(890-gp*(n-1))/n),x0=480-(n*w+gp*(n-1))/2;return head(p)+p.boxes.map((b,i)=>{const x=x0+i*(w+gp);return item(i+1,B(x,180,w,170,PAL[i%6])+PC(x+w/2,225,w-18,60,b[0],25,BD)+PC(x+w/2,300,w-18,80,b[1]||'',18)+(i?dot(`M${x-gp+4} 265 L${x-4} 265`,1.3,1):''))}).join('')+foot(p)},
// floors of a building, first one at the bottom: p={title,layers:[[name,sub],...max 6],notes}
stack:p=>{const n=p.layers.length,h=Math.min(76,355/n-10);return head(p)+p.layers.map((b,i)=>{const y=445-(i+1)*(h+10);return item(i+1,B(110,y,740,h,PAL[i%6])+PC(225,y+h/2,200,h-8,b[0],24,BD)+PC(595,y+h/2,480,h-8,b[1]||'',20))}).join('')+foot(p,490)},
// 1 to 6 cards: p={title,cards:[[name,text],...],notes}
cards:p=>{const n=p.cards.length,c=n<=3?n:n==4?2:3,r=Math.ceil(n/c),w=(900-20*(c-1))/c,h=r==1?240:165;return head(p)+p.cards.map((b,i)=>{const x=30+(i%c)*(w+20),y=(r==1?130:88)+Math.floor(i/c)*(h+16);return item(i+1,B(x,y,w,h,PAL[i%6])+PC(x+w/2,y+h*.26,w-24,h*.36,b[0],26,`fill="${M}" ${BD}`)+PC(x+w/2,y+h*.66,w-24,h*.5,b[1]||'',20))}).join('')+foot(p,485)},
// two sides: p={title,left:[heading,[lines]],right:[heading,[lines]],good:'left'|'right',notes}; step 1 left, step 2 both
compare:p=>head(p)+['left','right'].map((s,i)=>{const x=40+i*450,c=p.good?(p.good==s?GR:RD):M;return item(i+1,B(x,95,430,320,'#fff',c)+PC(x+215,135,400,50,p[s][0],26,`fill="${c}" ${BD}`)+p[s][1].slice(0,5).map((t,j,a)=>PC(x+215,185+(j+.5)*220/a.length,396,220/a.length-4,t,21)).join(''))}).join('')+foot(p),
// real word and everyday thing: p={title,rows:[[term,everyday],...max 5],notes}
analogy:p=>{const h=Math.min(80,380/p.rows.length-12);return head(p)+p.rows.map((r,i)=>{const y=90+i*(h+12);return item(i+1,B(70,y,330,h,'#fff')+PC(235,y+h/2,310,h-8,r[0],24,`fill="${M}" ${BD}`)+T(445,y+h/2+9,'is like',19)+B(490,y,400,h,'#FFF6DA','#d8a400')+PC(690,y+h/2,380,h-8,r[1],22))}).join('')+foot(p,497)},
// events on a line: p={title,events:[[when,what],...max 6],notes}
timeline:p=>{const n=p.events.length,w=880/n;return head(p)+`<line x1="40" y1="250" x2="920" y2="250" stroke="${Y}" stroke-width="5"/>`+p.events.map((e,i)=>{const x=40+w*(i+.5);return item(i+1,`<rect x="${x-13}" y="237" width="26" height="26" rx="13" fill="${M}"/>`+PC(x,190,w-10,60,e[0],22,`fill="${M}" ${BD}`)+PC(x,340,w-14,120,e[1],19))}).join('')+foot(p)},
// simple bar chart: p={title,unit,bars:[[label,number,colour?],...max 7],notes}
bars:p=>{const n=p.bars.length,w=860/n,mx=Math.max(...p.bars.map(b=>b[1]))||1;return head(p)+p.bars.map((b,i)=>{const x=50+w*i,h=Math.max(2,250*b[1]/mx);return item(i+1,`<rect x="${x+w*.2}" y="${380-h}" width="${w*.6}" height="${h}" rx="5" fill="${col(b[2]||M,i)}"/>`+T(x+w/2,370-h,b[1]+(p.unit||''),22,BD)+PC(x+w/2,408,w-8,44,b[0],18))}).join('')+`<line x1="50" y1="380" x2="910" y2="380" stroke="${Y}" stroke-width="3"/>`+foot(p,490)},
// one bar split into parts: p={title,parts:[[label,size,colour],...],lines:[text at step 0,1,..]}
ribbon:p=>{const t=p.parts.reduce((a,b)=>a+b[1],0);let x=50;return head(p)+p.parts.map((b,i)=>{const w=860*b[1]/t,r=`<g data-hot="${i+1}"><rect x="${x}" y="130" width="${w}" height="100" fill="${col(b[2],i)}"/>${PC(x+w/2,180,w-8,80,b[0],22,`fill="${b[2]=='gold'?K:'#fff'}" ${BD}`)}</g>`;x+=w;return r}).join('')+(p.lines||[]).map((s,i)=>at(String(i),PC(480,350,860,140,s,28,BD))).join('')},
// formula, then a worked example line by line: p={title,formula,lines:[...max 4],notes}; step 1 adds line 1, ...
formula:p=>head(p)+B(60,95,840,110,'#FFF6DA','#d8a400')+PC(480,150,800,90,p.formula,32,BD)+(p.lines||[]).map((s,i)=>at(`0,${i+1}-`,PC(480,255+i*50,860,46,s,24))).join('')+foot(p,490),
// one big number and what it means: p={number,label,meaning}; step 1 adds the meaning
number:p=>PC(480,180,860,170,p.number,130,`fill="${M}" ${BD}`)+PC(480,300,860,50,p.label,28,BD)+at('0,1-',PC(480,400,800,120,p.meaning||'',25)),
// code or text lines; step n highlights the lines in focus[n-1]: p={title,code:[...max 12],focus:[[1],[2,3]],notes}
code:p=>{const n=p.code.length,h=Math.min(34,350/n),z=Math.min(h*.66,820/(Math.max(...p.code.map(s=>s.length))*.56));return head(p)+`<rect x="40" y="85" width="880" height="${n*h+24}" rx="12" fill="#26252A"/>`+p.code.map((s,i)=>{const on=(p.focus||[]).map((f,j)=>f.includes(i+1)?j+1:0).filter(Boolean).join(',');return (on?at(on,`<rect x="48" y="${97+i*h}" width="864" height="${h}" rx="5" fill="${G}" fill-opacity=".35"/>`):'')+TL(66,97+i*h+h*.7,s,z,`${MF} fill="#fff" style="white-space:pre"`)}).join('')+foot(p,492)},
// many things in, few things out: p={title,inn,middle,out,notes}
funnel:p=>head(p)+[0,1,2,3,4,5].map(i=>dot(`M30 ${130+i*42} L395 ${190+i*20}`,1.2+i*.13,7,'#aaa',6)).join('')+`<path d="M400 115 L560 200 L560 285 L400 370 Z" fill="#E3E9F4" stroke="${M}" stroke-width="3"/>`+PC(478,243,130,80,p.middle,22,BD)+dot('M566 243 L900 243',4,2,G,15)+PC(200,410,330,50,p.inn,21,BD)+PC(745,320,330,70,p.out,21,BD)+foot(p,490),
// steps around a circle: p={title,steps:[name,...3 to 6],middle,notes}
loop:p=>{const n=p.steps.length,pt=i=>{const a=-Math.PI/2+i*2*Math.PI/n;return [480+300*Math.cos(a),262+138*Math.sin(a)]};return head(p)+`<ellipse cx="480" cy="262" rx="300" ry="138" fill="none" stroke="#c9c5bc" stroke-width="4"/>`+dot('M480 124 A300 138 0 1 1 479.9 124',6,2,G,11)+PC(480,262,240,90,p.middle||'',22,BD)+p.steps.map((s,i)=>{const[x,y]=pt(i);return item(i+1,B(x-95,y-34,190,68,PAL[i%6])+PC(x,y,176,58,s,20,BD))}).join('')+foot(p,490)},
// a decision: p={title,q,yes,no,notes}; step 1 shows yes, step 2 shows no too
branch:p=>head(p)+B(290,95,380,100,'#FFF6DA','#d8a400')+PC(480,145,360,90,p.q,23,BD)+item(1,B(60,300,380,110,'#E2F0E8',GR)+PC(250,355,360,100,p.yes,21)+`<path d="M400 197 L270 292" stroke="${GR}" stroke-width="5"/>`+T(290,245,'Yes',22,`fill="${GR}" ${BD}`))+item(2,B(520,300,380,110,'#FBE3DF',RD)+PC(710,355,360,100,p.no,21)+`<path d="M560 197 L690 292" stroke="${RD}" stroke-width="5"/>`+T(672,245,'No',22,`fill="${RD}" ${BD}`))+foot(p),
// a sentence to remember: p={text}
quote:p=>PC(480,260,760,300,p.text,42,`fill="${M}" ${BD}`),
/*CUSTOM*/
};
