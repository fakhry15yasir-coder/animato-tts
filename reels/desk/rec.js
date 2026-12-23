// node rec.js <outDir> <k/n | t1,t2,...>
// PHONE=1 records the mobile layout for the iPhone
const PH=!!process.env.PHONE;const {chromium}=require('playwright');const fs=require('fs');const [,,out,sel]=process.argv;fs.mkdirSync(out,{recursive:true});
const VT=()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};if(window.top===window)return;
 let now=0,id=1;const T=new Map(),R=new Map(),D0=1798000000000;performance.now=()=>now;Date.now=()=>D0+now;
 HTMLMediaElement.prototype.play=function(){this.__t0=now;this.__p=undefined;return Promise.resolve()};HTMLMediaElement.prototype.pause=function(){this.__p=now};
 window.requestAnimationFrame=f=>{R.set(++id,f);return id};window.cancelAnimationFrame=i=>R.delete(i);
 window.setTimeout=(f,d=0,...a)=>{T.set(++id,{f,t:now+(+d||0),a});return id};window.setInterval=(f,d=0,...a)=>{T.set(++id,{f,t:now+Math.max(+d,4),a,i:Math.max(+d,4)});return id};
 window.clearTimeout=window.clearInterval=i=>T.delete(i);Element.prototype.setPointerCapture=()=>{};
 window.__step=dt=>{now+=dt;for(const [i,x] of [...T])if(T.has(i)&&x.t<=now){if(x.i)x.t=now+x.i;else T.delete(i);try{typeof x.f=='function'&&x.f(...x.a)}catch(e){}}
  const r=[...R];R.clear();for(const[,f]of r)try{f(now)}catch(e){}
  for(const a of document.getAnimations()){try{if(a.playState!='paused')a.pause();const e=a.effect.getComputedTiming().endTime,n=(+a.currentTime||0)+dt;if(n>=e&&e!=Infinity)a.finish();else a.currentTime=n}catch(e){}}}};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:PH?{width:393,height:852}:{width:1240,height:720},deviceScaleFactor:PH?2:1.5});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(VT);await p.goto('http://localhost:8123/_desk/'+(PH?'phone':'stage')+'.html',{waitUntil:'load'});await p.waitForTimeout(1200);await p.addScriptTag({path:__dirname+'/film.js'});
await p.evaluate(()=>prep());await p.evaluate(()=>step(20));await p.waitForTimeout(400);
for(const y of PH?[1200,2300,3000,3700,4400,5100,5800,6500,7200,7800,0]:[1262,2205,3462,4700,6130,0]){await p.evaluate(y=>{document.getElementById('f').contentWindow.scrollTo(0,y);step(3)},y);await p.waitForTimeout(250)}
await p.evaluate(()=>step(50));await p.evaluate(()=>plan());if(PH)console.log(await p.evaluate(()=>lay()));const N=await p.evaluate(()=>window.N);
const part=/^(\d+)\/(\d+)$/.exec(sel||'');const want=part?i=>Math.floor(i*part[2]/N)==part[1]-1:(s=>i=>s.has(i))(new Set(sel.split(',').map(v=>Math.round(v*30))));const C=[];const max=part?Math.ceil(N*part[1]/part[2]):Math.max(...sel.split(',').map(v=>Math.round(v*30)))+1;
for(let i=0;i<max;i++){C.push(await p.evaluate(i=>film(i),i));if(want(i)){await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}}
if(!part||part[1]==part[2])fs.writeFileSync(out+'/cur.json',JSON.stringify(C));console.log('N',N,'done',max);await b.close()})().catch(e=>{console.error(e.message);process.exit(1)})
