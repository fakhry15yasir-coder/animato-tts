// "Choose your character": every frame is a pure function of time. await renderAt(seconds)
const W=1080,H=1920,FPS=30,R=document.getElementById('root'),GOLD='#ffb938';
const cl=(v,a=0,b=1)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a));
const E={o:x=>1-(1-x)**3,x:x=>x>=1?1:1-2**(-10*x),i:x=>x*x*x,io:x=>x<.5?4*x*x*x:1-(-2*x+2)**3/2,b:x=>{const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2}};
const el=(p,c,h='',s='')=>{const e=document.createElement('div');if(c)(c[0]=='#'?e.id=c.slice(1):e.className=c);e.innerHTML=h;e.style.cssText+=s;p.append(e);return e};
const cv=(p,w,h,s='')=>{const c=document.createElement('canvas');c.width=w;c.height=h;c.style.cssText=s;p.append(c);return c};
const cache=new Map();const load=async u=>{if(cache.has(u))return cache.get(u);const pr=(async()=>createImageBitmap(await(await fetch('../'+u)).blob()))();cache.set(u,pr);if(cache.size>60){const k=cache.keys().next().value;const o=await cache.get(k);cache.delete(k);if(!keep.has(k))o.close();else cache.set(k,Promise.resolve(o))}return pr};const keep=new Set();
const fr=(n,i)=>`rec/${n}/${String(i).padStart(3,'0')}.jpg`;
/* ---------- roster ---------- */
// name, frame, crop centre x,y and width in site px (432 wide)
const T=[['alya',0,216,150,250],['majlis',0,216,392,330],['gym',5,216,330,330],['milaqa',0,216,262,372],
['batla',36,216,470,370],['cafe',0,216,270,330],['palm',0,216,300,390],['volt',14,250,330,400],
['miqat',0,222,262,300],null,['khatwa',0,216,372,415],['oud',0,216,330,400],
['hadaya',0,216,392,400],['shahda',0,216,424,330],['noor',0,216,290,400],['dakin',0,216,300,400],
['glow',0,216,440,330],['salsal',0,216,330,360],['smile',0,216,250,430],['lumiere',0,216,200,400]];
const PX=252,PY=212,grid=el(R,'#grid'),tiles=T.map((d,i)=>{const x=(i%4)*PX,y=(i>>2)*PY;const e=el(grid,'tile','',`left:${x}px;top:${y}px`);
 if(d)e.c=cv(e,840,700);else{e.style.cssText+=`background:#0e0d0c;border:4px dashed #6d6558`;e.q=el(e,'','?',`position:absolute;inset:0;font:400 128px/190px Anton;text-align:center;color:#8d8474`)}return e});
const sel=el(grid,'#sel','<b>P1</b>');
const title=el(R,'#title','<div id="t1">Choose your</div><div id="t2">character</div>');
/* ---------- the three full entrances ---------- */
const mk=(o)=>{const f=el(R,'f');f.style.background=o.bg;const rows=el(f,'rows');const n=o.rowsN||6;for(let i=0;i<n;i++)el(rows,'',Array(7).fill(o.name).join('&nbsp;&nbsp;'),`top:${o.top+i*o.gap}px;font-size:${o.size}px;line-height:1.35;color:${o.ink};opacity:.17`);
 const nm=el(f,'name',o.name,`top:${o.nt}px;font-size:${o.ns}px;line-height:1.3;color:${o.ink}`);const site=cv(f,W,H,'position:absolute;inset:0');const hero=document.createElement('img');hero.src='../'+o.img;hero.className='hero';hero.style.width=o.r[2]*2.5+'px';hero.style.height=o.r[3]*2.5+'px';hero.style.objectFit='contain';if(o.sh)hero.style.filter=o.sh;f.append(hero);return{...o,f,rows,nm,scr:site,hero}};
// r = the product's own box inside the site
const F=[
 {n:'khatwa',t:3,site:4,end:6.5,bg:'radial-gradient(circle at 50% 55%,#ffc9a4,#ef8a62 70%)',ink:'#fff',name:'خطوة',img:'k_ember.webp',r:[27.59,205.7,376.7,340.5],s:1.2,rot:-14,nt:250,ns:322,hy:1130,from:[1500,-300],top:-60,gap:330,size:330,main:2,clicks:[[4.467,65,611],[5.133,65,611]],sh:'drop-shadow(0 50px 40px rgba(120,40,10,.35))'},
 {n:'cafe',z:1.014,t:6.5,site:7.5,end:9,bg:'#c98d5b',ink:'#fff4e4',name:'قهوة',img:'latte.webp',r:[76,117,280,590],s:.93,rot:12,nt:170,ns:345,hy:1120,from:[-200,1900],top:-60,gap:330,size:330,main:2,clicks:[[8.033,34,560]],sh:'drop-shadow(0 40px 40px rgba(42,26,18,.35))'},
 {n:'oud',z:1.056,t:9,site:10,end:11.5,bg:'radial-gradient(circle at 50% 45%,#e9d9bd,#dcc3a1 70%)',ink:'#fffaf0',name:'عود',img:'oud_cut.webp',r:[118.84,149.9,194.3,394.7],s:1.28,rot:-9,nt:120,ns:480,hy:1160,from:[540,-1700],top:-40,gap:330,size:380,main:2,clicks:[[10.533,38,685]],sh:'drop-shadow(0 40px 40px rgba(60,30,10,.35))'}].map(mk);
/* ---------- fast round ---------- */
const M=[['batla',11.5,6,1.4],['majlis',12.5,0,.28],['volt',13,4,1],['miqat',13.5,15,1],['gym',14,2,1],['milaqa',14.5,14,1]],MEND=15;
const mf=el(R,'f'),mc=cv(mf,W,H,'position:absolute;inset:0;transform-origin:50% 50%');const mf2=el(R,'f'),mc2=cv(mf2,W,H,'position:absolute;inset:0;transform-origin:50% 50%');
/* ---------- the empty slot ---------- */
const slot=el(R,'f','','background:#0e0d0c');slot.style.inset='auto';
const L1=el(R,'end','<span id="a1"></span><i id="car" style="display:inline-block;width:12px;height:250px;background:#ffb938;vertical-align:middle;margin:0 14px"></i>','font-size:290px;top:230px;direction:rtl'),
 L2=el(R,'end','<span>الـ</span><span style="font-family:Anton;font-weight:400;font-size:196px;color:#ffb938;margin-right:8px">character</span>','font-size:140px;top:590px;direction:rtl'),L3=el(R,'end','الياي','font-size:290px;top:840px;direction:rtl');
const LG=el(R,'end','<span style="color:#f4efe6">Fakhry</span> <span style="color:#d6b27a">Studio</span>','font-size:84px;font-weight:700;top:1290px'),DS=el(R,'end','تصميم مواقع للمحلات','font-size:50px;font-weight:600;top:1402px;direction:rtl'),HD=el(R,'end','@designwithfakhry','font-size:42px;font-weight:500;top:1484px;color:#c9c1b4');
const bar=el(R,'#bar');
const ptr=el(R,'#ptr','<svg width="74" height="90" viewBox="0 0 74 90"><path d="M6 4 L6 66 L22 52 L33 79 L46 73 L35 47 L57 46 Z" fill="#0e0d0c" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></svg><b>P1</b>');
/* ---------- timing ---------- */
const HOP=[[0,11],[.25,7],[.5,6],[.75,2],[1,1],[1.25,5],[1.5,4],[1.75,8],[2,9],[2.5,10]];
const cen=i=>[(i%4)*PX+120,(i>>2)*PY+100];
const hopPos=t=>{let k=0;while(k<HOP.length-1&&t>=HOP[k+1][0])k++;const b=cen(HOP[k][1]);if(!k)return[b,HOP[k][1]];const a=cen(HOP[k-1][1]),u=E.x(seg(t,HOP[k][0],HOP[k][0]+.2));return[[lerp(a[0],b[0],u),lerp(a[1],b[1],u)],HOP[k][1]]};
const GX=(W-(3*PX+240))/2,GY=640,GY2=(H-(4*PY+200))/2;
const show=(e,v)=>e.style.display=v?'':'none';
const draw=async(c,u)=>{if(c.u===u)return;const b=await load(u);c.getContext('2d').drawImage(b,0,0,c.width,c.height);c.u=u};
const setGrid=(z,fx,fy,sx,sy)=>grid.style.transform=`translate(${sx-fx*z}px,${sy-fy*z}px) scale(${z})`;
let last;
async function renderAt(t){last=t;
 const g1=t<3.2,g2=t>=MEND-.02&&t<18.0;show(grid,g1||g2);show(title,t<3.2);show(sel,t<3.2||t>=16.05&&t<17.1);
 if(g1){const[p,on]=hopPos(t);const z0=3.35*Math.exp(-.0);const u=E.io(seg(t,.12,2.05));const z=Math.exp(lerp(Math.log(3.35),0,u))*(1-.03*seg(t,2.05,3));
  // camera follows the pick, then settles on the whole roster
  const gw=3*PX+240,gh=4*PY+200,fx=lerp(p[0],gw/2,E.io(seg(t,.9,2.05))),fy=lerp(p[1],gh/2,E.io(seg(t,.9,2.05)));
  setGrid(z,fx,fy,540,lerp(1120,GY+gh/2,u));
  sel.style.left=p[0]-132+'px';sel.style.top=p[1]-112+'px';
  const lock=t>=2.55,bl=t>=2.0&&t<2.5?Math.sin((t-2)*70)*9*(1-seg(t,2,2.35)):0,hit=seg(t,2.75,2.95);
  sel.style.transform=`translateX(${bl}px) scale(${lock?lerp(1.16,1,E.b(seg(t,2.6,2.85))):1})`;
  sel.style.borderColor=lock&&Math.floor((t-2.6)*15)%2==0&&t>2.7&&t<2.95?'#fff':GOLD;
  tiles.forEach((e,i)=>{const c=i==on;e.style.opacity=lock?(c?1:lerp(.8,.22,seg(t,2.6,2.8))):lerp(c?1:.42,c?1:.8,seg(t,1,2));e.style.transform=c?`scale(${1+.0*hit})`:''});
  tiles[9].q.style.color=on==9?GOLD:'#8d8474';tiles[9].style.borderColor=on==9?GOLD:'#6d6558';
  const k=E.x(seg(t,-.35,.35));document.getElementById('t1').style.transform=`translateX(${(1-k)*-260}px)`;document.getElementById('t2').style.transform=`translateX(${(1-k)*260}px)`;
  title.style.transform=`scale(${lerp(1.04,1,seg(t,0,2))})`}
 /* entrances */
 for(const o of F){const on=t>=o.t-.2&&t<o.end+.22;show(o.f,on);if(!on)continue;const a=t-o.t;
  [...o.rows.children].forEach((r,i)=>{const d=i%2?1:-1;r.style.transform=`translateX(${d*(a*190)+(1-E.x(seg(a,-.05,.5+i*.05)))*d*-900}px)`});
  {const u=E.x(seg(a,.06,.5)),v=E.i(seg(t,o.site-.12,o.site+.06));o.nm.style.transform=`translateY(${(1-u)*-700-v*900}px) scale(${lerp(1,1.05,seg(a,.1,1))})`}
  const s=o.scr,cx=(o.r[0]+o.r[2]/2)*2.5,cy=(o.r[1]+o.r[3]/2)*2.5,land=E.io(seg(t,o.site-.12,o.site+.3)),inn=E.x(seg(a,.02,.62));
  const slow=seg(a,.1,1),bx=lerp(o.from[0],540,inn),by=lerp(o.from[1],o.hy,inn),px=lerp(bx,cx,land),py=lerp(by,cy,land);
  const sc=lerp(lerp(o.s*1.35,o.s*lerp(.96,1.05,slow),inn),1,land),ro=lerp(lerp(o.rot*-3.2,o.rot+slow*4,inn),0,land);
  o.hero.style.transform=`translate(${px-o.r[2]*1.25}px,${py-o.r[3]*1.25}px) scale(${sc}) rotate(${ro}deg)`;
  // the site builds itself around the product, band by band
  const i0=t-o.site-.36,live=i0>=0,idx=Math.floor(i0*FPS+1e-4);const n={khatwa:78,cafe:60,oud:66}[o.n];
  // the recordings hold their taps on known frames; map film time to them
  const rec=o.n=='khatwa'?idx+11:o.n=='cafe'?idx+11:idx+11;
  await draw(s,live?fr(o.n,cl(rec,0,n-1)):fr(o.n+'_h',0));
  const N=9;let path='';if(i0>=.0)s.style.clipPath='none';else{for(let k=0;k<N;k++){const u=E.x(seg(t,o.site-.08+Math.abs(k-4)*.022,o.site+.22+Math.abs(k-4)*.022));const y0=k*H/N,y1=(k+1)*H/N+1,w=u*W,x=k%2?W-w:0;path+=`M${x} ${y0}h${w}V${y1}h${-w}Z`}s.style.clipPath=`path('${path}')`}
  show(s,t>=o.site-.09);o.hero.style.opacity=live?1-seg(i0,0,.18):1;show(o.hero,i0<.19);
  const kick=seg(t,o.site+.28,o.site+.62),sh=t>o.site+.28?Math.sin(kick*16)*(1-kick)*9:0;
  const push=(o.z||1)+(o.z>1.05?0:.045)*seg(t,o.site+.4,o.end)+(sh?.014*(1-kick):0);o.f.style.transform=`translateY(${sh?sh-11*(1-kick):0}px) scale(${push})`;o.f.style.transformOrigin='50% 0';o.f.dataset.p=push}
 /* fast round */
 show(mf,t>=M[0][1]-.15&&t<16.1);show(mf2,false);mf.style.borderRadius='0';mf.style.transform='';mf.style.clipPath='';mf.style.zIndex='';
 if(t>=M[0][1]-.2&&t<16.1){let k=0;while(k<M.length-1&&t>=M[k+1][1])k++;const[n,s0,f0,sp]=M[k];const max={batla:44,volt:29,majlis:29,miqat:29,gym:29,milaqa:29}[n];
  const D=(c,m,tt)=>draw(c,fr(m[0],cl(m[2]+Math.max(0,Math.floor((tt-m[1])*FPS*m[3]+1e-4)),0,{batla:44}[m[0]]||29)));
  await D(mc,M[k],t);const z=(m,tt)=>1+.16*(1-E.x(seg(tt,m[1]-.12,m[1]+.4)))+.03*(tt-m[1]);mc.style.transform=`scale(${z(M[k],t)})`;
  if(M[k+1]&&t>M[k+1][1]-.12){show(mf2,true);await D(mc2,M[k+1],t);mc2.style.transform=`scale(${z(M[k+1],t)})`}
  // pull back into the roster
  if(t>=MEND){const u=E.io(seg(t,MEND,MEND+.62)),c=cen(3);const tx=GX+c[0]-120,ty=GY2+c[1]-100;const w=lerp(W,240,u),h=lerp(H,200,u);const d=T[3],zz=lerp(1,240/(d[4]*2.5),u),ox=lerp(0,(d[2]-d[4]/2)*2.5,u),oy=lerp(0,(d[3]-d[4]*200/480)*2.5,u);mc.style.transform='none';mc.style.transformOrigin='0 0';
   mf.style.transformOrigin='0 0';mf.style.clipPath=`inset(${oy}px ${W-ox-w/zz}px ${H-oy-h/zz}px ${ox}px round ${lerp(0,20,u)/zz}px)`;mf.style.transform=`translate(${lerp(0,tx,u)-ox*zz}px,${lerp(0,ty,u)-oy*zz}px) scale(${zz})`;if(u>=1)show(mf,false)}else{mc.style.transformOrigin='50% 50%'}}
 /* roster again: everyone has a site, one slot is empty */
 const SL=cen(9);
{const k=t>10?29:0;if(tiles[3].k!==k){tiles[3].k=k;const d=T[3],b=await load(fr('milaqa',k)),h=d[4]*200/240;tiles[3].c.getContext('2d').drawImage(b,(d[2]-d[4]/2)*2.5,(d[3]-h/2)*2.5,d[4]*2.5,h*2.5,0,0,840,700)}}
 if(g2){const gw=3*PX+240,gh=4*PY+200;const u=E.io(seg(t,MEND,MEND+.62));const zi=E.io(seg(t,16.75,17.35));const z=Math.exp(lerp(Math.log(lerp(1.5,1,u)),Math.log(7),zi));const px=lerp(gw/2,SL[0],zi),py=lerp(gh/2,SL[1],zi);
  setGrid(z,px,py,540,960);
  tiles.forEach((e,i)=>{const d=Math.hypot((i%4)-1,(i>>2)-2);const off=seg(t,16.0+(4-d)*.05,16.2+(4-d)*.05);e.style.opacity=i==9?1:(i==3&&t<MEND+.62?0:1)*lerp(1,.16,off);e.style.transform=''});
  const on=t>=16.3;tiles[9].q.style.color=on?GOLD:'#8d8474';tiles[9].style.borderColor=on?GOLD:'#6d6558';tiles[9].q.style.opacity=1-seg(t,16.78,16.95);
  const q=E.x(seg(t,16.1,16.4)),A=cen(3);sel.style.left=lerp(A[0],SL[0],q)-132+'px';sel.style.top=lerp(A[1],SL[1],q)-112+'px';sel.style.transform=`scale(${lerp(1.12,1,E.b(seg(t,16.4,16.65)))})`;sel.style.borderColor=GOLD;sel.style.opacity=1-seg(t,16.8,17.0)}else sel.style.opacity=1;
 /* closing line */
 const c0=17.2,e=t>=c0;for(const x of[L1,L2,L3,LG,DS,HD])show(x,e);
 slot.style.cssText='position:absolute;inset:0;background:#0e0d0c;opacity:'+seg(t,17.15,17.35);show(slot,t>17.15);
 if(e){const word='محلك',k=Math.floor(cl((Math.floor(t*30+1e-3)/30-c0+.001)/.1,0,4));document.getElementById('a1').textContent=word.slice(0,k);const car=document.getElementById('car');car.style.opacity=t<17.9?1:0;car.style.width=t<17.9?'12px':'0';car.style.margin=t<17.9?'0 14px':'0';
  const pop=(x,a,dx)=>{const u=E.x(seg(t,a,a+.45));x.style.transform=`translateX(${(1-u)*dx}px)`;x.style.opacity=seg(t,a,a+.08)};pop(L2,17.75,700);pop(L3,18.0,-700);
  for(const[x,a]of[[LG,18.5],[DS,18.6],[HD,18.7]]){const u=E.o(seg(t,a,a+.4));x.style.opacity=u;x.style.transform=`translateY(${(1-u)*40}px)`}}
 /* gold bar that wipes one player to the next */
 const B=[[3,'x'],[6.5,'y'],[9,'x-'],[11.5,'y-'],[12.5,'x'],[13,'y'],[13.5,'x-'],[14,'y-'],[14.5,'x']];show(bar,false);
 for(const o of F){o.f.style.clipPath='none';o.f.style.zIndex=''}mf2.style.clipPath='none';
 const setClip=(d,q)=>{const a=q*100+'%';return d=='x'?`inset(0 ${100-q*100}% 0 0)`:d=='x-'?`inset(0 0 0 ${100-q*100}%)`:d=='y'?`inset(0 0 ${100-q*100}% 0)`:`inset(${100-q*100}% 0 0 0)`};
 for(const[b,d]of B){const w=.15,u=(t-b+w)/(2*w);if(u<0||u>1)continue;const q=E.io(u);show(bar,true);bar.style.zIndex=8;const th=70+120*Math.sin(u*Math.PI);const L=d[0]=='x'?W:H;let pos=d.length>1?L-q*(L+th*1)-0:q*(L+th)-th;const frac=cl(d.length>1?(L-pos-th/2)/L:(pos+th/2)/L);
  bar.style.cssText=`position:absolute;z-index:8;background:${GOLD};`+(d[0]=='x'?`left:${pos}px;top:0;width:${th}px;height:${H}px`:`top:${pos}px;left:0;height:${th}px;width:${W}px`);
  const f=F.find(o=>o.t==b);
  if(f){f.f.style.zIndex=5;const p=+f.f.dataset.p||1;f.f.style.clipPath=setClip(d,frac)}
  else if(b==11.5){mf.style.zIndex=5;mf.style.clipPath=setClip(d,frac)}
  else{const k=M.findIndex(m=>m[1]==b);show(mf2,true);
   if(t>=b){await draw(mc,fr(M[k-1][0],cl(M[k-1][2]+Math.floor((t-M[k-1][1])*FPS*M[k-1][3]+1e-4),0,M[k-1][0]=='batla'?44:29)));mc.style.transform='scale(1.02)'}
   const m=M[k];await draw(mc2,fr(m[0],cl(m[2]+Math.max(0,Math.floor((t-b)*FPS*m[3]+1e-4)),0,29)));mc2.style.transform=`scale(${1+.16*(1-E.x(seg(t,b-.12,b+.4)))+.03*(t-b)})`;mf2.style.clipPath=setClip(d,frac);mf2.style.zIndex=5}}
 for(const o of F){const wip=B.find(b=>b[0]==o.t);if(t>=o.t-.2&&t<o.t-.15)show(o.f,false);if(t>=o.end+.151)show(o.f,false)}
 if(t<M[0][1]-.15)show(mf,false);
 /* player one's pointer */
 let P=null;const key=(L)=>{for(let k=L.length-1;k>=0;k--)if(t>=L[k][0]){const n=L[k+1];if(!n)return[L[k][1],L[k][2]];const u=E.io(seg(t,Math.max(L[k][0],n[0]-.42),n[0]));return[lerp(L[k][1],n[1],u),lerp(L[k][2],n[2],u)]}};
 const clicks=[2.75,...F.flatMap(o=>o.clicks.map(c=>c[0]))];
 for(const o of F)if(t>=o.site+.05&&t<o.end-.05){const c=o.clicks;P=key([[o.site,1240,1500],[c[0][0]-.05,c[0][1]*2.5,c[0][2]*2.5],...(c[1]?[[c[1][0]-.05,c[1][1]*2.5+4,c[1][2]*2.5+6]]:[]),[o.end-.45,c[0][1]*2.5+20,c[0][2]*2.5+30],[o.end,c[0][1]*2.5+420,2100]])}
 show(ptr,!!P);if(P){const o=F.find(o=>t>=o.site&&t<o.end),q=+o.f.dataset.p;P=[540+(P[0]-540)*q,P[1]*q];const near=Math.min(...clicks.map(c=>Math.abs(t-c)));ptr.style.zIndex=7;ptr.style.transform=`translate(${P[0]-6}px,${P[1]-4}px) scale(${1.25*(near<.09?.8+.2*near/.09:1)})`}
}
window.ready=(async()=>{await Promise.all(['400 40px Anton','900 40px Alx','700 40px Alx','500 40px Alx'].map(f=>document.fonts.load(f,'Aمحل')));await Promise.all([...document.images].map(i=>i.decode()));
 for(let i=0;i<T.length;i++){const d=T[i];if(!d)continue;const b=await load(fr(d[0],d[1])),h=d[4]*200/240;tiles[i].c.getContext('2d').drawImage(b,(d[2]-d[4]/2)*2.5,(d[3]-h/2)*2.5,d[4]*2.5,h*2.5,0,0,840,700)}
 await renderAt(0);window.isReady=true})();window.renderAt=renderAt;window.DUR=20;
