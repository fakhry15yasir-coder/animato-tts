const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1240,height:720},deviceScaleFactor:1.5});
await p.goto('file://'+process.cwd()+'/editor.html');await p.waitForTimeout(3000);
const N=144;require('fs').mkdirSync('fr',{recursive:true});
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),Math.min(1,i/(N-14)));
 await p.screenshot({path:`fr/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close()})();
