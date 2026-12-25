// فلم الورد: موشن جرافيك داخل EffectCraft. كل الحركة محسوبة على الدقة.
var R=$DIR$, W=1080,H=1920,FPS=30,B=60/87,DUR=17.4;
function b(n){return n*B}
var C={cream:'#FBF5E6',ink:'#22301A',coral:'#FF7F66',red:'#D9343A',yel:'#FFC73A',blue:'#AFC6F7',pink:'#F9C9CF',green:'#2F6B45',mint:'#CFE3C2',white:'#FFFFFF',lil:'#C9A8EE',deep:'#A81F33'};
function hex(h){return [parseInt(h.substr(1,2),16)/255,parseInt(h.substr(3,2),16)/255,parseInt(h.substr(5,2),16)/255]}
function cl(x){return x<0?0:x>1?1:x}
var E={lin:function(x){return x},out:function(x){return 1-Math.pow(1-x,4)},expo:function(x){return x>=1?1:1-Math.pow(2,-10*x)},inn:function(x){return x*x*x},io:function(x){return x<.5?8*x*x*x*x:1-Math.pow(-2*x+2,4)/2},
back:function(x){var c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},spr:function(x){return x>=1?1:1-Math.exp(-6*x)*Math.cos(11*x)}};
function T(l){return l.property('ADBE Transform Group')}
var PN={pos:'ADBE Position',sc:'ADBE Scale',rot:'ADBE Rotate Z',op:'ADBE Opacity',rx:'ADBE Rotate X',ry:'ADBE Rotate Y',ap:'ADBE Anchor Point'};
function P(l,k){return T(l).property(PN[k])}
// يحسب القيمة كل فريم بين وقتين
function bake(p,t0,t1,f){var ts=[],vs=[],a=Math.max(0,Math.round(t0*FPS)),z=Math.min(Math.round(DUR*FPS),Math.round(t1*FPS));for(var i=a;i<=z;i++){ts.push(i/FPS);vs.push(f(i/FPS))}p.setValuesAtTimes(ts,vs)}
function mix(a,c,k){if(typeof a==='number')return a+(c-a)*k;var r=[];for(var i=0;i<a.length;i++)r.push(a[i]+(c[i]-a[i])*k);return r}
// مقاطع: [[وقت,قيمة,منحنى],...]
function seq(K){return function(t){if(t<=K[0][0])return K[0][1];for(var i=1;i<K.length;i++)if(t<=K[i][0]){var x=(t-K[i-1][0])/(K[i][0]-K[i-1][0]);return mix(K[i-1][1],K[i][1],(K[i][2]||E.io)(cl(x)))}return K[K.length-1][1]}}
function key(l,k,K){bake(P(l,k),K[0][0],K[K.length-1][0],seq(K))}
function s2(v){return [v,v,100]}
function rnd(i){var x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)}
function comp(n,w,h,d){return app.project.items.addComp(n,w,h,1,d||DUR,FPS)}
function span(l,a,z){l.inPoint=a;l.outPoint=Math.min(z,DUR)}
function shp(c,n){var l=c.layers.addShape();l.name=n;return l}
function grp(l){var g=l.property('ADBE Root Vectors Group').addProperty('ADBE Vector Group');return g.property('ADBE Vectors Group')}
function fill(g,h){g.addProperty('ADBE Vector Graphic - Fill').property('ADBE Vector Fill Color').setValue(hex(h).concat([1]))}
function strk(g,h,w){var s=g.addProperty('ADBE Vector Graphic - Stroke');s.property('ADBE Vector Stroke Color').setValue(hex(h).concat([1]));s.property('ADBE Vector Stroke Width').setValue(w);s.property('ADBE Vector Stroke Line Cap').setValue(2);s.property('ADBE Vector Stroke Line Join').setValue(2);return s}
function ell(g,d,y){var e=g.addProperty('ADBE Vector Shape - Ellipse');e.property('ADBE Vector Ellipse Size').setValue(d.length?d:[d,d]);if(y)e.property('ADBE Vector Ellipse Position').setValue(y);return e}
function rr(g,w,h,r){var e=g.addProperty('ADBE Vector Shape - Rect');e.property('ADBE Vector Rect Size').setValue([w,h]);e.property('ADBE Vector Rect Roundness').setValue(r);return e}
function path(g,v,i,o,cl_){var s=new Shape();s.vertices=v;s.inTangents=i;s.outTangents=o;s.closed=cl_;var p=g.addProperty('ADBE Vector Shape - Group');p.property('ADBE Vector Shape').setValue(s);return p}
// وردة مدورة بأطراف متموجة
function scal(g,n,r,d,rot){var v=[],I=[],O=[],i,a,k=2*Math.PI/n;for(i=0;i<n;i++){a=rot+i*k;v.push([Math.cos(a)*(r-d),Math.sin(a)*(r-d)]);var q=r*k*.62,ro=a+k*.16,ri=a-k*.16;O.push([Math.cos(ro)*(r+d*.9)-v[i][0],Math.sin(ro)*(r+d*.9)-v[i][1]]);I.push([Math.cos(ri)*(r+d*.9)-v[i][0],Math.sin(ri)*(r+d*.9)-v[i][1]])}return path(g,v,I,O,true)}
// بتلة على شكل قطرة، قاعدتها عند الصفر وراسها لفوق
function pet(g,w,h){return path(g,[[0,0],[w/2,-h*.62],[0,-h],[-w/2,-h*.62]],[[-w*.12,-h*.1],[0,h*.3],[w*.3,0],[0,-h*.24]],[[w*.12,-h*.1],[0,-h*.24],[-w*.3,0],[0,h*.3]],true)}
function txt(c,s,size,h,font,tr){var l=c.layers.addText(s);l.name=s;var p=l.property('ADBE Text Properties').property('ADBE Text Document'),d=p.value;d.font=font||'AlexAd';d.fontSize=size;d.applyFill=true;d.fillColor=hex(h);d.justification=ParagraphJustification.CENTER_JUSTIFY;if(tr)d.tracking=tr;p.setValue(d);var r=l.sourceRectAtTime(0,false);P(l,'ap').setValue([r.left+r.width/2,r.top+r.height/2]);l._w=r.width;l._h=r.height;return l}
// قرص يكبر ويغطي الشاشة
function wipe(c,t,h,x,y,end){var l=shp(c,'wipe '+h),g=grp(l);ell(g,200);fill(g,h);P(l,'pos').setValue([x,y]);key(l,'sc',[[t-.07,s2(0)],[t+.3,s2(2500),E.out]]);span(l,t-.07,end);l.motionBlur=true;return l}
var CO=[['#FF7F66','#F2604C','#D9433A','#B92C33','#FFC73A'],['#FFD866','#FFC02E','#F59E12','#D97F0A','#7A3E08'],['#F9A9BC','#F07F9D','#DB5480','#B43566','#FFD866'],['#FFFFFF','#F6EFE2','#EADFC9','#DCCBAA','#FFC73A'],['#C9A8EE','#A981DE','#8759C4','#653C9E','#FFD866']];
// جوري: طبقات متموجة
function mkRose(k){var c=comp('rose'+k,600,600,DUR),i;for(i=0;i<4;i++){var l=shp(c,'r'+i),g=grp(l),n=[9,8,7,5][i],r=[270,205,142,84][i];scal(g,n,r,[34,28,22,16][i],i*.5);fill(g,CO[k][i]);P(l,'pos').setValue([300,300]);bake(P(l,'rot'),0,DUR,(function(i){return function(t){return (i%2?-1:1)*(18+7*i)*t}})(i))}var q=shp(c,'c'),gg=grp(q);ell(gg,70);fill(gg,CO[k][4]);P(q,'pos').setValue([300,300]);return c}
function mkDaisy(k,pc,cc,n){var c=comp('daisy'+k,600,600,DUR),i;for(i=0;i<n;i++){var l=shp(c,'p'+i),g=grp(l);pet(g,150*8/n+20,275);fill(g,pc);P(l,'pos').setValue([300,300]);P(l,'rot').setValue(i*360/n)}var q=shp(c,'c'),g2=grp(q);ell(g2,150);fill(g2,cc);P(q,'pos').setValue([300,300]);return c}
var ROSE=[],i,j,l,g;for(i=0;i<5;i++)ROSE.push(mkRose(i));
var DAISY=[mkDaisy(0,'#FFFFFF','#FFC73A',9),mkDaisy(1,'#FF7F66','#7A1F2B',7),mkDaisy(2,'#7FA2F2','#FFE08A',8),mkDaisy(3,'#D9343A','#FFC73A',6)];
var FL=[ROSE[0],DAISY[0],ROSE[1],DAISY[2],ROSE[2],DAISY[3],ROSE[4],DAISY[1]];
function img(f){return app.project.importFile(new ImportOptions(new File(R+f)))}
var CARD=[];for(i=0;i<12;i++)CARD.push(img('in/ui/card'+i+'.png'));
var io=new ImportOptions(new File(R+'in/seq3/s_0000.jpg'));io.sequence=true;var SITE=app.project.importFile(io);SITE.mainSource.conformFrameRate=30;

var M=comp('Main',W,H,DUR);M.bgColor=hex(C.cream);M.motionBlur=true;M.shutterAngle=200;M.shutterPhase=-100;app.run('comp.settings',{comp:'Main',motionBlurSamples:28});
function solid(h,a,z){var s=M.layers.addSolid(hex(h),'bg '+h,W,H,1,DUR);span(s,a,z);return s}
function add(it,a,z){var x=M.layers.add(it);span(x,a,z);x.motionBlur=true;return x}
function word(s,size,h,x,y,a,z,mw){var q=txt(M,s,size,h);mw=mw||900;if(q._w>mw){M.layer(q.index).remove();q=txt(M,s,Math.floor(size*mw/q._w),h)}span(q,a,z);q.motionBlur=true;P(q,'pos').setValue([x,y]);return q}

/* ===== ١) نقطة، ساق، برعم ===== */
var A4=b(4)-.07;solid(C.cream,0,A4+.35);
var GX=540,GY=1590,TY=1010;
l=shp(M,'ground');g=grp(l);path(g,[[-330,0],[330,0]],[[0,0],[0,0]],[[0,0],[0,0]],false);strk(g,C.ink,12);P(l,'pos').setValue([GX,GY+18]);key(l,'sc',[[b(.62),[0,100,100]],[b(1.4),[100,100,100],E.out]]);span(l,b(.6),A4+.3);
l=shp(M,'stem');g=grp(l);path(g,[[0,0],[0,TY-GY]],[[0,0],[-95,190]],[[95,-190],[0,0]],false);var tr=g.addProperty('ADBE Vector Filter - Trim');strk(g,C.green,26);bake(tr.property('ADBE Vector Trim End'),b(.9),b(2.1),seq([[b(.9),0],[b(2.1),100,E.io]]));P(l,'pos').setValue([GX,GY]);span(l,b(.92),A4+.3);
function leaf(x,y,rot,t,f){var q=shp(M,'leaf'),gg=grp(q);pet(gg,120,260);fill(gg,C.green);var g3=grp(q);path(g3,[[0,-20],[0,-190]],[[0,0],[0,0]],[[0,0],[0,0]],false);strk(g3,'#5C9A6B',7);P(q,'pos').setValue([x,y]);P(q,'rot').setValue(rot);key(q,'sc',[[t,s2(0)],[t+.6,s2(100),E.spr]]);bake(P(q,'rot'),t,A4,function(u){return rot+Math.sin((u-t)*7)*4*f});span(q,t,A4+.3);q.motionBlur=true}
leaf(560,1430,62,b(1.5),1);leaf(548,1290,-58,b(1.95),-1);leaf(536,1190,48,b(2.35),1);
(function(){var Q=[[728,1300,2,b(2.6),30],[352,1165,3,b(3.05),26]];for(var i=0;i<2;i++)(function(o){var q=add(FL[o[2]],o[3],A4+.05);P(q,'pos').setValue([o[0],o[1]]);key(q,'sc',[[o[3],s2(0)],[o[3]+.6,s2(o[4]),E.spr]]);bake(P(q,'rot'),o[3],A4+.05,function(t){return (o[2]%2?-1:1)*(160*E.out(cl((t-o[3])/.8))+30*(t-o[3]))})})(Q[i])})();
// النقطة
l=shp(M,'dot');g=grp(l);ell(g,130);fill(g,C.yel);l.motionBlur=true;
bake(P(l,'pos'),0,b(1.1),function(t){var h=b(.55);if(t<h){var x=t/h;return [322+(GX-322)*E.io(cl(x*1.1)),683-120*Math.sin(cl(x/.5)*Math.PI)*(x<.5?1:0)+(GY-28-683)*Math.pow(cl((x-.25)/.75),2)]}return [GX,GY-28]});
bake(P(l,'sc'),0,b(1.1),function(t){var h=b(.55);if(t<h){var gz=45+55*cl(t/h*2.2);return [gz-14*cl(t/h*1.3-.3),gz+22*cl(t/h*1.3-.3),100]}var x=t-h,q=Math.exp(-9*x)*Math.cos(26*x);var o=t>b(.95)?1-cl((t-b(.95))/.1):1;return [(100+62*q)*o,(100-50*q)*o,100]});span(l,0,b(1.12));
// رذاذ
for(i=0;i<9;i++){l=shp(M,'spark');g=grp(l);ell(g,22+rnd(i)*20);fill(g,[C.coral,C.yel,C.green][i%3]);(function(i,l){var a=-Math.PI*(.08+.84*i/8),v=300+rnd(i+3)*260,h=b(.55);bake(P(l,'pos'),h,h+.65,function(t){var x=cl((t-h)/.65);return [GX+Math.cos(a)*v*E.out(x),GY-20+Math.sin(a)*v*E.out(x)+240*x*x]});key(l,'sc',[[h,s2(100)],[h+.65,s2(0),E.inn]]);span(l,h,h+.66);l.motionBlur=true})(i,l)}
// البرعم
l=add(ROSE[0],b(2),A4+.02);P(l,'pos').setValue([GX,TY]);
bake(P(l,'sc'),b(2),A4,function(t){var x=cl((t-b(2))/.5),v=36*E.spr(x);var u=cl((t-b(3))/(A4-b(3)));v+=u*u*28+Math.sin(t*46)*u*2.2;return s2(v)});
bake(P(l,'rot'),b(2),A4,function(t){var u=cl((t-b(3))/(A4-b(3)));return Math.sin(t*52)*5*u});
// السؤال من أول فريم
var q1=word('عندك محل',190,C.ink,540,370,0,A4+.1),q2=word('ورد؟',330,C.coral,540,640,0,A4+.1);
key(q1,'sc',[[0,s2(92)],[.35,s2(100),E.out]]);bake(P(q2,'sc'),0,b(1.6),function(t){var u=t-b(.55);return s2(u<0?92+8*E.out(cl(t/.3)):100+9*Math.exp(-6*u)*Math.sin(u*20))});
key(q1,'pos',[[b(3.7),[540,370]],[A4,[540,250],E.inn]]);key(q2,'pos',[[b(3.7),[540,640]],[A4,[540,540],E.inn]]);

var B5=b(5)-.1,B7=b(7)-.1;
/* ===== ٢) كل دقة لون وكلمة ===== */
// تفتّح يغطي الشاشة
(function(){for(var i=0;i<4;i++){var q=shp(M,'bloom'+i),gg=grp(q);scal(gg,[9,8,7,6][i],200,24,i*.6);fill(gg,CO[0][3-i]);P(q,'pos').setValue([GX,TY]);var t=A4+i*.055;key(q,'sc',[[t,s2(20)],[t+.5,s2([1500,1100,700,0][i]||1),E.out]]);bake(P(q,'rot'),t,b(5.4),(function(t,i){return function(u){return (i%2?-1:1)*(70*E.out(cl((u-t)/.6))+14*(u-t))}})(t,i));span(q,i==3?DUR-.1:t,i==3?DUR:b(5.4));q.motionBlur=true}})();
function burst(t,n,x0,y0,spd,z,gr){if(gr===undefined)gr=90;for(var i=0;i<n;i++)(function(i){var q=add(gr<0?FL[1+i%6]:FL[i%8],t,z),a=i/n*2*Math.PI+rnd(i)*.4,v=spd*(.65+.7*rnd(i+20)),s=20+26*rnd(i+40);bake(P(q,'pos'),t,z,function(u){var x=E.out(cl((u-t)/.75));return [x0+Math.cos(a)*v*x,y0+Math.sin(a)*v*1.35*x*(gr<0?1+.05*(u-t):1)+Math.max(0,gr)*(u-t)*(u-t)]});key(q,'sc',[[t,s2(0)],[t+.45,s2(s),E.back]]);bake(P(q,'rot'),t,z,function(u){return (rnd(i)*2-1)*260*E.out(cl((u-t)/.9))+40*(u-t)})})(i)}
burst(A4+.04,14,GX,TY,760,b(5.25));
function slam(q,t,from){key(q,'sc',[[t-.03,s2(from)],[t+.42,s2(100),E.spr]]);}
var w1=word('وردك',430,C.white,540,930,A4+.02,b(5.2));slam(w1,A4+.05,20);
// دقة ٥: شبكة ورد
wipe(M,B5,C.yel,1080,300,b(6.4));
for(j=0;j<6;j++)for(i=0;i<4;i++)(function(i,j){var t=B5+.02+(i+j)*.028,q=add(FL[(i*3+j*5)%8],t,b(6.35)),x=90+i*300,y=130+j*332;P(q,'pos').setValue([x,y]);key(q,'sc',[[t,s2(0)],[t+.45,s2(46),E.back]]);bake(P(q,'rot'),t,b(6.35),function(u){return ((i+j)%2?-1:1)*(120*E.out(cl((u-t)/.7))+30*(u-t))})})(i,j);
l=shp(M,'pill');g=grp(l);rr(g,900,500,250);fill(g,C.ink);P(l,'pos').setValue([540,960]);key(l,'sc',[[B5+.05,[0,100,100]],[B5+.5,[100,100,100],E.back]]);span(l,B5+.05,b(6.35));l.motionBlur=true;
var w2=word('حلو',300,C.yel,540,945,B5+.1,b(6.35));slam(w2,B5+.13,0);
// دقة ٦: دوائر بحث
wipe(M,b(6),C.blue,0,1500,b(7.35));
for(i=0;i<5;i++)(function(i){var q=shp(M,'ring'),gg=grp(q);ell(gg,300);strk(gg,C.white,i%2?18:9);P(q,'pos').setValue([540,930]);var t=b(6)+.05+i*.09;key(q,'sc',[[t,s2(0)],[t+1,s2(260+i*120),E.out]]);span(q,t,b(7.3));q.motionBlur=true})(i);
for(i=0;i<3;i++)(function(i){var q=add(FL[i*3%8],b(6)+.1,b(7.3));bake(P(q,'pos'),b(6),b(7.3),function(t){var a=i*2.094+(t-b(6))*3.4;return [540+Math.cos(a)*430,930+Math.sin(a)*640]});key(q,'sc',[[b(6)+.1,s2(0)],[b(6)+.5,s2(36),E.back]]);bake(P(q,'rot'),b(6),b(7.3),function(t){return t*160})})(i);
var w3=word('بس وين',330,C.ink,540,930,b(6)-.06,b(7.3),860);key(w3,'sc',[[b(6)-.05,s2(150)],[b(6)+.2,s2(100),E.out]]);key(w3,'op',[[b(6)-.05,0],[b(6)+.07,100]]);
// دقة ٧: موقعه؟ وتلفون ينرسم
wipe(M,B7,C.ink,540,930,b(8.4));
l=shp(M,'phone line');g=grp(l);rr(g,640,1330,92);tr=g.addProperty('ADBE Vector Filter - Trim');strk(g,C.coral,14);bake(tr.property('ADBE Vector Trim End'),B7,b(7.85),seq([[B7,0],[b(7.75),100,E.io]]));P(l,'pos').setValue([540,960]);span(l,B7+.05,b(8)-.05);
var w4=word('موقعه؟',330,C.cream,540,930,B7+.05,b(8)-.08,520);slam(w4,B7+.08,30);key(w4,'op',[[b(7.65),100],[b(7.85),0]]);

/* ===== ٣) الموقع داخل التلفون ===== */
var PH=comp('phone',700,1400,DUR);
l=shp(PH,'body');g=grp(l);rr(g,640,1330,92);fill(g,'#14160F');P(l,'pos').setValue([350,700]);
l=PH.layers.add(SITE);l.name='site';P(l,'pos').setValue([350,700]);P(l,'sc').setValue([600/975*100,600/975*100,100]);
var t0=b(8)-.2;l.startTime=t0;app.run('layer.addMask',{layer:'site',comp:'phone',shape:'rounded',rect:[0,2,975,2106],roundness:122});
l=shp(PH,'island');g=grp(l);rr(g,170,46,23);fill(g,'#14160F');P(l,'pos').setValue([350,92]);
var c0=b(8)-.1,d0=b(12)-.2,e0=b(20)-.2;
(function(){var q=shp(M,'phone wipe'),gg=grp(q);rr(gg,640,1330,92);fill(gg,C.pink);P(q,'pos').setValue([540,960]);key(q,'sc',[[c0-.05,s2(98)],[c0+.3,s2(420),E.out]]);span(q,c0-.05,d0+.45);q.motionBlur=true})();
// نصف دائرة متحركة ورا التلفون
for(i=0;i<3;i++)(function(i){var q=shp(M,'halo'+i),gg=grp(q);scal(gg,14,480-i*110,34,i*.3);fill(gg,['#F5AEB9','#FBDDE0','#FFC73A'][i]);P(q,'pos').setValue([540,960]);key(q,'sc',[[c0+i*.06,s2(0)],[c0+.65+i*.06,s2(112),E.back]]);bake(P(q,'rot'),c0,d0+.4,function(t){return (i%2?-1:1)*26*(t-c0)});span(q,c0,d0+.4);q.motionBlur=true})(i);
function orbit(i,n,front){var q=add(FL[i%8],c0+.05,d0+.12);q.threeDLayer=true;var t1=c0+.05;bake(P(q,'pos'),t1,d0+.12,function(t){var u=t-t1,a=i/n*2*Math.PI+u*1.15,r=(620+90*(i%3))*E.out(cl(u/.8)),o=cl((t-(d0-.12))/.24);r*=1+o*1.6;return [540+Math.cos(a)*r,960+((i*37%n)/n-.5)*1500*E.out(cl(u/.8)),380+Math.sin(a)*160]});key(q,'sc',[[t1,s2(0)],[t1+.55,s2(26+16*rnd(i)),E.back]]);bake(P(q,'rot'),t1,d0+.12,function(t){return i*40+(i%2?-1:1)*55*(t-t1)});return q}
for(i=0;i<14;i++)orbit(i,14);function corners(){var Q=[[30,300,54],[1050,1640,66],[1045,400,36],[25,1560,42]];for(var i=0;i<4;i++)(function(i){var q=add(FL[[1,2,5,6][i]],c0+.2,d0+.2);bake(P(q,'pos'),c0+.2,d0+.2,function(t){return [Q[i][0]+Math.sin(t*1.7+i*2)*16+(Q[i][0]<540?-1:1)*(500*(1-E.out(cl((t-c0-.2)/.6)))+900*E.inn(cl((t-d0+.15)/.35))),Q[i][1]+Math.cos(t*1.4+i)*22]});P(q,'sc').setValue(s2(Q[i][2]));bake(P(q,'rot'),c0+.2,d0+.2,function(t){return (i%2?-1:1)*(t-c0)*60})})(i)}
function phoneMove(l,dz){l.threeDLayer=true;var z0=c0-.02;
 bake(P(l,'pos'),z0,d0+.6,function(t){var y=960;y+=Math.sin((t-c0)*2.2)*10;var o=E.io(cl((t-(d0-.1))/.6));return [540,y+o*200,dz+o*900]});
 bake(P(l,'ry'),z0,d0+.6,function(t){return -48*(1-E.out(cl((t-z0)/1)))+Math.sin((t-c0)*2.0)*13});
 bake(P(l,'rx'),z0,d0+.6,function(t){return 16*(1-E.out(cl((t-z0)/1.1)))+Math.cos((t-c0)*1.6)*4});
 bake(P(l,'sc'),z0,d0+.6,function(t){var v=100;for(var k=9;k<12;k++){var u=t-b(k);if(u>=0)v+=3.2*Math.exp(-7*u)}return s2(v*1.05)})}
var BK=comp('phone side',700,1400,DUR);l=shp(BK,'s');g=grp(l);rr(g,640,1330,92);fill(g,'#4A4F40');P(l,'pos').setValue([350,700]);
for(i=5;i>=0;i--){l=add(i?BK:PH,c0-.02,d0+.55);l.name='phone z'+i;phoneMove(l,i*6)}

corners();
/* ===== ٤) الموقع يتفكك كروت ===== */
wipe(M,d0,C.mint,540,960,e0+.4);
var CW=525;
function mkCard(k){var c=comp('card'+k,640,1130,DUR),q=shp(c,'paper'),gg=grp(q);rr(gg,610,1080,64);fill(gg,C.cream);P(q,'pos').setValue([320,565]);var im=c.layers.add(CARD[k]);P(im,'pos').setValue([320,565]);return c}
var K=[];for(i=0;i<12;i++)K.push(mkCard(i));
// ٣ أعمدة، واللي في النص يكمّل ويصير البطل
var h0=b(14),tp=b(16);
function gpos(i,j,t){var gx=(i-1)*690,gy=(j-2)*1190,del=.02*Math.abs(i-1)+.025*Math.abs(j-2),x=E.out(cl((t-d0-del)/.6)),dr=(i%2?1:-1)*(300*Math.min(t-d0,h0-d0)-190);return [540+gx*x,960+(gy+dr)*x,700-700*x]}
function grot(i,j,t){return (1-E.out(cl((t-d0)/.7)))*(rnd(i*5+j)*130-65)}
for(i=0;i<3;i++)for(j=0;j<5;j++)if(!(i==1&&j==2))(function(i,j){var z=h0+.5,q=add(K[(i*4+j)%12],d0,z);q.threeDLayer=true;
 bake(P(q,'pos'),d0,z,function(t){var g=gpos(i,j,t),o=E.inn(cl((t-h0+.3)/.5));return [540+(g[0]-540)*(1+2.6*o),960+(g[1]-960)*(1+2.2*o),g[2]+500*o]});
 key(q,'sc',[[d0,s2(12)],[d0+.5,s2(100),E.back]]);bake(P(q,'rot'),d0,d0+1,function(t){return grot(i,j,t)})})(i,j);
burst(tp+.01,18,540,930,760,e0+.1,-1);
// كرت البطل: الزر يتحول صح
var KH=mkCard(6);l=shp(KH,'ok');g=grp(l);rr(g,210,144,72);fill(g,C.green);P(l,'pos').setValue([157,947]);key(l,'sc',[[tp+.03,s2(0)],[tp+.4,s2(100),E.back]]);span(l,tp+.03,DUR);
l=shp(KH,'check');g=grp(l);path(g,[[-34,2],[-10,26],[36,-24]],[[0,0],[0,0],[0,0]],[[0,0],[0,0],[0,0]],false);tr=g.addProperty('ADBE Vector Filter - Trim');strk(g,C.white,17);bake(tr.property('ADBE Vector Trim End'),tp+.1,tp+.36,seq([[tp+.1,0],[tp+.36,100,E.out]]));P(l,'pos').setValue([157,947]);span(l,tp+.12,DUR);
l=add(KH,d0,e0+.05);l.name='hero card';l.threeDLayer=true;var N0=b(17)-.05;
bake(P(l,'pos'),d0,e0+.05,function(t){var g=gpos(1,2,t),x=E.back(cl((t-h0+.1)/.6)),n=E.io(cl((t-N0)/.5));return mix(mix(g,[540,1000,-330],x),[540,1000,420],n)});
bake(P(l,'rot'),d0,d0+1,function(t){return grot(1,2,t)});key(l,'op',[[b(17)+.05,100],[b(17)+.42,0,E.lin]]);l.outPoint=b(17)+.42;
bake(P(l,'ry'),h0-.1,e0,function(t){var u=t-h0+.1;return 17*Math.sin(u*2.3)*Math.exp(-.7*u)});
bake(P(l,'sc'),d0,e0,function(t){var v=12+88*E.back(cl((t-d0)/.5)),u=t-tp;if(u>-.1&&u<0)v-=6*cl((u+.1)/.1);if(u>=0)v+=-6*Math.exp(-14*u)+6*Math.exp(-5*u)*Math.sin(16*u);return s2(v)});
// ===== الإصبع =====
l=shp(M,'touch');g=grp(l);ell(g,118);fill(g,C.ink);strk(g,C.white,10);l.motionBlur=true;var t1=b(14.35);
var BX=337,BY=1501;bake(P(l,'pos'),t1,tp+.6,function(t){var x=E.io(cl((t-t1)/(b(15.3)-t1))),y=E.io(cl((t-tp+.36)/.24)),o=E.inn(cl((t-tp-.16)/.4));return [BX+10+(1-x)*640+(1-y)*90+o*120,BY+18+(1-x)*160+(1-y)*170+o*700]});
bake(P(l,'sc'),t1,tp+.6,function(t){var u=t-tp;return s2(u<-.12?100:u<0?100-34*cl((u+.12)/.12):66+34*E.out(cl(u/.25)))});key(l,'op',[[t1,0],[t1+.15,62]]);span(l,t1,tp+.6);
for(i=0;i<2;i++)(function(i){var q=shp(M,'tap'),gg=grp(q);ell(gg,150);strk(gg,i?C.white:C.coral,14);P(q,'pos').setValue([BX,BY]);var t=tp+i*.08;key(q,'sc',[[t,s2(40)],[t+.5,s2(260),E.out]]);key(q,'op',[[t,100],[t+.5,0]]);span(q,t,t+.52);q.motionBlur=true})(i);
// ===== طلبات تنزل ورا بعض =====
function toast(k,card,nm,pr,y,t){var c=comp('toast'+k,900,250,DUR),q=shp(c,'b'),gg=grp(q);rr(gg,880,230,64);fill(gg,C.ink);P(q,'pos').setValue([450,125]);
 var im=c.layers.add(CARD[card]);im.name='th';app.run('layer.addMask',{layer:'th',comp:'toast'+k,shape:'rounded',rect:[0,0,525,605],roundness:110});P(im,'ap').setValue([262,302]);P(im,'pos').setValue([775,125]);P(im,'sc').setValue([30,30,100]);
 function tx(s,z,h,x,yy){var d=txt(c,s,z,h),w=d._w;P(d,'pos').setValue([x-w/2,yy]);return d}
 tx('طلب يديد',44,C.yel,665,78);tx(nm,56,C.cream,665,160);var pp=txt(c,'درهم',44,C.cream);P(pp,'pos').setValue([52+pp._w/2,130]);var pn=txt(c,pr,54,C.cream,'InterDisplay-SemiBold');P(pn,'pos').setValue([64+pp._w+pn._w/2,125]);
 var L=add(c,t-.04,e0+.05);bake(P(L,'pos'),t-.04,e0+.05,function(u){var x=E.back(cl((u-t+.04)/.42)),v=y;for(var m=k+1;m<3;m++){var w=u-TT[m];if(w>=0)v+=14*Math.exp(-9*w)*Math.sin(w*26)}return [540,-200+(v+200)*x]});bake(P(L,'rot'),t-.04,t+.7,function(u){return (k%2?-1:1)*7*(1-E.out(cl((u-t+.04)/.55)))});return L}
var TT=[b(17),b(18),b(19)];
toast(0,6,'بوكس الدلال','450',1230,TT[0]);toast(1,3,'غيمة','260',955,TT[1]);toast(2,1,'أحبك','350',680,TT[2]);

/* ===== ٥) النهاية ===== */
wipe(M,e0,C.coral,540,690,DUR);burst(e0+.05,18,540,690,900,DUR,-1);
for(i=0;i<5;i++)(function(i){var q=shp(M,'end'+i),gg=grp(q),t=e0-.03+i*.035;scal(gg,12-i,[590,535,480,428,380][i],[38,34,30,26,22][i],i*.4);fill(gg,['#F2604C','#D9433A','#B92C33','#8F1C2B','#FBF5E6'][i]);P(q,'pos').setValue([540,690]);bake(P(q,'sc'),t,DUR,function(u){var v=86*E.back(cl((u-t)/.6));for(var m=21;m<26;m++){var w=u-b(m)-i*.03;if(w>=0)v+=(i==4?1.6:4.5)*Math.exp(-6*w)}return s2(v)});bake(P(q,'rot'),t,DUR,function(u){return (i%2?-1:1)*(90*E.out(cl((u-t)/1))+(i==4?0:20)*(u-t))});span(q,t,DUR);q.motionBlur=true})(i);

var z1=word('نسوي لك',150,C.ink,540,615,b(20)+.08,DUR,480),z2=word('موقعك',210,C.red,540,760,b(20.5)+.05,DUR,510);slam(z1,b(20)+.11,0);slam(z2,b(20.5)+.08,0);
var fs=txt(M,'Fakhry Studio',112,C.ink,'InterDisplay-SemiBold'),f0=b(21)-.05;span(fs,f0,DUR);fs.motionBlur=true;key(fs,'pos',[[f0,[540,1400]],[f0+.45,[540,1300],E.back]]);key(fs,'op',[[f0,0],[f0+.12,100]]);
f0=b(21.5)-.05;l=shp(M,'cta');g=grp(l);rr(g,540,150,75);fill(g,C.ink);P(l,'pos').setValue([540,1452]);l.motionBlur=true;bake(P(l,'sc'),f0,DUR,function(t){var v=100*E.back(cl((t-f0)/.4));for(var m=22;m<26;m++){var w=t-b(m);if(w>=0)v+=6*Math.exp(-7*w)}return s2(v)});span(l,f0,DUR);var ct=word('راسلنا',82,C.cream,540,1452,f0+.05,DUR);key(ct,'sc',[[f0+.05,s2(0)],[f0+.4,s2(100),E.back]]);
// كاميرا
var cam=M.layers.addCamera('Cam',[540,960]);cam.property('ADBE Camera Options Group').property('ADBE Camera Zoom').setValue(2000);
bake(P(cam,'pos'),c0,e0,function(t){var a=t-c0,d=cl((t-d0)/.8);return [540+Math.sin(a*1.1)*70*(1-d)+(t>d0?Math.sin(Math.min(t-d0,h0-d0)*1.9)*120*(1-E.io(cl((t-h0+.1)/.5))):0),960,-2000]});
// ملاحظة صغيرة وقت عرض الموقع
var HC=comp('head',1100,460,DUR),hq=shp(HC,'h'),hg=grp(hq);rr(hg,1100,230,0);fill(hg,C.mint);P(hq,'pos').setValue([550,115]);for(i=0;i<20;i++){hq=shp(HC,'s'+i);hg=grp(hq);rr(hg,1100,10,0);fill(hg,C.mint);P(hq,'pos').setValue([550,235+i*10]);P(hq,'op').setValue(100*(1-E.io((i+.5)/20)))}
l=add(HC,d0+.05,h0+.45);l.motionBlur=false;P(l,'pos').setValue([540,200]);key(l,'op',[[d0+.05,0],[d0+.35,100],[h0-.1,100],[h0+.3,0]]);l=shp(M,'note');g=grp(l);rr(g,300,72,36);fill(g,C.ink);P(l,'pos').setValue([540,176]);span(l,c0+.35,e0-.02);key(l,'sc',[[c0+.35,[0,100,100]],[c0+.7,[100,100,100],E.back]]);var nt=word('موقع تجريبي',38,C.cream,540,180,c0+.4,e0-.02);key(nt,'op',[[c0+.45,0],[c0+.65,100]]);

M.openInViewer();'layers '+M.numLayers;
