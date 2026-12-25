# «اطلب موقعك» - city of websites, one continuous shot. Blender/Cycles.
import bpy,bmesh,math,json,os,sys,time,random
import numpy as np
from mathutils import Vector,Matrix,Euler,Quaternion
D=os.path.dirname(os.path.abspath(__file__));GL=json.load(open(f'{D}/glyphs.json'));META=json.load(open(f'{D}/meta.json'));T=f'{D}/t'
N=480;FPS=30;PW,PH=3.9,8.48;BASE=1.2;SX=6.6;SY=11.5
S2L=lambda v:v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4
lin=lambda c:tuple(S2L(v/255) for v in c)
hx=lambda h:lin(tuple(int(h[i:i+2],16) for i in(1,3,5)))
cl=lambda x,a=0.,b=1.:a if x<a else b if x>b else x
io=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
E={'l':lambda x:x,'io':io,'s':lambda x:x*x*(3-2*x),'o':lambda x:1-(1-x)**3,'ex':lambda x:1. if x>=1 else 1-2**(-10*x),'i':lambda x:x**3,'i2':lambda x:x*x,'b':lambda x:1+2.2*(x-1)**3+1.2*(x-1)**2}
seg=lambda f,a,b,e='io':E[e](cl((f-a)/(b-a)))
mix=lambda a,b,k:a+(b-a)*k
def kf(f,K):
    if f<=K[0][0]:return K[0][1]
    for a,b in zip(K,K[1:]):
        if f<b[0]:
            k=E[b[2] if len(b)>2 else 'io']((f-a[0])/(b[0]-a[0]));return mix(a[1],b[1],k) if not isinstance(a[1],tuple) else tuple(mix(p,q,k) for p,q in zip(a[1],b[1]))
    return K[-1][1]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def link(o,p=None):
    sc.collection.objects.link(o)
    if p:o.parent=p
    return o
def empty(n,p=None):return link(bpy.data.objects.new(n,None),p)
def img(p):
    i=bpy.data.images.load(p,check_existing=True);return i
def nodes(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;return m,nt,nt.nodes['Principled BSDF']
def solid(name,c,rough=.35,metal=0,coat=0,emit=0,spec=.5):
    m,nt,b=nodes(name);I=b.inputs;I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.05;I['Specular IOR Level'].default_value=spec
    if emit:I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=emit
    return m
PAGE_E,PAGE_D=.74,.38
def tex(name,path,alpha=False,rough=.3,coat=.15,e=PAGE_E,d=PAGE_D,seq=None):
    """picture material: mostly self-lit, so the page keeps its real colours"""
    m,nt,b=nodes(name);t=nt.nodes.new('ShaderNodeTexImage');t.image=img(path);t.extension='EXTEND';I=b.inputs
    mu=nt.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=(d,d,d,1);nt.links.new(t.outputs['Color'],mu.inputs[6]);nt.links.new(mu.outputs[2],I['Base Color'])
    nt.links.new(t.outputs['Color'],I['Emission Color']);I['Emission Strength'].default_value=e;I['Roughness'].default_value=rough;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Specular IOR Level'].default_value=.25
    if alpha:nt.links.new(t.outputs['Alpha'],I['Alpha'])
    return m
def bake(o,fn,a=0,b=N,step=1,extra=()):
    """fn(f)->loc,rot,scale ; linear keys"""
    fr=sorted(set([a+i*step for i in range(int((b-a)/step)+1)]+list(extra)));act=bpy.data.actions.new(o.name);o.rotation_mode='XYZ'
    V=[];
    for f in fr:
        l,r,s=fn(f);s=(s,s,s) if not isinstance(s,tuple) else s;V.append((*l,*r,*s))
    V=np.array(V,float);o.animation_data_create();o.animation_data.action=act
    for g,(dp,off) in enumerate((('location',0),('rotation_euler',3),('scale',6))):
        for k in range(3):
            v=V[:,off+k]
            if np.ptp(v)<1e-6:
                getattr(o,dp)[k]=v[0];continue
            c=act.fcurve_ensure_for_datablock(o,dp,index=k);c.keyframe_points.add(len(fr));c.keyframe_points.foreach_set('co',np.c_[fr,v].ravel());c.keyframe_points.foreach_set('interpolation',[1]*len(fr));c.update()
def keyval(idb,sock,path,vals):
    pass
# ---------- meshes
def rr(w,h,r,n=10):
    P=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1):
            a=math.radians(a0+k*90/n);P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    return P
def slab(name,w,h,r,th,mats,uv=lambda x,z:(0,0),bev=.02,p=None,n=10,seg_=3):
    """rounded slab standing up; front at y=0 facing -Y, body behind it. mats=[front,side,back]"""
    bm=bmesh.new();L=bm.loops.layers.uv.new('UVMap');rings=[]
    prof=[(bev*(1-math.cos(math.radians(90*k/seg_))) ,bev*(1-math.sin(math.radians(90*k/seg_)))) for k in range(seg_+1)] # depth,inset
    R=[(d,i) for d,i in prof]+[(th-d,i) for d,i in prof[::-1]]
    for d,i in R:rings.append([bm.verts.new((x,d,z)) for x,z in rr(w-2*i,h-2*i,max(r-i,.004),n)])
    k=len(rings[0])
    f=bm.faces.new(rings[0]);f.material_index=0
    for l in f.loops:l[L].uv=uv(l.vert.co.x,l.vert.co.z)
    f=bm.faces.new(rings[-1][::-1]);f.material_index=2 if len(mats)>2 else 1
    for l in f.loops:l[L].uv=uv(-l.vert.co.x,l.vert.co.z)
    for a,b in zip(rings,rings[1:]):
        for i in range(k):
            q=bm.faces.new((a[i],b[i],b[(i+1)%k],a[(i+1)%k]));q.material_index=1;q.smooth=True
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    for m in mats:me.materials.append(m)
    return link(bpy.data.objects.new(name,me),p)
def plane(name,w,h,m,p=None):
    me=bpy.data.meshes.new(name);me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);u=me.uv_layers.new(name='UVMap')
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[i].uv=c
    me.materials.append(m);return link(bpy.data.objects.new(name,me),p)
def poly(key,size,box):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    g=GL[key];x0,y0,x1,y1=g['b'];cx,cy=(x0+x1)/2,(y0+y1)/2;U=[]
    for G in g['c']:
        A=None
        for S in G:
            P=[]
            for s in S:
                q=s[1:];n=1 if s[0]=='L' else 12
                for k in range(n):
                    t=k/n;u=1-t;P.append(q[0] if s[0]=='L' else (tuple(u*u*q[0][i]+2*u*t*q[1][i]+t*t*q[2][i] for i in(0,1)) if s[0]=='Q' else tuple(u**3*q[0][i]+3*u*u*t*q[1][i]+3*u*t*t*q[2][i]+t**3*q[3][i] for i in(0,1))))
            P.append(S[-1][-1])
            if len(P)<3:continue
            p=Polygon([((x-cx)*size,(y-cy)*size) for x,y in P]).buffer(0);A=p if A is None else A.symmetric_difference(p)
        U.append(A.buffer(size*.0005))
    return unary_union(U)
def text(key,width,depth,bev,m,p,x=0,z=0,y=0,back=False):
    b=GL[key]['b'];size=width/(b[2]-b[0]);A=poly(key,size,b);r=.012*size;A=A.buffer(-r,quad_segs=6).buffer(r+r*.6,quad_segs=6).buffer(-r*.6-bev,quad_segs=8).simplify(size*.0006)
    cu=bpy.data.curves.new(key,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    for g in(A.geoms if hasattr(A,'geoms') else[A]):
        for ring in[g.exterior,*g.interiors]:
            c=list(ring.coords)[:-1];sp=cu.splines.new('POLY');sp.points.add(len(c)-1);sp.use_cyclic_u=True;sp.use_smooth=True
            sp.points.foreach_set('co',np.array([(u,v,0,1) for u,v in c],'f').ravel())
    cu.extrude=max(depth/2-bev,.001);cu.bevel_depth=bev;cu.bevel_resolution=3;cu.materials.append(m)
    o=link(bpy.data.objects.new(key,cu),p);o.location=(x,y,z);o.rotation_euler=(math.pi/2,0,math.pi if back else 0);return o,(b[3]-b[1])*size
def cyl(r,h,m,p,z=0,seg_=40,r2=None,y=0,bev=0):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg_,radius1=r if r2 is None else r2,radius2=r,depth=h)
    for f in bm.faces:f.smooth=len(f.verts)==4
    me=bpy.data.meshes.new('cyl');bm.to_mesh(me);bm.free();me.materials.append(m);o=link(bpy.data.objects.new('cyl',me),p);o.location=(0,y,z);return o
# ---------- the sign
RED=solid('red',hx('#E4200E'),rough=.24,coat=.55,emit=.0001);CREAM=solid('cream',hx('#FFF3DF'),rough=.28,coat=.4,emit=.22);GOLD=solid('gold',(.86,.55,.20),rough=.16,metal=1)
SW,SH,SZ=2.7,1.95,1.45 # plate size, plate centre height
def sign(name):
    r=empty(name);pl=slab('plate',SW,SH,.2,.17,[RED,RED],bev=.035,p=r,n=14,seg_=5);pl.location=(0,-.085,SZ)
    fr=slab('gold',SW+.1,SH+.1,.25,.09,[GOLD,GOLD],bev=.03,p=r,n=14,seg_=4);fr.location=(0,-.045,SZ)
    for s,y in((1,-.09),(-1,.09)):      # inset cream line, both faces
        o=rr(SW-.2,SH-.2,.13,12);i=rr(SW-.25,SH-.25,.105,12);k=len(o);me=bpy.data.meshes.new('line');me.from_pydata([(x,y,z+SZ) for x,z in o+i],[],[(a,(a+1)%k,k+(a+1)%k,k+a) for a in range(k)]);me.materials.append(CREAM);link(bpy.data.objects.new('line',me),r)
    W_=os.environ.get('WORD','1');ws={'1':(1.0,2.24),'2':(.86,2.2),'3':(1.35,1.95)}[W_];text(f'w{W_}a',ws[0],.07,.012,CREAM,r,z=SZ+.57,y=-.1);text(f'w{W_}b',ws[1],.11,.02,CREAM,r,z=SZ-(.17 if W_=='1' else .2),y=-.11)
    text('e1',2.18,.07,.012,CREAM,r,z=SZ+.60,y=.1,back=True);text('e2',2.24,.07,.012,CREAM,r,z=SZ+.13,y=.1,back=True)
    Y=solid('yel',hx('#FFC93C'),rough=.25,coat=.5,emit=.3) if 'yel' not in bpy.data.materials else bpy.data.materials['yel']
    # من 300 درهم, right to left on the back face (its +x is the viewer's left)
    z=SZ-.36;text('mn',.36,.06,.01,CREAM,r,x=-.86,z=z-.03,y=.1,back=True);text('300',.98,.09,.016,Y,r,x=-.1,z=z,y=.11,back=True);text('dh',.56,.06,.01,CREAM,r,x=.76,z=z-.03,y=.1,back=True)
    text('fs',.86,.03,.004,CREAM,r,z=SZ-.75,y=.095,back=True)
    cyl(.055,SZ-SH/2+.12,GOLD,r,z=(SZ-SH/2+.02)/2);cyl(.055,.5,GOLD,r,z=-.25,r2=.004)
    for s in(-1,1):
        for zz in(SZ+SH/2-.0,):
            pass
    return r
# ---------- plots
MACS={'shahda':3.0,'miqat':3.0,'hadaya':3.0};LID={} # sites shown on a MacBook, and how high its plinth of floor tiles is
MAIN=['dar-al-oud','shahda','qahwa-house','khatwa','miqat','milaqa','hadaya','salsal']
BACK=[['batla','tibr','sadu-home','glow-lab','noor-atelier'],['waraq','volt','shahda','maison-alya','orvante'],['umami','dar-al-oud','jamra','qahwa-house','wahaj']]
HIT=[8,84,146,208,228,247,265,282];LEAP=[None,71,133,196,218,238,257,275]
WORLD=['#2B140C','#F2A01E','#EBD5B4','#2C2A6B','#A9CBE3','#F590AC','#0E4636','#A9C08F'];NIGHT='#0B4A52'
PX=[i*SX for i in range(8)];CITY=290;END=375;CUT=362
C=lambda s:META['C'][s]
def page_uv(x,z):return(x/PW+.5,z/PH+.5)
TI=solid('titan',(.60,.575,.54),rough=.27,metal=1);TI2=solid('antenna',(.36,.34,.32),rough=.5,metal=.4);BLK=solid('glass',(.004,.004,.005),rough=.06,coat=1.);LENS=solid('lens',(.006,.010,.030),rough=.05,coat=1.);BACKG=solid('backg',(.50,.48,.45),rough=.45,coat=.2)
PL=[]
PM={}
def phone(par,scr):
    """iPhone Pro: titanium frame, black glass, Dynamic Island, buttons. Screen surface sits at y=0"""
    cz=BASE+PH/2
    if not PM:
        w,h=PW+.25,PH+.25;P=[]
        o=slab('frame',w,h,.70,.50,[TI,TI,BACKG],bev=.10,n=20,seg_=6);P.append((o,(0,.022,cz)))
        o=slab('bezel',w-.09,h-.09,.655,.05,[BLK,BLK],bev=.018,n=20);P.append((o,(0,.003,cz)))
        o=slab('island',1.24,.365,.18,.02,[BLK,BLK],bev=.004,n=14);P.append((o,(0,-.004,BASE+PH-.295)))
        o=cyl(.082,.006,LENS,None);o.rotation_euler=(math.pi/2,0,0);P.append((o,(.42,-.006,BASE+PH-.295)))
        for sx,z,l in((1,1.75,1.02),(-1,2.62,.36),(-1,1.86,.62),(-1,1.02,.62)):
            o=slab('btn_',.15,l,.07,.10,[TI,TI],bev=.02,n=6);o.rotation_euler=(0,0,0);P.append((o,(sx*(w/2-.045),.225,cz+z)))
        o=slab('camctl',.10,.95,.045,.11,[TI2,TI2],bev=.02,n=6);P.append((o,(w/2-.045,.22,cz-1.25)))
        for sz in(-1,1):
            o=slab('ant',w+.002,.042,.004,.36,[TI2,TI2],bev=.002,n=2);P.append((o,(0,.09,cz+sz*(h/2-1.0))))
        for o,l in P:o.location=l;o.parent=par
        PM['p']=P
    else:
        for o,l in PM['p']:
            q=o.copy();sc.collection.objects.link(q);q.parent=par;q.location=l;q.rotation_euler=o.rotation_euler
    pts=rr(PW,PH,.56,20);me=bpy.data.meshes.new('screen');me.from_pydata([(x,0,z) for x,z in pts],[],[tuple(range(len(pts)))]);u=me.uv_layers.new(name='UVMap')
    for i,l in enumerate(me.loops):v=me.vertices[l.vertex_index].co;u.data[i].uv=(v.x/PW+.5,v.z/PH+.5)
    me.materials.append(scr);g=link(bpy.data.objects.new('screen',me),par);g.location=(0,0,cz)
def tower(s,flat):
    """root at ground level; the phone's screen at y=0"""
    r=empty('tw_'+s);phone(r,tex('pg_'+s,f'{T}/{s}.png' if flat else f'{T}/{s}_base.png',rough=.18,coat=.28));return r
def rise(f,t0,d=9,deep=11.6):
    """tower comes out of the floor and overshoots a little"""
    if f<t0:return -deep
    x=(f-t0)/d;return -deep*(1-E['ex'](cl(x)))+.55*math.exp(-max(x-.35,0)*2.2)*math.sin(max(x-.35,0)*5.2)*(1 if x>.35 else 0)
# ---------- MacBook Pro: aluminium body, real keyboard, thin black bezel, notch
MM=json.load(open(f'{D}/metam.json'));AL=solid('alu',(.62,.63,.645),rough=.30,metal=1);WELL=solid('well',(.004,.004,.005),rough=.55);PADM=solid('pad',(.55,.56,.575),rough=.36,metal=1);KEYM=tex('keys',f'{T}/m_keys.png',rough=.42,coat=0,e=.35,d=.75);RUB=solid('rubber',(.01,.01,.012),rough=.6)
MW,MD,MT=6.10,4.32,.21;SWm=5.86;SHm=SWm*.625;KM={}
def flat(o):o.rotation_euler=(-math.pi/2,0,0);return o   # slab front (-Y) turned up to +Z
def keys():
    K=MM['K'];w=5.06;k=w/K['W'];bm=bmesh.new();L=bm.loops.layers.uv.new('UVMap')
    for x,y,a,b in K['K']:
        cx,cy=(x+a/2)*k-w/2+.012,-(y+b/2)*k+K['H']*k/2;P=rr(a*k,b*k,.045,4);P2=rr(a*k-.012,b*k-.012,.04,4);n=len(P);top=[bm.verts.new((cx+u,cy+v,.030)) for u,v in P2];mid=[bm.verts.new((cx+u,cy+v,.022)) for u,v in P];bot=[bm.verts.new((cx+u,cy+v,-.02)) for u,v in P]
        F=[bm.faces.new(top)]+[bm.faces.new((p[(i+1)%n],q[(i+1)%n],q[i],p[i])) for p,q in((mid,top),(bot,mid)) for i in range(n)]
        for f in F:
            for l in f.loops:l[L].uv=((l.vert.co.x+w/2)/w,(l.vert.co.y/(K['H']*k)+.5))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('keys');bm.to_mesh(me);bm.free();me.materials.append(KEYM);return link(bpy.data.objects.new('keys',me))
def mac(par,scr,y1,z0,ang):
    """hinge at y=y1, stands on z0. Returns the lid empty: its local x,z are the screen plane, front is -Y"""
    b=empty('mbase',par);b.location=(0,y1,z0);lid=empty('mlid',b);lid.location=(0,-.05,MT+.035)
    if not KM:
        A=[];o=flat(slab('mbody',MW,MD,.30,MT,[AL,AL],bev=.055,n=18,seg_=6));A.append((o,(0,-MD/2,MT+.03)))
        o=flat(slab('mwell',5.16,2.20,.09,.03,[WELL,WELL],bev=.004,n=8));A.append((o,(0,-1.42,MT+.0325)))
        o=keys();A.append((o,(0,-1.42,MT+.034)))
        o=flat(slab('mpad',2.62,1.52,.10,.03,[PADM,WELL],bev=.004,n=8));A.append((o,(0,-3.42,MT+.033)))
        o=flat(slab('mpadr',2.645,1.545,.11,.03,[WELL,WELL],bev=.004,n=8));A.append((o,(0,-3.42,MT+.0315)))
        o=slab('mnotch',.95,.05,.02,.05,[WELL,WELL],bev=.004,n=6);A.append((o,(0,-MD-.004,MT+.02)))
        o=cyl(.075,MW-1.1,RUB,None);o.rotation_euler=(0,math.pi/2,0);A.append((o,(0,-.03,MT+.03)))
        B=[];h=SHm+.20;o=slab('mlidb',MW,h,.26,.10,[AL,AL],bev=.03,n=18,seg_=5);B.append((o,(0,.012,h/2)));o=slab('mbez',MW-.05,h-.05,.235,.03,[BLK,BLK],bev=.006,n=18);B.append((o,(0,.002,h/2)))
        o=slab('mcam',.72,.13,.05,.012,[WELL,WELL],bev=.003,n=8);B.append((o,(0,-.006,.115+SHm-.05)));o=cyl(.018,.004,LENS,None);o.rotation_euler=(math.pi/2,0,0);B.append((o,(0,-.0075,.115+SHm-.055)))
        for L_,p in((A,b),(B,lid)):
            for o,l in L_:o.location=l;o.parent=p
        KM['a'],KM['b']=A,B
    else:
        for L_,p in((KM['a'],b),(KM['b'],lid)):
            for o,l in L_:q=o.copy();sc.collection.objects.link(q);q.parent=p;q.location=l;q.rotation_euler=o.rotation_euler
    pts=rr(SWm,SHm,.12,12);me=bpy.data.meshes.new('mscreen');me.from_pydata([(x,0,z) for x,z in pts],[],[tuple(range(len(pts)))]);u=me.uv_layers.new(name='UVMap')
    for i,l in enumerate(me.loops):v=me.vertices[l.vertex_index].co;u.data[i].uv=(v.x/SWm+.5,v.z/SHm+.5)
    me.materials.append(scr);g=link(bpy.data.objects.new('mscreen',me),lid);g.location=(0,-.001,.115+SHm/2);lid.rotation_euler=(-math.radians(ang-90),0,0);return lid
def mcss(r):k=SWm/1440;return((r[0]+r[2]/2)*k-SWm/2,.115+SHm-(r[1]+r[3]/2)*k,r[2]*k,r[3]*k)
TW=[]
for i,s in enumerate(MAIN):
    if s in MACS:
        r=empty('tw_'+s);p0=MACS[s];b_=mac(r,tex('mpg_'+s,f'{T}/m_{s}_base.png',rough=.18,coat=.28),3.35 if s=='shahda' else 2.35,p0,112);LID[s]=b_
        if s=='shahda':
            q=empty('duo',r);mq=tex('pg_duo',f'{T}/shahda.png',rough=.12,coat=.03);mq.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.04;phone(q,mq);q.scale=(.50,)*3;DUO=q
    else:r=tower(s,False)
    TW.append(r)
    if i==0:bake(r,lambda f:((0,0,0),(0,0,0),1),0,N,N)
    else:bake(r,lambda f,i=i:((PX[i],0,rise(f,HIT[i]-3,9 if i<3 else 6)-(14*seg(f,139,151) if i==1 else 0)),(0,0,0),1),max(0,HIT[i]-6),HIT[i]+(74 if i==1 else 30))
CX=5.55*SX # centre column of the city view
SIGNS=[]
def css(r):return((r[0]+r[2]/2)/100-PW/2,BASE+PH-(r[1]+r[3]/2)/100,r[2]/100,r[3]/100)
def el(s,n,par,thick=0,col=None,rad=None,seqs=None,lift=.012):
    """a real piece of the page as its own object; origin at its centre"""
    x,z,w,h=css(META['L'][s][n]);m=tex(f'{s}_{n}',f'{T}/{s}_{n}.png',alpha=True,rough=.35,coat=.0,e=.82,d=.28)
    if thick:
        bx,bz,bw,bh=css(META['B'][s][n]);m2=tex(f'{s}_{n}_f',f'{T}/{s}_{n}_f.png',rough=.25,coat=.3);a=solid(f'{s}_{n}_s',tuple(v*.8 for v in hx(col)),rough=.25,coat=.6,emit=.25)
        o=slab(n,bw,bh,min(rad or bh/2,bh/2-.002),thick,[m2,a],uv=lambda u,v:((u+bx-x)/w+.5,(v+bz-z)/h+.5),bev=min(.03,thick*.3),p=par,n=12);o['home']=(bx,-thick-.0,bz)
    else:o=plane(n,w,h,m,par);o['home']=(x,-lift,z)
    o['wh']=(w,h);return o
def elm(s,n,thick=0,rad=None,lift=.012):
    x,z,w,h=mcss(MM['L'][s][n]);m=tex(f'm_{s}_{n}',f'{T}/m_{s}_{n}.png',alpha=True,rough=.35,coat=.0,e=.82,d=.28);par=LID[s]
    if thick:
        bx,bz,bw,bh=mcss(MM['B'][s][n]);m2=tex(f'm_{s}_{n}_f',f'{T}/m_{s}_{n}_f.png',rough=.25,coat=.3);a=solid(f'm_{s}_{n}_s',tuple(v*.8 for v in hx(MM['C'][s+'_'+n])),rough=.25,coat=.6,emit=.25)
        o=slab(n,bw,bh,min(rad or bh/2,bh/2-.002),thick,[m2,a],uv=lambda u,v:((u+bx-x)/w+.5,(v+bz-z)/h+.5),bev=min(.02,thick*.3),p=par,n=12);o['home']=(bx,-thick,bz)
    else:o=plane(n,w,h,m,par);o['home']=(x,-lift,z)
    return o
def shake(f,t0,a,fr=.42,dk=.16):
    t=f-t0;return a*math.exp(-t*dk)*math.sin(t*fr*2*math.pi) if t>0 else 0
# ---------- camera first (elements turn towards it)
#        frame  target(x,y,z)          dist  az   el   ease
CAM=[(0,(0,-2.5,2.45),7.2,-7,-3),(8,(0,-2.5,2.0),7.0,-5,-2,'i2'),(20,(0,-2.4,4.0),13.4,-20,6,'o'),(49,(0,-2.2,4.6),13.8,24,9,'l'),(61,(0,-.6,3.8),14.6,3,4,'io'),(71,(0,-.6,3.7),14.3,0,4,'s'),
 (84,(PX[1],-.6,3.4),14.6,-6,4,'io'),(96,(PX[1]-.35,-.9,3.75),14.9,-34,8,'io'),(124,(PX[1],-.9,3.75),14.2,-6,11,'s'),(131,(PX[1],-.6,3.6),14.3,0,6,'io'),(133,(PX[1],-.6,3.6),14.3,0,6),
 (146,(PX[2],-1.0,3.4),14.2,6,2,'io'),(160,(PX[2],-1.4,4.1),14.2,16,9,'io'),(186,(PX[2],-1.2,4.0),13.9,-14,6,'l'),(196,(PX[2],-.6,3.75),14.5,-2,4,'io'),
 (208,(PX[3],-.8,3.65),14.6,5,3,'io'),(218,(PX[3],-.8,3.65),14.2,2,3,'l'),(228,(PX[4],-.6,3.5),14.6,-7,5,'io'),(238,(PX[4],-.6,3.5),14.2,-2,5,'l'),(247,(PX[5],-.8,3.7),14.6,5,4,'io'),(257,(PX[5],-.8,3.7),14.2,2,4,'l'),(265,(PX[6],-.6,3.5),14.6,-6,5,'io'),(275,(PX[6],-.6,3.5),14.2,-1,5,'l'),(283,(PX[7]-1.0,-.4,4.0),16.2,0,7,'io'),
 (326,(CX,15.5,3.4),59,-14,49,'io'),(352,(CX,15.8,3.6),54,5,46,'l'),(CUT,(CX,15.8,3.6),53.2,8,45,'l')]
CAM2=[(CUT,(0,-2.5,1.9),7.6,186-180,2),(END,(0,-2.5,1.52),6.9,2,-1,'o'),(462,(0,-2.5,1.60),6.45,-4,0,'l'),(470,(0,-2.5,1.8),6.7,-5,-1,'i2'),(N,(0,-2.5,2.45),7.2,-7,-3,'s')]
def cam(f):
    K=CAM if f<=CUT+.45 else CAM2
    def g(j):return kf(f,[(k[0],k[j],*(k[5:6])) for k in K])
    t=g(1);d=g(2);a=math.radians(g(3));e=math.radians(g(4));return t,d,a,e
def campos(f):
    t,d,a,e=cam(f);return Vector(t)+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*d
def az(f):return cam(f)[2]
# ---------- sign choreography. y of the planted sign, in front of its tower
SY0=-2.5
PE=[None]
def signpose(f):
    """-> loc, rot. rot z = spin, rot x = lean"""
    w=2*math.pi
    if f<=8:
        k=min(1,f/7.5)**1.7;return Vector((0,SY0,mix(1.02,0,k))),(mix(.20,0,k),mix(-.12,0,k),mix(-.10,0,k))
    for i in range(1,8):
        a,b=LEAP[i],HIT[i];x0=PX[i-1]
        if f<a:
            j=i-1;t0=HIT[j];an=seg(f,a-(7 if i<4 else 5),a,'s')*(1 if i<4 else .4);return Vector((PX[j],SY0,-.16*an)),(shake(f,t0,.13),shake(f,t0,.05,.33),0)
        if f<b-.42: # the full-turn spin resets to 0 between two exposures, never inside one
            k=min(1.,(f-a)/(b-.5-a));h=[0,4.6,5.0,4.4,3.2,2.8,2.4,2.0][i];z=4*h*k*(1-k)*(1 if k<.5 else 1)+0;kk=k
            sp={1:-w,2:w,3:-w,4:0,5:-w,6:0,7:0}[i]*E['s'](k);fl={4:-w,6:w,7:-w}.get(i,0)*E['s'](k);lean=-.35*math.sin(k*math.pi)
            return Vector((mix(x0,PX[i],mix(k,E['s'](k),.5)),SY0-1.2*math.sin(k*math.pi),z-.16*(1-min(1,k*6)))),(lean*.4,fl,sp)
    if f<342:return Vector((PX[7],SY0,0)),(shake(f,HIT[7],.13),shake(f,HIT[7],.05,.33),0)
    if f<=CUT+.45: # flies straight at the lens, always facing it
        k=(f-342)/(CUT-342);c=campos(f);t,d,a,e=cam(f);fw=-(c-Vector(t)).normalized();rt=fw.cross(Vector((0,0,1))).normalized();up=rt.cross(fw)
        v=Vector((PX[7],SY0,SZ))-c;z0,x0,y0=v.dot(fw),v.dot(rt),v.dot(up);z=z0*(1.25/z0)**(E['i2'](k)*.45+k*.55);m=1-E['s'](cl(k*1.15));lift=.09*math.sin(math.pi*cl(k*1.1))
        q=E['s'](cl(k/.3));M3=Matrix.Rotation(mix(0,a,q),3,'Z')@Matrix.Rotation(mix(0,-e,q),3,'X')@Matrix.Rotation(math.pi*E['io'](cl((k-.12)/.55)),3,'Z');eu=M3.to_euler('XYZ',PE[0]) if PE[0] else M3.to_euler('XYZ');PE[0]=eu;ang=tuple(eu);p=c+fw*z+rt*(x0/z0*m*z)+up*((y0/z0*m+lift*m)*z)
        R=Euler(ang,'XYZ').to_matrix();return p-R@Vector((0,0,SZ)),ang
    if f<END:
        k=min(1.,(f-CUT)/(END-.5-CUT));c=campos(CUT+.6);t,d,a,e=cam(CUT+.6);fw=-(c-Vector(t)).normalized();src=c+fw*1.25-Vector((0,0,SZ));dst=Vector((0,SY0,0));kk=E['s'](k)
        p=src.lerp(dst,kk)+Vector((0,0,1.15*math.sin(k*math.pi)*(1-k*.3)));return p,(mix(-e,0,kk),0,math.pi+mix(a,0,kk))
    if f<460:return Vector((0,SY0,0)),(-shake(f,END,.10),shake(f,END,.035,.33),math.pi+.05*math.sin((f-END)/85*math.pi)*(1-math.exp(-(f-END)/12)))
    an=seg(f,460,465,'s')
    if f<465:return Vector((0,SY0,-.14*an)),(0,0,math.pi)
    k=(f-465)/(N-465);z=1.02*k+3.4*k*(1-k)-.14*(1-min(1,k*5));return Vector((0,SY0+.2*math.sin(k*math.pi),z)),(.20*E['s'](k),-.12*E['s'](k),math.pi+(math.pi-.10)*E['s'](k)) if k<1 else(.20,-.12,2*math.pi-.10)
EX=[CUT+.42,CUT+.58]+[h-.4 for h in HIT[1:]]
MS=sign('SIGN');bake(MS,lambda f:(*signpose(f),1),0,N,.5,EX)
# ---------- perfume: burst, slow orbit, snap back
A='dar-al-oud';t=TW[0]
def bill(f,k):return az(f)*k
def burst(o,p1,rot,order,out=11,drift=(0,0,0),face=.85,t0=9,back=(48,61),fn=None):
    h=Vector(o['home']);p1=Vector(p1);a=back[0]+order*.9;b=a+5.2;rn=random.Random(o.name);ph=rn.random()*6
    def g(f):
        k=seg(f,t0+order*.12,t0+out+order*.25,'ex');q=seg(f,a,b,'i');w=k*(1-q);t=cl((f-t0)/45);P=p1+Vector(drift)*t+Vector((0,0,.10*math.sin(f*.09+ph)))
        if fn:P,R=fn(f,P,w);
        else:R=(rot[0]*w,rot[1]*w,rot[2]*w+bill(f,face)*w)
        z=shake(f,b,.05,.2,.35);return h.lerp(P,w)+Vector((0,-abs(z),0)),R,1
    bake(o,g,0,75);return o
ring=el(A,'ring',t,lift=.01);burst(ring,(0,-1.3,6.3),(0,0,0),0,t0=11.5) # after the bottle, so it never crosses it
# bottle with its real 360 spin
bw=el(A,'bottle',t,lift=.09);bm_=bpy.data.materials['dar-al-oud_bottle'];nt=bm_.node_tree;ti=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0]
SP=[img(f'{D}/spin/{i:03d}.png') for i in range(1,121)]
def spin_idx(f):return int(round(kf(f,[(0,0),(9,0),(20,46,'o'),(50,104,'l'),(62,120,'o')])))%120
burst(bw,(-.75,-4.5,5.7),(0,.0,0),8,drift=(1.5,0,.25),face=1.)
def orbit(i,r,h0,sp):
    def fn(f,P,w):
        a=i/6*2*math.pi+(f-9)*sp;return Vector((r*math.cos(a),-4.5+r*.8*math.sin(a),h0+.35*math.sin(f*.07+i))),((.5*math.sin(f*.06+i))*w,(f-9)*.035*(1 if i%2 else -1)*w,bill(f,1.)*w)
    return fn
for i in range(6):burst(el(A,f'p{i}',t,lift=.03+.004*i),(0,0,0),(0,0,0),i*.7,fn=orbit(i,2.05+.25*(i%2),[5.4,6.5,5.9,7.3,5.1,6.9][i],.045))
HM=lambda n:Vector((lambda c:(c[0],0,c[1]))(css(META['L'][A][n])))
def near(n,y,dx=0,dz=0,o=2):burst(el(A,n,t),HM(n)+Vector((dx,y,dz)),(0,0,0),o,face=.6)
near('head',-.5,0,-.1);near('tabs',-.7,0,-.08,3)
near('name',-1.1,0,.1,4);near('meta',-.6,0,.12,5);near('tag',-.7,0,.05,6)
burst(el(A,'cta',t,.16,'#2A1C14'),(-1.55,-4.9,3.75),(-.08,.05,0),9,drift=(2.5,0,.25));near('dots',-.4,0,0,7)
near('next',-1.0,.05,.1,5);near('prev',-1.0,-.05,.1,6)
# ---------- honey: exploded view in depth, seen from the side
A='shahda';t=TW[1]
def deep(o,y,dx,dz,order,face,t0=93,back=140):
    h=Vector(o['home'])
    def g(f):
        w=seg(f,t0+order,t0+12+order,'b')*(1-seg(f,back+order*.7,back+5+order*.7,'i'));fl=.06*math.sin(f*.1+order)*w;return h+Vector((dx*w,y*w,dz*w+fl)),(0,0,az(f)*face*w),1
    bake(o,g,76,154);return o
def opening(L_,t0,t1,ang=112,ea='b'):
    bake(L_,lambda f:((0,-.05,MT+.035),(-math.radians((ang)*max(0.,seg(f,t0,t1,ea))-90)+shake(f,t1,.03),0,0),1),t0-8,t1+40)
opening(LID[A],84,96,ea='s')
def deepm(o,y,dx,dz,order,face,t0=93,back=121,s=1.):
    h=Vector(o['home'])
    def g(f):
        w=seg(f,t0+order,t0+11+order,'b')*(1-seg(f,back+order*.7,back+5+order*.7,'i'));fl=.05*math.sin(f*.1+order)*w;return h+Vector((dx*w,y*w,dz*w+fl)),(.38*w*face,0,az(f)*face*w),mix(1,s,w)
    bake(o,g,76,154);return o
deepm(elm(A,'mark',lift=.02),-.75,0,.45,0,.3,s=1.12);deepm(elm(A,'jar',lift=.05),-2.5,-.25,1.05,1,.9,s=1.75);deepm(elm(A,'p'),-.6,0,.1,2,.4,s=1.15);deepm(elm(A,'btn',.10,.05),-.5,0,-.04,3,.4,s=1.12);deepm(elm(A,'rq',.08),-.5,0,.05,2,.4)
bake(DUO,lambda f:((mix(2.3,1.42,seg(f,97,109,'o')),-1.42,2.52+15*(1-seg(f,98,109,'i2'))+(40 if f<97 else 0)+abs(shake(f,109,.22,.10,.22))),(0,0,mix(1.5,.06,seg(f,97,114,'o'))),.45),76,154)
# ---------- coffee: the word orbits the glass
A='qahwa-house';t=TW[2]
def pop(o,y,dx,dz,order,face=.5,t0=149,back=184,s=1.):
    h=Vector(o['home'])
    def g(f):
        w=seg(f,t0+order,t0+10+order,'b')*(1-seg(f,back+order*.6,back+5+order*.6,'i'));return h+Vector((dx*w,y*w,dz*w+.05*math.sin(f*.1+order)*w)),(0,0,az(f)*face*w),mix(1,s,w)
    bake(o,g,138,214);return o
pop(el(A,'hdr',t),-.35,0,-.05,0);cup=pop(el(A,'cup',t,lift=.06),-3.0,0,.55,0,.9,s=1.04);pop(el(A,'name',t,lift=.1),-.8,0,.0,2);pop(el(A,'price',t),-.9,.1,.05,3);pop(el(A,'size',t,.12,'#D9A679'),-.7,0,.05,2);pop(el(A,'add',t,.18,'#2B1A12'),-1.0,-.05,.05,4)
pop(el(A,'pv',t),-1.6,.25,0,1);pop(el(A,'nx',t),-1.6,-.25,0,1);pop(el(A,'rq',t,.14,'#25D366'),-.6,0,0,3)
gi=el(A,'giant',t,lift=.03)
def gfn(f):
    w=seg(f,148,152,'o')*(1-seg(f,188,191,'l'));return Vector(gi['home']),(0,0,0),max(.0001,1-w)
bake(gi,gfn,138,214)
CHOC=solid('choc',hx('#4A2010'),rough=.42,coat=.06,emit=.12,spec=.18);RG=empty('ring',t);RR=2.5;word='SPANISH';LS=1.05
ww=[(GL['g'+c]['b'][2]-GL['g'+c]['b'][0])*LS+.17 for c in word];tot=sum(ww);pos=0
for c,w_ in zip(word,ww):
    b=GL['g'+c]['b'];s_=pos+w_/2;pos+=w_;an=-math.pi/2+(s_-tot/2)/RR;o,_=text('g'+c,(b[2]-b[0])*LS,.30,.035,CHOC,RG);o.location=(RR*math.cos(an),RR*math.sin(an),((b[1]+b[3])/2-.35)*LS);o.rotation_euler=(math.pi/2,0,an+math.pi/2)
def ring(f):
    u=(f-168.5)/19.5;return(0,-3.0,5.35),(.10,-.07,1.75*u**3+.42*u),max(.0001,seg(f,149,157,'b')*(1-seg(f,184,190,'i')))
bake(RG,ring,138,214)
# ---------- fast sites: the product jumps out
for i in range(3,8):
    s=MAIN[i];t=TW[i];H0=HIT[i];mc=s in MACS
    if mc:opening(LID[s],H0-4,H0+3)
    for n in(MM['L'][s] if mc else META['L'][s]):
        th={'go':(.14,'#2B120A'),'btn':(.14,'#241c14'),'rq':(.12,'#25D366')}.get(n,(0,None));o=(elm(s,n,.08 if n!='prod' else 0,.05 if n=='btn' and s=='miqat' else None,lift=.03) if mc else el(s,n,t,*th,lift=.05)) if n!='btn' or mc else el(s,n,t,.14,{'milaqa':'#5E0B26','hadaya':'#0F5B42','miqat':'#1E1812','salsal':'#241A12'}[s],{'miqat':.16,'salsal':.18}.get(s))
        h=Vector(o['home']);am={'prod':2.6,'btn':1.0,'go':1.0,'rq':.12 if s in('khatwa','milaqa') else .7}[n]*(.62 if mc else 1);sc_=(.45 if mc else .10) if n=='prod' else 0
        def g(f,h=h,am=am,sc_=sc_,H0=H0):
            x=f-H0;w=0 if x<0 else E['b'](cl(x/6))*math.exp(-max(0,x-6)*.10);return h+Vector((0,-am*w,.12*w)),(0,.10*w*(1 if am>2 else 0),az(f)*.6*w),1+sc_*w
        bake(o,g,H0-6,H0+60)
# ---------- the city behind
rnd=random.Random(4)
for r_,row in enumerate(BACK):
    for c_,s in enumerate(row):
        x,y=(3+c_)*SX,(r_+1)*SY;d=math.hypot(x-PX[7],y);t0=CITY+d*.34
        if (r_+c_)%2==0:t=empty('tw_'+s);mac(t,tex('mpg2_'+s,f'{T}/m_{s}.png',rough=.18,coat=.28),2.35,2.2,112);PL.append((x,y,2.2,t0))
        else:t=tower(s,True)
        bake(t,lambda f,x=x,y=y,t0=t0:((x,y,rise(f,t0,11)),(0,0,0),1),int(CITY-2),362)
        SIGNS.append((x,y+SY0,t0+17+d*.22+rnd.random()*2))
for i in range(2,7):SIGNS.append((PX[i],SY0,316+abs(i-7)*2.6))
for i,(x,y,t0) in enumerate(SIGNS):
    if i==0:s0=sign('cs');cs=s0
    else:
        cs=empty('cs')
        for ch in s0.children:o=ch.copy();sc.collection.objects.link(o);o.parent=cs
    def g(f,x=x,y=y,t0=t0,j=i):
        k=cl((f-t0+11)/11);on=f>=t0-11 and f<CUT+.5;return(x,y,17*(1-k*k)),(shake(f,t0,.12),shake(f,t0,.05,.33),(1-k)*3.2*(1 if j%2 else -1)),1.12 if on else .0001
    bake(cs,g,300,368)
PW_=1.86;PH_=PW_*img(f'{T}/pill.png').size[1]/img(f'{T}/pill.png').size[0];CTA=slab('cta_pill',PW_,PH_,PH_/2-.002,.16,[tex('pillm',f'{T}/pill.png',rough=.25,coat=.3),solid('pills',tuple(v*.8 for v in hx('#25D366')),rough=.25,coat=.6,emit=.25)],uv=lambda u,v:(u/PW_+.5,v/PH_+.5),bev=.035,n=16)
def ctaf(f):
    if f<408 or f>464:return(0,-3.1,-3),(0,0,0),.0001
    k=seg(f,408,417,'b');q=seg(f,456,463,'i');p=.06*max(0,math.sin((f-424)*2*math.pi/16))*(1 if 424<=f<=456 else 0);return(0,-3.15,.30+.35*(1-k)-1.2*q),(-.04,0,0),max(.0001,k*(1+p))
bake(CTA,ctaf,0,N)
# ---------- chips thrown up by each hit
CH=[]
CMAT={}
def chip(x,y,t0,col,n,pw,seed):
    r=random.Random(seed)
    if col not in CMAT:CMAT[col]=solid('chip'+col,hx(col),rough=.25,coat=.5,emit=.15)
    for i in range(n):
        s=r.uniform(.05,.17);me=CUBE;o=link(bpy.data.objects.new('chip',me.copy()));o.data.materials.clear();o.data.materials.append(CMAT[col] if r.random()<.72 else GOLD);sd=r.choice((0,math.pi));a=sd+r.uniform(-.08,.55)*(1 if sd==0 else -1);v=r.uniform(.10,.24)*pw;vz=r.uniform(.16,.42)*pw;w=[r.uniform(-.3,.3) for _ in range(3)];x0,y0=x+.5*math.cos(a),y+.32
        def g(f):
            q=f-t0;z=vz*q-.0092*q*q
            if q<0 or z<-.4:return(x0,y0,-3),(0,0,0),.0001
            return(x0+v*math.cos(a)*q,y0+v*math.sin(a)*q*.8,z),(w[0]*q,w[1]*q,w[2]*q),s
        bake(o,g,int(t0)-2,int(t0)+66)
bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.09,segments=2,affect='EDGES',profile=.5);CUBE=bpy.data.meshes.new('cube');bm.to_mesh(CUBE);bm.free()
chip(0,SY0,8,WORLD[0],46,1.,1);chip(PX[1],SY0,HIT[1],WORLD[1],38,.95,2);chip(PX[2],SY0,HIT[2],'#B9793F',38,.95,3)
for i in range(3,8):chip(PX[i],SY0,HIT[i],WORLD[i],20,.8,10+i)
chip(0,SY0,END,WORLD[0],40,.8,30)
# ---------- pixel floor
PT=.42;gx=np.arange(-16,PX[7]+34,PT);gy=np.arange(-20,92,PT);X,Y=np.meshgrid(gx,gy);X=X.ravel();Y=Y.ravel();NP=len(X);rs=np.random.RandomState(3);JH=rs.rand(NP);JC=rs.rand(NP)
me=bpy.data.meshes.new('grid');me.vertices.add(NP);me.vertices.foreach_set('co',np.c_[X,Y,np.zeros(NP)].astype('f').ravel());AH=me.attributes.new('h','FLOAT','POINT');AC=me.attributes.new('col','FLOAT_COLOR','POINT');GR=link(bpy.data.objects.new('grid',me))
bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(PT-.024,PT-.024,5),verts=bm.verts);bmesh.ops.translate(bm,vec=(0,0,-2.5),verts=bm.verts);bmesh.ops.bevel(bm,geom=[e for e in bm.edges if all(v.co.z>-.1 for v in e.verts)],offset=.04,segments=2,affect='EDGES',profile=.5);TM=bpy.data.meshes.new('tile');bm.to_mesh(TM);bm.free();TO=bpy.data.objects.new('tile',TM)
fm,nt,b=nodes('floor');at=nt.nodes.new('ShaderNodeAttribute');at.attribute_type='INSTANCER';at.attribute_name='col';cd=nt.nodes.new('ShaderNodeCameraData');mr=nt.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';em=nt.nodes.new('ShaderNodeEmission');ms=nt.nodes.new('ShaderNodeMixShader');BG=nt.nodes.new('ShaderNodeRGB')
nt.links.new(at.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.24;b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.1;nt.links.new(at.outputs['Color'],b.inputs['Emission Color']);nt.links.new(at.outputs['Alpha'],b.inputs['Emission Strength'])
nt.links.new(cd.outputs['View Distance'],mr.inputs[0]);nt.links.new(BG.outputs[0],em.inputs[0]);nt.links.new(mr.outputs[0],ms.inputs[0]);nt.links.new(b.outputs[0],ms.inputs[1]);nt.links.new(em.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],nt.nodes['Material Output'].inputs[0]);TM.materials.append(fm)
ng=bpy.data.node_groups.new('gn','GeometryNodeTree');ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry');ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry');G=ng.nodes;L=ng.links
gi_=G.new('NodeGroupInput');go=G.new('NodeGroupOutput');mp=G.new('GeometryNodeMeshToPoints');ip=G.new('GeometryNodeInstanceOnPoints');oi=G.new('GeometryNodeObjectInfo');oi.inputs['Object'].default_value=TO;sp=G.new('GeometryNodeSetPosition');na=G.new('GeometryNodeInputNamedAttribute');na.data_type='FLOAT';na.inputs['Name'].default_value='h';cx=G.new('ShaderNodeCombineXYZ')
L.new(gi_.outputs[0],mp.inputs['Mesh']);L.new(mp.outputs[0],sp.inputs['Geometry']);L.new([o for o in na.outputs if o.enabled][0],cx.inputs[2]);L.new(cx.outputs[0],sp.inputs['Offset']);L.new(sp.outputs[0],ip.inputs['Points']);L.new(oi.outputs['Geometry'],ip.inputs['Instance']);L.new(ip.outputs[0],go.inputs[0]);GR.modifiers.new('g','NODES').node_group=ng
HT=[(HIT[i],PX[i],SY0,WORLD[i],1.) for i in range(8)]+[(CITY,PX[7],SY0,NIGHT,.8)]
SMALL=[(t0,x,y) for x,y,t0 in SIGNS]
NOCLIP=True
def floor(f):
    h=(JH-.5)*.05;col=np.tile(np.array(hx(WORLD[0])),(NP,1));gl=np.zeros(NP)
    H=HT if f<=CUT+.5 else[(END,0,SY0,WORLD[0],.8)]
    for t0,x,y,c,a in H:
        r=np.hypot(X-x,Y-y);t=f-t0-r/(2.1 if t0!=CITY else 4.2);m=t>0
        if f<t0:continue
        amp=a*1.25*np.exp(-r/11)*(1-np.exp(-r/1.1))
        h=h+np.where(m,amp*np.exp(-np.maximum(t,0)*.085)*np.sin(np.maximum(t,0)*.42),0);k=np.clip(t/2.5,0,1)[:,None];c=np.array(hx(c));col=col*(1-k)+c*k;gl=gl*(1-k[:,0])+np.where(m,np.exp(-np.maximum(t,0)*.22)*np.exp(-r/26),0)*1.1
    if f>CITY and f<CUT+.5:
        for t0,x,y in SMALL:
            if f<t0:continue
            r=np.hypot(X-x,Y-y);s=r<12;t=f-t0-r[s]/1.4;m=t>0;tt=np.maximum(t,0);h[s]+=np.where(m,.55*np.exp(-r[s]/3)*np.exp(-tt*.12)*np.sin(tt*.5),0);w=np.where(m,np.exp(-tt*.10)*np.exp(-r[s]/3.4),0)[:,None];col[s]=col[s]*(1-w*.85)+np.array(hx('#F03A18'))*w*.85;gl[s]=np.maximum(gl[s],w[:,0]*1.6)
    for x,y,hh,t0 in PL:
        if f<t0-1 or f>CUT+.5:continue
        hh=hh-(14*seg(f,139,151) if x==PX[1] else 0);m=(np.abs(X-x)<3.22)&(Y>y-1.95)&(Y<y+(3.6 if x==PX[1] else 2.6));h[m]=np.maximum(h[m]*.12+(hh+min(0,rise(f,t0,9 if t0<100 else 6))),h[m]*.5)
    if f<CUT+.5: # the wave never rises over the sign's lower edge
        for i_,x in enumerate(PX):
            if HIT[i_]<=f<CITY+12:
                d=np.maximum(np.maximum(np.abs(X-x)-1.7,0),np.maximum(np.abs(Y-SY0)-1.2,0));h=np.where(Y<SY0+.5,np.minimum(h,.30+d*1.1),h) if NOCLIP else h
    col=col*(.86+.28*JC[:,None]);AH.data.foreach_set('value',h.astype('f'));AC.data.foreach_set('color',np.c_[col,gl*.8+.06].astype('f').ravel());me.update()
floor.me=me
PL+=[(PX[MAIN.index(s_)],0.,h_,HIT[MAIN.index(s_)]-3) for s_,h_ in MACS.items()]
def world(f):
    if f>CUT+.5:return hx(WORLD[0]),1.
    c=np.array(hx(WORLD[0]));e=1.
    for t0,x,y,h,a in HT:
        k=seg(f,t0,t0+(5 if t0<CITY else 16),'s');c=c*(1-k)+np.array(hx(h))*k;e=e*(1-k)+(1. if h!=NIGHT else .9)*k
    return tuple(c),e
# ---------- light + sky
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;wn=W.node_tree;bgn=wn.nodes['Background'];lp=wn.nodes.new('ShaderNodeLightPath');b1=wn.nodes.new('ShaderNodeBackground');mx=wn.nodes.new('ShaderNodeMixShader');tc=wn.nodes.new('ShaderNodeTexCoord');sx_=wn.nodes.new('ShaderNodeSeparateXYZ');rm=wn.nodes.new('ShaderNodeValToRGB')
wn.links.new(tc.outputs['Generated'],sx_.inputs[0]);wn.links.new(sx_.outputs[2],rm.inputs[0]);wn.links.new(rm.outputs[0],b1.inputs[0]);wn.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);wn.links.new(bgn.outputs[0],mx.inputs[1]);wn.links.new(b1.outputs[0],mx.inputs[2]);wn.links.new(mx.outputs[0],wn.nodes['World Output'].inputs[0]);rm.color_ramp.elements[0].position=.0;rm.color_ramp.elements[1].position=.75
def area(n,e,sz,c=(1,1,1)):
    l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=e;l.color=c;o=link(bpy.data.objects.new(n,l));l['e']=e;return o
RIG=empty('rig');LT=[]
for n,e,sz,c,loc in(('key',2300,(7,9),(1,.95,.87),(-9,-13,13)),('fill',650,(9,9),(.86,.92,1),(11,-12,6)),('rim',2600,(12,4),(1,.86,.68),(5,9,14)),('strip',500,(1.2,10),(1,1,1),(4.5,-9,5))):
    o=area(n,e,sz,c);o.parent=RIG;o.location=loc;o.rotation_euler=(Vector((0,-1,3))-Vector(loc)).to_track_quat('-Z','Y').to_euler();LT.append(o)
    if n=='strip':o.visible_diffuse=False
bake(RIG,lambda f:((cam(f)[0][0],0,0),(0,0,0),1),0,N,1,EX)
# ---------- camera object
cd_=bpy.data.cameras.new('c');CO=link(bpy.data.objects.new('cam',cd_));sc.camera=CO;cd_.sensor_fit='VERTICAL';cd_.sensor_height=24;cd_.lens=27;cd_.clip_end=400;cd_.dof.use_dof=True;cd_.dof.aperture_fstop=2.8
HS=[(8,.34)]+[(HIT[i],.24 if i<3 else .15) for i in range(1,8)]+[(END,.2)]
prev=[0]
def camb(f):
    t,d,a,e=cam(f);p=campos(f);sh=Vector((0,0,0));ro=0
    for t0,am in HS:
        q=f-t0
        if q>=0:k=am*math.exp(-q*.26);sh+=Vector((k*.35*math.sin(q*2.3),0,-k*math.cos(q*2.0)));ro+=k*.07*math.sin(q*1.9+1)
    dr=(Vector(t)-p).normalized();q=dr.to_track_quat('-Z','Y')@Quaternion((0,0,1),ro);eu=q.to_euler('XYZ');z=eu.z
    while z-prev[0]>math.pi:z-=2*math.pi
    while z-prev[0]<-math.pi:z+=2*math.pi
    prev[0]=z;return p+sh,(eu.x,eu.y,z),1
bake(CO,camb,0,N,.5,EX)
def focus(f):
    p=campos(f);t,d,a,e=cam(f)
    if f<12 or f>CUT:return max(1.,(signpose(f)[0]+Vector((0,-.1,SZ))-p).length)
    s=signpose(f)[0];return kf(f,[(12,6.),(20,10.),(49,10.3),(61,14.),(84,13.8),(96,12.4),(124,12.0),(131,13.8),(146,13.6),(160,11.2),(186,11.),(196,14.),(283,15.6),(326,60),(362,58)])
def setup(f):
    """everything that is set per frame rather than keyed"""
    floor(f);c,e=world(f);BG.outputs[0].default_value=(*c,1);R=rm.color_ramp.elements;R[0].color=(*c,1);u=[.55,.5,.52];R[1].color=(*[v*k for v,k in zip(c,u)],1);bgn.inputs[0].default_value=(*[mix(v,.8,.45)*1. for v in c],1);bgn.inputs[1].default_value=.55*e
    far=kf(f,[(CITY-2,(26,60)),(330,(84,118))]) if f<=CUT+.5 else(26,60);mr.inputs[1].default_value,mr.inputs[2].default_value=far
    for o in LT:o.data.energy=o.data['e']*e
    ti.image=SP[spin_idx(f)];cd_.dof.focus_distance=focus(f);cd_.dof.aperture_fstop=kf(f,[(0,3.2),(CITY,3.2),(320,1.2)]) if f<CUT+.5 else 4.
    gl_=max([seg(f,a-1,a+1)*(1-seg(f,b-3,b)) for a,b in list(zip(LEAP,HIT))[1:4]]+[seg(f,463,465)*(1-seg(f,472,476))])   # matte while it spins: no pink flash
    I_=RED.node_tree.nodes['Principled BSDF'].inputs;I_['Coat Weight'].default_value=mix(.55,.03,gl_);I_['Specular IOR Level'].default_value=mix(.5,.08,gl_);I_['Roughness'].default_value=mix(.24,.5,gl_)
    k=seg(f,349,CUT,'s') if f<=CUT+.5 else 0   # the sign keeps its brightness while it covers the lens
    for m_,e0,e1 in((RED,.0001,.55),(CREAM,.22,.75),(bpy.data.materials['yel'],.3,.75)):m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=mix(e0,e1,k)
    for r,(a,b_) in VIS:
        h=not(a<=f<=b_) if a!='x' else 82<f<CUT+.5
        if r.get('hid')!=h:
            r['hid']=h
            for o in[r,*r.children_recursive]:o.hide_render=h
VIS=[(TW[i],(HIT[i]-5,CUT+.5 if i>1 else 152)) for i in range(1,8)]
VIS+=[(TW[0],('x',0))]+[(r,(CITY-2,CUT+.5)) for r in bpy.data.objects if r.name.startswith('tw_') and r not in TW]+[(r,(300,CUT+.5)) for r in bpy.data.objects if r.name.startswith('cs') and r.type=='EMPTY']
# ---------- render
r=sc.render;r.engine='CYCLES';cy=sc.cycles;r.resolution_x,r.resolution_y=1080,1920;r.fps=FPS;r.use_motion_blur=True;r.motion_blur_shutter=.5;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.transparent_max_bounces=24;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=4;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE'
sc.view_settings.view_transform='Khronos PBR Neutral';sc.view_settings.look='None';sc.frame_start=0;sc.frame_end=N-1
def shoot(fr,out,pct,smp,gpu=False,fmt='JPEG',q=92):
    os.makedirs(out,exist_ok=True);r.resolution_percentage=pct;cy.samples=smp;r.image_settings.file_format=fmt;r.image_settings.quality=q;r.use_persistent_data=True
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences;DV=os.environ.get('DEV','OPTIX');p.compute_device_type=DV;p.get_devices()
        for d in p.devices:d.use=d.type==DV
        cy.device='GPU';cy.denoising_use_gpu=True
    else:cy.denoising_prefilter='FAST'
    for f in fr:
        t=time.time();p=f'{out}/{f:04d}.{"jpg" if fmt=="JPEG" else "png"}'
        if os.path.exists(p) and '-k' in sys.argv:continue
        setup(f);sc.frame_set(f);r.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    a=sys.argv[1:];fr=[int(x) for x in a[0].split(',')] if ',' in a[0] or a[0].isdigit() else list(range(*[int(x) for x in a[0].split(':')]))
    shoot(fr,a[1],int(a[2]),int(a[3]),'gpu' in a,'JPEG' if 'png' not in a else 'PNG',96)
