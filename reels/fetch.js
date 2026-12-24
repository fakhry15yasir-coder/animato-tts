// One polite visit: saves the live demo site to a HAR so every render after that is offline.
const {chromium}=require('playwright');const [,,url,har]=process.argv;
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,recordHar:{path:har,content:'embed'}});const p=await c.newPage();
const r=await p.goto(url,{waitUntil:'load',timeout:45000});await p.waitForTimeout(1500);
if(r.status()!=200||/verify your browser/i.test(await p.evaluate(()=>document.body.innerText))){console.error('BLOCKED',r.status());await b.close();process.exit(2)}
await p.evaluate(()=>[...document.images].forEach(i=>i.loading='eager'));
const H=await p.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<H;y+=700){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(150)}
await p.waitForTimeout(2500);console.log(p.url(),H,'missing images:',await p.evaluate(()=>[...document.images].filter(i=>i.src&&!i.naturalWidth).length));
await c.close();await b.close()})().catch(e=>{console.error(e.message);process.exit(1)})
