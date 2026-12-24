// finger: list of [frame,x,y]; taps at frames
const lerp=(a,b,t)=>a+(b-a)*t,ez=t=>t<0?0:t>1?1:t*t*(3-2*t);
const finger=(keys,taps)=>async(p,i)=>{let x=keys[0][1],y=keys[0][2];for(let k=1;k<keys.length;k++){const[a,b]=[keys[k-1],keys[k]];if(i>=a[0]){const t=ez((i-a[0])/(b[0]-a[0]));x=lerp(a[1],b[1],t);y=lerp(a[2],b[2],t)}}
 const near=Math.min(...taps.map(t=>Math.abs(i-t)));const sc=near<4?0.72+0.07*near:1;const o=Math.min(1,Math.max(0,(i-keys[0][0])/5))*Math.min(1,Math.max(0,(keys[keys.length-1][0]-i)/5));
 await p.evaluate(([x,y,s,o])=>{const d=document.getElementById('__dot');d.style.left=x+'px';d.style.top=y+'px';d.style.transform='scale('+s+')';d.style.opacity=o},[x,y,sc,o]);
 if(taps.includes(i))await p.touchscreen.tap(x,y)};
const rects=sel=>`[...document.querySelectorAll('${sel}')].map(e=>{const r=e.getBoundingClientRect();return [(e.currentSrc||e.src||e.innerText||'').split('/').pop().slice(0,22),+r.x.toFixed(1),+r.y.toFixed(1),+r.width.toFixed(1),+r.height.toFixed(1),getComputedStyle(e).transform]})`;
const st=(url,o={})=>({url,dsf:2.5,real:true,...o});
module.exports={lerp,ez,finger,rects,st,
 honey:{url:'shahda/index.html',dsf:3,frames:70,hide:['img[src*="jar.webp"]'],probe:rects('img[src*="jar.webp"],.p')},
 honeyfull:st('shahda/index.html'),
 shoe:st('khatwa/index.html',{hide:['img[src*="k_ember"]'],probe:rects('img[src*="k_ember"]')}),shoefull:st('khatwa/index.html'),
 oud:st('dar-al-oud/index.html',{hide:['video','img[src*="ing0"]'],probe:rects('video,img[src*="ing0"]')}),oudfull:st('dar-al-oud/index.html'),
 latte:st('qahwa-house/index.html',{hide:['img[src*="latte"]'],probe:rects('img[src*="latte"]')}),lattefull:st('qahwa-house/index.html'),
 roses:{url:'batla/index.html',dsf:2,frames:60,at:async(p,i,step)=>{await p.evaluate(y=>scrollTo(0,y),1500*ez(i/50))}},
 abaya:st('noor-atelier/new.html'),salonfull:st('lumiere/new.html'),towerfull:st('palm-key/new.html'),gym:st('iron-desert/new.html'),food:st('bait-al-majlis/index.html'),volt:st('volt/index.html'),glow:st('glow-lab/index.html'),gifts:st('hadaya/index.html'),sadu:st('sadu-home/index.html'),smile:st('bright-smile/index.html'),sada:st('sada/index.html'),basar:st('basar/index.html'),alya:st('maison-alya/index.html'),umami:st('umami/index.html'),
 order:{url:'shahda/index.html',frames:62,setup:async(p,step)=>{for(let y=0;y<=2140;y+=200){await p.evaluate(y=>scrollTo(0,y),y);await step(6)}await p.waitForTimeout?0:0;await p.evaluate(()=>scrollTo(0,2150));await new Promise(r=>setTimeout(r,500));await step(60)},probe:rects('button,a')},
 book:{url:'lumiere/new.html',frames:56,probe:rects('button')},
 tower:{url:'palm-key/new.html',frames:56,probe:rects('button')},
};
const M=module.exports,g=(p)=>new Promise(r=>setTimeout(r,p));
M.order.setup=async(p,step)=>{for(let y=0;y<=2000;y+=200){await p.evaluate(y=>scrollTo(0,y),y);await step(8);await g(60)}await g(400);await step(60)};
M.order.at=finger([[4,330,640],[15,287,400],[24,287,400],[38,105,748],[58,105,748]],[17,41]);M.order.dsf=2.5;
M.book.at=finger([[2,300,600],[10,195,425],[16,195,425],[25,185,688],[32,185,688],[41,69,748],[54,69,748]],[11,27,43]);M.book.dsf=2.5;
M.tower.at=finger([[2,330,560],[13,250,741],[26,250,741]],[15]);M.tower.dsf=3;M.tower.setup=async(p,step)=>{await step(60)};
M.food={...M.food,url:'bait-al-majlis/page.html'};
M.choc=st('dakin/index.html',{setup:async p=>{await p.waitForTimeout(500);await p.evaluate(()=>scrollTo(0,2100));await p.waitForTimeout(1500)}});
M.galcard=st('gallery/index.html',{setup:async p=>{const e=p.getByText('وهني موقعك').first();await e.scrollIntoViewIfNeeded();await p.waitForTimeout(1200)}});
delete M.order.probe;delete M.book.probe;delete M.tower.probe;
