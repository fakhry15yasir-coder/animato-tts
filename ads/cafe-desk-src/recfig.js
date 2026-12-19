const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1240,height:720},deviceScaleFactor:1.5});
await p.goto('file://'+process.cwd()+'/figma.html');await p.waitForTimeout(2500);
const ts=process.argv.slice(2).map(Number);
const fs=require('fs');
if(ts.length){for(const t of ts){await p.evaluate(t=>render(t),t);await p.screenshot({path:`tst_${t}.jpg`,type:'jpeg',quality:85});}}
else{fs.mkdirSync('ff',{recursive:true});const N=274;for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/24);await p.screenshot({path:`ff/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}}
await b.close()})();
