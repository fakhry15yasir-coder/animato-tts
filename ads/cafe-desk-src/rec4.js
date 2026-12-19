const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1330,height:720},deviceScaleFactor:1.5});
await p.goto('https://agency-os-sage-nine.vercel.app/d/example-cafe-5rnegk',{waitUntil:'load'});await p.waitForTimeout(7000);
const MAX=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);
const tops=await p.evaluate(()=>[...document.querySelectorAll('section,footer')].map(s=>Math.round(s.getBoundingClientRect().top+scrollY)));
console.log('MAX',MAX,'tops',JSON.stringify(tops));
await p.addStyleTag({content:'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
const N=500;
let stops=[0,...tops.filter(t=>t>200&&t<MAX-100),MAX];
stops=stops.filter((t,i)=>i==0||t-stops[i-1]>250);
console.log('stops',JSON.stringify(stops));
const n=stops.length, hold=Math.floor(N/(n))*0.45, mv=(N-50-hold*n)/(n-1);
const K=[];let f=20;for(let i=0;i<n;i++){K.push([f,stops[i]]);f+=hold;K.push([f,stops[i]]);f+=mv;}
K.unshift([0,0]);K.push([N,MAX]);
const e=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
function y(f){for(let i=0;i<K.length-1;i++){const[a,ya]=K[i],[b,yb]=K[i+1];if(f<=b){return b==a?yb:ya+(yb-ya)*e((f-a)/(b-a))}}return MAX}
for(let i=0;i<N;i++){await p.evaluate(v=>window.scrollTo(0,v),Math.round(y(i)));await p.waitForTimeout(25);
 await p.screenshot({path:`scrn/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close()})();
