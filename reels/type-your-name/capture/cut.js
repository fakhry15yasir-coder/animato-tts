const {chromium}=require('playwright');const S='/tmp/claude-0/s/032620650438/scratchpad/';
(async()=>{const b=await chromium.launch();
const go=async(d,dpr)=>{const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:dpr});await p.clock.install({time:new Date('2026-12-24T10:09:30')});await p.goto('http://localhost:8123/'+d+'/index.html',{waitUntil:'load'});await p.clock.runFor(1500);await p.addStyleTag({content:'.rq,.nav>*{visibility:hidden!important;}.rq{display:none!important}'});return p};
let p=await go('milaqa',2);await p.addStyleTag({content:'.bw,.pr{display:none!important}'});await p.screenshot({path:S+'cap/milaqa_plate.png'});
p=await go('miqat',2);
console.log(await p.evaluate(()=>[...document.querySelector('.stage').children].map(e=>e.tagName+'.'+e.className+'#'+e.id+' '+e.children.length).join(' | ')+' || '+document.querySelector('.stage img').parentElement.outerHTML.slice(0,300)));
await p.evaluate(()=>{window.__w=document.querySelector('.stage img:not(.s)').closest('div')});
await p.addStyleTag({content:'body.pl .stage img,body.pl .stage svg{visibility:hidden!important} body.wo,body.wo html{background:transparent!important} html:has(body.wo){background:transparent!important} body.wo *{visibility:hidden} body.wo .keep,body.wo .keep *{visibility:visible!important}'});
await p.evaluate(()=>document.body.classList.add('pl'));await p.screenshot({path:S+'cap/miqat_plate.png'});
await p.evaluate(()=>{document.body.className='wo';window.__w.classList.add('keep')});
await p.close();
p=await go('miqat',4);await p.addStyleTag({content:'html,body{background:transparent!important} body *{visibility:hidden!important} .keep,.keep *{visibility:visible!important}'});await p.evaluate(()=>document.querySelector('.stage img:not(.s)').closest('div').classList.add('keep'));await p.screenshot({path:S+'cap/watch.png',omitBackground:true});
p=await go('batla',3);await p.evaluate(()=>scrollTo(0,2250));await p.clock.runFor(3000);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.stage *')].slice(0,60).map(e=>e.tagName+'.'+(e.className.baseVal??e.className)+'#'+e.id).join(' ')));
await p.addStyleTag({content:'html,body,.stage,main,section{background:transparent!important} .T,.nav,.bg,.bgs{display:none!important}'});await p.screenshot({path:S+'cap/bouquet.png',omitBackground:true});
await b.close()})()
