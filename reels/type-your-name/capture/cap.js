// node cap.js site outdir "sec:scroll,..." nframes hideSel
const {chromium}=require('playwright');const fs=require('fs');
const S='/tmp/claude-0/s/032620650438/scratchpad/';
const J={
 milaqa:{k:[[0,0],[.25,0],[.75,591],[1.15,591],[1.65,1182],[2.05,1182],[2.55,1773],[3.0,1773]],d:3.0,hide:'.nav>*{visibility:hidden!important}',extra:'.first'},
 miqat:{k:[[0,0],[.2,0],[1.0,2450],[1.15,2560],[2.6,5000],[3.0,5150]],d:3.0,hide:'.nav>*{visibility:hidden!important}'},
 batla:{k:[[0,0],[.2,0],[2.4,2250],[3.0,2500]],d:3.0,hide:'.nav>*{visibility:hidden!important}'}};
const io=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const at=(k,t)=>{for(let i=1;i<k.length;i++)if(t<=k[i][0]){const[a,x]=k[i-1],[b,y]=k[i];return x+(y-x)*io((t-a)/(b-a))}return k[k.length-1][1]};
(async()=>{const d=process.argv[2],j=J[d];const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
await p.clock.install({time:new Date('2026-12-24T10:09:30')});await p.goto('http://localhost:8123/'+d+'/index.html',{waitUntil:'load'});await p.clock.runFor(1500);await p.evaluate(()=>document.fonts.ready);
await p.addStyleTag({content:'.rq{display:none!important}::-webkit-scrollbar{display:none}'+j.hide});
fs.mkdirSync(S+'cap/'+d,{recursive:true});
const N=Math.round(j.d*30);
for(let i=0;i<=N;i++){await p.evaluate(y=>scrollTo(0,y),at(j.k,i/30));await p.clock.runFor(34);await p.clock.runFor(34);await p.screenshot({path:S+`cap/${d}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:93})}
await b.close();console.log(d,N)})()
