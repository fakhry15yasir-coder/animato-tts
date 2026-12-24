// node r.js t1,t2,.. out        test frames
// node r.js all out sub         every frame, sub sub-frames averaged later
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const[,,a,out,sub='1']=process.argv;fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();let L=[];
if(a!='all')L=a.split(',').map((x,i)=>[+x,`${out}/${String(i).padStart(3,'0')}.png`]);else{const n=20*30,k=+sub;for(let i=0;i<n*k;i++)L.push([(Math.floor(i/k)+(i%k)/k*.6)/30,`${out}/${String(i).padStart(5,'0')}.jpg`])}
L=L.filter(x=>!fs.existsSync(x[1]));const N=a=='all'?4:2,sz=Math.ceil(L.length/N);const t0=Date.now();
await Promise.all([...Array(N)].map(async(_,w)=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://127.0.0.1:8124/film/index.html');await p.waitForFunction('window.isReady',null,{timeout:30000});for(const[t,f]of L.slice(w*sz,(w+1)*sz)){if(a=='all'&&Date.now()-t0>+(process.env.MAX||1e9))break;await p.evaluate(t=>renderAt(t),t);await p.screenshot({path:f,...(f.endsWith('jpg')?{type:'jpeg',quality:95}:{})})}}));await b.close();console.log('done',(Date.now()-t0)/1000,L.length)})()
