// node render.js page outdir dur [times]
const {chromium}=require('playwright');const fs=require('fs');
const [,,page,out,dur,times]=process.argv;fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('http://localhost:8802/film/'+page);await p.waitForFunction('window.READY===true',null,{timeout:60000});
const T=times?times.split(',').map(Number):[...Array(Math.round(dur*30)).keys()].map(i=>i/30);
let i=0;const t0=Date.now();
for(const t of T){await p.evaluate(t=>window.renderAt(t),t);
 await p.screenshot({path:times?`${out}/p_${t}.png`:`${out}/f_${String(i).padStart(4,'0')}.jpg`,...(times?{}:{type:'jpeg',quality:93})});i++;
 if(i%60==0)console.log(i,((Date.now()-t0)/i).toFixed(0)+'ms/f');}
console.log('done',i,'errs',errs.slice(0,5));await b.close()})();
