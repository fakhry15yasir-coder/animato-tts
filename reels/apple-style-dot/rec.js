// node rec.js site from to [probe]  -> rec/site/NNN.jpg
const {chromium}=require('playwright');const fs=require('fs'),VT=require('./vt.js');const [,,site,A,B,probe]=process.argv;
const ez=x=>{x=Math.max(0,Math.min(1,x));return x<.5?4*x**3:1-(-2*x+2)**3/2};
const C=require('./acts.js')[site];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:probe?1:+(process.env.D||2.5),isMobile:true,hasTouch:true,locale:'ar-AE'});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,120)));
await p.addInitScript(VT);await p.goto('http://127.0.0.1:8141/demos/'+site+'/index.html',{waitUntil:'load'});
const step=(k,d=1000/60)=>p.evaluate(([k,d])=>{for(let i=0;i<k;i++)__step(d)},[k,d]);
const vids=dt=>p.evaluate(async dt=>{for(const v of document.querySelectorAll('video')){v.pause();if(!v.duration)continue;const t=((v.__t??0)+dt)%v.duration;v.__t=t;await new Promise(r=>{v.onseeked=r;v.currentTime=t;setTimeout.call;__raf(()=>__raf(()=>__raf(()=>__raf(r))))})}},dt);
await p.addStyleTag({content:(C.css||'')+'.demo,.demobar,.dm{display:none!important}*:focus,*:focus-visible{outline:none!important}html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
for(let i=0;i<10;i++){await step(12);await new Promise(r=>setTimeout(r,120))}
await p.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await document.fonts.ready;[...document.querySelectorAll('a,button,div')].forEach(e=>{if(/^\s*اطلب موقع مثله\s*$/.test(e.textContent)&&e.offsetHeight<80){(e.closest('.demo')||e).style.visibility='hidden'}})});
if(C.pre)await step(C.pre);fs.mkdirSync('rec/'+site,{recursive:true});
let y0=0;for(let i=0;i<+B;i++){for(const [f,s] of C.tap||[])if(f==i)await p.evaluate(s=>{const e=document.querySelector(s);if(!e){console.log('no',s);return}e.click()},s);
 if(C.y){const y=C.y(i,ez);if(y!==y0){await p.evaluate(y=>{scrollTo(0,y)},y);y0=y;await p.evaluate(()=>new Promise(r=>__raf(()=>__raf(r))))}}
 if(i)await step(2);if(C.vid)await vids(1/30);
 if(i<+A||(probe&&i%+probe))continue;await p.evaluate(()=>new Promise(r=>__raf(()=>__raf(r))));await p.screenshot({path:`rec/${site}/${probe?'p':''}${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:93})}
await b.close()})()
