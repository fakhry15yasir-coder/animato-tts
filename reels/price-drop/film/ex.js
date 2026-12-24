(()=>{const T=THREE,W=1080,H=1920,FPS=30;const Q=new URLSearchParams(location.search);const SUB=+(Q.get('sub')||10);
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t;
const E={l:x=>x,io:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,o:x=>1-Math.pow(1-x,3),ex:x=>x>=1?1:1-Math.pow(2,-10*x),i:x=>x*x*x,s:x=>x*x*(3-2*x),b:x=>1+2.3*Math.pow(x-1,3)+1.3*Math.pow(x-1,2)};
const kf=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const a=K[i-1],b=K[i];return lerp(a[1],b[1],E[b[2]||'io']((t-a[0])/(b[0]-a[0])))}return K[K.length-1][1]};
const seg=(t,a,b,e='io')=>E[e](cl((t-a)/(b-a)));const hash=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const HIT=5.25,DROP=.2;
const R=new T.WebGLRenderer({canvas:document.getElementById('gl'),antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);R.autoClear=false;R.toneMapping=T.NoToneMapping;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(30,W/H,.1,200);
// studio light: dark room with warm strips, so the gold has something to reflect
const es=new T.Scene();es.background=new T.Color(0x0a0705);const strip=(c,i,x,y,z,w,h)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)};
strip('#fff1d6',9,-7,5,6,2.2,9);strip('#ffd9a0',6,8,3,4,1.4,10);strip('#fff6e6',7,0,9,3,9,2);strip('#ff9d4a',3,0,2,-9,14,3);strip('#ffe9c8',2.2,1,1,10,5,5);strip('#ffdca8',1.5,-9,2,8,7,8);strip('#ffdca8',1.1,9,1,8,5,8);strip('#6a3a12',1.5,0,-8,0,14,14);
scene.environment=new T.PMREMGenerator(R).fromScene(es,.02).texture;const key=new T.DirectionalLight(0xffe7c4,1.5);key.position.set(-5,9,10);scene.add(key);
const root=new T.Group();scene.add(root);
const tex=s=>{const t=new T.Texture(s);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
const rr=(w,h,r)=>{r=Math.min(r,w/2,h/2);const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,1.5*Math.PI);return s};
// ---- 3D letters from the real font outlines
const gold=new T.MeshStandardMaterial({color:0xe2b45c,metalness:1,roughness:.24,envMapIntensity:1.3,emissive:0x5a3208,emissiveIntensity:.55}),ivory=new T.MeshStandardMaterial({color:0xffffff,metalness:.05,roughness:.32,envMapIntensity:1.0});
const geo={};function glyph(k){if(geo[k])return geo[k];const d=GL[k];const sp=new T.ShapePath();for(const g of d.g)for(const[c,...v]of g.c){if(c=='M')sp.moveTo(...v);else if(c=='L')sp.lineTo(...v);else if(c=='Q')sp.quadraticCurveTo(...v);else if(c=='C')sp.bezierCurveTo(...v)}
 const tt=sp.toShapes(false),area=s=>s.reduce((a,x)=>a+Math.abs(T.ShapeUtils.area(x.getPoints(6))),0);const shapes=tt;const g=new T.ExtrudeGeometry(shapes,{depth:.17,bevelEnabled:true,bevelThickness:.022,bevelSize:.012,bevelSegments:3,curveSegments:10});g.translate(-d.w/2,0,-.085);return geo[k]=g}
const word=(k,m,s)=>{const g=new T.Mesh(glyph(k),m);g.scale.setScalar(s);g.userData.w=GL[k].w*s;return g};
// ---- phone
const SW=3.9,SH=8.44,PS=.8;const ph=new T.Group();root.add(ph);ph.scale.setScalar(PS);
const body=new T.ExtrudeGeometry(rr(SW+.2,SH+.2,.66),{depth:.3,bevelEnabled:true,bevelThickness:.06,bevelSize:.05,bevelSegments:4,curveSegments:14});body.translate(0,0,-.37);
ph.add(new T.Mesh(body,new T.MeshStandardMaterial({color:0x8d8478,metalness:1,roughness:.28})));
const glass=new T.Mesh(new T.ShapeGeometry(rr(SW+.2,SH+.2,.66),14),new T.MeshBasicMaterial({color:0x040303}));glass.position.z=.002;ph.add(glass);
const scr=()=>new T.Mesh(new T.ShapeGeometry(rr(SW,SH,.55),14),new T.MeshBasicMaterial({color:0x140d09,transparent:true}));const page=scr();page.position.z=.012;ph.add(page);
const st=document.createElement('canvas');st.width=1170;st.height=162;const stT=tex(st);const bar=new T.Mesh(new T.PlaneGeometry(3.9,.54),new T.MeshBasicMaterial({map:stT,transparent:true,depthWrite:false}));bar.position.set(0,SH/2-.27,.52);bar.renderOrder=60;ph.add(bar);
// ---- site pieces. each one is a real element of the store, at its real place on the page
const shc=document.createElement('canvas');shc.width=shc.height=128;{const x=shc.getContext('2d');x.filter='blur(12px)';x.fillStyle='#000';x.fillRect(30,30,68,68)}const shT=tex(shc);
const imgs={},load=[];for(const k in RECTS){const i=new Image();i.src='a/'+k+'.png';imgs[k]=i;load.push(i.decode())}
const pcs={};function piece(k,par,z){const r=RECTS[k],w=r.w/100,h=r.h/100;const g=new T.Group();const solid=k.startsWith('a_c')&&k!='a_cart'||/_go$|pay|tabs/.test(k);
 const sh=new T.Mesh(new T.PlaneGeometry(w*128/68,h*128/68),new T.MeshBasicMaterial({map:shT,transparent:true,opacity:0,depthWrite:false}));sh.position.z=.006;g.add(sh);
 const m=new T.Group();g.add(m);const f=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex(imgs[k]),transparent:true,depthWrite:false}));f.position.z=.062;f.renderOrder=10+z;m.add(f);
 if(solid){const rad=k.startsWith('a_c')?.16:h/2;const b=new T.Mesh(new T.ExtrudeGeometry(rr(w-.02,h-.02,rad),{depth:.05,bevelEnabled:false,curveSegments:8}),new T.MeshStandardMaterial({color:/_go$|pay/.test(k)?0x9a7638:0x4a3520,metalness:.6,roughness:.4}));b.position.z=0;m.add(b)}
 g.position.set((r.x+r.w/2-195)/100,(422-54-r.y-r.h/2)/100,.02);par.add(g);return pcs[k]={g,m,sh,f,solid}}
const slabB=new T.Group(),slabC=new T.Group();
const P0=1.0,A=[['a_logo',0],['a_cart',.06],['a_h',.12],['a_tabs',.25],['a_c0',.5],['a_c1',.625],['a_c2',.75],['a_c3',.875]],
 B=[['b_h',2.62],['b_x',2.66],['b_i0',2.75],['b_i1',2.875],['b_t0',3.0],['b_t1',3.05],['b_t2',3.1],['b_go',3.25]],
 C=[['c_h',3.68],['c_p0',3.75],['c_p1',3.875],['c_p2',4.0],['c_p3',4.125],['c_f',4.25],['c_t',4.4],['c_pay',4.5]];
const land=[];function build(){for(const s of[slabB,slabC]){const b=new T.Mesh(new T.ShapeGeometry(rr(SW,SH,.55),14),new T.MeshBasicMaterial({color:0x140d09}));s.add(b);ph.add(s)}
 A.forEach(([k,t],i)=>{piece(k,ph,i);land.push([k,P0+t+.3,i])});B.forEach(([k,t],i)=>{piece(k,slabB,10+i);land.push([k,t+.25,i+20])});C.forEach(([k,t],i)=>{piece(k,slabC,20+i);land.push([k,t+.25,i+40])})
 const x=st.getContext('2d');x.scale(3,3);x.fillStyle='#000';x.beginPath();x.roundRect(134,11,122,35,18);x.fill();x.fillStyle='#fff';x.font='600 17px sans-serif';x.textAlign='center';x.fillText('9:41',66,35);for(let i=0;i<4;i++){x.beginPath();x.roundRect(300+i*5,28-i*2.4,3.4,5+i*2.4,1);x.fill()}x.beginPath();x.roundRect(329,22,25,12,3.6);x.fill();stT.needsUpdate=true}
// ---- title, digits, answer
const tl=new T.Group(),S1=2.5/GL['بكم'].w,S2=4.6/GL['هالموقع؟'].w,t1=word('بكم',ivory,S1),t2=word('هالموقع؟',gold,S2);root.add(tl);tl.add(t1,t2);
const pool=[];for(let i=0;i<6;i++){const m=new T.Mesh(glyph('0'),gold);root.add(m);pool.push(m)}
const DS=1.5;function digits(s,cx,y,z,o){const ws=[...s].map(c=>c==','?.3*DS:.68*DS),tot=ws.reduce((a,b)=>a+b,0);let x=cx-tot/2;[...s].forEach((c,i)=>{const m=pool[i];m.visible=true;m.geometry=glyph(c);m.scale.setScalar(DS);m.position.set(x+ws[i]/2,y,z);m.rotation.set(0,0,0);x+=ws[i];o&&o(m,i)})}
const a5=[...'500'].map(c=>word(c,gold,2.5)),aMin=word('من',ivory,1.15),aDh=word('درهم',ivory,1.15);root.add(...a5,aMin,aDh);
const deb=[];for(let i=0;i<70;i++){const m=new T.Mesh(new T.BoxGeometry(1,1,1),gold);m.scale.set(.03+hash(i)*.09,.03+hash(i+99)*.07,.03+hash(i+7)*.05);root.add(m);deb.push(m)}
// value climbs with every piece that lands
const VAL=[[1.0,0],[1.3,150],[1.55,400],[1.8,550],[1.92,700],[2.05,850],[2.17,1000],[2.62,1000],[2.9,1400],[3.0,1900],[3.12,2400],[3.35,2700],[3.5,3000],[3.75,3000],[4.0,3500],[4.12,4000],[4.25,4500],[4.4,4700],[4.75,5000]];
// ---- passes
const qc=new T.OrthographicCamera(-1,1,1,-1,0,1),quad=new T.Mesh(new T.PlaneGeometry(2,2)),qs=new T.Scene();qs.add(quad);const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mBg=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{hz:{value:.3},g:{value:0}},vertexShader:V,fragmentShader:`varying vec2 v;uniform float hz,g;void main(){vec2 p=(v-vec2(.5,.60))*vec2(1.,1.45);float d=exp(-dot(p,p)*5.5);vec3 c=mix(vec3(.010,.0055,.003),vec3(.20,.085,.022),d*(.75+g));gl_FragColor=vec4(c,1.);}`});
const mFl=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{g:{value:0}},vertexShader:'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:'varying vec3 w;uniform float g;void main(){float r=length(w.xz*vec2(1.,.7));vec3 c=mix(vec3(.05,.024,.009),vec3(.008,.0045,.003),smoothstep(0.,9.,r));c+=vec3(1.,.62,.22)*g*exp(-r*.55);gl_FragColor=vec4(c,mix(.80,1.,smoothstep(2.,15.,r))*(1.-smoothstep(16.,34.,-w.z)));}'});
const floor=new T.Mesh(new T.PlaneGeometry(120,80),mFl);floor.rotation.x=-Math.PI/2;floor.position.set(0,0,0);const fs=new T.Scene();fs.add(floor);
const rt=(d)=>new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:d}),rtS=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:true,samples:0}),rtA=rt(false),rtB=new T.WebGLRenderTarget(W/4,H/4,{type:T.HalfFloatType,depthBuffer:false}),rtC=rtB.clone();
const mAdd=new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,uniforms:{t:{value:rtS.texture},w:{value:1}},vertexShader:V,fragmentShader:'varying vec2 v;uniform sampler2D t;uniform float w;void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(4.))*w,1.);}'});
const mBl=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{t:{value:null},d:{value:new T.Vector2()},k:{value:0}},vertexShader:V,fragmentShader:'varying vec2 v;uniform sampler2D t;uniform vec2 d;uniform float k;void main(){vec3 c=vec3(0.);float s=0.;for(int i=-9;i<=9;i++){float w=exp(-float(i*i)/32.);vec3 q=texture2D(t,v+d*float(i)).rgb;c+=max(q-k,0.)*w;s+=w;}gl_FragColor=vec4(c/s,1.);}'});
const mOut=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{t:{value:rtA.texture},b:{value:rtC.texture},s:{value:0},f:{value:0}},vertexShader:V,fragmentShader:`varying vec2 v;uniform sampler2D t,b;uniform float s,f;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+s)*43758.5453);}
void main(){vec3 c=texture2D(t,v).rgb+texture2D(b,v).rgb*.55;c+=vec3(1.,.75,.4)*f;vec2 q=v-.5;c*=1.-.45*dot(q,q)*1.4;c=mix(c,1.-exp(-c*1.25),smoothstep(.75,1.6,max(c.r,max(c.g,c.b))));c=clamp(c,0.,1.);c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));c+=(h(gl_FragCoord.xy)-.5)*.018;gl_FragColor=vec4(c,1.);}`});
const pass=(m,r)=>{quad.material=m;R.setRenderTarget(r);R.render(qs,qc)};
const Sx=.0;let foc=new T.Vector3();
function pose(t){
 // phone: leans, turns with the camera and takes a small knock from every landing
 let knock=0;for(const[,lt,i]of land){const a=t-lt;if(a>0&&a<.35)knock+=Math.sin(a*42)*Math.exp(-a*13)*(i%2?1:-1)}
 const back=kf(t,[[HIT-.02,0],[HIT+.55,1,'ex']]);
 ph.position.set(0,SH*PS/2+.12+kf(t,[[0,-.4],[1.1,0,'o']]),kf(t,[[0,-3.4],[1.05,-2.1]])-back*2.4);ph.rotation.set(-.05-back*.05,kf(t,[[0,-.5],[1.1,.30],[2.3,.12,'s'],[2.75,-.36],[3.5,-.12,'s'],[3.9,.32],[4.7,.02,'s']])+knock*.012,knock*.01);
 // pieces
 for(const[k,lt,i]of land){const p=pcs[k],d=k[0]=='a'?.42:.34,q=cl((t-(lt-d))/d),e=E.o(q),n=i%20,sx=n%2?1:-1;p.g.visible=q>0&&!(k[0]=='a'&&t>2.95)&&!(k[0]=='b'&&t>4);const fly=1-e,b=t>lt?Math.exp(-(t-lt)*11)*Math.sin((t-lt)*30)*.10:0;
  p.m.position.set(sx*fly*(1.6+hash(i)*2),fly*(hash(i+3)-.35)*3,fly*(6.5+hash(i+5)*2)+Math.max(0,b)+.004*n);p.m.rotation.set(fly*(hash(i+8)-.5)*2.6,fly*sx*1.9,fly*(hash(i+2)-.5)*1.4);p.f.material.opacity=cl(q*4);p.sh.material.opacity=p.solid?.6*e*cl(1-fly*2.5):0;p.sh.position.set(fly*.3,-.05-fly*.4,.006)}
 const bIn=seg(t,2.45,2.78,'ex'),cIn=seg(t,3.52,3.82,'ex');slabB.visible=bIn>0;slabB.position.set(-(1-bIn)*6.5,0,.16+(1-bIn)*2.4);slabB.rotation.y=(1-bIn)*1.1;slabC.visible=cIn>0;slabC.position.set(0,-(1-cIn)*8,.34+(1-cIn)*3);slabC.rotation.x=-(1-cIn)*.9;
 // title
 const up=seg(t,.72,1.12);const gone=seg(t,HIT-.02,HIT+.3,'ex');tl.visible=gone<1;tl.position.set(0,lerp(3.55,7.62,up),lerp(2.2,-1.9,up)+gone*-3);tl.scale.setScalar(lerp(.87,.74,up));tl.position.y+=gone*4;tl.rotation.x=gone*-1.2;
 const i1=seg(t,-.45,.2,'ex'),i2=seg(t,-.42,.3,'ex');{const s1=lerp(S1,S2,up),w1=GL['بكم'].w*s1,gp=.32,tw=w1+gp+4.6;t1.scale.setScalar(s1);t1.position.set(lerp(0,tw/2-w1/2,up),lerp(.95,0,up),0);t2.position.set(lerp(0,-tw/2+2.3,up),lerp(-.85,0,up),0)};t1.rotation.y=(1-i1)*1.2;t2.rotation.y=-(1-i2)*1.4+Math.sin(t*2)*.05*(1-up);
 // price counter standing on the floor
 for(const m of pool)m.visible=false;if(t>1.0){const v=Math.round(kf(t,VAL.map(a=>[a[0],a[1],'o']))/10)*10;const s=v.toLocaleString('en-US');const rise=seg(t,1.0,1.35,'b');let bump=0;for(const[,lt]of land){const a=t-lt;if(a>0&&a<.25)bump=Math.max(bump,(1-a/.25)**2)}
  const tense=t>4.75&&t<HIT?(t-4.75)/.5:0;const h=t-HIT;
  digits(s,0,.03-(1-rise)*2,1.35,(m,i)=>{if(h<=0){m.scale.multiplyScalar(1+bump*.06);m.position.x*=1+bump*.05;m.position.x+=Math.sin(t*95+i*2)*.022*tense;m.rotation.z=Math.sin(t*80+i)*.02*tense}
   else{const vx=(m.position.x)*4.2+(hash(i+60)-.5)*3,vy=5.5+hash(i+61)*4,vz=9+hash(i+62)*7;m.position.x+=vx*h;m.position.y+=vy*h-13*h*h+.4*0;m.position.z+=vz*h;m.rotation.set(h*(6+hash(i+70)*6),h*(hash(i+71)-.5)*14,h*(hash(i+72)-.5)*12);m.visible=h<1.2&&m.position.z<15}})}
 // the answer falls in
 const on=t>HIT-DROP;for(const m of[...a5,aMin,aDh])m.visible=on;if(on){const h=t-HIT;a5.forEach((m,i)=>{const d=i*.0;const y=h<0?Math.pow(-h/DROP,1)*11:Math.abs(Math.sin(cl(h/.26)*Math.PI))*.34*(h<.26?1:0);m.position.set((i-1)*1.62,.03+y+1.42*seg(h,.42,.72,'b'),1.2);const sq=h>0?Math.exp(-h*14)*.13:-.06;m.scale.set(2.5*(1+sq*.6),2.5*(1-sq),2.5)});
  const w=seg(t,HIT+.24,HIT+.62,'b'),lift=1.42*seg(h,.42,.72,'b');aMin.position.set(0,2.22+lift,1.2);aMin.scale.setScalar(Math.max(.001,1.35*w));aMin.rotation.y=(1-w)*2;const w2=seg(h,.42,.72,'b');aDh.position.set(0,-1.6+w2*1.98,1.25);aDh.scale.setScalar(1.5);aDh.visible=h>.42}
 deb.forEach((m,i)=>{const h=t-HIT;m.visible=h>0;if(h<=0)return;const an=hash(i+200)*6.283,sp=2+hash(i+201)*7,vy=3+hash(i+202)*8,G=17;let y=vy*h-G*h*h/2;const T1=2*vy/G;if(h>T1){const u=h-T1,v2=vy*.32,T2=2*v2/G;y=u<T2?v2*u-G*u*u/2:0}const dr=(1-Math.exp(-h*1.7))/1.7;m.position.set(Math.cos(an)*sp*dr,Math.max(.03,y+.03),1.2+Math.sin(an)*sp*dr);const r=Math.min(h,T1*1.3)*9;m.rotation.set(r*hash(i),r*hash(i+1),r*hash(i+2))});
 // camera
 const K=(a)=>kf(t,a);const sh=t>HIT?Math.exp(-(t-HIT)*7)*.22:0;
 const cx=K([[0,.9],[1.0,-2.2],[2.3,-5,'s'],[2.8,4.3],[3.5,5.4,'s'],[3.95,-4.2],[4.7,-.8],[HIT,-.3,'s'],[7,1.5,'s']]),cy=K([[0,2.6],[1.0,4.4],[2.3,2.0,'s'],[2.8,6.6],[3.5,5.4,'s'],[3.95,1.6],[4.7,3.2],[HIT,2.6,'s'],[7,2.3,'s']]),cz=K([[0,17.5],[1.0,22.5],[2.3,19,'s'],[2.8,20.5],[3.5,19,'s'],[3.95,19.5],[4.7,23],[HIT,21.5,'s'],[HIT+.35,19.5,'ex'],[7,18.4,'s']]);
 cam.position.set(cx+Math.sin(t*97)*sh,cy+Math.sin(t*113)*sh,cz);foc.set(K([[0,0],[2.3,.1],[2.8,0],[7,0]]),K([[0,3.5],[1.0,3.5],[2.3,3.3],[4.7,3.5],[HIT,3.3],[HIT+.6,2.75],[7,2.7]]),K([[0,1.6],[1.0,-.1],[4.7,-.1],[HIT,.8],[7,1.2]]));cam.up.set(Math.sin(t*61)*sh*.12+K([[0,.02],[1,-.02],[2.3,.05],[2.8,-.06],[3.5,-.03],[3.95,.06],[4.7,0],[7,0]]),1,0);cam.lookAt(foc);
 const gl=t>HIT?Math.exp(-(t-HIT)*3)*.5+.06:.0;mFl.uniforms.g.value=gl;mBg.uniforms.g.value=gl*1.6;return t>HIT?Math.exp(-(t-HIT)*16)*.16:0}
const right=new T.Vector3(),up=new T.Vector3(),base=new T.Vector3();
window.renderAt=t=>{const fr=t*FPS;let N=SUB;if(Q.get('sub')>4&&((t>2.4&&t<2.95)||(t>3.5&&t<4)||(t>HIT-.2&&t<HIT+.4)))N=Math.round(SUB*1.8);let fl=0;R.setRenderTarget(rtA);R.setClearColor(0,1);R.clear();
 for(let i=0;i<N;i++){const st=Math.max(0,t+((i+.5)/N-.5)*.5/FPS);fl+=pose(st)/N;
  cam.updateMatrixWorld();right.setFromMatrixColumn(cam.matrixWorld,0);up.setFromMatrixColumn(cam.matrixWorld,1);const a=i*2.39996,r=Math.sqrt((i+.5)/N)*.05;cam.position.addScaledVector(right,Math.cos(a)*r).addScaledVector(up,Math.sin(a)*r);cam.up.copy(up);cam.lookAt(foc);
  cam.setViewOffset(W,H,hash(i*3+1)-.5,hash(i*3+2)-.5,W,H);
  R.setRenderTarget(rtS);R.clear();pass(mBg,rtS);root.scale.y=-1;R.render(scene,cam);root.scale.y=1;R.clearDepth();R.render(fs,cam);R.render(scene,cam);mAdd.uniforms.w.value=1/N;pass(mAdd,rtA)}
 mBl.uniforms.t.value=rtA.texture;mBl.uniforms.k.value=.8;mBl.uniforms.d.value.set(3/W,0);pass(mBl,rtB);mBl.uniforms.t.value=rtB.texture;mBl.uniforms.k.value=0;mBl.uniforms.d.value.set(0,3/H);pass(mBl,rtC);mOut.uniforms.s.value=fr%97;mOut.uniforms.f.value=fl;pass(mOut,null)};
Promise.all(load).then(()=>{build();renderAt(0);window.__ready=true})})();
