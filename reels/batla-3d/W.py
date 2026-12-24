# one continuous shot: closed shop -> open -> shelves -> night -> the shop was a phone all along
from lib import *
from lib import _poly
from PIL import Image
import cv2
SITE='/tmp/claude-0/s/630984714550/scratchpad/sites/demos/batla/assets/';FR=522;s=reset(frames=FR,samples=5);s.cycles.transparent_max_bounces=8;s.cycles.max_bounces=3
U=3/390;H=800*U;Dp=4.2;X=lambda p:(p-195)*U;Z=lambda p:H-p*U;WJ=json.load(open(f'{D}/wall.json'))
kf=lambda o,p,f,**k:o.keyframe_insert(p,frame=f,**k)
def hk(d,p,K):  # keyed number on a datablock
    for t,v in K:setattr(d,p,v);d.keyframe_insert(p,frame=t*30)
room=empty('room')
# ---- cut-out photos given a soft relief so light and parallax work on them
RC={}
def relief(name,h,p=None,amp=.16):
    if name not in RC:
        im=Image.open(SITE+name).convert('RGBA');a=np.array(im);al=a[...,3];hh,ww=al.shape;k=(al>90).astype(np.uint8);k=cv2.copyMakeBorder(k,2,2,2,2,cv2.BORDER_CONSTANT);dt=cv2.distanceTransform(k,cv2.DIST_L2,5)[2:-2,2:-2];R=.17*max(hh,ww);q=np.sqrt(np.clip(1-(1-np.clip(dt/R,0,1))**2,0,1));lu=cv2.GaussianBlur(cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2GRAY).astype(np.float32)/255,(0,0),hh/70);q=cv2.GaussianBlur((q*(.75+.5*lu)).astype(np.float32),(0,0),hh/110)
        n=84;nx=max(12,int(n*ww/hh));gy=np.linspace(0,hh-1,n);gx=np.linspace(0,ww-1,nx);V=[];T=[];kd=cv2.dilate((al>8).astype(np.uint8),np.ones((9,9),np.uint8))
        for y in gy:
            for x in gx:V.append(((x-(ww-1)/2)/hh,-float(q[int(y),int(x)])*amp,1-y/(hh-1)));T.append((x/(ww-1),1-y/(hh-1)))
        F=[]
        for j in range(n-1):
            for i in range(nx-1):
                if kd[int(gy[j]):int(gy[j+1])+1,int(gx[i]):int(gx[i+1])+1].max():F.append((j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1))
        tp=f'{D}/tx/_{name[:-5]}.png'
        if not os.path.exists(tp):im.save(tp+f'.{os.getpid()}.png');os.replace(tp+f'.{os.getpid()}.png',tp)
        m=mat(img=f'tx/_{name[:-5]}.png',rough=.62,alpha=True,spec=.15,emit=.16);o=obj(name,V,F,m,T);me=o.data;bpy.data.objects.remove(o);RC[name]=me
    o=link(bpy.data.objects.new(name,RC[name]),p);o.scale=(h,)*3;return o
# ---- room shell = his page
pink=mat(hx('#b4d8ae'),rough=.75);peach=mat(hx('#f3efdc'),rough=.8)
wl=mat(img='tx/wall.png',rough=.7,spec=.2,emit=.10);obj('wall',[(-1.5,Dp,0),(1.5,Dp,0),(1.5,Dp,H),(-1.5,Dp,H)],[(0,1,2,3)],wl,[(0,0),(1,0),(1,1),(0,1)],False,room)
for x in(-1.5,1.5):obj('sw',[(x,0,0),(x,Dp,0),(x,Dp,H),(x,0,H)],[(0,1,2,3)],pink,None,False,room)
obj('cl',[(-1.5,0,H),(1.5,0,H),(1.5,Dp,H),(-1.5,Dp,H)],[(0,1,2,3)],peach,None,False,room);obj('fl',[(-1.5,0,-.05),(1.5,0,-.05),(1.5,Dp,-.05),(-1.5,Dp,-.05)],[(0,1,2,3)],peach,None,False,room)
obj('sk',[(-1.5,Dp,-.06),(1.5,Dp,-.06),(1.5,Dp,.001),(-1.5,Dp,.001)],[(0,1,2,3)],peach,None,False,room)
for x in(-1.5,1.5):obj('sk',[(x,0,-.06),(x,Dp,-.06),(x,Dp,.001),(x,0,.001)],[(0,1,2,3)],peach,None,False,room)
ta,tb=mat(hx('#ff8f73'),rough=.35,coat=.2),mat(hx('#fffaf0'),rough=.35,coat=.2);TL=[];ff=rbox(3.0,3.4,.05,.01,1,[ta]);
for i in range(6):
    for j in range(8):o=rbox(.492,.517,.05,.012,2,[ta if (i+j)%2 else tb],room);TL.append((o,-1.25+.5*i,.262+.525*j,j*.075+abs(i-2.5)*.02))
# ---- niches + bouquets on his four real products
wood=mat(hx('#fffaf0'),rough=.45,coat=.2);NI=[]
for i,w in enumerate(WJ[:4]):
    a,b,c,d=w['im'];col=tuple(int(v) for v in w['bg'][4:-1].split(','));pm=mat(lin(col),rough=.7,emit=.12);h=empty('n',room);cx,cz=X(a+c/2),Z(b+d/2);pn=card(c*U,d*U,24*U,.05,pm,pm,pm,h)
    ia,ib,ic,idd=w['img'];bq=relief(w['src'],idd*U,room);NI.append((h,cx,cz,bq,X(ia+ic/2),Z(ib+idd)))
# ---- shutter slats; two of them become the shelves
NS=30;sh=H/NS;coral=mat(hx('#ff7f63'),rough=.38,coat=.3);prof=[(-1.52,0),(1.52,0)];SL=[]
def slat():
    n=9;V=[];F=[]
    for x in(-1.52,1.52):
        for k in range(n+1):a=math.pi*k/n;V.append((x,-.045*math.sin(a)**.7 if 0<k<n else 0,(k/n-.5)*sh))
    for k in range(n):F.append((k,n+1+k,n+2+k,k+1))
    return obj('sl',V,F,coral,None,True)
for i in range(NS):SL.append(slat())
bar=rbox(3.02,.12,.16,.03,3,[mat(hx('#fffaf0'),rough=.4,coat=.3)])
SF=[]
for i,zp in enumerate((WJ[0]['im'],WJ[2]['im'])):
    o=rbox(2.96,.26,.05,.016,3,[wood],room);SF.append((o,Z(zp[1]+zp[3])+.055,(19,7)[i]))
# words painted in 3D on the shutter
cr=mat(hx('#fffaf0'),rough=.3,coat=.4,emit=.12);tx=empty('tx')
def line(words,size,z,m,p,dep=.16,bev=.018):
    wd=[(GL[w]['b'][2]-GL[w]['b'][0])*size for w in words];g=.26*size;x=(sum(wd)+g*(len(words)-1))/2;O=[]
    for w,d in zip(words,wd):b=GL[w]['b'];o=text(w,size,dep,bev,m,p,thin=True);o.location=(x-d/2,0,z+((b[1]+b[3])/2-.2)*size);O.append(o);x-=d+g
    return O
line(['محلك','متى'],.42,.52,cr,tx);line(['يسكّر؟'],.60,-.40,cr,tx)
# hanging sign: closed / open
sg=empty('sg');sb=empty('sb',sg);gd=mat(hx('#1f2e17'),rough=.4,coat=.2);gm=mat(hx('#2fbf6b'),rough=.4,coat=.2);bd=card(1.35,.62,.12,.06,gd,gm,wood,sb);bd.location=(0,0,-.62)
f1=line(['مغلق'],.36,0,cr,sb,.05,.008);f2=line(['مفتوح'],.33,0,cr,sb,.05,.008)
for o in f1:o.location.y=-.045;o.location.z-=.60
for o in f2:o.rotation_euler=(math.pi/2,0,math.pi);o.location.x*=-1;o.location.y=.045;o.location.z-=.60
rp=mat(hx('#fffaf0'),rough=.6);tube([(-.5,0,-.33),(0,0,0),(.5,0,-.33)],.014,rp,sb)
ab=card(3.3,.43,.20,.08,mat(img='tx/bar.png',rough=.4,emit=.35,coat=.2),wood,wood)
# ---- side shelves
SD=[('k6',-1.13,1.7,3.35,1.3),('k13',1.13,1.7,3.35,1.35),('f4',-1.1,1.5,1.15,1.1),('k7',1.12,1.5,1.15,1.25),('k9',-1.02,2.9,0,1.15),('k12',1.05,2.8,0,1.05),('k14',-1.2,.8,0,1.5),('k16',1.2,.8,0,1.3)];SO=[]
for i,(n,x,y,z,h) in enumerate(SD):
    b=None
    if z>0:b=rbox(.52,.5,.05,.016,3,[wood],room);b.location=(x*1.10,y+.1,z-.035)
    SO.append((relief(n+'.webp',h,room),b,x,y,z,h,i))
PT=[]
for i,(n,x) in enumerate((('320',.53),('350',-.62))):
    e=empty('pt',room);card(.86,.30,.10,.05,mat(hx('#ffd24a'),rough=.35,coat=.4),wood,wood,e)
    for q in line([n,'درهم'],.165,.0,mat(hx('#1f2e17'),rough=.35,coat=.3),e,.02,.003):q.location.y=-.058
    PT.append((e,x,(5.0,5.95)[i],(5.62,6.42)[i]))
# ---- lamps + neon
gl=mat(hx('#fff2d8'),rough=.3,emit=1.2);LP=[];crd=mat(hx('#1f2e17'),rough=.5)
for x,y,l in((-1.0,2.6,.42),(1.0,2.8,.42),(.05,2.0,.25)):
    e=empty('lp',room);e.location=(x,y,H);tube([(0,0,0),(0,0,-l)],.012,crd,e);bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=20,radius=.17);[setattr(q,'smooth',True) for q in bm.faces];me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();me.materials.append(gl);link(bpy.data.objects.new('g',me),e).location=(0,0,-l-.15);LP.append((e,x,y))
ne=empty('ne',room);nm=[mat(hx('#ff2f6e'),emit=1),mat(hx('#ffd36b'),emit=1)]
def neon(words,size,z,m):line(words,size,z,m,ne,.05,.012)
neon(['مفتوح'],.45,.29,nm[0]);neon(['وانت','نايم'],.335,-.22,nm[1])
# order cards
CH=[]
for i in range(3):
    e=mat(img=f'tx/chip{i}.png',rough=.4,emit=.35,coat=.2);o=card(1.36,1.36*220/760,.10,.06,e,wood,wood);CH.append(o)
# ---- phone
from shapely.geometry import box as SB
ph=empty('ph');dk=mat(hx('#15110f'),rough=.24,coat=.6,spec=.6)
def plate(g,th,bev,m,p,y):
    cu=bpy.data.curves.new('pl','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';g=g.buffer(0)
    for r in[g.exterior,*g.interiors]:
        c=list(r.coords)[:-1];sp=cu.splines.new('POLY');sp.points.add(len(c)-1);sp.use_cyclic_u=True
        for q,(u,v) in zip(sp.points,c):q.co=(u,v,0,1)
    cu.extrude=th/2-bev;cu.bevel_depth=bev;cu.bevel_resolution=5;cu.materials.append(m);o=link(bpy.data.objects.new('pl',cu),p);o.rotation_euler=(math.pi/2,0,0);o.location=(0,y,H/2);return o
RR=lambda w,h,r:SB(-w/2+r,-h/2+r,w/2-r,h/2-r).buffer(r,quad_segs=24)
plate(RR(3.20,H+.20,.50).difference(RR(2.98,H-.02,.38)),.34,.05,dk,ph,.10);plate(RR(3.24,H+.24,.52).difference(RR(3.1,H+.10,.45)),.20,.03,mat(hx('#8d8580'),rough=.25,metal=1),ph,.12)
isl=plate(RR(.82,.22,.11),.03,.008,dk,ph,-.03);isl.location.z=H-.20
# the screen that takes over once the room is flat
sm=bpy.data.materials.new('scr');sm.use_nodes=True;nt=sm.node_tree;nt.nodes.clear();ti=nt.nodes.new('ShaderNodeTexImage');im=bpy.data.images.load(f'{D}/tx/ph2/0000.jpg');im.source='SEQUENCE';ti.image=im;ti.image_user.frame_duration=195;ti.image_user.frame_start=int(10.7*30);ti.image_user.frame_offset=-1;ti.image_user.use_auto_refresh=True;ti.extension='EXTEND'
em=nt.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=.97;tr=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');ou=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(ti.outputs[0],em.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0])
sc=obj('scr',[(-1.5,0,0),(1.5,0,0),(1.5,0,H),(-1.5,0,H)],[(0,1,2,3)],sm,[(0,0),(1,0),(1,1),(0,1)],False)
for t,v in((0,0),(10.81,0),(11.01,1)):mx.inputs[0].default_value=v;mx.inputs[0].keyframe_insert('default_value',frame=round(t*30))
# price badge
bg=empty('bg');ye=mat(hx('#ffd24a'),rough=.35,coat=.4);ng=[]
for k in range(96):a=2*math.pi*k/96;r=.80+.045*math.cos(12*a);ng.append((r*math.cos(a),r*math.sin(a)))
from shapely.geometry import Polygon
o=plate(Polygon(ng),.14,.03,ye,bg,0);o.location=(0,0,0);ink=mat(hx('#1f2e17'),rough=.35,coat=.3)
for ws,sz,z in((['موقعك'],.25,.47),(['من','300'],.36,.13),(['إلى','800'],.36,-.24),(['درهم'],.20,-.53)):
    for q in line(ws,sz,z,ink,bg,.02,.003):q.location.y=-.078
# ---- outside world
cm=mat(hx('#8ea6ff'),rough=.7,spec=.2);cy=cyc(cm,y0=-30,y1=9,h=30,r=6,w=90);cy.location=(0,0,-1.5)
FN=['v_c1','v_y3','v_k1','v_c2','v_w2','v_y1','v_c3','v_k2','v_y2','v_w1','v_leaf','v_k3'];R_=random.Random(5);BU=[]
for i in range(58):
    n=FN[i%12];h=(.34 if 'k' in n or 'leaf' in n else .5)*R_.uniform(.8,1.25);BU.append((relief(n+'.webp',h,None,.3),R_.uniform(-.95,.95),R_.uniform(1.3,5.0),R_.uniform(-7.5,-12),R_.uniform(-1.1,1.1),R_.uniform(-.4,2.2),1.10+.014*i,[R_.uniform(-7,7) for _ in range(3)],h))
FL=[]
for i in range(16):
    a=i*2.399;r=R_.uniform(2.2,3.5);n=FN[(i*5)%12];h=(.5 if 'k' in n or 'leaf' in n else .85)*R_.uniform(.75,1.25);xf,zf=r*math.cos(a),H/2+r*1.65*math.sin(a)
    if zf>H-.6 and abs(xf)<2.9:zf=H/2+(zf-H/2)*.55;xf=math.copysign(2.35+.25*(i%3),xf)
    if xf>.2 and -.4<zf<3.3:xf=2.75+.12*(i%3)
    FL.append((relief(n+'.webp',h,None,.3),xf,zf,R_.uniform(-1.2,3.2),i,h))
# comment bubbles
z_=[('#1f2e17','#fffaf0'),('#fffaf0','#e8506a'),('#ffd24a','#1f2e17'),('#ff5f6d','#ffffff'),('#2fbf6b','#ffffff')];P_=[(mat(hx(a),rough=.3,coat=.3),mat(hx(b),rough=.4)) for a,b in z_];mw=text('موقع',1,.05,.008,None,thin=True);mw.location=(0,90,0);BB=[];BP=[(-1.62,3.5),(1.6,4.35),(-1.55,1.85),(-1.6,5.0)]
for i in range(4):
    q=(1.12,1.2,1.05,1.0,.95,1.05)[i];m,tm=P_[i%5];b=rbox(1.48*q,.28,.72*q,.13,6,[m]);cu=mw.data.copy();cu.materials.clear();cu.materials.append(tm);k=1.02*q/mw['w'];h=link(bpy.data.objects.new('t',cu),b);h.rotation_euler=(math.pi/2,0,0);h.scale=(k,k,1);h.location=(0,-.145,0)
    tl=obj('tail',[(.36*q,-.1,-.3*q),(.62*q,-.1,-.3*q),(.60*q,-.1,-.52*q),(.36*q,.1,-.3*q),(.62*q,.1,-.3*q),(.60*q,.1,-.52*q)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],m,None,False,b);BB.append((b,BP[i][0],BP[i][1],-1.0-.35*(i%4),i,q))
# ---- light
c=cam(34)
kl=area((-3.5,-8,9),(0,0,3),4,900,(1,.97,.93));rl=area((6,-5,3),(0,0,3),4,320,(1,.8,.72));world((1,.96,.93),(1,.82,.76),.7)
il=area((0,1.6,H-.25),(0,2.2,0),2.4,105,(1,.95,.88));il.parent=room;fl=area((0,-1.0,5.2),(0,4.2,2.6),1.6,70,(1,.95,.9))
nl=area((0,1.9,4.6),(0,4.2,2.6),1.4,0,(1,.25,.5));nl.parent=room;bl=area((0,-1.6,1.2),(0,4,3),2,0,(.30,.42,1))
T0=6.75;T1=10.35
hk(il.data,'energy',[(0,0),(1.0,0),(1.5,105),(T0,105),(T0+.07,3),(9.4,3),(10.0,16),(T1,16),(T1+.25,70),(10.68,60),(10.8,0)]);hk(fl.data,'energy',[(0,0),(1.2,0),(1.8,70),(T0,70),(T0+.07,0),(T1,0)]);hk(nl.data,'energy',[(0,0),(T0+.40,0),(T0+.43,12),(T0+.47,2),(T0+.55,15),(9.4,15),(10.0,26),(T1+.1,26),(T1+.4,0)]);hk(bl.data,'energy',[(0,0),(T0,0),(T0+.1,48),(9.4,48),(10.0,75),(T1,75),(T1+.3,0)])
def ek(m,K):
    i=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for t,v in K:i.default_value=v;i.keyframe_insert('default_value',frame=t*30)
for m,dl in((nm[0],.40),(nm[1],.55)):ek(m,[(0,.05),(T0+dl,.05),(T0+dl+.03,3.2),(T0+dl+.07,.3),(T0+dl+.13,3.4),(T1+.1,3.4),(T1+.4,.3)])
ek(gl,[(0,1.0),(T0,1.0),(T0+.07,.06),(T0+.3,.35),(T1,.35),(T1+.5,1)]);ek(wl,[(0,.1),(T0,.1),(T0+.07,.0),(T1,.0),(T1+.6,.1)])
for i in NI:
    m=i[0].children[0].data.materials[0];ek(m,[(0,.12),(T0,.12),(T0+.07,.01),(T1,.01),(T1+.6,.12)])
for me in RC.values():ek(me.materials[0],[(0,.16),(T0,.16),(T0+.07,.04),(T1,.04),(T1+.6,.16)])
wbg=s.world.node_tree
for n in wbg.nodes:
    if n.type=='BACKGROUND':
        v0=n.inputs[1].default_value
        for t,v in((0,v0),(T0,v0),(T0+.1,v0*.06),(T1,v0*.06),(T1+.4,v0)):n.inputs[1].default_value=v;n.inputs[1].keyframe_insert('default_value',frame=t*30)
hk(kl.data,'energy',[(0,900),(T0,900),(T0+.1,30),(T1,30),(T1+.4,900)]);hk(rl.data,'energy',[(0,320),(T0,320),(T0+.1,20),(9.4,20),(9.9,330),(T1,330),(T1+.4,320)])
C0=(0,-4.75,3.12)
OUT=(0,0,-60)
def f(t):
    R=[]
    # camera: one path from the closed door to the phone reveal
    K=[(0,(0,-4.78,3.12),(0,4.2,3.12)),(.95,(0,-4.45,3.12),(0,4.2,3.12)),(2.5,(0,-1.7,3.25),(0,4.2,3.2)),(4.2,(.12,-.45,3.95),(0,4.2,3.92)),(5.1,(.62,1.05,4.0),(.70,4.2,4.08)),(6.15,(-.62,1.05,4.0),(-.70,4.2,4.08)),(7.1,(0,-2.15,3.75),(0,4.2,3.75)),(9.25,(0,-2.45,3.6),(0,4.2,3.6)),(10.2,(-1.4,-8.3,3.8),(0,0,3.4)),(10.95,(1.4,-9.6,3.95),(0,0,4.1)),(12.4,(-1.6,-10.5,4.3),(0,0,4.32)),(14.2,(1.6,-10.3,4.1),(0,0,4.32)),(15.9,(-1.3,-10.4,4.2),(0,0,4.3)),(17.4,(.5,-9.9,4.1),(0,0,4.2))]
    for a,b in zip(K,K[1:]):
        if t<=b[0]:break
    u=seg(t,a[0],b[0]);u=io2(u);L=mix(a[1],b[1],u);T=mix(a[2],b[2],u);shk=.035*math.sin(t*88)*sum(math.exp(-(t-q)*10) for q in(.18,1.02,T0,10.95) if t>q);look(c,(L[0],L[1],L[2]+shk),T);R.append(c)
    # shutter
    up=seg(t,.98,1.62);rise=(up**2.2)*(H+.5)+.05*math.sin(t*70)*math.exp(-max(0,t-.92)*14)*(t>.92);rat=.02*math.sin(t*60)*math.exp(-t*7)
    ff.location=(0,-1.71,-.03) if 1.0<t<3.4 else OUT;R.append(ff)
    for i,o in enumerate(SL):
        z=(i+.5)*sh+rise+rat;o.location=(0,.10,z) if z<H+.1 else OUT;R.append(o)
    bar.location=(0,.06,.08+rise) if rise<H else OUT;tx.location=(-.10,-.02,3.50+rise) if rise<H-1 else OUT;tx.rotation_euler=(0,0,0);pop=mix(1.12,1,eo(cl(t/.3)));tx.scale=(pop,)*3;ph.location=OUT if t<4.9 else (0,0,0);R+=[bar,tx,ph]
    # sign: rides up with the shutter, comes back on the phone and flips to open
    if t<2:sg.location=(-.06,-.12,2.36+rise) if rise<5 else OUT;sb.rotation_euler=(0,.16*math.sin(t*5.2)*math.exp(-t*.5)+.02*rise,0);sg.scale=(1,)*3
    else:
        k=el(cl((t-11.55)/.9),1,.42) if t>11.55 else 0;e=i3(seg(t,12.55,12.8));sg.scale=(max(.001,1.12*k*(1-e)),)*3;sg.location=(0,-.30,H-.30) if t>11.55 and e<1 else OUT;v=1+2*(1-eo(cl((t-11.55)/.8)));sb.rotation_euler=(.03*math.sin(t*3),.12*math.sin((t-11.3)*5)*math.exp(-(t-11.3)*1.1) if t>11.3 else 0,math.pi*v+.18*0)
    if t>=2:sg.location=OUT
    k=el(cl((t-11.0)/.8),1,.45) if t>11.0 else 0;ab.location=(0,-.22,H-.34+.35*(1-eo(cl((t-11.0)/.35)))) if t>11.0 else OUT;ab.scale=(max(.001,k),)*3;ab.rotation_euler=((1-min(1,k))*1.2,0,.02*math.sin(t*2));R.append(ab);R+=[sg,sb]
    for o in f1:o.scale=(1,)*3 if t<2 else (.001,)*3;R.append(o)
    fz=io3(seg(t,10.57,10.95));room.scale=(1,mix(1,.004,fz),1);room.location=(0,.02,0) if t<11.07 else (0,.02,-80);R.append(room)
    gone=i3(seg(t,10.33,10.6))   # things that are not on the page tuck away before it flattens
    for o,x,y,d in TL:v=seg(t,1.25+d,1.75+d);o.location=(x,y,-.025+.35*math.sin(math.pi*v));o.rotation_euler=(math.pi*io2(v)*1.0,0,0);o.scale=(1,)*3;R.append(o)
    for o,z,i0 in SF:
        v=io3(seg(t,1.22,1.95+.12*(i0<10)));o.location=mix((0,.1,(i0+.5)*sh+1.6*v*(1-v)*2),(0,Dp-.13,z),v);o.rotation_euler=((1-v)*math.pi*1.5,0,0);o.scale=(max(.001,1-gone),1,1) if t>1.2 else (.001,)*3;R.append(o)
    for i,(h,cx,cz,b,bx,bz) in enumerate(NI):
        a=1.8+.12*i;k=el(cl((t-a)/.6),1,.5) if t>a else 0;h.location=(cx,Dp-.03,cz);h.scale=(max(.001,k),1,max(.001,k));R.append(h)
        a+=.22;v=seg(t,a,a+.5);bo_=.10*math.exp(-(t-a-.5)*7)*abs(math.sin((t-a-.5)*13)) if t>a+.5 else 0;p=mix(((-1)**i*.5,-.6,6.6),(bx,Dp-.17,bz),io2(v));p=(p[0],p[1],p[2]+.9*math.sin(math.pi*v)*(1-v)+bo_);rz=(1-eo(v))*5;sc_=1 if t>a else .001
        # night: an order takes the bouquet off the shelf, a fresh one grows back
        n=T0+.85+.45*i;w=seg(t,n,n+.6) if i<3 else 0;g0=9.36+.08*i
        if w>0:
            if t<g0:q=w*w;p=(bx+math.copysign(1.5,bx)*q,mix(Dp-.2,-1.6,q),bz-.35*q);rz=w*3;sc_=1 if w<1 else .001
            else:sc_=max(.001,el(cl((t-g0)/.6),1,.45));p=(bx,Dp-.17,bz);rz=0
        b.location=p;b.rotation_euler=(0,0,rz+.03*math.sin(t*2+i)*(1-fz));H0=179.39*U;b.scale=(H0*sc_,)*3;R.append(b)
    for o,b,x,y,z,h,i in SO:
        a=1.75+.10*i;k=(el(cl((t-a)/.6),1,.45) if t>a else 0)*(1-gone);o.scale=(max(.001,h*k),)*3;sl=1.5*io3(seg(t,4.15,4.7))*(1-io3(seg(t,6.78,7.0)))*(1 if y<2 else 0)*(1 if x>0 else -1);o.location=(x*1.0+sl,y-.05,z+.7*math.sin(math.pi*seg(t,a,a+.35)));o.rotation_euler=(0,0,(1-eo(cl((t-a)/.6)))*3-.25*(1 if x>0 else -1));R.append(o)
        if b:b.scale=(max(.001,k),1,1);b.location=(x*1.10+sl,y+.1,z-.035);R.append(b)
    for i,(e,x,a,z) in enumerate(PT):
        k=el(cl((t-a)/.6),1,.42) if t>a else 0;q=i3(seg(t,z,z+.25));e.location=(x+.02*math.sin(t*3),mix(Dp-.1,2.85,eo(cl((t-a)/.35))),mix(3.28,3.63,eo(cl((t-a)/.35)))) if t>a and q<1 else OUT;e.scale=(max(.001,.88*k*(1-q)),)*3;e.rotation_euler=(.10*math.sin(t*4),.05*math.sin(t*5),(1-eo(cl((t-a)/.55)))*6.283-.12+q*3);R.append(e)
    for i,(e,x,y) in enumerate(LP):
        a=1.6+.1*i;k=eo(cl((t-a)/.6));e.location=(x,y,H+2.2*(1-k));e.scale=(max(.001,1-gone),)*3;e.rotation_euler=(.22*math.sin((t-a)*4.4)*math.exp(-max(0,t-a)*.9)+.02*math.sin(t*1.6+i),.12*math.sin((t-a)*3.8+i)*math.exp(-max(0,t-a)*.9),0);R.append(e)
    k=eo(seg(t,T0+.1,T0+.42));ne.location=(0,1.25,mix(7.4,4.42,k));nk=1-i3(seg(t,10.37,10.63));ne.scale=(max(.001,nk),)*3;ne.rotation_euler=(.05*math.sin((t-T0)*5)*math.exp(-max(0,t-T0)*1.2),0,0);R.append(ne)
    for i,o in enumerate(CH):
        a=T0+1.0+.45*i;k=el(cl((t-a)/.55),1,.45) if t>a else 0;e=i3(seg(t,9.2+.05*i,9.45+.05*i));o.scale=(max(.001,k*1.06*(1-e)),)*3;o.location=((.05,-.05,.03)[i],1.0,3.40-.44*i+.25*(1-eo(cl((t-a)/.6)))) if t>a and e<1 else OUT;o.rotation_euler=(.03*math.sin(t*2+i),0,(.05 if i%2 else -.05)+(1-min(1,k))*.9);R.append(o)
    sc.location=(0,-.012,0);R.append(sc)
    for o,x,z,vy,vx,vz,a,w,h in BU:
        u=t-a;o.location=(x+vx*u,1.4+vy*u,z+vz*u-2.2*u*u) if 0<u<1.3 else OUT;o.rotation_euler=(w[0]*u*.5,w[1]*u*.5,w[2]*u);g=h*min(1,.3+u*4)*cl((1.4+vy*u-L[1]-.9)/.9) if u>0 else .001;o.scale=(max(.001,g),)*3;R.append(o)
    for o,x,z,y,i,h in FL:
        k=eo(cl((t-10.5-.012*i)/.9));o.location=(x*mix(.25,1,k)+.06*math.sin(t*1.3+i),y,H/2+(z-H/2)*mix(.25,1,k)+.12*math.sin(t*1.1+i*1.7)) if t>10.45 else OUT;o.rotation_euler=(.25*math.sin(t*.9+i),.35*t*(1 if i%2 else -1)*.8+(1-k)*4,.4*math.sin(t*.7+i*2));o.scale=(h*max(.001,k),)*3;R.append(o)
    k=el(cl((t-11.9)/.8),1,.42) if t>11.9 else 0;e=io2(seg(t,14.3,14.7));bg.scale=(max(.001,mix(1.5,1.18,e)*k*(1+.07*math.sin(math.pi*seg(t,16.55,16.9)))),)*3;bg.location=mix((1.0,-.60,2.45),(1.28,-.60,1.42),e) if t>11.9 else OUT;bg.rotation_euler=(.08,(1-min(1,k))*2.5-.05+.03*math.sin(t*2.6),-.04+.05*math.sin(t*1.9));R.append(bg)
    for b,x,z,y,i,q in BB:
        a=14.75+.32*i;v=eo(cl((t-a)/.9));b.location=(mix(0,x,v),mix(-.1,y,v),mix(H/2,z,v)+.10*math.sin(t*2.3+i)) if t>a else OUT;b.scale=(max(.001,mix(.1,1,bo(cl((t-a)/.6),1.4))),)*3;b.rotation_euler=(.12*math.sin(t*1.3+i),.10*math.sin(t+i*2),(1-v)*2.5*(-1)**i+.20*math.sin(t*2.1+i));R.append(b)
    return R
import inspect
bake(f,FR);run('W')
