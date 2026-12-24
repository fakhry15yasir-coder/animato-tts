// Usage: node render.js <episode.js> <site.har> <outDir> [k/n | t1,t2,...]   Renders the real site inside a deterministic clock.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ep=require(path.resolve(process.argv[2])),har=process.argv[3],out=process.argv[4];const stills=process.argv[5];
const FPS=30,DT=1000/FPS;fs.mkdirSync(out,{recursive:true});
const VT=()=>{let now=0,id=1;const T=new Map(),R=new Map(),D0=1798000000000;performance.now=()=>now;Date.now=()=>D0+now;
 window.requestAnimationFrame=f=>{R.set(++id,f);return id};window.cancelAnimationFrame=i=>R.delete(i);
 window.setTimeout=(f,d=0,...a)=>{T.set(++id,{f,t:now+(+d||0),a});return id};window.setInterval=(f,d=0,...a)=>{T.set(++id,{f,t:now+Math.max(+d,4),a,i:Math.max(+d,4)});return id};
 window.clearTimeout=window.clearInterval=i=>T.delete(i);Element.prototype.setPointerCapture=()=>{};
 window.__step=dt=>{now+=dt;for(const [i,x] of [...T])if(T.has(i)&&x.t<=now){if(x.i)x.t=now+x.i;else T.delete(i);try{typeof x.f=='function'&&x.f(...x.a)}catch(e){}}
  const r=[...R];R.clear();for(const[,f]of r)try{f(now)}catch(e){}
  for(const a of document.getAnimations()){try{if(a.playState!='paused')a.pause();const e=a.effect.getComputedTiming().endTime,n=(+a.currentTime||0)+dt;if(n>=e&&e!=Infinity)a.finish();else a.currentTime=n}catch(e){}}}};
const STAGE=`<!doctype html><html style='overflow:hidden'><meta charset=utf-8><style>
*{box-sizing:border-box}#o{direction:rtl}body{margin:0;position:relative;overflow:clip;background:#000;overflow:hidden;width:432px;height:768px;font-family:Alexandria,"IBM Plex Sans Arabic","Noto Color Emoji",sans-serif}
#cam{position:absolute;inset:0;transform-origin:0 0}iframe{border:0;width:432px;height:768px;display:block}
#f{position:absolute;width:44px;height:44px;margin:-22px;border-radius:50%;background:rgba(255,255,255,.5);box-shadow:0 0 0 2px rgba(255,255,255,.8),0 4px 16px rgba(0,0,0,.35)}
.n{position:absolute;left:16px;right:16px;height:70px;border-radius:21px;background:rgba(246,244,241,.96);color:#111;display:flex;align-items:center;gap:11px;padding:0 13px;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.n .i{flex:none;width:44px;height:44px;border-radius:11px;display:grid;place-items:center;font-size:27px;line-height:1}.n div{min-width:0;flex:1}.n small{display:flex;justify-content:space-between;font-size:12.5px;color:#666;line-height:1.5}.n b{display:block;font-size:19px;font-weight:600;line-height:1.45;white-space:nowrap}
.c{position:absolute;left:18px;right:18px;text-align:center;font-weight:700;font-size:29px;line-height:1.45}.c span{display:inline-block;background:#fff;color:#0b0b0b;border-radius:14px;padding:5px 17px 10px}
.c small{display:block;font-size:15px;font-weight:600;opacity:.6}
.p{position:absolute;left:50%;transform:translateX(-50%);background:rgba(20,20,20,.92);color:#fff;font-size:19px;font-weight:600;padding:11px 20px 13px;border-radius:15px;white-space:nowrap}
#d{position:absolute;inset:0;background:#000;opacity:0}</style><body><div id=cam><iframe src="${ep.url}"></iframe><div id=f></div></div><div id=d></div><div id=o></div></body>`;
const io=x=>x<0?0:x>1?1:x*x*(3-2*x),outq=x=>x<0?0:x>1?1:1-Math.pow(1-x,4);
const kf=(K,t)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<=K[i][0]){const a=K[i-1],b=K[i],k=io((t-a[0])/(b[0]-a[0]||1));return a.slice(1).map((v,j)=>v+(b[j+1]-v)*k)}return K[K.length-1].slice(1)};
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5});const p=await c.newPage();await p.addInitScript(VT);
await c.routeFromHAR(har,{notFound:'abort'});const org=new URL(ep.url).origin;
await p.route(org+'/__stage',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:STAGE}));
await p.route(u=>u.href.split('#')[0]==ep.url,async r=>{const h=JSON.parse(fs.readFileSync(har)).log.entries.find(e=>e.request.url==ep.url&&e.response.status==200).response.content;r.fulfill({contentType:'text/html; charset=utf-8',body:h.encoding=='base64'?Buffer.from(h.text,'base64'):h.text})});
await p.goto(org+'/__stage',{waitUntil:'load',timeout:30000});
{const u=(f)=>fs.readFileSync(path.join(__dirname,f)).toString('base64');await p.addStyleTag({content:`@font-face{font-family:Alexandria;font-weight:100 900;src:url(data:font/woff2;base64,${u('Alexandria.woff2')});unicode-range:U+0600-06FF,U+200C-200E,U+FE70-FEFC}@font-face{font-family:Alexandria;font-weight:100 900;src:url(data:font/woff2;base64,${u('Alexandria-latin.woff2')});unicode-range:U+0000-00FF,U+2000-206F}`});await p.evaluate(()=>Promise.all(['محفظتي',' @a'].flatMap(x=>['600 20px Alexandria','700 20px Alexandria','400 20px Alexandria'].map(f=>document.fonts.load(f,x)))))}
const step=n=>p.evaluate(([n,d])=>{const w=document.querySelector('iframe').contentWindow;for(let i=0;i<n;i++)w.__step(d)},[n,DT]);
await p.evaluate(()=>{const w=document.querySelector('iframe').contentWindow;w.document.documentElement.style.scrollBehavior='auto';[...w.document.images].forEach(i=>i.loading='eager')});
await step(60);for(const y of ep.warm||[]){await p.evaluate(y=>document.querySelector('iframe').contentWindow.scrollTo(0,y),y);await step(12);await p.waitForTimeout(500)}
await p.evaluate(y=>document.querySelector('iframe').contentWindow.scrollTo(0,y),ep.scroll[0][1]);await step(40);await p.waitForTimeout(700);
const N=Math.round(ep.len*FPS);let down=false;const part=/^(\d+)\/(\d+)$/.exec(stills||'');const want=part?{has:i=>Math.floor(i*part[2]/N)==part[1]-1}:stills?new Set(stills.split(',').map(s=>Math.round(+s*FPS))):null;
for(let i=0;i<N;i++){const t=i/FPS;const [sy]=kf(ep.scroll,t),[x,y,op]=kf(ep.finger,t),cam=kf(ep.cam,t);let sh=[0,0];for(const s of ep.shake||[]){const k=t-s;if(k>=0&&k<.4){const a=13*(1-k/.4);sh=[a*Math.sin(i*2.7),a*Math.cos(i*3.9)]}}
 const drag=(ep.drags||[]).some(([a,b])=>t>=a&&t<b),taps=(ep.taps||[]).filter(s=>Math.round(s*FPS)==i).length;
 const ns=(ep.notifs||[]).filter(n=>t>=n.t&&t<n.end+.25);
 const items=ns.map(n=>{const newer=ns.filter(m=>m.t>n.t);const push=newer.reduce((s,m)=>s+outq((t-m.t)/.3),0);const ent=outq((t-n.t)/.32),ex=io((t-n.end)/.22);return {k:'n',icon:n.icon,bg:n.bg||'#ffd84a',from:n.from,text:n.text,top:(n.top||ep.notifTop)+push*77-(1-ent)*110,o:Math.min(1,ent*1.6)*(1-ex)*(push>1.5?0:push>.05?1-.12*push:1),s:1-.04*Math.min(push,1)}});
 const caps=(ep.caps||[]).filter(q=>t>=q.t&&t<q.end).map(q=>({k:'c',html:q.html,top:q.top,s:t<.02||q.t==0?1:.8+.2*outq((t-q.t)/.22)}));const pills=(ep.pills||[]).filter(q=>t>=q.t&&t<q.end).map(q=>({k:'p',text:q.text,top:q.top,o:io((t-q.t)/.12)}));
 const dark=(ep.dark||[]).reduce((m,[a,b,v])=>Math.max(m,t>=a&&t<b?v*io((t-a)/.25)*(1-io((t-b+.15)/.15)):0),0);
 await p.evaluate(([sy,x,y,op,cam,sh,ev,taps,items,dark,sq,js])=>{const w=document.querySelector('iframe').contentWindow,D=w.document;w.scrollTo(0,sy);
  const fire=(ty,el)=>el&&el.dispatchEvent(new w.PointerEvent(ty,{bubbles:true,cancelable:true,composed:true,clientX:x,clientY:y,pointerId:1,pointerType:'touch',isPrimary:true,button:0,buttons:ty=='pointerup'?0:1}));const el=D.elementFromPoint(x,y);
  if(ev)fire(ev,el);if(taps){fire('pointerdown',el);fire('pointerup',el);(el.closest('button,a')||el).click()}if(js)w.eval(js);
  const f=document.getElementById('f').style;f.left=x+'px';f.top=y+'px';f.opacity=op;f.transform=`scale(${sq})`;
  let [s,cx,cy]=cam;if(sh[0]||sh[1])s*=1.07;document.getElementById('cam').style.transform=`translate(${216-cx*s+sh[0]}px,${384-cy*s+sh[1]}px) scale(${s})`;document.getElementById('d').style.opacity=dark;
  document.getElementById('o').innerHTML=items.map(n=>n.k=='n'?`<div class=n style="top:${n.top}px;opacity:${n.o};transform:scale(${n.s})"><span class=i style="background:${n.bg}">${n.icon}</span><div><small><span>${n.from}</span><span>الآن</span></small><b>${n.text}</b></div></div>`:n.k=='c'?`<div class=c style="top:${n.top}px;transform:scale(${n.s})"><span>${n.html}</span></div>`:`<div class=p style="top:${n.top}px;opacity:${n.o}">${n.text}</div>`).join('');w.__step(1000/30)},
  [sy,x,y,op,cam,sh,drag&&!down?'pointerdown':drag?'pointermove':down?'pointerup':null,taps,[...items,...pills,...caps],dark,drag||(ep.taps||[]).some(s=>Math.abs(t-s)<.09)?.8:1,(ep.js||[]).filter(j=>Math.round(j[0]*FPS)==i).map(j=>j[1]).join(';')]);down=drag;
 if(!want||want.has(i))await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}
console.log('frames',N);await b.close()})().catch(e=>{console.error(e.message);process.exit(1)})
