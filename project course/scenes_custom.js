...(()=>{const M='#8C1D40',G='#FFC627',K='#262529',Y='#5b5a60',GR='#2e7d4f',BL='#3b6fb5',RD='#c0392b';
const T=(x,y,s,z=20,o='')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" ${o}>${s}</text>`;
const TL=(x,y,s,z=20,o='')=>`<text x="${x}" y="${y}" font-size="${z}" ${o}>${s}</text>`;
const B=(x,y,w,h,f='#fff',s=M,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${f}" stroke="${s}" stroke-width="3" ${o}/>`;
const g=(k,c,h='')=>`<g data-k="${k}" ${h?`data-hot="${h}"`:''}>${c}</g>`;
const BD='font-weight="700"',MF='font-family="Consolas,monospace"';
const dot=(path,dur,n,col=M,r=8)=>Array.from({length:n},(_,i)=>`<circle r="${r}" fill="${col}"><animateMotion dur="${dur}s" begin="${-i*dur/n}s" repeatCount="indefinite" path="${path}"/></circle>`).join('');
const S={
cell:()=>`
 ${B(40,150,120,200,'#FFE48A','#d8a400')}${T(100,185,'Yellow rack',18,BD)}
 <g data-hot="1-2">${B(200,130,130,110,'#fff')}${T(265,172,'Robot 1',20,BD)}${T(265,200,'Dobot M1 Pro',16)}</g>
 <line x1="350" y1="350" x2="640" y2="350" stroke="${Y}" stroke-width="10" stroke-linecap="round"/>${T(495,392,'conveyor',18)}
 <g data-hot="3">${B(545,130,130,110,'#fff')}${T(610,172,'Camera',20,BD)}${T(610,200,'pass or reject?',16)}<path data-k="3" d="M610 242 L560 325 L660 325 Z" fill="${G}"/></g>
 <g data-hot="4">${B(700,265,120,100,'#fff')}${T(760,305,'Robot 2',20,BD)}${T(760,332,'myCobot 600',16)}</g>
 ${B(845,120,90,140,'#cfe0f5',BL)}${T(890,150,'Blue',18,BD)}${T(890,172,'pass',16)}
 ${B(845,290,90,130,'#d5d5d8',K)}${T(890,320,'Black',18,BD)}${T(890,342,'reject',16)}
 <circle class="mv" data-pos="100,260;265,275;385,325;610,325;890,215" r="20" fill="#fff" stroke="${K}" stroke-width="4"/>
 ${g('0',T(480,65,'One robot cell: machines that do one job together',26,BD))}${g('1',T(480,65,'1. Robot 1 picks a wafer',26,BD))}${g('2',T(480,65,'2. It places the wafer in the carrier; a sensor checks',26,BD))}${g('3',T(480,65,'3. The camera decides: pass or reject',26,BD))}${g('4',T(480,65,'4. Robot 2 sorts it: blue is pass, black is reject',26,BD))}
 ${T(480,485,'One START = two wafers = 82 seconds on the real cell',20,`fill="${Y}"`)}`,
memory:()=>`
 ${B(90,130,330,250,'#fff',K)}${T(255,110,'PLC: the boss of the cell',22,BD)}
 ${g('0',T(255,235,'Robot 1: move',26)+T(255,285,'Conveyor: go',26))}
 ${g('1-',T(255,265,'(wiped clean)',26,`fill="#888"`)+`<rect class="wipe" x="110" y="150" width="46" height="90" rx="8" fill="${Y}"/>`+T(255,420,'The whiteboard is wiped every cycle',20,`fill="${RD}" ${BD}`))}
 ${g('1',T(680,200,'What failed?',30,BD)+T(680,260,'For how long?',30,BD)+T(680,320,'How often?',30,BD)+T(680,390,'Nobody knows.',30,`fill="${RD}" ${BD}`))}
 ${g('2-',B(560,130,320,250,'#FFF6DA','#d8a400')+T(720,110,'Your notebook (the cloud)',22,BD)+['15:32:24  cycle starts','15:32:45  fault 3','15:33:14  reset','15:40:47  cycle starts'].map((s,i)=>TL(585,185+i*48,s,20,MF)).join('')+dot('M425 255 L555 255',1.4,3))}
 ${g('3',T(720,430,'“Why did cycle 7 fail?”',26,`fill="${M}" ${BD}`)+T(720,465,'Now it can answer.',22))}`,
regs:()=>{const c=(x,n,h)=>`<g data-hot="${h}">${B(x,100,200,90,'#fff',M)}${T(x+100,128,n,17)}</g>`;return `
 ${T(480,60,'Registers: small boxes, one number each',26,BD)}
 ${c(100,'step','1')}${c(380,'fault code','1,3')}${c(660,'robot 1 status','1')}
 ${T(200,172,'7',36,BD)}${T(760,172,'1',36,BD)}${g('0-2',T(480,172,'3',36,`fill="${RD}" ${BD}`))}${g('3-',T(480,172,'0',36,BD)+T(480,230,'The 3 is gone. Overwritten.',24,`fill="${RD}" ${BD}`))}
 ${g('2',T(480,262,'Coils: switches, only on or off',26,BD)+['wafer in carrier?','E-stop OK?','fault?'].map((n,i)=>{const x=100+280*i,on=i!=0;return B(x,290,200,80,'#fff',Y)+T(x+100,318,n,17)+`<rect x="${x+72}" y="330" width="56" height="28" rx="14" fill="${on?GR:'#bbb'}"/><circle cx="${x+(on?114:86)}" cy="344" r="11" fill="#fff"/>`}).join('')+T(480,430,'12 numbers + 17 switches = 29 values',26,BD)+T(480,470,'29 × 10 times a second = 290 values a second',26,`fill="${M}" ${BD}`))}
 ${g('3-',T(480,340,'15:00  fault code = 3',26)+T(480,385,'15:01  reset: fault code = 0',26)+T(480,430,'16:00  “What failed?”  …',26,BD))}`},
layers:()=>{const R=[['1  Machine','PLC, robots, conveyor, camera','#ECE0E4'],['2  Network','Modbus, then MQTT: the two roads','#FBF1D8'],['3  Laptop (edge)','Python: keep only the important moments','#E3E9F4'],['4  Cloud','Azure receives, Neon stores','#E2F0E8'],['5  Screens','Grafana dashboard + AI assistant','#F3E9F7']];
 return R.map((r,i)=>{const y=420-i*84;return `<g data-k="0,${i+1}-" data-hot="${i+1},7">${B(130,y,660,72,r[2],M)}${TL(155,y+45,r[0],24,BD)}${TL(385,y+45,r[1],20)}</g>`}).join('')+g('0,5-',dot('M850 480 L850 90',3,5)+T(850,520,'data goes up',18,BD))+g('6',T(460,52,'“Which floor is this question about?”',26,`fill="${M}" ${BD}`))},
why:()=>`${T(480,60,'Why these tools?',28,BD)}`+[['Modbus','The PLC already speaks it'],['MQTT','Light, and confirms every message'],['Azure IoT Hub','Every device gets its own key'],['PostgreSQL','All results calculated in one place']].map((r,i)=>B(130,95+i*98,700,80,'#fff',M)+TL(160,145+i*98,r[0],26,`fill="${M}" ${BD}`)+TL(400,145+i*98,r[1],22)).join(''),
net:()=>`
 ${B(40,200,180,120,'#ECE0E4')}${T(130,255,'PLC',28,BD)}${T(130,285,'the cell',18)}
 ${B(390,200,180,120,'#E3E9F4')}${T(480,255,'Laptop',28,BD)}${T(480,285,'the edge',18)}
 ${B(740,200,180,120,'#E2F0E8')}${T(830,255,'Azure',28,BD)}${T(830,285,'the cloud',18)}
 <line x1="225" y1="260" x2="385" y2="260" stroke="#bbb" stroke-width="3"/><line x1="575" y1="260" x2="735" y2="260" stroke="#bbb" stroke-width="3"/>
 ${g('0-2',T(305,150,'Road 1: Modbus',24,`fill="${M}" ${BD}`))}${g('0,4-',T(655,150,'Road 2: MQTT',24,`fill="${M}" ${BD}`))}
 ${g('1-2',dot('M385 240 L225 240',1.6,1,G,10)+dot('M225 282 L385 282',1.6,1,M,10)+T(305,360,'“What is in your boxes?”',20,BD)+T(305,390,'“Step 7, fault 0, …”',20)+T(305,420,'10 times a second',18))}
 ${g('2',T(730,360,'Code 1: read switches ✓',24,`fill="${GR}" ${BD}`)+T(730,400,'Code 3: read numbers ✓',24,`fill="${GR}" ${BD}`)+T(730,440,'Write codes: never used ✗',24,`fill="${RD}" ${BD}`))}
 ${g('4-',`<g><animateMotion dur="3s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.45;1" calcMode="linear" path="M595 240 L712 240"/><rect x="-18" y="-13" width="36" height="26" rx="3" fill="${G}" stroke="${K}" stroke-width="2"/><path d="M-18 -13 L0 3 L18 -13" fill="none" stroke="${K}" stroke-width="2"/></g>`+`<g><animateMotion dur="3s" repeatCount="indefinite" keyPoints="0;0;1" keyTimes="0;.5;1" calcMode="linear" path="M712 285 L595 285"/><circle r="13" fill="${GR}"/><text y="6" text-anchor="middle" font-size="17" fill="#fff">✓</text></g>`+T(655,360,'Letter goes out, receipt comes back',20,BD)+T(655,390,'No receipt? Send it again.',20))}
 ${g('5',`<g transform="translate(655,445)"><rect x="-26" y="-8" width="52" height="40" rx="6" fill="${M}"/><path d="M-15 -8 v-12 a15 15 0 0 1 30 0 v12" fill="none" stroke="${M}" stroke-width="7"/></g>`+T(655,510,'TLS: a locked envelope',20,BD))}`,
json:()=>`${B(60,90,330,330,'#ECE0E4')}${T(225,130,'What the PLC says',22,BD)}${['2','3','0','1','1','0'].map((v,i)=>T(145+(i%2)*160,200+Math.floor(i/2)*75,v,36,MF)).join('')}
 ${dot('M395 255 L490 255',1.3,3)}
 ${B(500,90,420,330,'#26252A',K)}${T(710,70,'One event, in JSON (shortened)',20,BD)}${['{','  "kind": "fault",','  "cycle_id": "…c0007",','  "step": 2,','  "e10": "UNSCHEDULED_DOWN",','  "regs": { "fault_code": 3, … }','}'].map((s,i)=>`<text style="white-space:pre" x="518" y="${135+i*42}" font-size="20" ${MF} fill="${i==5?G:'#fff'}">${s}</text>`).join('')}
 ${g('1',T(480,480,'Just text with labels',26,`fill="${M}" ${BD}`))}${g('2',T(480,480,'Gold line: the raw numbers travel along, so anyone can check',24,`fill="${M}" ${BD}`))}`,
edge:()=>`
 ${g('0',T(480,90,'The edge program: a careful assistant with five jobs',26,BD)+['Filter','Understand','Save','Translate','Protect'].map((s,i)=>B(45+i*178,200,160,130)+T(125+i*178,255,String(i+1),36,`fill="${M}" ${BD}`)+T(125+i*178,300,s,22,BD)).join(''))}
 ${g('1',T(480,60,'290 values a second in, a few events out',26,BD)+[0,1,2,3,4,5].map(i=>dot(`M30 ${130+i*50} L400 ${200+i*22}`,1.2+i*.13,7,'#aaa',6)).join('')+`<path d="M400 130 L540 215 L540 305 L400 390 Z" fill="#E3E9F4" stroke="${M}" stroke-width="3"/>`+T(465,267,'edge',22,BD)+dot('M545 260 L900 260',4,2,G,16)+T(740,330,'“new step”   “pass”   “fault”',24,BD)+T(200,450,'most values did not change',20))}
 ${g('2-',B(60,180,170,130,'#E3E9F4')+T(145,235,'Edge',26,BD)+T(145,265,'makes events',17)+B(370,140,220,210,'#FFF6DA','#d8a400')+T(480,175,'Outbox',24,BD)+T(480,200,'a file on the laptop',16)+B(740,180,170,130,'#E2F0E8')+T(825,250,'Azure',26,BD)+dot('M235 245 L365 245',1.8,2,G,10))}
 ${g('2',T(480,60,'Every event is saved first',26,BD)+T(480,280,'#15  saved',24,MF))}
 ${g('3',T(480,60,'Internet down: events wait',26,`fill="${RD}" ${BD}`)+['#15','#16','#17'].map((s,i)=>T(480,240+i*36,s+'  waiting',22,MF)).join('')+`<path d="M640 220 L690 270 M690 220 L640 270" stroke="${RD}" stroke-width="10" stroke-linecap="round"/>`)}
 ${g('4',T(480,60,'Internet back: sent, with a receipt. Nothing lost.',26,`fill="${GR}" ${BD}`)+['#15','#16','#17'].map((s,i)=>T(480,240+i*36,s+'  sent ✓',22,`${MF} fill="${GR}"`)).join('')+dot('M595 230 L735 230',1.5,2,G,10)+dot('M735 265 L595 265',1.5,2,GR,8))}`,
kpi:()=>`
 ${g('1-4',T(480,60,'The machine’s time as a ribbon',26,BD)+`<rect x="60" y="130" width="250" height="90" fill="${GR}"/><rect x="310" y="130" width="170" height="90" fill="${BL}"/><rect x="480" y="130" width="130" height="90" fill="${RD}"/><rect x="610" y="130" width="290" height="90" fill="${GR}"/>`)}
 ${g('1',T(185,182,'cycle',24,`fill="#fff" ${BD}`)+T(755,182,'cycle',24,`fill="#fff" ${BD}`)+T(545,182,'fault',24,`fill="#fff" ${BD}`)+T(395,182,'waiting',24,`fill="#fff" ${BD}`)+T(480,320,'It knows where each story begins and ends.',26)+T(480,370,'Which wafer passed. How long it was down.',26))}
 ${g('2',T(185,182,'PRODUCTIVE',20,`fill="#fff" ${BD}`)+T(395,182,'STANDBY',20,`fill="#fff" ${BD}`)+T(545,182,'DOWN',20,`fill="#fff" ${BD}`)+T(755,182,'PRODUCTIVE',20,`fill="#fff" ${BD}`)+T(480,310,'Productive = working',26,`fill="${GR}" ${BD}`)+T(480,360,'Standby = ready and waiting',26,`fill="${BL}" ${BD}`)+T(480,410,'Unscheduled down = broken, not planned',26,`fill="${RD}" ${BD}`))}
 ${g('3',T(480,300,'Availability = time NOT red ÷ all the time',30,`fill="${M}" ${BD}`)+T(480,360,'Example: watch 100 minutes, red for 20',24)+T(480,405,'Availability = 80 percent',28,BD))}
 ${g('4',T(545,187,'?',44,`fill="#fff" ${BD}`)+T(480,300,'MTTR = average length of the red parts',30,`fill="${M}" ${BD}`)+T(480,360,'Example: red for 50 s, 60 s and 70 s',24)+T(480,405,'MTTR = 60 seconds',28,BD))}
 ${g('5',T(480,60,'Same formula, different time windows',28,BD)+[['82.0 %','Slide 8','25 minutes'],['79.3 %','Slide 10','2 hours'],['74.4 %','Your paper','73 minutes']].map((r,i)=>B(80+i*280,150,240,210)+T(200+i*280,225,r[0],40,`fill="${M}" ${BD}`)+T(200+i*280,280,r[1],24,BD)+T(200+i*280,320,r[2],22)).join('')+T(480,430,'All three are right.',26,BD))}`,
cloud:()=>`
 <g data-hot="1">${B(50,170,240,180,'#E2F0E8')}${T(170,215,'Front door',26,BD)}${T(170,245,'Azure IoT Hub',20)}</g><g data-hot="2-3">${B(360,170,240,180,'#E3E9F4')}${T(480,215,'Checker',26,BD)}${T(480,245,'cloud_ingest.py',20)}</g><g data-hot="4">${B(670,170,240,180,'#FFF6DA')}${T(790,215,'Notebook',26,BD)}${T(790,245,'Neon PostgreSQL',20)}</g>
 ${dot('M292 260 L358 260',1.2,1)}${dot('M602 260 L668 260',1.2,1)}
 ${g('1',T(170,290,'key: edge01 ✓',20,MF)+T(170,320,'key: sim01 ✓',20,MF)+T(480,440,'No key, no entry. Real and practice data stay apart.',24,`fill="${M}" ${BD}`))}
 ${g('2',T(480,290,'right shape? ✓',20)+T(480,320,'right sender? ✓',20))}
 ${g('3',T(480,290,'#15  saved ✓',20,`${MF} fill="${GR}"`)+T(480,320,'#15  again: ignored',18,`${MF} fill="${RD}"`)+T(480,440,'The same letter twice is counted once',24,`fill="${M}" ${BD}`))}
 ${g('4',['#14 | state | step 1','#15 | fault | code 3','#16 | reset | step 0'].map((s,i)=>T(790,277+i*28,s,17,MF)).join('')+T(480,440,'One event = one row',24,`fill="${M}" ${BD}`))}`,
ai:()=>`
 ${B(50,90,360,90,'#fff',K)}${g('1-3',T(230,143,'“Why did cycle 7 fail?”',24,BD))}${g('4',T(230,143,'“Start the conveyor.”',24,BD))}
 ${g('2-',B(50,230,360,230,'#F3E9F7')+T(230,265,'Menu: 7 tools',24,BD)+['cell overview','cycle timeline','list faults','KPIs … and 3 more'].map((s,i)=>T(230,305+i*30,'read: '+s,19)).join('')+T(230,440,'(nothing that moves or writes)',18,`fill="${RD}" ${BD}`))}
 ${g('2-3',B(600,270,300,140,'#FFF6DA','#d8a400')+T(750,330,'Database',26,BD)+T(750,365,'real saved rows',19)+dot('M415 320 L595 320',1.5,2,G,10)+dot('M595 365 L415 365',1.5,2))}
 ${g('3',B(480,50,430,180,'#26252A',K)+['Robot 1: “I placed it.”','Carrier sensor: no wafer','5 s later: fault 3','Down for 29 s'].map((s,i)=>TL(510,92+i*38,s,23,'fill="#fff"')).join(''))}
 ${g('4',B(520,200,370,180,'#26252A',K)+T(705,270,'I can’t do that.',30,`fill="${G}" ${BD}`)+T(705,320,'It has no hands: only read tools',21,'fill="#fff"'))}`,
fault3:()=>`${T(260,70,'Good',28,`fill="${GR}" ${BD}`)}${T(700,70,'Fault 3',28,`fill="${RD}" ${BD}`)}
 ${[260,700].map(x=>`<path d="M${x-170} 250 H${x-95} V310 H${x+95} V250 H${x+170} V380 H${x-170} Z" fill="#cfcdd6" stroke="${K}" stroke-width="3"/>`).join('')}
 <rect x="172" y="284" width="176" height="22" rx="6" fill="${G}" stroke="${K}" stroke-width="3"/><rect x="628" y="238" width="176" height="22" rx="6" fill="${G}" stroke="${K}" stroke-width="3" transform="rotate(-17 795 249)"/>
 <circle cx="260" cy="345" r="13" fill="${GR}"/><circle cx="700" cy="345" r="13" fill="${RD}"/>${T(260,425,'Wafer in the pocket. Sensor sees it.',20)}${T(700,425,'Wafer on the edge. Sensor sees nothing.',20)}${T(480,495,'Simple side view of the carrier, not to scale',17)}`,
phone:()=>`${B(380,190,200,130,'#ECE0E4')}${T(480,245,'Robot 1',26,BD)}${T(480,280,'one call at a time',18)}${B(50,200,210,110,'#fff')}${T(155,250,'Robot program',22,BD)}${T(155,280,'(the real caller)',17)}${B(700,200,210,110,'#fff')}${T(805,250,'Second program',22,BD)}${T(805,280,'“just checking”',17)}
 <path d="M265 255 H300 M340 255 H375 M305 235 L335 275 M335 235 L305 275" stroke="${RD}" stroke-width="7"/><line x1="585" y1="255" x2="695" y2="255" stroke="${GR}" stroke-width="7"/>${T(480,100,'The new call cuts off the old one. The cell stops.',26,BD)}${T(480,420,'Lesson: read only the PLC, leave the robots alone',26,`fill="${M}" ${BD}`)}`,
wall:()=>`${B(720,180,190,140,'#ECE0E4')}${T(815,245,'PLC',30,BD)}${T(815,280,'no password',18)}<rect x="520" y="80" width="50" height="350" fill="${M}"/>${T(545,60,'Firewall',22,BD)}
 ${[['Your edge: read only',130,GR],['Cell team’s programs',240,GR],['Anyone else',350,RD]].map(([s,y,c])=>B(50,y-35,300,70,'#fff',c)+T(200,y+8,s,22,BD)+(c==GR?dot(`M355 ${y} L515 ${y} L715 250`,2.2,2,c,9):dot(`M355 ${y} L505 ${y}`,1.8,2,c,9)+T(440,y+45,'stopped',20,`fill="${c}" ${BD}`))).join('')}${T(480,490,'A guard with a guest list (future work, not built yet)',22)}`
};
return S})(),
