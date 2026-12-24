const {chromium}=require('playwright');const fs=require('fs'),VT=require('./vt.js');const probe=process.argv[2]=='probe';
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:694},deviceScaleFactor:1080/390,isMobile:true,hasTouch:true,locale:'ar-AE'});const p=await c.newPage();
p.on('requestfailed',r=>console.log('fail',r.url().slice(0,90)));
await p.route(/wa\.me/,r=>r.abort());await p.addInitScript(VT);await p.goto('http://127.0.0.1:8131/demos/qahwa-house/index.html',{waitUntil:'load'});
const step=(k,d=1000/60)=>p.evaluate(([k,d])=>{for(let i=0;i<k;i++)__step(d)},[k,d]);
for(let i=0;i<8;i++){await step(10);await new Promise(r=>setTimeout(r,150))}
await p.addStyleTag({content:'.demo{display:none!important}.sheet{padding-bottom:150px!important}*:focus,*:focus-visible{outline:none!important}html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
await p.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await document.fonts.ready;
 const d=document.createElement('div');d.id='__dot';d.style.cssText='position:fixed;z-index:2147483647;left:0;top:0;width:44px;height:44px;margin:-22px;border-radius:50%;background:rgba(255,255,255,.55);border:2px solid #fff;box-shadow:0 3px 14px rgba(0,0,0,.4);pointer-events:none;opacity:0';document.documentElement.append(d);
 window.__q={};window.__tap=(sel,ph)=>{const e=document.querySelector(sel);const r=e.getBoundingClientRect();d.style.left=r.left+r.width/2+'px';d.style.top=r.top+r.height/2+'px';d.style.opacity=ph<0?0:ph<4?ph/4:ph<8?1:Math.max(0,1-(ph-8)/5);d.style.transform=`scale(${ph<5?1.35-ph*.1:.85+Math.min(1,(ph-5)/8)*.5})`;if(sel=='#custAdd'){d.style.left=r.left+34+'px';if(ph>5)d.style.opacity=0}if(ph==5)e.click()};
 window.__top=s=>{const e=document.querySelector(s);return e.getBoundingClientRect().top+scrollY}});
const Y=await p.evaluate(()=>({menu:__top('#hgrid')-76,loy:__top('.lcard')-236,film:__top('.film'),hr:__top('#hr')-84,cup:(r=>[r.left,r.top,r.width,r.height])(document.querySelector('.cup img').getBoundingClientRect())}));fs.writeFileSync('y.json',JSON.stringify(Y));console.log(Y);
await p.evaluate(y=>scrollTo(0,y),Y.film);await new Promise(r=>setTimeout(r,200));await step(120);await p.evaluate(()=>scrollTo(0,0));await p.evaluate(()=>new Promise(r=>__raf(()=>__raf(r))));await step(70);
await p.evaluate(()=>document.querySelectorAll('.lcard').forEach(e=>e.classList.contains('in')&&console.log('early')));const ez=x=>x<.5?8*x**4:1-(-2*x+2)**4/2;
const TAPS=[[24,'#nextS'],[53,'#nextS'],[82,'#nextS'],[143,'[data-quick=matcha]'],[162,'#hgrid [data-cust=latte] .ph'],[184,'[data-k=L]'],[198,'[data-k=oat]'],[236,'#custAdd']];
const N=350;const want=probe?[0,25,55,100,165,175,215,240,262,290,330,371]:null;
for(let i=0;i<N;i++){let y=i<106?0:i<136?Y.menu*ez((i-106)/30):i<253?Y.menu:i<281?Y.menu+(Y.hr-Y.menu)*ez((i-253)/28):Y.hr+(i-281)*.35+(Y.loy-Y.hr)*(x=>x*x*(3-2*x))(Math.max(0,Math.min(1,(i-300)/24)));if(i==155||i==251)await p.evaluate(()=>document.querySelector('#toast').classList.remove('show'));
 await p.evaluate(([y,i,T])=>{if(!document.body.classList.contains('lock'))window.scrollTo(0,y);for(const[f,s]of T){const ph=i-f+5;if(ph>=0&&ph<14)__tap(s,ph)}},[y,i,TAPS]);
 await p.evaluate(i=>{const s=document.querySelector('#cust');if(i>=204&&i<=218){const x=(i-204)/14;s.scrollTop=(s.scrollHeight-s.clientHeight)*(x*x*(3-2*x))}},i);if(i)await step(2);
 if(i<+process.argv[2]||i>=+process.argv[3])continue;
 await p.evaluate(()=>new Promise(r=>__raf(()=>__raf(r))));await p.screenshot({path:`take5/${probe?'p':'f'}${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:95})}
await b.close()})()
