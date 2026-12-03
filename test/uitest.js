const w=m=>new Promise(r=>setTimeout(r,m)),R={};const until=async(f,ms=15000)=>{const t=Date.now();while(!f()&&Date.now()-t<ms)await w(50);return Date.now()-t};
l=2;b=3;show(true);await w(600);
$('hb').click();R.paused=!talk;R.box=$('ask').style.display;R.live=LIVE;
$('aq').value='SLOW How does it decide?';$('ag2').click();await w(1500);R.status=$('am').textContent;
R.msToFirst=await until(()=>br);R.title=$('ti').textContent;R.talk=talk;R.voice=(voice()||{}).name;R.speaking=speechSynthesis.speaking;
await w(400);next();next();R.holdMsg=$('cap').textContent;R.waiting=wait;await until(()=>b==2);R.resumedAt=b;R.resTalk=talk;
await until(()=>!br.open);R.steps=br.b.map(x=>x[1].d||x[1].i);R.spoken=br.s[1];R.open=br.open;b=br.b.length-1;next();await w(300);
R.end=$('end').innerText;R.saved=QS.length;R.qs=$('qs').innerText;
$('hb2').click();$('aq').value='follow up';$('ag2').click();await until(()=>br&&br.q=='follow up');R.depth=st.length;await until(()=>!br.open);b=br.b.length-1;show(false);next();await w(200);R.backLabel=$('go').textContent;$('go').click();await w(200);R.afterBack=[br&&br.q,$('end').style.display];$('go').click();await w(400);R.home=[br,l,b,talk,$('ti').textContent];
quiz();R.quizTotal=$('end').innerText.match(/of (\d+)/)[1];
l=2;b=3;home();show(false);$('hb').click();$('aq').value='LOGIN';$('ag2').click();await until(()=>$('li'));R.login=$('am').innerText;
$('hb').click();$('hb').click();$('aq').value='SLOW stop me';$('ag2').click();await w(700);$('ac').click();await w(300);R.cancelled=[ctl,$('ask').style.display,br];
[...$('qs').querySelectorAll('button')][0].click();await w(300);R.replay=[$('ti').textContent,talk];b=br.b.length-1;show(false);next();$('dl').click();await w(600);R.leftAfterDelete=QS.length;R.serverLeft=(await post('/saved').then(r=>r.json())).length;stop();R
