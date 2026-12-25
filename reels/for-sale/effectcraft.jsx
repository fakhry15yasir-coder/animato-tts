// المونتاج النهائي داخل EffectCraft: توهج، ألوان، وومضة وشرار ذهبي مع كل ضربة
var R=$DIR$,W=1080,H=1920,FPS=30,N=$N$,HITS=$HITS$;
var c=app.project.items.addComp('Main',W,H,1,N/FPS,FPS);
var ft=app.project.importFile(new ImportOptions(new File(R+'/base.mov')));
var L=c.layers.add(ft);
function tr(l,n){return l.property('ADBE Transform Group').property(n)}
var g=L.property('ADBE Effect Parade').addProperty('ADBE Glo2');
g.property('ADBE Glo2-0002').setValue(94);g.property('ADBE Glo2-0003').setValue(38);g.property('ADBE Glo2-0004').setValue(.05);
function hex(h){return [parseInt(h.substr(1,2),16)/255,parseInt(h.substr(3,2),16)/255,parseInt(h.substr(5,2),16)/255]}
function rnd(i){var x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)}
for(var i=0;i<HITS.length;i++){
  var t=HITS[i][0],x=HITS[i][1],y=HITS[i][2],big=(i<3||i==HITS.length-1),n=big?22:12;
  // ومضة
  var s=c.layers.addSolid(hex('#FFE7C2'),'flash'+i,W,H,1);s.blendingMode=BlendingMode.ADD;s.inPoint=t/FPS;s.outPoint=(t+6)/FPS;
  tr(s,'ADBE Opacity').setValuesAtTimes([t/FPS,(t+1)/FPS,(t+5)/FPS],[big?9:5,big?4:2,0]);
  // خطوط شرار تطلع من مكان الضربة
  var l=c.layers.addShape();l.name='sparks'+i;l.inPoint=t/FPS;l.outPoint=Math.min(N/FPS,(t+13)/FPS);tr(l,'ADBE Position').setValue([x,y]);tr(l,'ADBE Opacity').setValuesAtTimes([t/FPS,(t+(big?5:3))/FPS,(t+(big?9:7))/FPS],[100,100,0]);
  for(var k=0;k<n;k++){
    var side=k%2,a=side?Math.PI*(1.01+.17*rnd(k+i*31)):Math.PI*(1.82+.17*rnd(k+i*31)),r0=(big?190:170)+60*rnd(k*3+i),r1=r0+(big?330:220)*(.4+.75*rnd(k*7+i*5)),ca=Math.cos(a),sa=Math.sin(a)*.85;
    var G=l.property('ADBE Root Vectors Group').addProperty('ADBE Vector Group').property('ADBE Vectors Group');
    var sh=new Shape();sh.vertices=[[r0*ca,r0*sa],[r1*ca,r1*sa]];sh.inTangents=[[0,0],[0,0]];sh.outTangents=[[0,0],[0,0]];sh.closed=false;
    G.addProperty('ADBE Vector Shape - Group').property('ADBE Vector Shape').setValue(sh);
    var T=G.addProperty('ADBE Vector Filter - Trim'),d=2*rnd(k*11+i);
    T.property('ADBE Vector Trim Start').setValuesAtTimes([(t+d)/FPS,(t+3+d)/FPS,(t+10+d)/FPS],[0,38,100]);
    T.property('ADBE Vector Trim End').setValuesAtTimes([(t+d)/FPS,(t+3+d)/FPS,(t+8+d)/FPS],[0,82,100]);
    var q=G.addProperty('ADBE Vector Graphic - Stroke');q.property('ADBE Vector Stroke Color').setValue(hex(k%3?'#FFB731':'#FFDB8A').concat([1]));q.property('ADBE Vector Stroke Width').setValue(big?2+2.5*rnd(k*5):1.5+2*rnd(k*5));q.property('ADBE Vector Stroke Line Cap').setValue(2);
  }
}
