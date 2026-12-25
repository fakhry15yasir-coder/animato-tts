const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,locale:'ar-AE',reducedMotion:'reduce'});const p=await c.newPage();await p.goto('http://127.0.0.1:8141/demos/batla/index.html');await p.waitForTimeout(1500);
await p.addStyleTag({content:'.rq,.pd-i{display:none!important}.rv{opacity:1!important;transform:none!important}.ty{visibility:hidden}'});
const n=await p.$$eval('article.it',a=>a.length);console.log(n);
await p.$eval('#g',e=>e.scrollIntoView());await p.waitForTimeout(500);
const info=await p.$$eval('article.it',a=>a.slice(0,8).map(e=>({t:e.innerText.replace(/\n/g,' | '),r:getComputedStyle(e).borderRadius,h:e.innerHTML.slice(0,300)})));console.log(JSON.stringify(info,null,1));
// كرت كامل بخلفية شفافة
await p.evaluate(()=>{for(let e=document.querySelector('#g');e;e=e.parentElement)e.style.background='transparent';document.documentElement.style.background='transparent'});
const a=await p.$$('article.it');for(let i=0;i<12&&i<a.length;i++){await a[i].scrollIntoViewIfNeeded();await p.waitForTimeout(150);await a[i].screenshot({path:`in/ui/card${i}.png`,omitBackground:true})}
await b.close()})()
