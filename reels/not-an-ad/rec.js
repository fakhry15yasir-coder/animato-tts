// node rec.js name...   virtual-time recorder for the local demo sites
const {chromium}=require('playwright');const fs=require('fs');
const VT=()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
 let now=0,id=1;const T=new Map(),R=new Map(),D0=1798000000000;performance.now=()=>now;Date.now=()=>D0+now;
 window.__raf=window.requestAnimationFrame.bind(window);
 window.requestAnimationFrame=f=>{R.set(++id,f);return id};window.cancelAnimationFrame=i=>R.delete(i);
 window.setTimeout=(f,d=0,...a)=>{T.set(++id,{f,t:now+(+d||0),a});return id};window.setInterval=(f,d=0,...a)=>{T.set(++id,{f,t:now+Math.max(+d,4),a,i:Math.max(+d,4)});return id};
 window.clearTimeout=window.clearInterval=i=>T.delete(i);Element.prototype.setPointerCapture=()=>{};
 window.open=()=>null;
 window.__step=dt=>{now+=dt;for(const [i,x] of [...T])if(T.has(i)&&x.t<=now){if(x.i)x.t=now+x.i;else T.delete(i);try{typeof x.f=='function'&&x.f(...x.a)}catch(e){}}
  const r=[...R];R.clear();for(const[,f]of r)try{f(now)}catch(e){}
  for(const a of document.getAnimations()){try{if(a.playState!='paused')a.pause();const e=a.effect.getComputedTiming().endTime,n=(+a.currentTime||0)+dt;if(n>=e&&e!=Infinity)a.finish();else a.currentTime=n}catch(e){}}}};
const S=require('./scenes.js');
(async()=>{const b=await chromium.launch();const L=process.argv.slice(2);
async function w(){while(L.length){const n=L.shift(),s=S[n];const out='rec/'+n;fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const c=await b.newContext({viewport:{width:390,height:790},deviceScaleFactor:s.dsf||2,isMobile:true,hasTouch:true,locale:'ar-AE'});const p=await c.newPage();
await p.route(/wa\.me/,r=>r.abort());if(!s.real)await p.addInitScript(VT);
try{await p.goto('http://127.0.0.1:8123/'+s.url,{waitUntil:'load'});const step=(k,d=1000/60)=>s.real?p.waitForTimeout(k*d):p.evaluate(([k,d])=>{for(let i=0;i<k;i++)__step(d)},[k,d]);
await new Promise(r=>setTimeout(r,900));for(let i=0;i<8;i++){await step(20);await new Promise(r=>setTimeout(r,120))}
await p.evaluate(h=>{for(const e of document.querySelectorAll('body *')){const t=e.textContent;if(t.length<160&&/اطلب موقع مثله|معاينة تصميم|موقع تجريبي من|تصميم Fakhry/.test(t)){let q=e,f=e;while(q&&q!==document.body){const ps=getComputedStyle(q).position;if(ps=='fixed'||ps=='sticky'||ps=='absolute')f=q;q=q.parentElement}if(f.getBoundingClientRect().height<120)f.style.setProperty('display','none','important')}}
 for(const q of h||[])document.querySelectorAll(q).forEach(e=>e.style.setProperty('visibility','hidden','important'));
 const d=document.createElement('div');d.id='__dot';d.style.cssText='position:fixed;z-index:2147483647;left:-100px;top:0;width:46px;height:46px;margin:-23px;border-radius:50%;background:rgba(255,255,255,.5);border:2px solid rgba(255,255,255,.95);box-shadow:0 3px 14px rgba(0,0,0,.4);pointer-events:none;opacity:0';document.documentElement.append(d)},s.hide);
await step(4);
if(s.setup){await s.setup(p,step)}
if(s.probe)console.log(n,JSON.stringify(await p.evaluate(s.probe)));
const shot=async i=>{await p.evaluate(()=>new Promise(r=>(window.__raf||requestAnimationFrame)(()=>r())));await p.screenshot({path:`${out}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:92})};
const N=s.frames||1;for(let i=0;i<N;i++){if(s.at)await s.at(p,i,step);if(i)await step(2);await shot(i)}
console.log(n,'ok',N)}catch(e){console.log(n,'ERR',e.message.slice(0,200))}await c.close()}}
await Promise.all([w(),w(),w(),w()]);await b.close()})()
