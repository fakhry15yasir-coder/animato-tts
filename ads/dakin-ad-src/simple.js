const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:720},deviceScaleFactor:1.5});
await p.goto('file://'+process.cwd()+'/simple.html');await p.waitForTimeout(600);await p.screenshot({path:'simple.jpg',type:'jpeg',quality:92});await b.close()})();
