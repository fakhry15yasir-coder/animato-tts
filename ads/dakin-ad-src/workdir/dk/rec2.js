const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const ctx=await b.newContext({viewport:{width:1240,height:720},deviceScaleFactor:1.5});const p=await ctx.newPage();
await p.addInitScript(()=>{let T=0;performance.now=()=>T;const Q=[];window.requestAnimationFrame=f=>{Q.push(f);return Q.length};window.cancelAnimationFrame=()=>{};
 window.__adv=dt=>{T+=dt;const c=Q.splice(0);for(const f of c){try{f(T)}catch(e){console.error(e)}}};});
const cdp=await ctx.newCDPSession(p);
await p.goto('http://localhost:8765/index.html?nointro',{waitUntil:'load'});await new Promise(r=>setTimeout(r,3000));
await p.addStyleTag({content:'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
await cdp.send('Animation.enable');await cdp.send('Animation.setPlaybackRate',{playbackRate:0.05});
fs.mkdirSync('site2',{recursive:true});
const N=+process.argv[2]||175, FT=1000/24, PADMS=FT/0.05;
const K=[[0,0],[112,0],[170,620],[400,620]];
const e=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const y=f=>{for(let i=0;i<K.length-1;i++){const[a,ya]=K[i],[c,yc]=K[i+1];if(f<=c)return ya+(yc-ya)*e((f-a)/(c-a))}return 620};
for(let i=0;i<N;i++){const t0=Date.now();
 await p.evaluate(([v,ft])=>{scrollTo(0,v);__adv(ft/2);__adv(ft/2)},[Math.round(y(i)),FT]);
 await p.screenshot({path:`site2/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});
 const el=Date.now()-t0; if(el<PADMS) await new Promise(r=>setTimeout(r,PADMS-el)); if(i%25==0)console.log(i,el);}
await b.close()})();
