// node full.js outdir N  : N sub-frames where things move, one where they do not (linked N times)
const {chromium}=require('playwright');const fs=require('fs');const[,,out,Ns]=process.argv,N=+Ns;fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const FAST=[[0,2.75],[2.8,3.55],[3.85,4.5],[4.65,5.15],[6,7.05],[7.35,8.05],[8.5,9.55],[9.85,10.55],[11,11.8],[12.3,12.8],[12.8,13.3],[13.3,13.8],[13.8,14.3],[14.3,14.8],[14.95,15.7],[16.05,17.4],[17.7,18.6]];
const fast=t=>FAST.some(([a,b])=>t>=a&&t<=b);const L=[];for(let i=0;i<600;i++)L.push(i);
(async()=>{const b=await chromium.launch();const t0=Date.now();const nm=k=>`${out}/${String(k).padStart(5,'0')}.jpg`;
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://127.0.0.1:8124/film/index.html');await p.waitForFunction('window.isReady',null,{timeout:30000});
 while(L.length){const chunk=L.splice(0,10);for(const i of chunk){const f=fast(i/30)?N:1;for(let j=0;j<f;j++){await p.evaluate(t=>renderAt(t),(i+j/f*.55)/30);await p.screenshot({path:nm(i*N+j),type:'jpeg',quality:95})}for(let j=f;j<N;j++)fs.linkSync(nm(i*N),nm(i*N+j))}}}));await b.close();console.log('done',(Date.now()-t0)/1000)})()
