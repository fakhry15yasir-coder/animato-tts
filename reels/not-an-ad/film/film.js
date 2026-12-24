(()=>{const T=THREE,W=1080,H=1920,FPS=30,DUR=22;const Q=new URLSearchParams(location.search);let SUB=+(Q.get('sub')||8);
// ---------- easing + keyframes (pure functions of time)
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t;
const E={l:x=>x,io:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,o:x=>1-Math.pow(1-x,4),o3:x=>1-Math.pow(1-x,3),i:x=>x*x*x,ex:x=>x>=1?1:1-Math.pow(2,-10*x),s:x=>x*x*(3-2*x),
 b:x=>{const c=1.5;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const kf=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const a=K[i-1],b=K[i];return lerp(a[1],b[1],E[b[2]||'io']((t-a[0])/(b[0]-a[0])))}return K[K.length-1][1]};
const seg=(t,a,b,e='io')=>E[e](cl((t-a)/(b-a)));const hash=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// ---------- cue sheet (120 bpm: a beat is .5 s)
const C={reveal:1.5,shops:[3,4.5,5.75,7],order:9,flood:10.35,book:11.5,tower:13,dive:13.95,night:14.6,pull:16,left:17.5,end:19,fin:22};
// ---------- assets
const A={},imgs=[];const im=(k,u)=>{const i=new Image();i.src='assets/'+u;A[k]=i;imgs.push(i.decode().catch(()=>console.error('missing '+u)));return i};
const seqN={honey:70,order:62,book:56,tower:56,roses:60};for(const k in seqN){A[k]=[];for(let i=0;i<seqN[k];i++){const m=new Image();m.src=`assets/seq/${k}/${String(i).padStart(3,'0')}.jpg`;A[k].push(m);imgs.push(m.decode().catch(()=>console.error(k+i)))}}
for(const k of['shoe','oud','latte'])im('s_'+k,`seq/${k}.jpg`);
const P=['jar','shoe','oud','i0','i1','i2','i3','latte','c1','c2','y1','y2','w1','k2'];for(const k of P){im('p_'+k,`p/${k}.webp`);im('q_'+k,`p/${k}-s.webp`)}
const WALL=['shoefull','gym','abaya','oudfull','food','salonfull','honeyfull','volt','lattefull','roses','towerfull','gifts','choc','glow','sadu','smile','alya','basar'];for(const k of WALL)im('w_'+k,`w/${k}.jpg`);
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
// ---------- three
const R=new T.WebGLRenderer({canvas:document.getElementById('gl'),antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setPixelRatio(1);R.setSize(W,H,false);R.autoClear=false;R.outputColorSpace=T.SRGBColorSpace;R.toneMapping=T.NoToneMapping;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(30,W/H,.1,200);
const env=new T.PMREMGenerator(R).fromScene(new T.RoomEnvironment(),.03).texture;scene.environment=env;scene.environmentIntensity=.55;
const key=new T.DirectionalLight(0xffffff,1.6);key.position.set(-6,9,12);scene.add(key);
const tex=(src,mip=true)=>{const t=new T.Texture(src);t.colorSpace=T.SRGBColorSpace;t.generateMipmaps=mip;t.minFilter=mip?T.LinearMipmapLinearFilter:T.LinearFilter;t.magFilter=T.LinearFilter;t.anisotropy=8;t.needsUpdate=true;return t};
// rounded rect helpers. 1 unit = 100 css px. Screen is 390x844.
const SW=3.9,SH=8.44;const rr=(w,h,r)=>{const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,1.5*Math.PI);return s};
const uvfit=(g,w,h)=>{const p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return g};
const gBody=new T.ExtrudeGeometry(rr(SW+.2,SH+.2,.66),{depth:.3,bevelEnabled:true,bevelThickness:.06,bevelSize:.05,bevelSegments:4,curveSegments:14});gBody.translate(0,0,-.36-.005);
const gGlass=new T.ShapeGeometry(rr(SW+.2,SH+.2,.66),14),gScr=uvfit(new T.ShapeGeometry(rr(SW,SH,.55),14),SW,SH),gBtn=new T.BoxGeometry(.05,.95,.13);
const mBody=new T.MeshStandardMaterial({color:0x9b958c,metalness:1,roughness:.32}),mGlass=new T.MeshBasicMaterial({color:0x050506}),
 mRef=new T.MeshStandardMaterial({color:0x000000,metalness:0,roughness:.12,transparent:true,blending:T.AdditiveBlending,depthWrite:false,envMapIntensity:.35});
function phone(map){const g=new T.Group();g.add(new T.Mesh(gBody,mBody));const gl=new T.Mesh(gGlass,mGlass);gl.position.z=.002+.0;g.add(gl);
 const m=new T.MeshBasicMaterial({map});const s=new T.Mesh(gScr,m);s.position.z=.012;g.add(s);const f=new T.Mesh(gGlass,mRef);f.position.z=.02;g.add(f);
 for(const[x,y,h]of[[2.11,1.5,1.1],[-2.11,2.2,.35],[-2.11,1.5,.65],[-2.11,.7,.65]]){const b=new T.Mesh(gBtn,mBody);b.scale.y=h;b.position.set(x,y,-.18);g.add(b)}
 g.userData={m,ref:f};return g}
// soft shadow sprite
const shc=mk(300,500);{const x=shc.getContext('2d');x.filter='blur(26px)';x.fillStyle='#000';x.beginPath();x.roundRect(70,70,160,360,34);x.fill()}const shT=tex(shc);
const shadow=new T.Mesh(new T.PlaneGeometry(300/160*4.1,500/360*8.64),new T.MeshBasicMaterial({map:shT,transparent:true,opacity:.45,depthWrite:false}));shadow.renderOrder=-5;
// ---------- hero phone screen: a canvas redrawn from site frames
const sc=mk(1170,2532),sx=sc.getContext('2d');const scT=tex(sc);let scKey='';
function statusbar(x,k,dark){x.save();x.scale(k,k);x.fillStyle='#000';x.beginPath();x.roundRect(134,11,122,35,18);x.fill();const c=dark?'#111':'#fff';x.fillStyle=c;x.font='600 17px Alx';x.textAlign='center';x.direction='ltr';x.fillText('9:41',66,35);
 for(let i=0;i<4;i++){x.beginPath();x.roundRect(300+i*5,32-4-i*2.4,3.4,5+i*2.4,1);x.fill()}x.strokeStyle=c;x.lineWidth=1.2;x.globalAlpha=.5;x.beginPath();x.roundRect(329,22,25,12,3.6);x.stroke();x.globalAlpha=1;x.beginPath();x.roundRect(331,24,19,8,2);x.fill();x.restore()}
const LUM=new WeakMap();function lum(img){if(LUM.has(img))return LUM.get(img);const c=mk(8,1),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0,img.naturalWidth,6,0,0,8,1);const d=x.getImageData(0,0,8,1).data;let s=0;for(let i=0;i<32;i+=4)s+=d[i]*.3+d[i+1]*.59+d[i+2]*.11;LUM.set(img,s/8);return s/8}
function site(x,k,img){const iw=img.naturalWidth,ih=img.naturalHeight;x.drawImage(img,0,0,iw,3,0,0,390*k,55*k);x.drawImage(img,0,0,iw,ih,0,54*k,390*k,790*k);statusbar(x,k,lum(img)>150)}
function showSite(img,key){if(scKey===key)return;scKey=key;site(sx,3,img);scT.needsUpdate=true}
const hero=phone(scT);scene.add(shadow,hero);
// ---------- cutout products that leave the screen. rects are css px inside the site (measured from the page)
const cut=(k,rx,ry,rw,rh)=>{const g=new T.Group();const p=new T.PlaneGeometry(rw/100,rh/100);const s=new T.Mesh(new T.PlaneGeometry(rw*1.5/100,rh*1.5/100),new T.MeshBasicMaterial({map:tex(A['q_'+k]),transparent:true,opacity:0,depthWrite:false}));
 const m=new T.Mesh(p,new T.MeshBasicMaterial({map:tex(A['p_'+k]),transparent:true,depthWrite:false,alphaTest:.004}));const x=(rx+rw/2-195)/100,y=(422-54-ry-rh/2)/100;g.position.set(x,y,0);g.userData={x,y,m,s,k};g.add(s,m);hero.add(g);return g};
let cuts={};
function lift(c,l,o={}){const u=c.userData;const dx=o.dx||0,dy=o.dy||0,sc=o.s||1;u.m.position.set(dx,dy,.03+l);u.m.scale.setScalar(sc);u.m.rotation.z=o.r||0;u.s.position.set(dx*.8+l*.22,dy*.8-l*.3,.024);u.s.scale.setScalar(sc*(1+l*.06));u.s.rotation.z=o.r||0;u.s.material.opacity=(o.a??1)*cl(l*2)*.42;u.m.material.opacity=o.a??1;c.visible=(o.a??1)>0.003;u.m.renderOrder=20+(o.z||0);u.s.renderOrder=10}
// loose flowers around the phone
let petals=[];
// ---------- background + full screen quads
const quadCam=new T.OrthographicCamera(-1,1,1,-1,0,1),quad=new T.Mesh(new T.PlaneGeometry(2,2));const qs=new T.Scene();qs.add(quad);
const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const col=h=>new T.Color(h);
const mBg=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{a1:{value:col('#fff')},a2:{value:col('#fff')},b1:{value:col('#fff')},b2:{value:col('#fff')},r:{value:0},c:{value:new T.Vector2(.5,.5)},g:{value:new T.Vector2(.5,.6)}},vertexShader:V,
 fragmentShader:`varying vec2 v;uniform vec3 a1,a2,b1,b2;uniform float r;uniform vec2 c,g;void main(){vec2 p=(v-g)*vec2(1.,1.35);float d=smoothstep(0.,.95,length(p));vec3 A=mix(a1,a2,d),B=mix(b1,b2,d);float q=length((v-c)*vec2(1.,1.7778));float m=1.-smoothstep(r-.012,r+.012,q);if(r<=0.)m=0.;gl_FragColor=vec4(mix(A,B,m),1.);}`});
const mTx=()=>{const c=mk(W,H);const t=tex(c,false);t.premultiplyAlpha=true;return{c,x:c.getContext('2d'),t,key:'',m:new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,premultipliedAlpha:true,uniforms:{t:{value:t}},vertexShader:V,fragmentShader:'varying vec2 v;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,v);}',blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendEquation:T.AddEquation})}};
const back=mTx(),front=mTx();
const mTint=new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,uniforms:{c:{value:col('#000')},o:{value:0}},vertexShader:V,fragmentShader:'uniform vec3 c;uniform float o;void main(){gl_FragColor=vec4(c,o);}'});
const rtS=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:true}),rtA=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:false});
const mAdd=new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,uniforms:{t:{value:rtS.texture},w:{value:1}},vertexShader:V,fragmentShader:'varying vec2 v;uniform sampler2D t;uniform float w;void main(){gl_FragColor=vec4(texture2D(t,v).rgb*w,1.);}',blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,blendEquation:T.AddEquation});
const mOut=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{t:{value:rtA.texture},s:{value:0}},vertexShader:V,fragmentShader:`varying vec2 v;uniform sampler2D t;uniform float s;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+s)*43758.5453);}
 void main(){vec3 c=texture2D(t,v).rgb;c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c));float n=h(gl_FragCoord.xy)-.5;c+=n*.014;gl_FragColor=vec4(c,1.);}`});
const pass=(m,rt)=>{quad.material=m;R.setRenderTarget(rt);R.render(qs,quadCam)};
// ---------- wall
const wall=new T.Group();scene.add(wall);let wp=[];const COLS=7,ROWS=7,GX=5.1,GY=9.6;const endC=mk(1170,2532),ex=endC.getContext('2d'),endT=tex(endC);let endKey='',endPhone;
function buildWall(){const maps={};for(const k of WALL){const c=mk(520,1125);site(c.getContext('2d'),520/390,A['w_'+k]);maps[k]=tex(c)}let n=0;
 for(let c=0;c<COLS;c++)for(let r=0;r<ROWS;r++){const cx=c-3,cy=r-3;const me=cx==0&&cy==0,dead=cx==1&&cy==-1;if(me)continue;const k=WALL[(n++*7+c*3)%WALL.length];const p=phone(dead?endT:maps[k]);p.userData.c=cx;p.userData.r=cy;p.userData.on=dead?-1:hash(c*13+r*7);p.position.set(cx*GX,cy*GY+(cx%2?GY*.5:0),0);p.userData.dead=dead;if(dead)endPhone=p;wall.add(p);wp.push(p)}}
// end screen, in the studio's own black and gold
function drawEnd(t){const a=t-C.end+.35,a0=t-C.left-.1;const k=a0<0?'off':a>2.2?'full':a0>.9&&a<0?'line':t.toFixed(3);if(k===endKey)return;endKey=k;const x=ex;x.setTransform(3,0,0,3,0,0);x.fillStyle='#0b0a09';x.fillRect(0,0,390,844);if(a0>=0){x.globalAlpha=cl(a*4);statusbar(x,1,false);x.globalAlpha=1;
  x.setTransform(3,0,0,3,0,0);x.textAlign='center';x.direction='rtl';
  const d=seg(a0,0,.8,'io');x.save();x.strokeStyle='#d9b36c';x.lineWidth=lerp(5,2.6,cl(a));x.setLineDash([11,9]);x.beginPath();x.rect(0,0,390,844*d);x.clip();x.beginPath();x.roundRect(28,84,334,436,30);x.stroke();x.restore();
  const w=(s,y,f,c,t0)=>{const q=seg(a,t0,t0+.5,'o');if(q<=0)return;x.save();x.beginPath();x.rect(0,y-92,390,176);x.clip();x.font=f;x.fillStyle=c;x.globalAlpha=q;x.direction=s[0]=='@'?'ltr':'rtl';x.fillText(s,195,y+(1-q)*112);x.restore()};
  w('وهني',246,'800 88px Alx','#fff',.3);w('موقعك',398,'800 80px Alx','#d9b36c',.42);
  const b=seg(a,.8,1.25,'b');if(b>0){x.save();x.translate(195,580);x.scale(b,b);x.fillStyle='#d9b36c';x.beginPath();x.roundRect(-167,-40,334,80,40);x.fill();x.fillStyle='#1a1206';x.font='700 32px Alx';x.fillText('علّق بـ «موقع»',0,11);x.restore()}
  w('وأرسل لك التفاصيل',656,'600 27px Alx','#ffffff',.95);w('@designwithfakhry',700,'600 21px Alx','#b9b2a6',1.05);w('Fakhry Studio',766,'600 20px Alx','#8f7a50',1.15)}endT.needsUpdate=true}
// ---------- text
function tx(x,s,cx,y,size,o){// one line; o: in,out progress; masked rise
 const{q=1,z=0,c='#fff',w=800,sh=0}=o;if(q<=0||z>=1)return;x.save();x.direction='rtl';x.textAlign='center';x.font=`${w} ${size}px Alx`;x.beginPath();x.rect(0,y-size*1.12,W,size*1.9);x.clip();if(sh){x.shadowColor=`rgba(0,0,0,${sh})`;x.shadowBlur=36;x.shadowOffsetY=4}x.fillStyle=c;x.fillText(s,cx,y+(1-q)*size*1.95-z*size*1.95);x.restore()}
const words=(x,s,cx,y,size,t,t0,o={})=>{x.save();x.font=`${o.w||800} ${size}px Alx`;x.direction='rtl';const ws=s.split(' '),sp=size*.27,wd=ws.map(w=>x.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);x.restore();let rx=cx+tot/2;ws.forEach((w,i)=>{tx(x,w,rx-wd[i]/2,y,size,{...o,c:o.cs?o.cs[i]:o.c,q:seg(t,t0+i*.07,t0+i*.07+.42,'ex'),z:o.out?seg(t,o.out+i*.03,o.out+i*.03+.2,'i'):0});rx-=wd[i]+sp})};
const SHOP=[['الأحذية','#fff7f0'],['العود','#3a2313'],['القهوة','#fff3e2'],['الورد','#2a3a22']];
function drawBack(x,t){const s=C.shops;
 if(t>C.reveal&&t<s[0]+.4)words(x,'هذا موقع',540,424,172,t,C.reveal+.16,{c:'#2b1605',w:900,out:s[0]-.12});
 if(t>s[0]-.1&&t<C.order+.3){const ci=t<s[1]?0:t<s[2]?1:t<s[3]?2:3;tx(x,'موقع لمحل',540,278,60,{q:seg(t,s[0]+.02,s[0]+.42,'ex'),z:seg(t,C.order-.16,C.order+.04,'i'),c:SHOP[ci][1],w:600});
  SHOP.forEach(([w,c],i)=>{const a=s[i]+.06,b=(s[i+1]||C.order)-.14;if(t>a&&t<b+.25)tx(x,w,540,466,164,{q:seg(t,a,a+.45,'ex'),z:seg(t,b,b+.2,'i'),c,w:900})})}
 if(t>C.order-.1&&t<C.book)words(x,'زبونك يطلب',540,424,150,t,C.order+.05,{c:'#3a1f05',w:900,out:C.flood-.32});
 if(t>C.book-.2&&t<C.tower+.3)words(x,'ويحجز',540,424,176,t,C.book+.08,{c:'#ffd9e2',w:900,out:C.tower-.14});
 if(t>C.tower-.2&&t<C.night)words(x,'ويتفرج',540,424,176,t,C.tower+.08,{c:'#ffe2c4',w:900,out:C.dive});
 if(t>C.end-.2)words(x,'من 300 درهم',540,338,128,t,C.end+.55,{cs:['#fff','#d9b36c','#fff'],w:900})}
function drawFront(x,t){
 if(t<C.reveal+.15){const a=1-seg(t,C.reveal-.15,C.reveal+.1);x.save();x.globalAlpha=a;let g=x.createLinearGradient(0,0,0,640);g.addColorStop(0,'rgba(74,34,4,.62)');g.addColorStop(1,'rgba(74,34,4,0)');x.fillStyle=g;x.fillRect(0,0,W,640);g=x.createLinearGradient(0,1500,0,1920);g.addColorStop(0,'rgba(10,5,2,0)');g.addColorStop(.75,'rgba(10,5,2,.9)');g.addColorStop(1,'rgba(10,5,2,1)');x.fillStyle=g;x.fillRect(0,1500,W,420);x.restore()}
 if(t<C.reveal+.3)words(x,'هذا مب إعلان عسل',540,1310,90,t,-1,{c:'#fff',w:900,sh:.55,out:C.reveal-.14});
 if(t>C.flood&&t<C.book+.3){words(x,'على الواتساب',540,1000,130,t,C.flood+.22,{c:'#fff',w:900,out:C.book-.06});}
 if(t>C.night-.2&&t<C.pull+.4)words(x,'حتى وإنت راقد',540,980,124,t,C.night+.15,{c:'#fff',w:900,out:C.pull-.05});
 if(t>C.left-.2&&t<C.end+.3)words(x,'باقي موقعك',540,470,146,t,C.left,{c:'#fff',w:900,sh:.9,out:C.end-.12})}
const paint=(o,f,t,act)=>{const k=act?t.toFixed(4):'';if(o.key===k)return;o.key=k;o.x.clearRect(0,0,W,H);f(o.x,t);o.t.needsUpdate=true};
// ---------- backgrounds
const BG={honey:['#ffd06b','#c97f1e'],shoe:['#ffb087','#e2602f'],oud:['#ecdcc0','#b99a6c'],latte:['#e3ab77','#a7683a'],roses:['#ffe3e3','#ec9fa8'],order:['#ffe2a0','#e9a93c'],wa:['#2fe07a','#12a150'],book:['#8d2350','#3c0a20'],tower:['#e79a6b','#3c3560'],night:['#12131c','#030305'],end:['#5a3f1c','#080604']};
const FL=[[C.shops[0],'honey','shoe'],[C.shops[1],'shoe','oud'],[C.shops[2],'oud','latte'],[C.shops[3],'latte','roses'],[C.order,'roses','order'],[C.flood,'order','wa',.42,.36],[C.book,'wa','book'],[C.tower,'book','tower'],[C.night-.1,'tower','night',.01],[C.end+.08,'night','end',1.1]];
function bg(t){let f=null;for(const q of FL)if(t>=q[0]-.08)f=q;const u=mBg.uniforms;if(!f){u.a1.value.set(BG.honey[0]);u.a2.value.set(BG.honey[1]);u.r.value=0;return}u.a1.value.set(BG[f[1]][0]);u.a2.value.set(BG[f[1]][1]);u.b1.value.set(BG[f[2]][0]);u.b2.value.set(BG[f[2]][1]);if(f[2]=='end'){const k=seg(t,f[0],f[0]+1.1);u.a1.value.lerp(u.b1.value,k);u.a2.value.lerp(u.b2.value,k);u.r.value=0;return}u.r.value=1.3*seg(t,f[0]-.08,f[0]-.08+(f[3]||.5),'io');u.c.value.set(f[4]||.5,.46)}
// green flood over everything
const mFl=new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,uniforms:{r:{value:0},c:{value:new T.Vector2(.36,.3)},a:{value:col(BG.wa[0])},b:{value:col(BG.wa[1])}},vertexShader:V,fragmentShader:'varying vec2 v;uniform float r;uniform vec2 c;uniform vec3 a,b;void main(){float q=length((v-c)*vec2(1.,1.7778));float m=1.-smoothstep(r-.006,r+.006,q);float d=smoothstep(0.,.95,length((v-vec2(.5,.55))*vec2(1.,1.35)));gl_FragColor=vec4(mix(a,b,d),r<=0.?0.:m);}'});
// ---------- the scene at time t
const v3=new T.Vector3();const D=w=>w/(2*Math.tan(Math.PI/12)*W/H);
function pose(t){const s=C.shops;
 // hero screen content
 const fi=(k,t0,sp=30)=>{const n=Math.round(cl((t-t0)*sp,0,seqN[k]-1));showSite(A[k][n],k+n)};
 if(t<s[0])fi('honey',0,20);else if(t<s[1])showSite(A.s_shoe,'shoe');else if(t<s[2])showSite(A.s_oud,'oud');else if(t<s[3])showSite(A.s_latte,'latte');else if(t<C.order)fi('roses',s[3]+.15,44);else if(t<C.book)fi('order',C.order-.1,30);else if(t<C.tower)fi('book',C.book-.05,37);else fi('tower',C.tower-.2,40);
 // spin: edge-on exactly on each cut
 let ry=0,rx=0,rz=0,px=0,py=0,pz=0;const cutsT=[...s,C.book===0?0:C.order,C.tower];
 const turn=(c)=>{if(t>=c-.2&&t<c)return -1.47*E.i((t-c+.2)/.2);if(t>=c&&t<c+.62)return 1.47*(1-E.b(cl((t-c)/.62)));return 0};
 for(const c of cutsT)ry+=turn(c);
 // resting angle, always travelling a little
 const rest=(a,b,y0,y1)=>{if(t>=a&&t<b)ry+=lerp(y0,y1,(t-a)/(b-a))};
 ry+=kf(t,[[C.reveal-.1,0],[C.reveal+.75,-.42,'io'],[s[0],-.3,'l']])*(t<s[0]?1:0);rx+=kf(t,[[C.reveal-.1,0],[C.reveal+.75,.12],[s[0],.08,'l']])*(t<s[0]?1:0);rz+=kf(t,[[C.reveal-.1,0],[C.reveal+.75,.07],[s[0],.04,'l']])*(t<s[0]?1:0);
 rest(s[0],s[1],.36,.2);rest(s[1],s[2],-.34,-.18);rest(s[2],s[3],.34,.18);rest(s[3],C.order,-.26,-.1);rest(C.order,C.book,.2,.06);rest(C.book,C.tower,-.2,-.1);if(t>=C.tower)ry+=kf(t,[[C.tower,.2],[C.dive,.13,'l'],[C.night-.05,0]]);
 if(t>=s[0]&&t<C.order){const i=t<s[1]?0:t<s[2]?1:t<s[3]?2:3;rz+=[.06,-.05,.05,-.04][i];rx+=.05}
 if(t>=C.book&&t<C.tower){py-=9*(1-seg(t,C.book-.05,C.book+.55,'b'))}
 hero.rotation.set(rx,ry,rz);hero.position.set(px,py,pz);
 // camera: frame width in world units at the phone, and look-at centre
 const fw=kf(t,[[0,3.72],[C.reveal-.12,3.5,'l'],[C.reveal+.7,7.6,'ex'],[s[0],7.2,'l'],[s[0]+.6,7.45],[C.order-.1,7.3,'l'],[C.order+.5,7.2],[C.order+.85,7.2],[C.flood-.1,5.6],[C.book-.3,5.2],[C.book-.29,7.4,'l'],[C.tower,7.1,'l'],[C.tower+.5,7.3],[C.dive,7.1,'l'],[C.night,3.15,'i'],[C.pull-.1,3.0,'l'],[C.left,24,'io'],[C.end-.35,22,'l'],[C.end+.75,7.0,'io'],[C.fin,6.75,'l']]);
 const cy=kf(t,[[0,-.28],[C.reveal-.12,-.2,'l'],[C.reveal+.7,1.55,'ex'],[C.order+.85,1.55],[C.flood-.1,-2.3],[C.book-.3,-2.4],[C.book-.29,1.55,'l'],[C.dive,1.55],[C.night,-.27,'io'],[C.pull,-.27],[C.left,0]])+(t>.3&&t<.75?Math.sin((t-.3)*62)*.045*Math.exp(-(t-.3)*9):0);
 const w=seg(t,C.pull,C.left+.1,'io'),e=seg(t,C.end-.35,C.end+.75,'io');
 // night wall
 wall.visible=t>C.pull-.3;let tx0=0,ty0=cy,ro=0;
 if(wall.visible){drawEnd(t);const drift=(t-C.pull),e2=seg(t,C.end-.1,C.end+.8,'io'),EY=-GY+GY*.5+drift*.55*(1-e);hero.position.x=lerp(0,-GX*1.4,e2);hero.position.y=lerp(0,8,e2);for(const p of wp){const u=p.userData;const mv=(u.c%2?1:-1)*drift*.55*(1-e);const by=u.r*GY+(u.c%2?GY*.5:0)+(u.c?mv:0);p.position.y=u.dead?by:lerp(by,EY+(by-EY)*1.9,e2);p.position.x=u.dead?u.c*GX:lerp(u.c*GX,GX+(u.c-1)*GX*1.9,e2);let o;if(u.dead)o=1;else{const on=C.pull+.35+u.on*1.15;o=t<on?.035:kf(t,[[on,.035],[on+.05,1.15,'l'],[on+.12,.5,'l'],[on+.2,1,'l']]);o*=lerp(1,.22,seg(t,C.left-.1,C.left+.4))*(1-.8*e);}u.m.color.setScalar(o);u.ref.visible=false}
  const y=endPhone.position;const h=.62*seg(t,C.pull+.5,C.left+.2);tx0=lerp(0,y.x,Math.max(h,e));ty0=lerp(cy,lerp(y.y+1.2,y.y+1.0,e),Math.max(h,e));ro=.2*w*(1-e)}
 const dark=kf(t,[[C.night-.35,1],[C.night+.35,.2,'io'],[C.pull+.2,.2],[C.left-.5,1],[C.left-.1,1],[C.left+.4,.22],[C.end+.6,.1]]);hero.userData.m.color.setRGB(dark,dark*lerp(1,1.0,1),dark<1?Math.min(1,dark*1.35):1);
 const d=D(fw);const tilt=.34*w*(1-e);cam.position.set(tx0+Math.sin(tilt*.7)*d*.35*0+0,ty0-Math.sin(tilt)*d,Math.cos(tilt)*d);cam.up.set(Math.sin(ro),Math.cos(ro),0);cam.lookAt(tx0,ty0,0);cam.near=Math.max(.1,d-14);cam.far=d+60;
 shadow.visible=t<C.pull;shadow.position.set(hero.position.x+.5,hero.position.y-.75,-1.6);shadow.rotation.set(0,0,rz);shadow.scale.set(Math.max(.12,Math.abs(Math.cos(ry))),1,1);shadow.material.opacity=.5*(t<C.reveal-.1?0:1)*(t>C.dive?1-seg(t,C.dive,C.night-.2):1);
 mRef.envMapIntensity=.16*seg(t,C.reveal,C.reveal+.5);hero.userData.ref.visible=t<C.dive;
 // products
 const c=cuts;for(const k in c)c[k].visible=false;for(const p of petals)p.visible=false;
 if(t<s[0]+.0){const l=kf(t,[[0,.05],[C.reveal-.1,.12,'l'],[C.reveal+.75,1.25,'b'],[s[0]-.25,1.35,'l'],[s[0],.1,'i']]);const fall=kf(t,[[0,.62],[.3,0,'i'],[.4,.07,'o3'],[.5,0,'i']]);lift(c.jar,l,{s:1+l*.1,dy:fall})}
 const pop=(i,mx)=>{const a=s[i],b=s[i+1]||C.order;return kf(t,[[a,.05],[a+.16,.1],[a+.72,mx,'b'],[b-.24,mx*1.06,'l'],[b,.1,'i']])};
 if(t>=s[0]&&t<s[1]){const l=pop(0,1.7);lift(c.shoe,l,{s:1+l*.12,r:-.1*l/1.7,dy:l*.16})}
 if(t>=s[1]&&t<s[2]){const l=pop(1,1.5),h=l/1.5;lift(c.oud,l*.8,{s:1+h*.13,z:3});[['i0',-1,.7,1.3],['i1',1,.6,1.0],['i2',-1.1,-.5,1.75],['i3',1,-.55,1.55],['i0b',1.75,-1.95,1.7],['i3b',-.8,-1.35,1.2]].forEach(([k,x,y,z],n)=>lift(c[k],h*z*1.25,{dx:x*h*.95,dy:y*h*.75,r:(n%2?1:-1)*(h*.35+(t-s[1])*.18),s:1+h*.18,z:n>2?5:1}))}
 if(t>=s[2]&&t<s[3]){const l=pop(2,1.6);const h=l/1.6;lift(c.latte,l,{s:1-h*.24,r:.05*l,dy:h*.95})}
 if(t>=s[3]&&t<C.order){petals.forEach((p,i)=>{const u=p.userData;const a=s[3]+.05+u.d*.45,k=seg(t,a,a+.62,'io'),inn=seg(t,s[3]-.1,s[3]+.3,'o');if(k>=1)return;p.visible=true;p.position.set(lerp(u.x,u.tx,k),lerp(u.y,u.ty,k)+Math.sin(k*Math.PI)*.15,lerp(u.z,.1,k));p.scale.setScalar(u.s*lerp(1,.45,k)*inn);p.rotation.z=u.r+t*u.v*2;p.material.opacity=1-seg(k,.86,1,'l')})}
}
const act=(t,L)=>L.some(([a,b])=>t>=a&&t<=b);
const s=C.shops,bA=[[C.reveal,C.reveal+.9],[s[0]-.2,s[0]+.6],[s[1]-.2,s[1]+.6],[s[2]-.2,s[2]+.6],[s[3]-.2,s[3]+.6],[C.order-.25,C.order+.7],[C.flood-.35,C.flood+.1],[C.book-.1,C.book+.6],[C.tower-.2,C.tower+.6],[C.dive-.05,C.night],[C.end+.4,C.end+1.3]],
 fA=[[C.reveal-.2,C.reveal+.3],[C.flood,C.flood+.9],[C.book-.2,C.book+.3],[C.night,C.night+.9],[C.pull-.1,C.pull+.4],[C.left-.05,C.left+.7],[C.end-.2,C.end+.3]];
const holdKey=(L,t)=>{let n=0;for(const[a,b]of L)if(t>b)n++;return'h'+n};
const paintK=(o,f,t,L)=>{const k=act(t,L)?t.toFixed(4):holdKey(L,t);if(o.key===k)return;o.key=k;o.x.clearRect(0,0,W,H);f(o.x,t);o.t.needsUpdate=true};
const HAL=[[.5,.333],[.25,.667],[.75,.111],[.125,.444],[.625,.778],[.375,.222],[.875,.556],[.0625,.889],[.5625,.037],[.3125,.37],[.8125,.704],[.1875,.148],[.6875,.481],[.4375,.815],[.9375,.259],[.03,.593]];
const FAST=[[C.shops[3]+.1,C.shops[3]+1.15],[C.reveal-.12,C.reveal+.55],...[...C.shops,C.order,C.tower].map(x=>[x-.22,x+.3]),[C.flood-.4,C.flood+.3],[C.book-.05,C.book+.4],[C.dive+.1,C.night+.05],[C.pull,C.left],[C.end-.3,C.end+.7]];
function render(t0){const N=FAST.some(([a,b])=>t0>=a&&t0<=b)?Math.round(SUB*((t0>C.end-.3&&t0<C.end+.5)||(t0>C.pull+.2&&t0<C.left-.3)?4:3)):SUB,fr=Math.round(t0*FPS);R.setRenderTarget(rtA);R.setClearColor(0,1);R.clear();
 for(let i=0;i<N;i++){const t=cl(t0+(N>1?((i+.5)/N-.5)*(N>SUB?.34:.55)/FPS:0),0,DUR);pose(t);bg(t);paintK(back,drawBack,t,bA);paintK(front,drawFront,t,fA);
  const j=HAL[i%16];cam.aspect=W/H;cam.setViewOffset(W,H,j[0]-.5,j[1]-.5,W,H);cam.updateProjectionMatrix();
  R.setRenderTarget(rtS);R.clear();pass(mBg,rtS);if(t<C.night||t>C.end)pass(back.m,rtS);R.setRenderTarget(rtS);R.render(scene,cam);
  const fl=t<C.book?seg(t,C.flood-.02,C.flood+.42,'io')*1.5:1.5*(1-seg(t,C.book-.06,C.book+.42,'io'));if(t>C.flood-.05&&t<C.book+.45){mFl.uniforms.c.value.set(t<C.book?.33:.5,t<C.book?.36:.46);mFl.uniforms.r.value=fl;pass(mFl,rtS)}
  const v=kf(t,[[0,0],[1,0]]);if(v>0){mTint.uniforms.o.value=v;pass(mTint,rtS)}
  pass(front.m,rtS);mAdd.uniforms.w.value=1/N;pass(mAdd,rtA)}
 mOut.uniforms.s.value=fr%97;pass(mOut,null)}
window.__sub=n=>SUB=n;
const ready=(async()=>{await Promise.all([...imgs,document.fonts.load('900 100px Alx','موقع'),document.fonts.load('600 20px Alx','9:41')]);
 cuts={jar:cut('jar',109.2,202.3,171.6,266),shoe:cut('shoe',6.6,217.2,376.7,340.5),oud:cut('oud',94.9,154.6,200.2,406.6),i0:cut('i0',-4,186,100,104),i1:cut('i1',290,208,93,224),i2:cut('i2',-49,327,119,111),i3:cut('i3',318,362,108,76),i0b:cut('i0',247,457,108,111),i3b:cut('i3',40,480,100,70),latte:cut('latte',69.8,117.3,250.4,531.4)};
 const ks=['c1','y1','w1','c2','w1','y2','c1','y1','y2','c2','w1','y1','y2','c1'];ks.forEach((k,i)=>{const im=A['p_'+k];const g=new T.Mesh(new T.PlaneGeometry(im.naturalWidth/150,im.naturalHeight/150),new T.MeshBasicMaterial({map:tex(im),transparent:true,depthWrite:false}));const a=i/ks.length*6.283+.3;g.renderOrder=30;g.userData={x:Math.cos(a)*(3.1+hash(i)*.9),y:Math.sin(a)*4.6+.4,z:.6+hash(i+9)*3.2,tx:(hash(i+3)-.5)*1.6,ty:.2+(hash(i+5)-.5)*1.4,s:.9+hash(i+2)*.5,d:hash(i+7),r:hash(i)*6,v:hash(i+1)-.5};{const u=g.userData;if(u.y>2.2){u.y=1.9-hash(i+20)*1.2;u.x=(u.x<0?-1:1)*(2.9+hash(i+21)*.7)}}petals.push(g);scene.add(g)});
 buildWall();R.compile(scene,cam);render(0);window.__ready=true})();
window.renderAt=render;let last=-1;const go=t=>{if(!window.__ready){last=t;return}render(t);last=t};ready.then(()=>{if(last>0)render(last)});
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};window.__hf.buildReady.film=ready;
window.addEventListener('hf-seek',e=>go(e.detail.time));
const tl=gsap.timeline({paused:true});tl.to({},{duration:DUR});window.__timelines=window.__timelines||{};window.__timelines.main=tl;
})();
