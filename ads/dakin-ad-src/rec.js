const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=await b.newPage({viewport:{width:1240,height:720},deviceScaleFactor:1.5});
await p.goto('file://'+process.cwd()+'/bad.html');await p.waitForTimeout(500);await p.screenshot({path:'bad.jpg',type:'jpeg',quality:92});
await p.close();
p=await b.newPage({viewport:{width:1240,height:720},deviceScaleFactor:1.5});
await p.clock.install();
await p.goto('http://localhost:8765/index.html',{waitUntil:'load'});
await p.clock.runFor(1500);
await p.addStyleTag({content:'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
await p.click('#skip');
fs.mkdirSync('site',{recursive:true});
const K=[[0,0],[78,0],[100,720],[150,2200],[184,4320],[220,4320]];
const e=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const y=f=>{for(let i=0;i<K.length-1;i++){const[a,ya]=K[i],[c,yc]=K[i+1];if(f<=c)return ya+(yc-ya)*e((f-a)/(c-a))}return 4320};
for(let i=0;i<220;i++){await p.evaluate(v=>scrollTo(0,v),Math.round(y(i)));await p.clock.runFor(1000/24);
 await p.screenshot({path:`site/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close()})();
