// node rec.js name...  frame-exact recordings of the live demo sites (30 fps virtual clock)
const {chromium}=require('playwright');const fs=require('fs');const U=require('./sites.js');
const VT=()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};let now=0,id=1;const T=new Map(),R=new Map(),D0=1798000000000;performance.now=()=>now;Date.now=()=>D0+now;
 window.__raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>{R.set(++id,f);return id};window.cancelAnimationFrame=i=>R.delete(i);
 window.setTimeout=(f,d=0,...a)=>{T.set(++id,{f,t:now+(+d||0),a});return id};window.setInterval=(f,d=0,...a)=>{T.set(++id,{f,t:now+Math.max(+d,4),a,i:Math.max(+d,4)});return id};window.clearTimeout=window.clearInterval=i=>T.delete(i);Element.prototype.setPointerCapture=()=>{};window.open=()=>null;
 window.__step=dt=>{now+=dt;for(const [i,x] of [...T])if(T.has(i)&&x.t<=now){if(x.i)x.t=now+x.i;else T.delete(i);try{typeof x.f=='function'&&x.f(...x.a)}catch(e){}}const r=[...R];R.clear();for(const[,f]of r)try{f(now)}catch(e){}
  for(const a of document.getAnimations()){try{if(a.playState!='paused')a.pause();const e=a.effect.getComputedTiming().endTime,n=(+a.currentTime||0)+dt;if(n>=e&&e!=Infinity)a.finish();else a.currentTime=n}catch(e){}}}};
const ez=t=>t<0?0:t>1?1:t*t*(3-2*t);const tap=(l)=>async(p,i)=>{for(const[f,x,y]of l)if(f==i)await p.touchscreen.tap(x,y)};
const scroll=(a,b,n,s0=0)=>async(p,i)=>p.evaluate(y=>scrollTo(0,y),a+(b-a)*ez((i-s0)/n));
const S={
 khatwa3:{u:'khatwa',n:140,at:async(p,i)=>{if(i==14||i==98)await p.evaluate(()=>{const e=document.elementFromPoint(65,611);(e.closest('button,a,[role=button]')||e).click()})}},khatwa_h:{u:'khatwa',n:1,hide:'img[src*="k_ember"]'},
 cafe:{n:60,at:tap([[16,34,560]])},cafe_h:{u:'cafe',n:1,hide:'img[src*="latte"]'},
 oud:{n:66,at:tap([[16,38,685]])},oud_h:{u:'oud',n:1,hide:'video'},
 batla:{n:45,at:scroll(0,1500,40)},gym:{n:30},milaqa:{n:30,at:tap([[8,256,733]])},miqat:{n:30,at:tap([[8,216,674]])},majlis:{n:30,at:tap([[6,38,543]])},volt:{n:30,drag:1},noor:{n:30,at:scroll(0,700,28)},palm:{n:30},shahda:{n:30,at:scroll(0,700,28)},alya:{n:24,at:tap([[8,150,622]])},dakin:{n:1,sc:760*2},glow:{n:1},lumiere:{n:1},salsal:{n:1},smile:{n:1},hadaya:{n:30,at:tap([[8,195,692]])}};
(async()=>{const b=await chromium.launch();const L=process.argv.slice(2).length?process.argv.slice(2):Object.keys(S);
async function w(){while(L.length){const n=L.shift(),s=S[n],o='rec/'+n;fs.mkdirSync(o,{recursive:true});const c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true,locale:'ar-AE'});const p=await c.newPage();await p.route(/wa\.me/,r=>r.abort());await p.addInitScript(VT);
try{await p.goto(U[s.u||n],{waitUntil:'load',timeout:30000});const step=(k,d=1000/60)=>p.evaluate(([k,d])=>{for(let i=0;i<k;i++)__step(d)},[k,d]);const g=t=>new Promise(r=>setTimeout(r,t));
await g(900);for(let i=0;i<12;i++){await step(20);await g(120)}
await p.evaluate(h=>{for(const e of document.querySelectorAll('body *')){const t=e.textContent;if(t.length<160&&/اطلب موقع مثله|معاينة تصميم|موقع تجريبي من|تصميم Fakhry/.test(t)){let q=e,f=e;while(q&&q!==document.body){const ps=getComputedStyle(q).position;if(ps=='fixed'||ps=='sticky'||ps=='absolute')f=q;q=q.parentElement}if(f.getBoundingClientRect().height<120)f.style.setProperty('display','none','important')}}if(h)document.querySelectorAll(h).forEach(e=>e.style.setProperty('visibility','hidden','important'))},s.hide);await step(6);if(s.sc){for(let y=0;y<=s.sc;y+=80){await p.evaluate(y=>scrollTo(0,y),y);await step(6)}await step(90)}
const vid=()=>p.evaluate(async()=>{for(const v of document.querySelectorAll('video')){const r=v.getBoundingClientRect();if(!v.duration||r.bottom<0||r.top>768||!r.width)continue;v.pause();await new Promise(k=>{v.onseeked=k;v.currentTime=(v.currentTime+1/30)%v.duration;__raf(()=>0);window.__raf&&fetch('data:,').then(()=>0);const t0=new Date;(function z(q){q>90?k():__raf(()=>z(q+1))})(0)})}});
if(s.drag){await p.mouse.move(300,500);}
if(s.hide||n=='khatwa'||n=='cafe'||n=='oud')console.log(n,JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('img[src*="k_ember"],img[src*="latte"],video')].slice(0,3).map(e=>{const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height,getComputedStyle(e).transform]}))));
for(let i=0;i<s.n;i++){if(s.at)await s.at(p,i);if(s.drag)await p.mouse.wheel(i<15?14:-6,18);if(i){await step(2);await vid()}await p.evaluate(()=>new Promise(r=>__raf(()=>r())));await p.screenshot({path:`${o}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:92})}console.log(n,'ok',await p.title())}catch(e){console.log(n,'ERR',e.message.slice(0,200))}await c.close()}}
await Promise.all([w(),w(),w(),w()]);await b.close()})()
