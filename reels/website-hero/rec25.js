// node rec.js site from to [probe]  -> rec/site/NNN.jpg
const {chromium}=require('playwright');const fs=require('fs'),VT=require('./vt.js');const [,,site,A,B,probe]=process.argv;
const ez=x=>{x=Math.max(0,Math.min(1,x));return x<.5?4*x**3:1-(-2*x+2)**3/2};
let Y1=0,Y2=0;const A0=require('./acts.js');const cl=x=>Math.max(0,Math.min(1,x)),q=(i,a,n)=>ez((i-a)/n);
const EV=(e,x)=>`(()=>{const s=document.getElementById('stage');s.dispatchEvent(new PointerEvent('pointer${e}',{clientX:${x},clientY:300,pointerId:1,bubbles:true,pointerType:'touch',isPrimary:true,buttons:1}))})()`;
const C=({
 'dar-al-oud':{vid:1,css:'.fab,.hint{display:none!important}#hero,.hero{height:100svh!important;min-height:100svh!important}',pre:120,y:i=>Math.round(Y1*q(i,81,13)+(Y2-Y1)*(q(i,134,14)-q(i,163,19))),
  tap:[[24,'#next'],[56,'#prev'],[194,'#sadd'],[211,'#bagBtn']],ring:[[22,'#next'],[54,'#prev'],[97,'#spr'],[190,'#sadd'],[226,'#checkout']],
  js:i=>i==92?EV('down',330):i>92&&i<122?EV('move',330-300*q(i,92,30)):i==122?EV('up',30):0},
 'khatwa':{pre:60,tap:[[8,'#nx']]},'volt':{pre:120,y:i=>Math.round(560*q(i,7,24))},
 'batla':Object.assign({},A0.batla),'shahda':Object.assign({},A0.shahda),'qahwa-house':{pre:60,tap:[[9,'#nextS']]},
})[site];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const c=await b.newContext({viewport:{width:390,height:800},deviceScaleFactor:probe?1:+(process.env.D||2.5),isMobile:true,hasTouch:true,locale:'ar-AE'});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,120)));
await p.addInitScript(VT);await p.goto('http://127.0.0.1:8141/demos/'+site+'/index.html',{waitUntil:'load'});
const step=(k,d=1000/60)=>p.evaluate(([k,d])=>{for(let i=0;i<k;i++)__step(d)},[k,d]);
const vids=dt=>p.evaluate(async dt=>{for(const v of document.querySelectorAll('video')){v.pause();if(!v.duration)continue;const t=((v.__t??0)+dt)%v.duration;v.__t=t;await new Promise(r=>{v.onseeked=r;v.currentTime=t;setTimeout.call;__raf(()=>__raf(()=>__raf(()=>__raf(r))))})}},dt);
await p.addStyleTag({content:(C.css||'')+'.demo,.demobar,.dm{display:none!important}*:focus,*:focus-visible{outline:none!important}html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
for(let i=0;i<10;i++){await step(12);await new Promise(r=>setTimeout(r,120))}
await p.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await document.fonts.ready;[...document.querySelectorAll('a,button,div')].forEach(e=>{if(/^\s*اطلب موقع مثله\s*$/.test(e.textContent)&&e.offsetHeight<80){(e.closest('.demo')||e).style.visibility='hidden'}})});
if(C.pre)await step(C.pre);fs.mkdirSync('rec25/'+site+'',{recursive:true});
if(site=='dar-al-oud'){[Y1,Y2]=await p.evaluate(()=>[document.getElementById('sadd').getBoundingClientRect().top+scrollY-690,[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&/خلال 24 ساعة/.test(e.textContent))[0].getBoundingClientRect().top+scrollY-420]);console.log(Y1,Y2)}let y0=0;for(let i=0;i<+B;i++){for(const [f,s] of C.tap||[])if(f==i)await p.evaluate(s=>{const e=document.querySelector(s);if(!e){console.log('no',s);return}e.click()},s);
 for(const [f,s] of C.ring||[])if(f==i)await p.evaluate(s=>{const r=document.querySelector(s).getBoundingClientRect(),d=document.createElement('div');d.id='tapring';d.style.cssText=`position:fixed;z-index:2147483647;left:${r.left+r.width/2-30}px;top:${r.top+r.height/2-30}px;width:60px;height:60px;border-radius:50%;background:rgba(37,211,102,.35);border:3px solid #25d366;box-sizing:border-box;pointer-events:none`;d.dataset.f=0;document.body.append(d)},s);
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#tapring')){const f=+d.dataset.f;d.dataset.f=f+1;const s=f<4?1.5-.17*f:f<6?.85:.85+.12*(f-5);d.style.transform=`scale(${s})`;d.style.opacity=f<6?1:Math.max(0,1-(f-5)/6);if(f>12)d.remove()}});
 if(C.js&&C.js(i))await p.evaluate(C.js(i));if(C.y){const y=C.y(i,ez);if(y!==y0){await p.evaluate(y=>{scrollTo(0,y)},y);y0=y;await p.evaluate(()=>new Promise(r=>__raf(()=>__raf(r))))}}
 if(i)await step(2,1000/48);if(C.vid)await vids(1/24);
 if(i<+A||(probe&&i%+probe))continue;await p.evaluate(()=>new Promise(r=>__raf(()=>__raf(r))));await p.screenshot({path:`rec25/${site}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}
await b.close()})()
