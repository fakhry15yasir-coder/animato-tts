# python3 iphone.py <outDir> <scale%> <samples> [passes]   iPhone 15 Pro on a charging stand, matched to the desk plate's camera
import bpy,math,sys,os
from mathutils import Vector,Matrix
OUT,SC,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); PASS=(sys.argv[4] if len(sys.argv)>4 else 'M,K,S,mask,D0,D1,DS').split(',')
os.makedirs(OUT,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; mm=.001
# ---- camera: 1300 px focal, horizon at y=930, 200 mm above the desk (solved from the plate) ----
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam
cam.location=(0,0,.2); cam.rotation_euler=(math.pi/2,0,0); cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.lens=36*1300/1920; cd.shift_y=-30/1920; cd.clip_start=.01
sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=1080,1920,SC
X0,X1,Y0,Y1=[int(v) for v in os.environ.get('CROP','600,1010,1130,1830').split(',')]
r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x=X0/1080,X1/1080; r.border_min_y,r.border_max_y=1-Y1/1920,1-Y0/1920
def mat(n,col=(0,0,0),em=None,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1)
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    if em is not None: b.inputs['Emission Color'].default_value=(1,1,1,1); b.inputs['Emission Strength'].default_value=em
    return m
def link(n,v,f,m,par=None,smooth=True):
    me=bpy.data.meshes.new(n); me.from_pydata([[c*mm for c in p] for p in v],[],f); me.update(); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=smooth
    if par: o.parent=par
    return o
W,HH,TK=70.6,146.6,8.25; SEG=40; NN=2.32
def ring(inset,z,w=W,h=HH,R=12.7):
    a,b=w/2-inset,h/2-inset; rr=max(R-inset,.05); P=[]
    for q in range(4):
        sx,sy=[(1,1),(-1,1),(-1,-1),(1,-1)][q]
        for i in range(SEG+1):
            t=math.pi/2*i/SEG; c,s=math.cos(t)**(2/NN) if math.cos(t)>1e-9 else 0,math.sin(t)**(2/NN) if t else 0
            if q%2: c,s=s,c
            P.append((sx*(a-rr+rr*c),sy*(b-rr+rr*s),z))
    return P
def loft(n,prof,m,cap0=False,cap1=False,**k):
    v=[];f=[];N=4*(SEG+1)
    for i,z in prof: v+=ring(i,z,**k)
    for j in range(len(prof)-1):
        for i in range(N): f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    if cap0: f.append(tuple(range(N))[::-1])
    if cap1: f.append(tuple(range((len(prof)-1)*N,len(prof)*N)))
    return n,v,f,m
# ---- materials ----
ti=mat('titanium',(.47,.435,.39),Metallic=1,Roughness=.3,Anisotropic=.5)
nt=ti.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(900,60,5000)
ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Detail'].default_value=3; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.06; bp.inputs['Distance'].default_value=.0002
nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],ns.inputs['Vector']); nt.links.new(ns.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
band=mat('antenna',(.17,.155,.14),Roughness=.45); glass=mat('glass',(.002,.002,.0025),Roughness=.035,IOR=1.5); back=mat('back',(.32,.3,.27),Roughness=.5)
seam=mat('seam',(.004,.004,.004),Roughness=.6); disp=mat('disp',(.002,.002,.0025),Roughness=.035,IOR=1.5)
alu=mat('stand',(.028,.028,.03),Metallic=1,Roughness=.38); rub=mat('rubber',(.012,.012,.013),Roughness=.7)
# ---- phone (x right, y up, z out of the screen) ----
P=bpy.data.objects.new('phone',None); sc.collection.objects.link(P); h=TK/2
arc=lambda z0,sg,r,n=10:[(r-r*math.cos(math.pi/2*(1-i/n)) if 0 else r*(1-math.sin(math.pi/2*(1-i/n))),z0+sg*r*math.cos(math.pi/2*(1-i/n))*1) for i in range(n+1)]
R1=1.55; pr=[(R1*(1-math.cos(t)),-h+R1-R1*math.sin(t)) for t in [math.pi/2*(1-i/12) for i in range(13)]]
pf=[(R1*(1-math.cos(t)),h-R1+R1*math.sin(t)) for t in [math.pi/2*i/12 for i in range(13)]]
cut=[p for p in pf if p[0]<=.95]; prof=[p for p in pr]+cut+[(1.02,cut[-1][1]-.12)]
fr=link(*loft('frame',prof,ti,cap0=True),par=P); fr.data.materials.append(band); fr.data.materials.append(back)
for p in fr.data.polygons:
    c=p.center/mm; side=abs(c.x)>W/2-2.4 and abs(c.y)<HH/2-10
    if len(p.vertices)>4: p.material_index=2
# antenna lines: thin strips just proud of the band
def strip(cx,cy,vert):
    v=[];f=[];w=.55
    for i,(ins,z) in enumerate(prof[:-1]):
        for s in(-w,w):
            if vert: v.append((math.copysign(W/2-ins+.012,cx),cy+s,z))
            else: v.append((cx+s,math.copysign(HH/2-ins+.012,cy),z))
    for i in range(len(prof)-2): f.append((2*i,2*i+1,2*i+3,2*i+2))
    link('ant',v,f,band,P)
for x in(-W/2,W/2):
    for y in(HH/2-16.2,-HH/2+16.2): strip(x,y,True)
strip(-W/2+17,-HH/2,False); strip(W/2-17,HH/2,False)
gz=cut[-1][1]-.03
link(*loft('seam',[(1.0,gz-.35),(1.12,gz-.18),(1.18,gz-.02)],seam),par=P)
G=[(1.14,gz-.2),(1.16,gz+.02),(1.24,gz+.12),(1.42,gz+.19),(1.7,gz+.225),(2.1,gz+.235)]
link(*loft('glass',G,glass,cap1=True),par=P); top=gz+.235
DW,DH=65.1,141.1
link(*loft('display',[(0,top+.004)],disp,cap1=True,w=DW,h=DH,R=9.9),par=P)
def stad(n,cx,cy,w,hh,z,m,seg=24):   # pill
    r=hh/2; v=[]
    for i in range(seg+1): t=-math.pi/2+math.pi*i/seg; v.append((cx+w/2-r+r*math.cos(t),cy+r*math.sin(t),z))
    for i in range(seg+1): t=math.pi/2+math.pi*i/seg; v.append((cx-w/2+r+r*math.cos(t),cy+r*math.sin(t),z))
    return link(n,v,[tuple(range(len(v)))],m,P)
pt=65.1/393; iy=DH/2-(11.3+37/2)*pt
stad('island',0,iy,126*pt,37*pt,top+.008,glass)
def disc(n,cx,cy,r,z,m,par=P,seg=48): return link(n,[(cx+r*math.cos(2*math.pi*i/seg),cy+r*math.sin(2*math.pi*i/seg),z) for i in range(seg)],[tuple(range(seg))],m,par)
lens=mat('lens',(.004,.006,.018),Roughness=.08); disc('lens',126*pt/2-37*pt/2,iy,1.55,top+.011,lens); disc('lens2',126*pt/2-37*pt/2,iy,.7,top+.013,mat('l2',(.012,.02,.07),Roughness=.05))
def button(sx,cy,L):
    ww=3.0; r=ww/2; pts=[]; S=14
    for i in range(S+1): t=math.pi*i/S; pts.append((cy+L/2-r+r*math.sin(t),-r*math.cos(t)))
    for i in range(S+1): t=math.pi+math.pi*i/S; pts.append((cy-L/2+r+r*math.sin(t),-r*math.cos(t)))
    v=[];f=[];n=len(pts)
    for ex,k in((-.6,1),(.34,1),(.46,.93),(.5,.8)):
        for y,z in pts: v.append((sx*(W/2+ex),cy+(y-cy)*(1-(1-k)*.35),z*k-.1))
    for j in range(3):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple(range(3*n,4*n))); link('btn',v,f,ti,P)
    pp=[(sx*(W/2+.02),cy+(y-cy)*1.03,z*1.1-.1) for y,z in pts]; link('gap',pp,[tuple(range(n))],seam,P)
Y=lambda d:HH/2-d
button(-1,Y(33.2),8.6); button(-1,Y(47.6),11.2); button(-1,Y(61.6),11.2); button(1,Y(54.4),17.8)
# ---- placement ----
PX,DEP,LIFT,TILT,YAW=822,308,1.1,25,-5
xw=(PX-540)*DEP/1300; t=math.radians(TILT); y=math.radians(YAW)
rot=Matrix.Rotation(y,4,'Z')@Matrix.Rotation(math.pi/2-t,4,'X')           # local y up -> leaning back, z towards camera
P.matrix_world=Matrix.Translation(Vector((xw,DEP+HH/2*math.sin(t),LIFT+HH/2*math.cos(t)))*mm)@rot
# ---- stand ----
def lathe(n,prof,m,loc,seg=128):
    v=[(r_*math.cos(2*math.pi*i/seg),r_*math.sin(2*math.pi*i/seg),z) for r_,z in prof for i in range(seg)]; f=[]
    for j in range(len(prof)-1):
        for i in range(seg): f.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    f.append(tuple(range((len(prof)-1)*seg,len(prof)*seg))); o=link(n,v,f,m); o.location=Vector(loc)*mm; return o
k=lathe('kick',[(24,0),(24,2.6),(23.4,3),(.01,3.1)],alu,(0,0,0)); k.matrix_world=P.matrix_world@Matrix.Translation(Vector((0,10,-TK/2-3.2))*mm)
# ---- room ----
desk=link('desk',[(-900,60,0),(1400,60,0),(1400,1100,0),(-900,1100,0)],[(0,1,2,3)],mat('desk',(.022,.022,.023),Roughness=.75))
v=[];f=[];n=60
for i in range(n+1):
    x=-256+1102*i/n; d=835-165*((x-295)/551)**2; v+=[(x,d,72),(x,d,400)]
    if i<n: f.append((2*i,2*i+1,2*i+3,2*i+2))
Mo=link('monitor',v,f,mat('mon',em=0)); Mo.visible_camera=False
kb=link('kb',[(-330,322,24),(-48,322,24),(-48,470,30),(-330,470,30)],[(0,1,2,3)],mat('kb',(.05,.05,.05),em=0,Roughness=.6)); kb.visible_camera=False
def area(n,loc,tgt,sx,sy,col):
    l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=sx,sy; l.color=col; l.energy=0; o=bpy.data.objects.new(n,l); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
c=(xw*mm,DEP*mm,.1)
A1=area('soft',(-.42,.12,.34),c,.12,.7,(1,.95,.88)); A2=area('edge',(.5,.16,.3),c,.1,.7,(.85,.93,1)); A3=area('topl',(.12,.8,.62),c,.8,.12,(1,.96,.9))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
def em(m,s,col=(1,1,1)): q=bpy.data.materials[m].node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(*col,1); q.inputs['Emission Strength'].default_value=s
# ---- passes ----
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=6; cy.caustics_reflective=True; cy.sample_clamp_indirect=6
r.film_transparent=True; sc.view_settings.view_transform='Raw'; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; r.image_settings.color_mode='RGBA'; r.threads_mode='AUTO'
body=[o for o in bpy.data.objects if o.type=='MESH' and o.name not in('desk','monitor','kb')]
import time
for p in PASS:
    em('mon',0); em('kb',0); em('disp',0); A1.data.energy=A2.data.energy=A3.data.energy=0; desk.visible_camera=False; bpy.data.objects['display'].visible_camera=True; cy.samples=SP
    for o in body: o.hide_render=False; o.is_holdout=False
    if p=='M': em('mon',1)
    if p=='K': em('kb',.05,(.25,.9,1)); A1.data.energy=1.1; A2.data.energy=.7; A3.data.energy=1.6
    if p=='S': em('disp',1); bpy.data.objects['display'].visible_camera=False
    if p=='mask':
        em('disp',1); cy.samples=48
        for o in body: o.is_holdout=o.name!='display'
    if p in('D0','D1','DS'):
        desk.visible_camera=True; em('disp' if p=='DS' else 'mon',1); cy.samples=max(32,SP//2)
        for o in body: o.hide_render=p=='D0'; o.is_holdout=p!='D0'
    r.filepath=f'{OUT}/{p}.exr'; t0=time.time(); bpy.ops.render.render(write_still=True); print('PASS',p,round(time.time()-t0,1),flush=True)
# screen corners in full-frame pixels (1080x1920)
import json; from bpy_extras.object_utils import world_to_camera_view as wc
C=[]
for x,y_ in((-1,1),(1,1),(1,-1),(-1,-1)):
    q=wc(sc,cam,P.matrix_world@(Vector((x*DW/2,y_*DH/2,top))*mm)); C.append((q.x*1080,(1-q.y)*1920))
json.dump({'crop':[X0,Y0,X1,Y1],'screen':C},open(OUT+'/geo.json','w')); print(C)
