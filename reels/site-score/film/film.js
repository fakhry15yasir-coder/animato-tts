import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const $=i=>document.getElementById(i),{sin,cos,PI,min,max,floor,abs}=Math,cl=(x,a=0,b=1)=>min(b,max(a,x)),mix=(a,b,t)=>a+(b-a)*t,sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const rnd=n=>{const x=sin(n*127.1+31.7)*43758.5453;return x-floor(x)};
/* put an element: centre x,y */
const put=(e,o)=>{const op=o.o??1;e.style.visibility=op<=.002?'hidden':'visible';e.style.opacity=op;e.style.transform=`translate(${o.x}px,${o.y}px) translate(-50%,-50%) rotate(${o.r||0}deg) scale(${(o.s??1)*(o.sx??1)},${(o.s??1)*(o.sy??1)})`;e.style.filter=o.b>.15?`blur(${o.b}px)`:'none'};
const size=(e,w,h,r)=>{e.style.width=w+'px';e.style.height=h+'px';e.style.borderRadius=(r??h/2)+'px'};
const O={};const ob=(k,v)=>O[k]={...v};
/* state */
ob('h1',{x:540,y:745,s:1.09,b:0,o:1});ob('h2',{x:756,y:1055,s:1.12,b:0,o:1});
ob('pill',{x:284,y:1058,s:.5,w:392,h:236,k:.92,q:1,sl:0,n:0,ring:0,ro:0,nw:0,b:0,o:1});
ob('cam',{fx:540,fy:1115,sx:540,sy:1115,s:1,rx:0,ry:0,rz:0,o:0,dy:1100});
ob('viv',{x:540,y:1000,r:2400,i:-400,soft:240});
ob('bg',{w:0,g:0});
ob('ph',{p:0,sk:1});ob('price',{p:0,d:0});ob('bt',{a:0,k:0,d:0,s:1});
ob('pan',{x:540,y:1130,w:340,h:340,r:170,s:0,ry:0,rx:0,c:0,bag:1,o:1,by:0,sq:1});
ob('bdg',{x:672,y:1002,s:0,o:1});
ob('hl',{y:140});ob('pay',{x:540,y:1385,w:692,h:128,r:64,o:0,t:1,s:1});ob('ok',{o:0,c:0,p:0,s:1,x:540,y:1010,rot:0,tr:1});ob('okm',{x:540,y:1370,o:0,b:14});ob('oks',{x:540,y:1310,o:0,b:0});ob('go',{s:1});
ob('box',{x:540,y:1015,z:0,rx:0,ry:0,rz:0,s:600,h:.02,o:0});ob('foc',{k:0});ob('vis',{o:1});ob('zc',{z:1,f:1130,c:1130});ob('ring',{o:0,k:0,a:0,spin:0,out:0});
ob('o1',{x:540,y:745,b:24,o:0,s:1});ob('o2',{x:452,y:965,b:30,o:0,s:.6});ob('o3',{x:800,y:985,b:16,o:0,s:1});ob('o4',{x:540,y:1160,b:16,o:0,s:1});
ob('fld',{x:540,y:1010,w:0,h:0,o:1});ob('ft',{o:0,n:0});ob('snd',{x:222,y:1010,s:0,b:0});ob('e1',{x:540,y:785,b:20,o:0,s:1});ob('e2',{x:530,y:1250,b:20,o:0,s:1});
ob('cur',{x:900,y:1700,s:1,o:0});ob('rip',{x:0,y:0,r:0,o:0});
/* captions */
const caps=[['موقعك جذي؟',2.72,3.98],['صور واضحة',4.08,5.45],['سعر واضح',5.62,7.05],['سلة تسوق',7.25,11.4],['دفع أونلاين',11.5,15.35]];
const capE=caps.map(([t,a,b],i)=>{const g=document.createElement('div');g.className='w';g.style.cssText='font-size:112px;display:flex;gap:28px';t.split(' ').forEach(w=>{const s=document.createElement('span');s.textContent=w;s.style.display='inline-block';s.style.padding='0 .1em .42em';s.style.margin='0 -.1em -.42em';g.append(s)});$('caps').append(g);return g});
/* number column */
const seq=[10,2,4,6,8,10];$('col').innerHTML=seq.map((n,i)=>`<i>${i?n:'<span class="gt">10</span>'}</i>`).join('');
const W=[266,136,136,136,136,266];
document.querySelectorAll('#pr .dg').forEach((d,k)=>{const end=[2,9,9][k],n=10*(k+1)+end;let h='';for(let i=0;i<=n;i++)h+=`<i>${i%10}</i>`;const s=document.createElement('span');s.style.display='block';s.innerHTML=h;s.dataset.n=n;d.append(s)});
/* ---------- timeline ---------- */
const E=gsap.parseEase,tl=gsap.timeline({paused:true});
const to=(k,t,d,v,e='expo.out')=>tl.to(O[k],{...v,duration:d,ease:e},t);
const set=(k,t,v)=>tl.set(O[k],v,t);
/* A hook */
to('h1',0,.7,{s:1});to('h2',0,.6,{s:1});
to('pill',.05,.6,{s:1,w:392,h:236,k:.92},'back.out(1.7)');
to('h1',.75,1.03,{s:1.035},'none');
/* B colour drains into the pill, 10 falls to 2 */
to('h1',1.78,.4,{y:640,o:0,b:26,s:.9},'power3.in');to('h2',1.84,.38,{y:960,o:0,b:22},'power3.in');
to('pill',1.95,.85,{x:540,y:312,w:380,h:150,k:.56,q:0,sl:1},'expo.inOut');to('pill',2.2,.95,{n:1,nw:1},'expo.inOut');to('pill',2.7,.7,{ro:1,ring:20});
to('viv',1.95,.8,{r:0,soft:60,x:540,y:312},'power3.inOut');
to('cam',2.35,1.0,{o:1,dy:0,s:1.13,sy:1215},'expo.out');tl.fromTo(O.cam,{rx:52},{rx:6,duration:1.25,ease:'expo.out'},2.35);to('cam',3.2,.9,{s:1.16,ry:4},'none');
/* C photo */
to('cam',3.82,.85,{fx:540,fy:930,sy:1190,s:1.34,rx:12,ry:-19,rz:2.2},'expo.inOut');
to('ph',4.3,.85,{p:1},'power2.inOut');to('ph',4.55,.6,{sk:0},'power2.out');to('bg',4.3,1.0,{w:1,g:.35},'power2.out');
to('pill',4.8,.6,{n:2,ring:40},'expo.out');to('cam',4.7,.95,{s:1.44,ry:-12,rx:7},'none');
/* D price */
to('cam',5.42,.8,{fx:585,fy:1440,sy:1255,sx:598,s:1.64,ry:15,rx:8,rz:-1.6},'expo.inOut');
to('price',5.9,.45,{p:1},'expo.inOut');to('price',5.95,1.0,{d:1},'expo.out');to('pill',6.45,.6,{n:3,ring:60},'expo.out');to('bg',6.3,.8,{g:.55});
to('cam',6.25,.75,{ry:10,s:1.7},'none');
/* E button + cart */
to('cam',6.95,.7,{fx:392,fy:1494,sx:540,sy:1160,s:3.15,ry:-13,rx:6,rz:1},'expo.inOut');
to('foc',6.95,.4,{k:1},'power2.inOut');to('foc',8.12,.35,{k:0},'power2.inOut');to('bt',7.32,.42,{a:1},'expo.inOut');
set('cur',7.2,{x:1010,y:1690});to('cur',7.25,.12,{o:1},'none');to('cur',7.25,.55,{x:690,y:1215},'power3.inOut');
to('cur',7.82,.08,{s:.8},'power2.in');to('cur',7.9,.3,{s:1},'back.out(3)');to('bt',7.82,.08,{s:.88},'power2.in');to('bt',7.9,.5,{s:1},'elastic.out(1,.45)');
set('rip',7.88,{x:665,y:1190,r:30,o:.5});to('rip',7.88,.5,{r:190,o:0});to('bt',7.92,.22,{k:1},'power2.out');to('bt',7.98,.28,{d:1},'power2.out');
to('cur',8.1,.35,{x:1160,y:1760,o:0},'power2.in');
to('cam',8.12,.42,{fx:540,fy:1115,sx:540,sy:1190,s:1,ry:0,rx:0,rz:0},'power3.inOut');
set('box',8.54,{o:1});to('box',8.54,.16,{h:.42},'none');
to('box',8.54,.62,{y:1010,z:420,rx:-46,rz:-28,ry:14,s:400},'power3.out');to('cam',8.56,.36,{s:.3,sy:1130,o:0},'power2.in');
to('pan',9.14,.42,{s:1},'back.out(1.8)');
to('box',9.12,.5,{y:1120,z:0,s:80,rx:-20,rz:40},'power3.in');set('box',9.61,{o:0});
tl.to(O.pan,{sq:.8,duration:.07,ease:'power2.out'},9.58).to(O.pan,{sq:1,duration:.7,ease:'elastic.out(1.1,.4)'},9.65);
to('bdg',9.62,.45,{s:1},'back.out(3)');to('pill',9.62,.6,{n:4,ring:80},'expo.out');to('bg',9.6,.7,{g:.75});
/* F cart opens, flips to payment */
to('pan',10.02,.68,{w:800,h:720,r:58,y:1090,bag:0,c:1},'expo.inOut');to('zc',10.02,.68,{z:1.18,f:1090,c:1130},'expo.inOut');to('zc',11.72,.62,{z:1.25,f:1029,c:1200},'expo.inOut');to('vis',12.66,.26,{o:0},'power2.out');to('zc',12.66,.44,{f:1340,c:1190},'power3.inOut');to('bdg',10.0,.25,{s:0},'back.in(2)');
set('cur',10.6,{x:1090,y:1800});to('cur',10.62,.1,{o:1},'none');to('cur',10.62,.5,{x:760,y:1462},'power3.inOut');
to('cur',11.14,.08,{s:.8},'power2.in');to('cur',11.22,.3,{s:1},'back.out(3)');to('go',11.14,.08,{s:.94},'power2.in');to('go',11.22,.3,{s:1},'back.out(3)');
set('rip',11.2,{x:735,y:1440,r:30,o:.45});to('rip',11.2,.45,{r:190,o:0});
to('pan',11.3,.85,{ry:-180,h:910,y:1115},'expo.inOut');tl.to(O.pan,{s:.86,duration:.4,ease:'power2.in'},11.3).to(O.pan,{s:1,duration:.45,ease:'power2.out'},11.7);
to('cur',11.3,.5,{x:940,y:1330},'power2.inOut');set('pay',11.98,{o:0,y:1487});to('zc',13.24,.66,{z:1,f:960,c:960},'expo.inOut');to('pay',13.0,.01,{o:1},'none');
to('cur',12.2,.35,{x:520,y:1225},'power3.inOut');to('hl',12.5,.32,{y:298},'expo.out');to('cur',12.72,.36,{x:830,y:1408},'power3.inOut');
to('cur',13.08,.08,{s:.8},'power2.in');to('cur',13.16,.3,{s:1},'back.out(3)');to('pay',13.08,.08,{s:.93},'power2.in');to('pay',13.16,.3,{s:1},'back.out(3)');
set('rip',13.12,{x:805,y:1386,r:30,o:.45});to('rip',13.12,.45,{r:200,o:0});to('cur',13.3,.35,{x:1160,y:1800,o:0},'power2.in');
/* G pay → spinner → tick */
set('pan',13.85,{o:0});to('pay',13.24,.2,{t:0},'none');to('pay',13.24,.66,{w:1120,h:1980,r:60,y:960},'expo.inOut');set('pay',16.5,{o:0});
to('ok',13.6,.25,{o:1},'none');set('ok',13.5,{c:.22,rot:-90});to('ok',13.5,.95,{rot:560},'power1.inOut');to('oks',13.7,.3,{o:.7},'power2.out');to('oks',14.18,.2,{o:0,b:12},'power2.in');
to('ok',14.2,.45,{c:1},'expo.inOut');to('ok',14.38,.4,{p:1},'power3.inOut');to('okm',14.4,.5,{o:1,b:0,y:1350});
tl.to(O.ok,{s:1.06,duration:.14,ease:'power2.out'},14.62).to(O.ok,{s:1,duration:.6,ease:'elastic.out(1,.5)'},14.76);
to('pill',14.66,.6,{n:5,nw:0,ring:100},'expo.out');to('bg',14.6,.6,{g:1});
/* H 10/10 takes the screen, colour erupts */
to('ok',15.22,.24,{y:960,s:.7,o:0},'power2.in');to('okm',15.2,.22,{y:1310,o:0,b:16},'power2.in');
to('pill',15.32,.62,{x:540,y:960,w:740,h:330,k:1.2},'expo.inOut');
set('viv',15.7,{x:540,y:960,r:40,i:-300,soft:160});to('viv',15.72,1.0,{r:1700,soft:300},'power2.out');to('viv',16.3,1.0,{i:1700},'power2.inOut');
tl.to(O.pill,{s:1.1,duration:.12,ease:'power2.out'},15.86).to(O.pill,{s:1,duration:.5,ease:'elastic.out(1,.5)'},15.98);
set('ring',15.78,{o:1});to('ring',15.78,1.0,{k:1},'expo.out');tl.fromTo(O.ring,{a:-1.5},{a:1.15,duration:3.0,ease:'power2.out'},15.78);
/* I offer */
to('pill',16.62,.38,{s:.7,o:0,b:24},'power3.in');
to('o1',16.9,.55,{o:1,b:0});to('o2',17.02,.65,{o:1,b:0,s:1},'back.out(1.6)');to('o3',17.14,.45,{o:1,b:0});to('o4',17.26,.45,{o:1,b:0});
/* J collapse → comment field */
to('ring',18.94,.56,{k:0,spin:2.6},'power3.in');set('ring',19.5,{o:0});
to('o1',18.84,.36,{y:930,s:.4,o:0,b:16},'power3.in');to('o2',18.84,.4,{y:1000,s:.2,o:0,b:14},'power3.in');to('o3',18.84,.36,{y:1030,s:.3,o:0},'power3.in');to('o4',18.84,.36,{y:1030,s:.3,o:0},'power3.in');
to('fld',19.30,.18,{w:70,h:70},'power2.out');to('fld',19.45,.6,{w:880,h:244},'back.out(1.25)');to('snd',19.70,.45,{s:1},'back.out(2.2)');to('e1',19.60,.5,{o:1,b:0});
to('ft',19.72,.1,{o:1},'none');to('ft',19.72,.5,{n:1},'steps(4)');
set('cur',20.04,{x:960,y:1500});to('cur',20.04,.1,{o:1},'none');to('cur',20.04,.42,{x:262,y:1050},'power3.inOut');to('cur',20.46,.08,{s:.8},'power2.in');to('cur',20.54,.3,{s:1},'back.out(3)');
to('snd',20.46,.08,{s:.84},'power2.in');to('snd',20.54,.5,{s:1},'elastic.out(1,.45)');to('cur',20.72,.12,{o:0},'none');
set('viv',20.54,{x:222,y:1010,r:0,i:-400,soft:60});to('viv',20.56,.75,{r:2300,soft:260},'power2.inOut');to('e2',20.99,.55,{o:1,b:0});
tl.set({}, {}, 23);window.DUR=23;
for(const q of[4.8,6.45,9.62])tl.to(O.pill,{s:1.28,duration:.14,ease:'power2.out'},q).to(O.pill,{s:1,duration:.6,ease:'elastic.out(1,.55)'},q+.16);
/* ---------- 3D gifts ---------- */
const R=new THREE.WebGLRenderer({canvas:$('gl'),alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920,false);R.outputColorSpace=THREE.SRGBColorSpace;
const sc=new THREE.Scene(),camr=new THREE.PerspectiveCamera(35,1080/1920,100,9000);camr.position.z=960/Math.tan(17.5*PI/180);
const pm=new THREE.PMREMGenerator(R);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.62;
const dl=new THREE.DirectionalLight(0xfff1e2,1.75);dl.position.set(-500,900,1400);sc.add(dl);
const im=s=>new Promise(r=>{const i=new Image;i.onload=()=>r(i);i.src=s});
const tex=c=>{const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const SHAD=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),g=x.createRadialGradient(128,128,10,128,128,128);g.addColorStop(0,'rgba(60,25,10,.42)');g.addColorStop(.5,'rgba(60,25,10,.17)');g.addColorStop(1,'rgba(60,25,10,0)');x.fillStyle=g;x.fillRect(0,0,256,256);return tex(c)})();
const geo=new RoundedBoxGeometry(1,1,.42,4,.022);
async function gift(n){const i=await im(`a/f-${n}.webp`);const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d',{willReadFrequently:true});x.imageSmoothingQuality='high';x.drawImage(i,8,4,574,574,0,0,1024,1024);
 const px=(X,Y)=>{const d=x.getImageData(X,Y,14,14).data;let a=[0,0,0];for(let k=0;k<d.length;k+=4)for(let j=0;j<3;j++)a[j]+=d[k+j]*4/d.length;return a.map(v=>v|0)};const base=px(30,900),rb=px(500,30);
 const side=(v)=>{const s=document.createElement('canvas');s.width=512;s.height=512;const y=s.getContext('2d');y.fillStyle=`rgb(${base})`;y.fillRect(0,0,512,512);const g=y.createLinearGradient(v?0:196,v?180:0,v?0:316,v?300:0);g.addColorStop(0,`rgb(${rb.map(q=>q*.72|0)})`);g.addColorStop(.5,`rgb(${rb.map(q=>min(255,q*1.12+8)|0)})`);g.addColorStop(1,`rgb(${rb.map(q=>q*.7|0)})`);y.fillStyle=g;v?y.fillRect(0,182,512,118):y.fillRect(190,0,122,512);return new THREE.MeshStandardMaterial({map:tex(s),roughness:.6})};
 const top=new THREE.MeshStandardMaterial({map:tex(c),roughness:.62});const sv=side(1),sh=side(0);
 return new THREE.Mesh(geo,[sv,sv,sh,sh,top,new THREE.MeshStandardMaterial({color:new THREE.Color(`rgb(${base})`),roughness:.7})])}
async function flat(n){const i=await im(`a/${n}.webp`);const c=document.createElement('canvas');const k=700/max(i.width,i.height);c.width=c.height=720;const x=c.getContext('2d');x.imageSmoothingQuality='high';const w=i.width*k,h=i.height*k;x.drawImage(i,(720-w)/2,(720-h)/2,w,h);return new THREE.Mesh(new THREE.PlaneGeometry(1.35,1.35),new THREE.MeshBasicMaterial({map:tex(c),transparent:true,depthWrite:false}))}
const wrap=m=>{const g=new THREE.Group(),s=new THREE.Mesh(new THREE.PlaneGeometry(1.9,1.9),new THREE.MeshBasicMaterial({map:SHAD,transparent:true,depthWrite:false}));s.renderOrder=-1;g.add(s,m);g.m=m;g.s=s;g.visible=false;sc.add(g);return g};
const names=['bday','*teddy','ramadan','mom','*choco','eid','baby','*roses','corp','thanks','*candle','wedding'];
const RG=[];for(const n of names)RG.push(wrap(n[0]=='*'?await flat(n.slice(1)):await gift(n)));
const BX=wrap(await gift('eid'));BX.m.material=BX.m.material.slice();BX.m.material[4]=new THREE.MeshBasicMaterial({map:BX.m.material[4].map,toneMapped:false});
const pos=(g,x,y,z=0)=>g.position.set(x-540,960-y,z);
/* ---------- photo: grey blocks → the real photo ---------- */
const photo=await im('a/f-eid.webp'),pc=$('phc').getContext('2d'),lo=document.createElement('canvas');lo.width=lo.height=20;const lx=lo.getContext('2d');lx.filter='grayscale(1) contrast(.5) brightness(1.35)';lx.imageSmoothingQuality='high';lx.drawImage(photo,8,4,574,574,0,0,20,20);
const hot=['#ff9a2b','#ff4b2b','#e5145f','#ffc27a'];
function drawPhoto(p){const N=20,c=60;pc.imageSmoothingEnabled=true;pc.imageSmoothingQuality='high';if(p>=1){pc.drawImage(photo,8,4,574,574,0,0,1200,1200);return}pc.imageSmoothingEnabled=false;pc.drawImage(lo,0,0,1200,1200);if(p<=0)return;pc.imageSmoothingEnabled=true;const e=mix(-.05,1.42,p);
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){const u=1-(i+.5)/N+rnd(i*31+j*7)*.2,d=e-u;if(d<=0)continue;const k=cl(d/.13);if(k<1){pc.fillStyle=hot[floor(rnd(i*3+j*17)*4)];const z=c*(.35+.65*k)+1;pc.fillRect(i*c+(c-z)/2,j*c+(c-z)/2,z,z)}if(k>=1)pc.drawImage(photo,8+i*28.7,4+j*28.7,28.7,28.7,i*c,j*c,c+.5,c+.5)}}
/* ---------- grounds ---------- */
const bgx=$('bg').getContext('2d');const vx=$('viv').getContext('2d'),vd=vx.createImageData(540,240);
const ramp=[[150,8,58],[229,20,95],[255,64,40],[255,120,30],[255,178,92]];const RM=new Uint8Array(3*1024);for(let i=0;i<1024;i++){const f=i/1023*(ramp.length-1),a=min(ramp.length-2,floor(f)),t=f-a,q=t*t*(3-2*t);for(let j=0;j<3;j++)RM[i*3+j]=mix(ramp[a][j],ramp[a+1][j],q)}
function drawViv(t){const d=vd.data,SL=90;const T=t*2*PI/23;for(let x=0;x<540;x++){const s=floor(x/SL),u=(x-s*SL)/SL,X=(s*SL+45+(u-.5)*150)/540,sh=.09*sin(s*2.1+1.3),edge=.07*(u*u);for(let y=0;y<240;y++){const Y=y/240*1.78+sh;const n=sin(X*3.1+1.1*sin(Y*2.2+T*3)+T*2)*.5+sin(Y*2.7-X*1.6+1.4*sin(X*2.4-T*4)+.6)*.5;let v=.47+.33*n+edge-.03;v=cl(v,0,1);const k=(v*1023|0)*3,o=(y*540+x)*4;d[o]=RM[k];d[o+1]=RM[k+1];d[o+2]=RM[k+2];d[o+3]=255}}vx.putImageData(vd,0,0)}
function drawBg(t){const w=O.bg.w,g=O.bg.g;const b=[mix(226,251,w),mix(224,246,w),mix(221,239,w)];bgx.fillStyle=`rgb(${b.map(v=>v|0)})`;bgx.fillRect(0,0,270,480);
 const bl=(x,y,r,c,a)=>{const G=bgx.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,`rgba(${c},${a})`);G.addColorStop(.5,`rgba(${c},${a*.42})`);G.addColorStop(1,`rgba(${c},0)`);bgx.fillStyle=G;bgx.fillRect(0,0,270,480)};
 bl(135,190,260,'255,255,255',mix(.75,.55,w));if(g>0){bl(20+30*sin(t*.7),430+20*cos(t*.5),200,'255,120,60',.42*g);bl(250+20*cos(t*.6),400+30*sin(t*.8),190,'240,40,110',.30*g);bl(250+25*sin(t*.5),40,150,'255,180,90',.4*g);bl(10,120+20*sin(t*.6),120,'255,140,120',.2*g)}}
/* ---------- render ---------- */
window.renderAt=t=>{tl.time(floor(t*30+1e-4)/30,false);const CU={...O.cur};tl.time(t,false);const o=O;$('visa').style.opacity=o.vis.o;
 drawBg(t);const v=o.viv,vs=v.r>2&&v.i<1690;$('viv').style.visibility=vs?'visible':'hidden';if(vs){drawViv(t);const m=v.r>=2280&&v.i<-100?'none':`radial-gradient(circle at ${v.x}px ${v.y}px,${v.i>-90?`transparent ${max(0,v.i)}px,#000 ${max(0,v.i)+v.soft}px,`:''}#000 ${max(0,v.r-v.soft)}px,transparent ${v.r}px)`;$('viv').style.webkitMaskImage=$('viv').style.maskImage=m}
 put($('h1'),o.h1);put($('h2'),o.h2);
 /* pill */
 const p=o.pill,P=$('pill');size(P,p.w,p.h);put(P,{x:p.x,y:p.y,s:p.s,o:p.s<.01?0:p.o,b:p.b});
 for(const id of['rg0','rg']){const r=$(id),q=6;r.setAttribute('x',q);r.setAttribute('y',q);r.setAttribute('width',max(1,p.w-2*q));r.setAttribute('height',max(1,p.h-2*q));r.setAttribute('rx',max(1,p.h/2-q))}
 $('rg').setAttribute('stroke-dasharray',`${max(.01,p.ring)} 200`);$('rg').setAttribute('stroke-dashoffset',0);$('rg').style.opacity=$('rg0').style.opacity=p.ro;
 $('pin').style.transform=`translate(-50%,-50%) translateY(${-6*p.k}px) scale(${p.k})`;$('qm').style.opacity=p.q;$('qm').style.maxWidth=p.q*130+'px';$('sl').style.opacity=p.sl;$('sl').style.maxWidth=p.sl*330+'px';$('num').style.width=mix(236,136,p.nw)+'px';$('col').style.transform=`translate(${-(266-mix(236,136,p.nw))/2}px,${-p.n*240}px)`;$('col').style.width='266px';
 /* card */
 const c=o.cam,zf=c.s>1.95?3:c.s>1.5?2:1,bob=sin(t*1.7)*5;{const M='linear-gradient(to bottom,transparent 645px,#000 714px)',a=$('plane').parentNode,b=$('pw');a.style.webkitMaskImage=a.style.maskImage=t>5.4&&t<8.54?M:'none';b.style.webkitMaskImage=b.style.maskImage=t>12&&t<13.9?M:'none'}$('plane').style.visibility=c.o>.002?'visible':'hidden';$('plane').style.opacity=cl(c.o*1.6);$('plane').style.transform=`translate(${c.sx}px,${c.sy+c.dy+bob*(c.rx||c.ry?1:0)}px) rotateX(${c.rx}deg) rotateY(${c.ry}deg) rotateZ(${c.rz}deg) scale(${c.s/zf}) translate(${-c.fx*zf}px,${-c.fy*zf}px)`;$('zin').style.zoom=zf;
 if(c.o>.002){drawPhoto(o.ph.p);const e=mix(-.05,1.3,o.ph.p);$('scan').style.left=(1-e+.05)*600+'px';$('scan').style.opacity=sm(0,.06,o.ph.p)*(1-sm(.72,.86,o.ph.p));
  $('phc').style.visibility=o.box.o?'hidden':'visible';const k=o.ph.sk;const k1=cl((k-.45)/.55),k2=cl(1-k/.45),fo=1-o.foc.k,fb=o.foc.k*14;for(const e of['s1','s2']){$(e).style.transform=`scaleX(${k1})`;$(e).style.transformOrigin='100% 50%';$(e).style.opacity=k1>.01?1:0}for(const[e,z]of[['tt',1],['sm',.6],['pr',1]]){$(e).style.opacity=(e=='pr'?1:k2)*z*fo;$(e).style.filter=fb>.2?`blur(${fb}px)`:'none'}$('tt').style.transform=$('sm').style.transform=`translateX(${(1-k2)*-30}px)`;
  const q=o.price;$('p0').style.transform=`translateY(${-q.p*120}px)`;$('p1').style.transform=`translateY(${(1-q.p)*120}px)`;document.querySelectorAll('#pr .dg>span').forEach((s,i)=>s.style.transform=`translateY(${-110*s.dataset.n*cl(q.d*(1.0+.0*i))}px)`);
  const b=o.bt;$('b0').style.transform=`translateY(${-b.a*104}px)`;$('b1').style.transform=`translateY(${(1-b.a)*104}px)`;$('b2').style.clipPath=`circle(${b.k*130}% at 45% 55%)`;$('bk').style.strokeDasharray='1 2';$('bk').style.strokeDashoffset=1-b.d;$('bt').style.transform=`scale(${b.s})`}
 /* captions */
 caps.forEach(([_,a,b],i)=>{const g=capE[i];if(t<a||t>b){g.style.visibility='hidden';return}g.style.visibility='visible';g.style.transform=`translate(540px,548px) translate(-50%,-50%)`;const x=E('power3.in')(cl((t-(b-.3))/.3));[...g.children].forEach((s,j)=>{const u=E('expo.out')(cl((t-a-j*.12)/.6));s.style.transform=`translateY(${(1-u)*70-x*60}px) scale(${mix(.86,1,u)})`;s.style.opacity=cl(u*1.3)*(1-x);const bl=(1-u)*20+x*16;s.style.filter=bl>.2?`blur(${bl}px)`:'none';const h=cl((t-a-.1-j*.1)/.62);if(h<1){s.style.backgroundImage='linear-gradient(90deg,#1c1512 0 33%,#a80f45 42%,#ff4b2b 50%,#e5145f 58%,#e5145f 100%)';s.style.backgroundSize='320% 100%';s.style.backgroundPosition=`${mix(100,0,E('sine.inOut')(h))}% 0`;s.style.webkitBackgroundClip='text';s.style.color='transparent'}else{s.style.backgroundImage='none';s.style.color=O.pay.y-O.pay.h/2<548&&t>13?'#fff':'#1c1512'}})});
 /* panel */
 const n=o.pan,PN=$('pan');size(PN,n.w,n.h,0);const vis=n.s>.01&&n.o>.01;PN.style.visibility=vis?'visible':'hidden';PN.style.opacity=1;const Z=o.zc,zy=y=>Z.c+(y+sin(t*1.7)*3-Z.f)*Z.z;PN.style.transform=`translate(${n.x}px,${zy(n.y)}px) translate(-50%,-50%) rotateY(${n.ry}deg) scale(${n.s*Z.z*(2-n.sq)},${n.s*Z.z*n.sq})`;for(const f of['f1','f2']){$(f).style.borderRadius=n.r+'px';$(f).style.opacity=n.o}
 $('f1').style.visibility=vis&&n.ry>-90?'visible':'hidden';$('f2').style.visibility=vis&&n.ry<=-90?'visible':'hidden';$('bag').style.transform=`translate(-50%,-50%) scale(${mix(1.9,1,n.bag)})`;$('bag').style.opacity=cl(n.bag*2-1);$('cin').style.opacity=cl(n.c*2-1);$('cin').style.transform=`scale(${mix(.8,1,n.c)})`;$('go').style.transform=`scale(${o.go.s})`;$('hl').style.top=o.hl.y+'px';$('hld').style.top=o.hl.y+58+'px';
 const y=o.pay;size($('pay'),y.w,y.h,y.r);put($('pay'),{x:y.x,y:zy(y.y),s:y.s*Z.z,o:y.o});$('payt').style.opacity=y.t;
 put($('ok'),{x:o.ok.x,y:o.ok.y,s:o.ok.s,o:o.ok.o});$('okc').setAttribute('stroke-dasharray',`${o.ok.c} 2`);$('okc').style.transform=`rotate(${o.ok.rot}deg)`;$('okc').style.transformOrigin='42px 42px';$('okp').setAttribute('stroke-dasharray',`${o.ok.p} 2`);$('okp').style.opacity=o.ok.p>.01?1:0;put($('okm'),o.okm);put($('oks'),o.oks);put($('bdg'),{...o.bdg,o:o.bdg.s>.01?1:0});
 /* gifts */
 let any=false;const b=o.box;BX.visible=!!b.o;if(b.o){any=true;pos(BX,b.x,b.y,b.z);BX.m.scale.set(b.s,b.s,b.s*b.h/.42);BX.m.rotation.set(b.rx*PI/180,b.ry*PI/180,b.rz*PI/180);BX.s.scale.setScalar(b.s*1.0);BX.s.position.set(20,-b.s*.28,-b.s*.4);BX.s.material.opacity=cl((b.h-.02)*2.5)}
 const r=o.ring;RG.forEach((g,i)=>{g.visible=!!r.o&&r.k>.004;if(!g.visible)return;any=true;const a=i/12*2*PI+r.a+r.spin+(t-15.78)*.1,k=r.k,l=(names[i][0]=='*');const x=540+cos(a)*470*k,yy=940+sin(a)*735*k,z=sin(a*2+i)*140*k+(1-k)*200;pos(g,x,yy,z);const sz=(l?172:196)*mix(.15,1,cl(k*1.4))*(i%2?1.06:.94)*(1-.3*abs(cos(a))**3);g.m.scale.setScalar(sz);const q=t*1.1+i*1.9,tw=(1-k)*5;if(l)g.m.rotation.set(.12*sin(q),.3*sin(q*.8),.14*sin(q*.9)+tw*.4);else g.m.rotation.set(-.62+.2*sin(q)+tw,.42*sin(q*.8)+.2*cos(a),.35*sin(q*.6+i)+tw*.5);g.s.scale.setScalar(sz);g.s.position.set(14,-sz*.34,-sz*.6)});
 $('gl').style.visibility=any?'visible':'hidden';if(any)R.render(sc,camr);
 for(const k of['o1','o2','o3','o4','e1','e2'])put($(k),o[k]);
 for(const e of document.querySelectorAll('.gt'))e.style.backgroundPosition=`${50+50*sin(t*1.6)}% 0`;
 /* comment field */
 const f=o.fld;size($('fld'),f.w,f.h);put($('fld'),{x:f.x,y:f.y,o:f.h>1?1:0});const nT=floor(o.ft.n*4+.01),FT=$('ft');const TX=['','م','مو','موق','موقع'][nT];if(FT._t!==TX){FT.textContent=FT._t=TX;FT._w=FT.offsetWidth}const cx=922-FT._w;FT.style.visibility=o.ft.o>.5&&nT?'visible':'hidden';FT.style.transform=`translate(${cx}px,${f.y}px) translateY(-52%)`;
 const cv=t>19.78&&t<20.6;$('car').style.visibility=cv&&(nT<4||floor((t-20.2)*2.4)%2==0||t<20.2)?'visible':'hidden';$('car').style.transform=`translate(${922-FT._w-20}px,${f.y}px) translateY(-50%)`;put($('snd'),{...o.snd,o:o.snd.s>.01?1:0});$('e1').style.color=(()=>{const k=sm(20.79,20.99,t);return`rgb(${[mix(28,255,k),mix(21,255,k),mix(18,255,k)].map(v=>v|0)})`})();
 const u=CU;$('cur').style.visibility=u.o>.01?'visible':'hidden';$('cur').style.opacity=u.o;$('cur').style.transform=`translate(${u.x-25}px,${u.y-15}px) scale(${u.s})`;$('cur').style.transformOrigin='25px 15px';
 const rr=o.rip;size($('rip'),rr.r*2,rr.r*2);put($('rip'),{x:rr.x,y:rr.y,o:rr.o});
};
$('viv').after($('hook'));
await Promise.all(['800 40px Alx','900 40px Alx','600 40px Alx','600 40px Plx','500 40px Plx'].flatMap(f=>[document.fonts.load(f,'موقع'),document.fonts.load(f,'10')]));await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));renderAt(0);window.__ready=1;
