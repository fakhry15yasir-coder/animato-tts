const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1240,height:720}});
await p.goto('file://'+process.cwd()+'/figma.html');await p.waitForTimeout(1500);
const r=await p.evaluate(()=>{const o=[];for(let i=0;i<274;i++){const c=curAt(i/24);o.push([c[0],c[1]]);}return o;});
require('fs').writeFileSync('cur.json',JSON.stringify(r));await b.close()})();
