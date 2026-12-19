const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000}});
await p.goto('https://agency-os-sage-nine.vercel.app/d/example-cafe-5rnegk',{waitUntil:'load'});await p.waitForTimeout(7000);
const MAX=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);console.log('MAX',MAX);
await p.addStyleTag({content:'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}'});
// keyframes: [frame, scrollY]
const K=[[0,0],[60,0],[110,1080],[160,1080],[205,2040],[245,2040],[285,2640],[330,2640],[375,3200],[420,3200],[455,MAX],[480,MAX]];
const e=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
function y(f){for(let i=0;i<K.length-1;i++){const[a,ya]=K[i],[b,yb]=K[i+1];if(f<=b){return ya+(yb-ya)*e((f-a)/(b-a))}}return K[K.length-1][1]}
for(let i=0;i<480;i++){await p.evaluate(v=>window.scrollTo(0,v),Math.round(y(i)));await p.waitForTimeout(25);
 await p.screenshot({path:`scr2/f${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close()})();
