const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const ctx=await b.newContext({viewport:{width:1240,height:720},deviceScaleFactor:1.5});const p=await ctx.newPage();
await p.addInitScript(()=>{let T=0;performance.now=()=>T;const Q=[];window.requestAnimationFrame=f=>{Q.push(f);return Q.length};window.cancelAnimationFrame=()=>{};
 window.__adv=dt=>{T+=dt;const c=Q.splice(0);for(const f of c){try{f(T)}catch(e){console.error(e)}}};});
const cdp=await ctx.newCDPSession(p);
await p.goto('http://localhost:8765/index.html?nointro',{waitUntil:'load'});await new Promise(r=>setTimeout(r,3000));
await p.addStyleTag({content:'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
await cdp.send('Animation.enable');
const FT=1000/24, PADMS=FT/0.05;
const SEG=[['s4',1150,18,60],['s5',1900,18,60],['s6',3400,18,60],['s7',4320,18,50],['s8',4995,28,60],['s9',5146,56,0]];
for(const [nm,y0,N,dr] of SEG){
 fs.mkdirSync(nm,{recursive:true});
 await cdp.send('Animation.setPlaybackRate',{playbackRate:1});
 await p.evaluate(v=>scrollTo(0,v),y0);
 for(let i=0;i<40;i++){await p.evaluate(()=>__adv(50));await new Promise(r=>setTimeout(r,50));}
 await cdp.send('Animation.setPlaybackRate',{playbackRate:0.05});
 for(let i=0;i<N;i++){const t0=Date.now();const k=i/(N-1);
  await p.evaluate(([v,ft])=>{scrollTo(0,v);__adv(ft/2);__adv(ft/2)},[Math.round(y0+dr*k*k*(3-2*k)),FT]);
  await p.screenshot({path:`${nm}/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});
  const el=Date.now()-t0;if(el<PADMS)await new Promise(r=>setTimeout(r,PADMS-el));}
 console.log(nm,'done');}
await b.close()})();
