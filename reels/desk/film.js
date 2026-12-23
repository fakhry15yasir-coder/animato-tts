// One timeline: live hook -> the same page being designed in the editor -> live again on the beat.
const FPS=30,B0=5.13,BT=.5445,b=k=>B0+k*BT,E0=1.1,END=b(19);           // seconds
const PH=location.pathname.endsWith('phone.html');                              // same timeline, mobile layout
const S=752/1240,FX=234,FY=104,FW=752,FH=720*S;                        // frame inside the editor
const cl=(x,a=0,z=1)=>Math.max(a,Math.min(z,x)),io=x=>(x=cl(x),x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2),oq=x=>1-Math.pow(1-cl(x),3),L=(a,z,k)=>a+(z-a)*k;
const F=document.getElementById('f'),W=()=>F.contentWindow,D=()=>F.contentDocument,$=id=>document.getElementById(id);
// what gets designed: key,label,kind,selector,start,duration (editor seconds)
const EL=[['word','عود','text','.slide.on .word i',.62,.42],['bottle','bottle-oud.png','img','.slide.on .bottle',1.08,.66],
['p2','saffron','img','[data-p="2"]',1.76,.1],['p6','saffron blur','img','[data-p="6"]',1.86,.1],['p0','oud chip','img','[data-p="0"]',1.96,.1],['p1','oud chip','img','[data-p="1"]',2.06,.1],['p7','oud chip blur','img','[data-p="7"]',2.16,.1],['p4','oud chip','img','[data-p="4"]',2.26,.1],['p3','oud chip','img','[data-p="3"]',2.36,.1],['p5','oud chip','img','[data-p="5"]',2.46,.1],
['logo','دار العود','text','.logo',2.6,.16],['tabs','Tabs','text','#tabs',2.76,.2],['icons','Icons','rect','.icons',2.96,.1],
['name','عود الليل','text','#pname',3.06,.14],['meta','Notes','text','#meta',3.16,.08],['tag','Tagline','text','#ptag',3.22,.12],['cta','Button · أضف للسلة','rect','#heroAdd',3.36,.16],['dots','Dots','rect','#dots',3.5,.05],['next','Arrow','rect','#next',3.54,.07],['prev','Arrow','rect','#prev',3.6,.07],['bar','Top bar','rect','.demobar',3.66,.06]];
const PLAY=3.8;const Q={};let box={};
function q(sel){return sel.startsWith('[data')?D().querySelector('.slide.on '+sel):D().querySelector(sel)}
window.measure=()=>{for(const e of EL){const r=q(e[3]).getBoundingClientRect();box[e[0]]=[r.left,r.top,r.width,r.height]}return box};
const pt=(x,y)=>[FX+x*S,FY+y*S];
// ---- cursor -------------------------------------------------------------
let K=[];const cur=(t,x,y,c)=>K.push([t,x,y,c||0]);
window.plan=()=>{lay();measure();K=[];cur(0,560,330);cur(.8,640,300);cur(E0,700,420);
 cur(E0+.02,FX,FY,1);cur(E0+.3,FX+FW,FY+FH,1);cur(E0+.42,1060,300,1);cur(E0+.55,1150,330,1);
 const at=(t,d,k,kind)=>{const [x,y,w,h]=box[k];const a=pt(cl(x+w,0,1240),y),z=pt(cl(x,0,1240),y+h);if(kind=='text'){cur(E0+t,...a,1);cur(E0+t+d,...z)}else if(kind=='rect'){cur(E0+t,...z.map((v,i)=>i?a[1]:v),1);cur(E0+t+d,a[0],z[1],1)}};
 for(const [k,,kind,,t,d] of EL){const [x,y,w,h]=box[k];if(k=='bottle'){cur(E0+t,52,552,1);cur(E0+t+.4,...pt(x+w/2,y+h/2),1);cur(E0+t+.46,...pt(x+w,y+h),1);cur(E0+t+d,...pt(x+w+14,y+h+14),1)}
  else if(kind=='img')cur(E0+t+.05,...pt(cl(x+w/2,20,1220),cl(y+h/2,20,700)),1);else at(t,d,k,kind)}
 cur(E0+PLAY-.02,1152,22,1);cur(E0+PLAY+.12,1152,22,1);
 cur(B0+.25,1040,120);cur(b(2)-.12,60,664);cur(b(2),60,664,1);cur(b(4),62,662,1);cur(b(4)+.45,70,650);
 cur(b(7),1010,395);cur(b(7)+.14,1010,395,1);cur(b(9)+.1,640,372,1);cur(b(9)+.35,700,380);cur(b(9)+.6,1000,392,0);cur(b(9)+.62,1000,392,1);cur(b(11)-.1,690,376,1);cur(b(12),760,330);cur(b(16),770,340);cur(b(17),660,360);cur(END,600,335);
 K.sort((p,r)=>p[0]-r[0])};
function curAt(t){let i=0;while(i<K.length-1&&K[i+1][0]<=t)i++;const a=K[i],z=K[Math.min(i+1,K.length-1)];if(z[0]<=a[0])return [a[1],a[2],a[3]];const k=(t-a[0])/(z[0]-a[0]),drag=a[3]&&z[3]&&t>B0,x=drag?L(io(k),k,.6):io(k);return [L(a[1],z[1],x),L(a[2],z[2],x),(a[3]&&(drag||t-a[0]<.09))||(z[3]&&z[0]-t<.05)?1:0]}
// ---- scroll -------------------------------------------------------------
const SD=[[0,0],[b(5)+.1,0],[b(7),1262],[b(11)-.02,1262],[b(12),2205],[b(12)+.18,2205],[b(13),2833],[b(13)+.18,2833],[b(14),3462],[b(14)+.18,3462],[b(15),4090],[b(15)+.2,4090],[b(17)-.1,6130],[END,6215]];let SC=SD;
window.lay=()=>{if(!PH)return;const d=D(),y=e=>Math.round((typeof e=='string'?d.querySelector(e):e).getBoundingClientRect().top+W().scrollY),sl=[...d.querySelectorAll('#deck>.slot')].map(y),g=y('#pgrid'),m=new Map([[0,0],[1262,y('#spin')-0],[2205,sl[0]+8],[2833,sl[1]+8],[3462,sl[2]+8],[4090,sl[3]+8],[6130,g-150],[6215,g-90]]);SC=SD.map(([t,v])=>[t,m.get(v)]);return JSON.stringify(SC)};
function scr(t){for(let i=1;i<SC.length;i++)if(t<=SC[i][0]){const a=SC[i-1],z=SC[i],k=(t-a[0])/(z[0]-a[0]||1);return L(a[1],z[1],i==SC.length-1?k:io(k))}return SC[SC.length-1][1]}
// ---- site helpers -------------------------------------------------------
window.prep=()=>{const d=D();d.documentElement.style.scrollBehavior='auto';const st=d.createElement('style');st.textContent='::-webkit-scrollbar{display:none}.vf{display:block;width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply;animation:float 6s ease-in-out infinite alternate}.bottle video{display:none!important}';if(PH)st.textContent+='.hero{height:calc(100svh - 58px)!important}';d.head.appendChild(st);
 const N=[120,120,115];window.VF=[...d.querySelectorAll('.bottle video')].map((v,i)=>{const im=d.createElement('img');im.className='vf';v.after(im);const fr=Array.from({length:N[i]},(_,k)=>{const a=new Image();a.src=`/_desk/sp${i}/${String(k+1).padStart(3,'0')}.jpg`;return a});im.src=fr[0].src;return {v,im,fr}});
 [...d.images].forEach(i=>i.loading='eager');return Promise.all(VF.flatMap(o=>o.fr.map(a=>a.decode())))};
const spin=()=>{const now=W().performance.now();for(const o of VF){const t0=o.v.__t0??0;const end=o.v.__p>t0?o.v.__p:now;const n=Math.floor((end-t0)*30/1000+1e-4)%o.fr.length;const s=o.fr[(n+o.fr.length)%o.fr.length].src;if(o.im.src!==s)o.im.src=s}};
window.step=(n,dt=1000/FPS)=>{for(let i=0;i<n;i++)W().__step(dt);spin()};
const vis=(el,o,cp,tr)=>{el.style.setProperty('transition','none','important');o==null?el.style.removeProperty('opacity'):el.style.setProperty('opacity',o,'important');el.style.clipPath=cp||'';if(tr!==undefined)el.style.scale=tr};
const sb=(x,y,w,h,lab)=>`<div class=sb style="left:${x}px;top:${y}px;width:${w}px;height:${h}px">${[[-5,-5],[w-6,-5],[-5,h-6],[w-6,h-6]].map(([l,t])=>`<b style="left:${l}px;top:${t}px"></b>`).join('')}${lab?`<div class=dim style="left:${w/2-32}px;top:${h+6}px">${lab}</div>`:''}</div>`;
function panel(name,x,y,w,h,kind,fill){const f=(a,v)=>`<div class=fld><em>${a}</em>${v}</div>`;$('rp').innerHTML=`<div class=hd><span>Design</span><span style="color:#888">Prototype</span></div><div class=sec style="color:#fff">${name}</div><div class=row>${f('X',x)}${f('Y',y)}</div><div class=row>${f('W',w)}${f('H',h)}</div>`+(kind=='text'?`<div class=hd><span>Text</span></div><div class=row><div class=fld>Aref Ruqaa</div></div><div class=row><div class=fld>Bold</div><div class=fld>${Math.round(h*.7)}</div></div>`:'')+`<div class=hd><span>Fill</span><span>+</span></div><div class=row><div class=fld style="justify-content:flex-start"><span class=sw style="background:${fill}"></span>${kind=='img'?'Image':fill.slice(1).toUpperCase()}</div><div class=fld style="flex:0 0 50px">100%</div></div><div class=hd><span>Effects</span><span>+</span></div>${kind=='img'?'<div class=row><div class=fld>Multiply</div></div>':''}<div class=hd><span>Export</span><span>+</span></div>`}
let ed=null;
function editor(on){if(ed===on)return;ed=on;if(PH)D().getElementById('main').style.visibility=on?'hidden':'';if(!on){for(const e of EL){const el=q(e[3]);if(el)vis(el,null,'','')}for(const s of D().querySelectorAll('.rise'))s.style.setProperty('transition','none','important');D().querySelector('.slide.on').style.background='#dcc5a6';D().documentElement.style.background=D().body.style.background='';$('ov').innerHTML='';$('gh').style.opacity=0}}
// ---- one frame ----------------------------------------------------------
let last=-1,down=false;const done=new Set();
window.film=i=>{const t=i/FPS,e=t-E0,live=t<E0||t>=E0+PLAY+.02;const w=$('wrap').style;let [x,y,c]=curAt(t);
 const once=(k,at,f)=>{if(t>=at-1e-6&&!done.has(k)){done.add(k);f()}};
 if(live){editor(false);const z=t<E0?1:io((e-PLAY-.02)/(B0-E0-PLAY-.02));w.transform=`translate(${L(FX,0,z)}px,${L(FY,0,z)}px) scale(${L(S,1,z)})`;w.width='1240px';w.height='720px';w.zIndex=50;if(PH){w.transform='none';w.width='393px';w.height='793px';w.opacity=1}
  if(t>=B0||t<E0){const el=PH?D().getElementById('stage'):D().elementFromPoint(x,y);const P=ty=>el&&el.dispatchEvent(new (W().PointerEvent)(ty,{bubbles:true,cancelable:true,clientX:x,clientY:y,pointerId:1,isPrimary:true,buttons:ty=='pointerup'?0:1}));
   once('n1',b(2),()=>D().getElementById('next').click());once('n2',b(4),()=>D().getElementById('next').click());
   W().scrollTo(0,scr(t));const dr=(t>=b(7)+.14&&t<b(9)+.1)||(t>=b(9)+.62&&t<b(11)-.1);if(dr&&!down)P('pointerdown');else if(dr)P('pointermove');else if(down)P('pointerup');down=dr;c=c||dr;
   if(i>0)step(1)}
 }else{editor(true);w.zIndex=1;w.transform=`translate(${FX}px,${FY}px) scale(${S})`;const fr=io(e/.3);w.width=1240*fr+'px';w.height=720*fr+'px';
  if(PH){w.transform='none';w.width='393px';w.height='793px';w.opacity=e<.3?0:1}const tinted=e>.5,sl=D().querySelector('.slide.on');sl.style.background=tinted?'#dcc5a6':'#fff';D().documentElement.style.background=D().body.style.background=tinted?'#dcc5a6':'#fff';let act=null,tool=e<.32?'t-frame':'t-move',ly=[['Desktop — Home','r']],ov='';
  for(const [k,name,kind,sel,t0,d] of EL){const el=q(sel),[bx,by,bw,bh]=box[k];const p=(e-t0)/d;if(p<0){vis(el,0,'');continue}
   ly.push([name,kind=='text'?'t':'r']);if(p<1.6||(kind=='img'&&p<1.6))act=[k,name,kind,bx,by,bw,bh];if(p<1)tool=kind=='text'?'t-text':kind=='rect'?'t-rect':'t-img';
   const [X,Y]=pt(bx,by);
   if(kind=='text'){const r=oq(p/.9);vis(el,1,r>=1?'':`inset(-80% -20% -80% ${(1-r)*110}%)`)}
   else if(kind=='rect'){const r=oq(p/.8);if(r<1){vis(el,0,'');ov+=`<div class=sb style="left:${X}px;top:${Y}px;width:${bw*S*r}px;height:${bh*S*r}px;background:#0d99ff22"></div>`}else vis(el,1,'')}
   else if(k=='bottle'){if(p<.62){vis(el,0,'');const g=io(p/.6),gh=$('gh').style,gw=L(76,bw*S*.86,g),hh=L(76,bh*S*.86,g);gh.opacity=.9;gh.backgroundImage='url(../dar-al-oud/assets/bottle0.webp)';gh.width=gw+'px';gh.height=hh+'px';gh.left=x-gw/2+'px';gh.top=y-hh/2+'px'}else{$('gh').style.opacity=0;const s=L(.86,1,io((p-.62)/.3));vis(el,1,'',String(s))}}
   else vis(el,cl(p*2),'',String(L(.5,1,oq(p))))}
  if(e<.62){ov=sb(FX,FY,FW*fr,FH*fr,e<.34?`${Math.round(1240*fr)} × ${Math.round(720*fr)}`:'');panel('Desktop — Home',0,0,Math.round(1240*fr),Math.round(720*fr),'rect',tinted?'#dcc5a6':'#ffffff')}
  if(e>.36&&e<.62)ov+=`<div class=pick style="left:812px;top:215px"><div class=grad></div><div class=hue></div><div class=row style="padding:8px 0 0"><div class=fld>${tinted?'DCC5A6':'FFFFFF'}</div></div></div>`;
  if(act){const [k,n,kd,bx,by,bw,bh]=act,[X,Y]=pt(bx,by);if(!(k=='bottle'&&$('gh').style.opacity>0))ov+=sb(X,Y,bw*S,bh*S,k=='bottle'?`${Math.round(bw)} × ${Math.round(bh)}`:'');panel(n,Math.round(bx),Math.round(by),Math.round(bw),Math.round(bh),kd,k=='word'?'#fffaf2':'#2a1810')}
  $('ov').innerHTML=ov;$('lab').style.cssText=`left:${FX}px;top:${FY-18}px`;const show=ly.length>17?[ly[0],...ly.slice(ly.length-16)]:ly;
  $('layers').innerHTML=show.map((l,j)=>`<div class="layer${j==show.length-1?' sel':''}" style="padding-left:${j?28:14}px"><i class="${l[1]=='t'?'t':''}">${l[1]=='t'?'T':''}</i>${l[0]}</div>`).join('');
  for(const n of document.querySelectorAll('.tool'))n.classList.toggle('on',n.id==tool)}
 $('play').classList.toggle('on',e>PLAY-.06&&t<B0);$('cur').style.cssText=`left:${x-3}px;top:${y-2}px;transform:${c?'scale(.84)':'none'}`;if(PH){const Y=W().scrollY,k=D().elementFromPoint(196,785)?.closest('.hero,#spin');$('home').style.background=k&&w.opacity!=='0'?'#000':'#fff'}return [x,y]};
window.N=Math.round(END*FPS);
