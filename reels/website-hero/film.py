import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kit import *
import bmesh
FPS=24; BEAT=60/107.1; H=[n*BEAT for n in(0,4,7,11,25,35,43.5)]; CARD=H[2]; END=H[6]; HERE=os.path.dirname(os.path.abspath(__file__))
def arg(n,d): return next((a.split('=')[1] for a in sys.argv if a.startswith(n+'=')),d)
SHOT=arg('shot','A'); SPP=int(arg('spp',16)); PCT=int(arg('pct',75)); MB=int(arg('mb',1)); TH=int(arg('th',0))
cl=lambda x,a=0,b=1:max(a,min(b,x)); lerp=lambda a,b,x:a+(b-a)*x
out=lambda x:1-(1-cl(x))**4; io=lambda x:(lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2)(cl(x)); inn=lambda x:cl(x)**3
def back(x,s=1.4): x=cl(x)-1; return 1+(s+1)*x**3+s*x*x
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    c.use_adaptive_sampling=True; c.adaptive_threshold=.1; c.adaptive_min_samples=6; c.max_bounces=6; c.transmission_bounces=6; c.transparent_max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
    r.resolution_x,r.resolution_y=1080,1920; r.resolution_percentage=PCT; r.use_persistent_data=True; r.fps=FPS; r.use_motion_blur=bool(MB); r.motion_blur_shutter=.45
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*lin('#efe2cf'),1); bg.inputs[1].default_value=.32
    sc.view_settings.view_transform='Khronos PBR Neutral'; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; return sc
sc=setup(); M={}
if TH: sc.render.threads_mode='FIXED'; sc.render.threads=TH
def m(n,*a,**k):
    if n not in M: M[n]=mat(n,*a,**k)
    return M[n]
INK=lambda:m('ink','#141211',.26,coat=.5); CREAM=lambda:m('cream','#fff3df',.45); GREEN=lambda:m('green','#1ec45e',.3,coat=.5); SAND='#d5c1a5'; TINK=lambda:m('text ink','#12100e',.7); GOLD=lambda:m('gold','#d9a441',.18,1)
def stage(col=SAND):
    bm=bmesh.new(); prof=[(-16,0)]+[(4+3*math.sin(a),3-3*math.cos(a)) for a in [i/16*math.pi/2 for i in range(17)]]+[(7,40)]
    vs=[[bm.verts.new((x,*p)) for p in prof] for x in(-40,40)]
    for i in range(len(prof)-1): bm.faces.new((vs[0][i],vs[1][i],vs[1][i+1],vs[0][i+1]))
    me=bpy.data.meshes.new('cyc'); bm.to_mesh(me); o=obj(me,'backdrop',m('sand',col,.62)); smooth(o,60); return o
def liquid():
    """perfume: light pooling at the bottom, dark towards the shoulders and sides"""
    if 'amber' in M: return M['amber']
    import numpy as np
    W,H_=256,330; y,x=np.mgrid[0:H_,0:W]; u=x/W*2-1; v=y/H_
    g=np.exp(-((u*.85)**2+((v-.20)/.34)**2)*1.5)*1.0+.42*np.exp(-((v-.62)/.5)**2)*(1-np.abs(u)**2.2); g*=1-np.clip((np.abs(u)-.82)/.18,0,1)*.75
    st=np.array([lin(h) for h in('#1e0400','#6e1a02','#c84404','#f26a08','#ffa030')]); q=np.clip(g/1.35,0,1)*4; i=np.clip(q.astype(int),0,3); f=(q-i)[...,None]; c=st[i]*(1-f)+st[i+1]*f
    im=bpy.data.images.new('perfume',W,H_,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'; im.pixels=np.concatenate([c,np.ones((H_,W,1))],2).astype(np.float32).ravel(); im.pack()
    a=m('amber','#000000',.3); n=a.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=0; tc=n.nodes.new('ShaderNodeTexCoord'); t=n.nodes.new('ShaderNodeTexImage'); t.image=im; t.extension='EXTEND'
    n.links.new(tc.outputs['Generated'],t.inputs[0]); n.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.62; return a
def bottle():
    amber=liquid(); glass=m('glass','#ffffff',.02,Transmission_Weight=1,IOR=1.33); blk=m('cap','#0f0e0e',.2,coat=.7); lab=m('label','#14110f',.4)
    B=bpy.data.objects.new('bottle',None); sc.collection.objects.link(B)
    def bx(n,w,h,d,r,b,mt,z): o=obj(slab(n,w,h,r,d,b),n,mt,B,(0,0,z),(math.pi/2,0,0)); smooth(o,40)
    bx('glass',1.46,2.15,.74,.10,.06,glass,1.075); bx('juice',1.24,1.72,.5,.09,.05,amber,1.17)
    def cyl(n,rad,dep,v,z,mt,bv,ro=0):
        bpy.ops.mesh.primitive_cylinder_add(radius=rad,depth=dep,vertices=v,location=(0,0,z),rotation=(0,0,ro)); o=bpy.context.object; o.name=n; o.data.materials.append(mt); d=o.modifiers.new('b','BEVEL'); d.width=bv; d.segments=3; o.parent=B; smooth(o,30); return o
    cyl('collar',.27,.17,48,2.22,GOLD(),.03); cyl('cap',.37,.82,8,2.70,blk,.022,math.pi/8); cyl('cap top',.33,.02,8,3.115,GOLD(),.005,math.pi/8)
    lb,bs,_=tex(f'{HERE}/tex/label.png',False); bs.inputs['Roughness'].default_value=.35
    obj(slab('label',.80,.926,.012,.02,.003),'label back',GOLD(),B,(0,-.385,1.37),(R90,0,0)); plane('label art',.79,.915,lb,B,(0,-.398,1.37),(R90,0,0))
    B.rotation_euler.z=math.radians(-18); return B
_bm={}
def bubble(t,s=1,mt=None,tm=None,tail='l',size=.62,padx=.66,back=None,h=.98,both=False,bs=None):
    """chat bubble lying in XY, front = +Z"""
    k=(t,s,tail,size)
    if k not in _bm:
        me,tw,th=text_mesh(t,700,size*s,.03*s,.007*s); w=tw+padx*s
        if back: w=max(w,text_mesh(back,700,(bs or size)*s,.03*s,.007*s)[1]+padx*s)
        b=slab('bub '+t,w,h*s,.40*s,.34*s,.12*s,'l')
        if tail=='r': b.transform(Matrix.Scale(-1,4,(1,0,0))); b.flip_normals()
        _bm[k]=(b,me,w)
    b,me,w=_bm[k]; o=obj(b if not b.materials else b.copy(),'bubble '+t); o.data.materials.clear(); o.data.materials.append(mt or INK()); smooth(o,50)
    obj(me if not me.materials else me,'text '+t,None,o,(0,.02*s,.175*s)); me.materials.clear(); me.materials.append(tm or CREAM()); o['w']=w
    if both: obj(me,'text back '+t,None,o,(0,.02*s,-.175*s),(0,math.pi,0)); me.materials.append(tm or CREAM()) if not me.materials else 0
    return o
def cam(lens=62,f=1.6):
    cd=bpy.data.cameras.new('cam'); c=bpy.data.objects.new('cam',cd); sc.collection.objects.link(c); sc.camera=c; cd.lens=lens; cd.dof.use_dof=True; cd.dof.aperture_fstop=f; return c
def aim(c,fr,pos,to,focus=None,roll=0):
    p,t=Vector(pos),Vector(to); c.location=p; c.rotation_mode='QUATERNION'; q=(t-p).to_track_quat('-Z','Y')@Euler((0,0,roll)).to_quaternion()
    if c.get('q'): q.make_compatible(Vector(c['q']) and __import__('mathutils').Quaternion(c['q']))
    c['q']=list(q); c.rotation_quaternion=q; c.keyframe_insert('location',frame=fr); c.keyframe_insert('rotation_quaternion',frame=fr); c.data.dof.focus_distance=focus or (t-p).length; c.data.dof.keyframe_insert('focus_distance',frame=fr)
def bake(o,n0,n1,fn):
    """fn(sec)->(loc,euler,scale)"""
    for f in range(n0,n1+1):
        l,r,s=fn(f/FPS); o.location=l; o.rotation_euler=r; o.scale=(s,)*3
        for p in('location','rotation_euler','scale'): o.keyframe_insert(p,frame=f)
def lights(k=1,rim=1):
    area('key',(-4.5,-6,8),(0,0,1.2),3.2,950*k,(1,.97,.92)); area('rim',(5.5,2.2,6),(0,0,1.6),2.4,800*rim,(1,.92,.8)); area('strip',(4.4,-4,2.6),(0,0,1.5),.7,220*k,(1,1,1),5)
R90=math.pi/2
# ------------------------------------------------------------ A + B : the questions pile up
def pile():
    random.seed(5); stage(); B=bottle(); B.location=(.42,.35,0); lights()
    for t,z in (('زبونك',4.87),('ما ينتظر',3.94)): me,_,_=text_mesh(t,800,.72,.05,.01); obj(me,'wall '+t,m('wallink','#1b1612',.7),None,(0,3.4,z),(R90,0,0))
    W=['بكم؟','متوفر؟','بكم؟','وين موقعكم؟','بكم؟','كم السعر؟','بكم؟','توصلون؟']
    ev=[(0,'بكم؟',1.22,-.52,-.74)]+[(k*BEAT-.17,t,sc_,x,y) for k,t,sc_,x,y in ((.8,'بكم؟',.86,-.66,-.80),(1.5,'كم السعر؟',.57,.50,-1.10),(2.1,'متوفر؟',.72,-.50,-.82),(2.6,'بكم؟',.76,.86,-1.05),(3.1,'بكم؟',.70,.80,-1.08))]
    TZ=[(.70,-4),(1.73,4),(.30,2),(2.51,-3),(.97,-5),(1.69,4)]; NT=len(ev)
    t=H[1]-.32; i=0
    while t<CARD-.30: ev.append((t,W[i%8],random.uniform(.85,1.3) if W[i%8]!='وين موقعكم؟' else .85,random.uniform(-2.5,2.5),random.uniform(-1.4,-.7))); t+=max(.032,.10-.012*i); i+=1
    for fr in range(0,round(H[2]*FPS)+2):
        q=fr/FPS-.26; B.rotation_euler=(-.10*max(-.2,kick(q,1.6,15,6)),.05*kick(q,1.5,17,6),math.radians(-18)+.10*kick(q,1,13,6)); B.keyframe_insert('rotation_euler',frame=fr)
    f=f'{HERE}/sim/pile.json'; O=[]
    for k,(t0,t,s,x,y) in enumerate(ev): O.append(bubble(t,s,both=True))
    if not os.path.exists(f) or arg('resim',''):
        bpy.ops.rigidbody.world_add(); rw=sc.rigidbody_world; rw.substeps_per_frame=24; rw.solver_iterations=30; sc.gravity=(0,0,-20); N=int((CARD+.25)*FPS)+1; sc.frame_end=N; rw.point_cache.frame_end=N
        def rb(o,ty,sh,**kw):
            bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.rigidbody.object_add(type=ty); o.select_set(False); r=o.rigid_body; r.collision_shape=sh; r.friction=.75; r.restitution=.18; r.use_margin=True; r.collision_margin=.004
            for a,v in kw.items(): setattr(r,a,v)
        def box(n,l,d):
            bpy.ops.mesh.primitive_cube_add(size=1,location=l); o=bpy.context.object; o.name=n; o.scale=d; bpy.context.view_layer.update(); rb(o,'PASSIVE','BOX'); return o
        box('fl',(0,0,-.5),(30,30,1)); box('fr',(0,-2.2,10),(30,1,30)); box('bk',(0,1.6,10),(30,1,30)); box('l',(-3.9,0,10),(1,30,30)); box('r',(3.9,0,10),(1,30,30)); bb=box('bt',(.42,.35,1.1),(1.46,.74,2.2)); bb.rotation_euler.z=math.radians(-18); bb=box('bt2',(.42,.35,2.65),(.68,.68,.95)); bb.rotation_euler.z=math.radians(-18)
        for k,((t0,t,s,x,y),o) in enumerate(zip(ev,O)):
            rb(o,'ACTIVE','CONVEX_HULL',mass=s**3,angular_damping=.8,linear_damping=.02); f0=int(t0*FPS)+1; v=7; z=9.5
            if k<NT:
                zr,tl=TZ[k]; fall=.13 if k==0 else .17; hh=1.05 if k==0 else 3.4
                def f1(t,x=x,y=y,zr=zr,tl=tl,t0=t0,fall=fall,hh=hh,k=k):
                    u=(t-t0)/fall; q=t-t0-fall; b=.34 if k==0 else .15; z=zr+hh*(1-cl(u)**1.5) if u<1 else zr+b*math.sin(math.pi*cl(q/.24))*(q<.24)+b*.22*math.sin(math.pi*cl((q-.24)/.14))*(.24<=q<.38)
                    for w,(e0,*_) in enumerate(ev[:NT]):  # the stack below gives a little when the next one lands on it
                        q2=t-e0-.17
                        if q2>0 and ((k in(0,1) and w in(1,3) and w>k) or (k in(2,4) and w in(4,5) and w>k)): z-=.035*math.exp(-q2*9)*math.sin(min(q2*26,math.pi*4))
                    st=out(q/.5) if q>0 else 0
                    if k==0:  # opening: the question fills the screen, then slams back into the product
                        q=t-.26
                        if q<0: v=inn((t-.10)/.16); return ((lerp(-.10,x,v),lerp(-3.75-.8*t,y,v),lerp(2.02,z,v) if v else 2.02),(math.radians(lerp(88,82,v)),math.radians(lerp(3,-9,v)),math.radians(5*v)),1)
                        st=out(q/.5); z=zr+.30*math.sin(math.pi*cl(q/.26))*(q<.26)+.06*math.sin(math.pi*cl((q-.26)/.14))*(.26<=q<.40)
                    return ((x,y,z),(math.radians(lerp(86,82,st)),math.radians(lerp(tl*2.4,tl,st)+(5*math.exp(-q*7)*math.sin(q*22) if q>0 else 0)),math.radians(5 if x<0 else -4)),1)
                bake(o,max(0,f0-1),round(H[1]*FPS)+2,lambda t:f1(t-1/FPS)); r=o.rigid_body; r.kinematic=True; r.keyframe_insert('kinematic',frame=round(H[1]*FPS)); r.kinematic=False; r.keyframe_insert('kinematic',frame=round(H[1]*FPS)+1); continue
            e=Euler((math.radians(random.uniform(70,92)),math.radians(random.uniform(-14,14)),math.radians(random.uniform(-12,12))))
            o.rotation_euler=e; r=o.rigid_body
            for q in range(3): o.location=(x,y,z+v/FPS*(1-q)); o.keyframe_insert('location',frame=f0-1+q)
            r.kinematic=True; r.keyframe_insert('kinematic',frame=f0); r.kinematic=False; r.keyframe_insert('kinematic',frame=f0+1)
        D=[[] for _ in O]
        for fr in range(1,N+1):
            sc.frame_set(fr); dg=bpy.context.evaluated_depsgraph_get()
            for k,o in enumerate(O): D[k].append([round(v,5) for r in o.evaluated_get(dg).matrix_world for v in r])
        json.dump(D,open(f,'w')); 
        for o in list(sc.objects):
            if o.rigid_body: bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.rigidbody.object_remove(); o.select_set(False)
        bpy.ops.rigidbody.world_remove()
        for n in('fl','fr','bk','l','r','bt','bt2'): bpy.data.objects.remove(bpy.data.objects[n])
        for o in O: o.animation_data_clear()
    D=json.load(open(f))
    for (t0,*_),o,d in zip(ev,O,D):
        o.rotation_mode='QUATERNION'; pq=None; f0=int(t0*FPS)
        for i,v in enumerate(d):
            if i<f0-1: continue
            mw=Matrix([v[j:j+4] for j in(0,4,8,12)]); l,q,_=mw.decompose(); 
            if pq: q.make_compatible(pq)
            pq=q; o.location=l; o.rotation_quaternion=q; o.keyframe_insert('location',frame=i); o.keyframe_insert('rotation_quaternion',frame=i)
        for ob in(o,*o.children):
            ob.hide_render=True; ob.keyframe_insert('hide_render',frame=-1); ob.hide_render=False; ob.keyframe_insert('hide_render',frame=max(0,f0-1))
    return ev,O
def A():
    pile(); c=cam(62,1.5); N=int(H[1]*FPS)
    for f in range(-1,N+2):
        t=f/FPS; k=t/H[1]; sh=.10*kick(t-.26,1,70,8); aim(c,f,(lerp(-.16,.10,io(k)),-10.9+lerp(0,.9,out(k*1.2)),2.2+sh),(0,0,1.93+sh*.6),lerp(6.9,10,io((t-.10)/.2)))
    return 0,round(H[1]*FPS)
def Bs():
    pile(); c=cam(50,2.4); 
    n0,n1=round(H[1]*FPS),round(CARD*FPS)
    for f in range(n0-1,n1+2):
        t=f/FPS-H[1]; k=t/3.1; sh=.09*math.exp(-t*7)*math.sin(t*70)+.07*cl((f/FPS-H[2]+.5)/.5)**2*math.sin(t*95); aim(c,f,(lerp(.5,-.3,k)+sh*.5,-14.3-1.0*k,3.4+.5*k+sh),(0,0,3.75+.25*k+sh*.6),13.4)
    return n0,n1
# ------------------------------------------------------------ helpers
def tex(p,alpha=True):
    im=bpy.data.images.load(p); mt=bpy.data.materials.new(os.path.basename(p)); mt.use_nodes=True; n=mt.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=im; t.extension='CLIP'; n.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45
    if alpha: n.links.new(t.outputs[1],b.inputs['Alpha'])
    return mt,b,t
def plane(n,w,h,mt,par=None,loc=(0,0,0),rot=(0,0,0)):
    me=bpy.data.meshes.new(n); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
    return obj(me,n,mt,par,loc,rot)
def phone(first=None,sc_=1):
    first=first or f'{HERE}/seq/{round(H[2]*FPS):04d}.jpg'
    P=bpy.data.objects.new('phone',None); sc.collection.objects.link(P); w,h=1.78,3.72
    b=obj(slab('body',w,h,.30,.19,.045),'body',m('titan','#8d8a86',.28,1),P,(0,0,h/2),(R90,0,0)); smooth(b,40)
    g=obj(slab('glass',w-.05,h-.05,.28,.02,.006),'front',m('black','#050505',.12,coat=1),P,(0,-.096,h/2),(R90,0,0)); smooth(g,40)
    sw=w-.13; sh=sw*844/390
    me=slab('scr',sw,sh,.235,.004,.001); u=me.uv_layers.new(name='scr'); me.uv_layers.active=u; u.active_render=True
    for lp in me.loops: v=me.vertices[lp.vertex_index].co; u.data[lp.index].uv=(v.x/sw+.5,v.y/sh+.5)
    mt,bs,t=tex(first,False); n=mt.node_tree; bs.inputs['Base Color'].default_value=(0,0,0,1)
    for l in list(n.links): 
        if l.to_node==bs: n.links.remove(l)
    n.links.new(t.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=1.04; bs.inputs['Roughness'].default_value=.3; bs.inputs['Specular IOR Level'].default_value=.25
    t.extension='EXTEND'; t.image.source='SEQUENCE'; iu=t.image_user; iu.use_auto_refresh=True; iu.frame_duration=5000; iu.frame_start=1; iu.frame_offset=0
    obj(me,'screen',mt,P,(0,-.108,h/2),(R90,0,0)); obj(slab('isl',.42,.115,.057,.004,.001),'island',m('black','#050505',.12,coat=1),P,(0,-.112,h/2+sh/2-.12),(R90,0,0))
    bk=obj(slab('back glass',w-.05,h-.05,.28,.02,.006),'back',m('backg','#26221f',.35,coat=.6),P,(0,.096,h/2),(R90,0,0)); smooth(bk,40)
    cb=obj(slab('cam',.74,.78,.2,.06,.02),'camera bump',m('backg','#26221f',.35),P,(.44,.12,h-.52),(R90,0,0)); smooth(cb,40)
    for x,z in((.62,h-.36),(.62,h-.70),(.27,h-.53)):
        bpy.ops.mesh.primitive_cylinder_add(radius=.135,depth=.06,vertices=40,location=(x,.165,z),rotation=(R90,0,0)); o=bpy.context.object; o.data.materials.append(m('black','#050505',.12,coat=1)); o.parent=P; smooth(o,40)
        bpy.ops.mesh.primitive_torus_add(major_radius=.135,minor_radius=.014,location=(x,.195,z),rotation=(R90,0,0)); o=bpy.context.object; o.data.materials.append(m('titan','#8d8a86',.28,1)); o.parent=P
    P.scale=(sc_,)*3; return P
PS=1.25; kick=lambda q,a=1,w=16,d=6: a*math.exp(-d*q)*math.sin(w*q) if q>0 else 0
def show(o,a,b=None):
    for ob in(o,*o.children_recursive):
        for v,fr in((True,-1),(False,a))+(((True,b),) if b else ()): ob.hide_render=v; ob.keyframe_insert('hide_render',frame=fr)
def pop(text,size,mt,t0,loc,t1=None,w=800,n0=0,n1=1):
    me,_,_=text_mesh(text,w,size,.07,.011); o=obj(me,text,mt,None,loc,(R90,0,0))
    bake(o,n0,n1,lambda t:(loc,(R90+.5*(1-out((t-t0)/.3)),0,0),max(.001,back((t-t0)/.30,1.9)*(1-inn((t-t1)/.12) if t1 else 1)))); return o
# ------------------------------------------------------------ C : the website breaks out of the pile
def C():
    ev,O=pile(); q0=H[2]; n0,n1=round(q0*FPS),round(H[3]*FPS); rr=random.Random(11); D=json.load(open(f'{HERE}/sim/pile.json'))
    for o in list(bpy.data.objects):
        if o.name.startswith('wall'): o.hide_render=True
        elif o.parent and o.parent.name=='bottle': o.keyframe_insert('hide_render',frame=n0-2); o.hide_render=True; o.keyframe_insert('hide_render',frame=n0+8)
    for o,d in zip(O,D):
        for ob in(o,*o.children): ob.animation_data_clear(); ob.hide_render=False
        v=d[n0]; mw=Matrix([v[j:j+4] for j in(0,4,8,12)]); p,q,_=mw.decompose(); sx=1 if p.x>=0 else -1; dl=.012*max(0,p.z)+rr.uniform(0,.02)
        vx=sx*(rr.uniform(8.5,11) if abs(p.x)<1.4 and p.z<5 else max(4.2,abs(p.x)*3.4+rr.uniform(0,3))); vy=-rr.uniform(.5,6.5) if abs(p.x)>.9 else rr.uniform(-2,1); vz=rr.uniform(5,10)+p.z*.9; ax=Vector((rr.uniform(-1,1),rr.uniform(-1,1),rr.uniform(-1,1))).normalized(); w=rr.uniform(3,9)*rr.choice((-1,1)); o.rotation_mode='QUATERNION'; pq=None
        for f in range(n0-1,n1+2):
            t=max(0,f/FPS-q0-dl); z=p.z+vz*t-9.5*t*t; T0=(vz+math.sqrt(vz*vz+38*max(.01,p.z-.25)))/19
            if t>T0: g=t-T0; z=.25+max(0,5*g-9.5*g*g)
            qq=__import__('mathutils').Quaternion(ax,w*min(t,T0+.2))@q
            if pq: qq.make_compatible(pq)
            pq=qq; o.location=(p.x+vx*t,p.y+vy*t,z); o.rotation_quaternion=qq; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    P=phone(sc_=PS)
    def fp(t): t-=q0+.11; u=cl(t/.32); z=lerp(-5.6,.55,out(u)) if u<1 else .55*(1-inn((t-.32)/.20)); z=max(z,0) if t>.52 else z; return ((0,-.55,z+.10*math.sin(math.pi*cl((t-.52)/.16))),(math.radians(-3)+.05*kick(t-.52,1,20,7),0,-2*math.pi*(1-io((t-.02)/.80))+math.radians(7)*out(t/1.2)),PS)
    bake(P,n0-1,n1+1,fp)
    pop('خلّ موقعك',.47,INK(),q0+1.0*BEAT,(0,-.3,5.90),n0=n0-1,n1=n1+1); ans=bubble('يرد عنك',.62,GREEN(),TINK(),'l',.62,.8); t1_=q0+1.7*BEAT
    bake(ans,n0-1,n1+1,lambda t:((0,-.45,5.16),(R90,math.radians(-3-8*math.exp(-max(0,t-t1_)*6)*math.cos(max(0,t-t1_)*20)),0),max(.001,back((t-t1_)/.32,2.0)))); show(ans,round(t1_*FPS))
    c=cam(50,2.4)
    for f in range(n0-1,n1+2):
        t=f/FPS-q0; p=io(t/1.0); sh=.16*math.exp(-t*5)*math.sin(t*60)+.08*kick(t-.63,1,60,8); k=t/2.24
        aim(c,f,(lerp(-.3,.15,p),lerp(-15.3,-12.3,p)+.5*k,lerp(3.9,3.4,p)+sh),(0,0,lerp(4.0,3.10,p)+sh*.6),lerp(14.2,11.0,p))
    return n0,n1
# ------------------------------------------------------------ D : the customer asks, the website answers (real screen recording)
QA=[('بكم؟','680 درهم',.52,3.30,2.12,1),('توصلون؟','خلال 24 ساعة',2.10,1.28,2.12,-1),('كيف أطلب؟','من الموقع',.38,2.35,2.12,1)]  # question, answer, z on screen, z of answer, camera z, side
def D():
    stage(); lights(); area('front',(0,-9,5),(0,0,2.3),4,160,(1,.97,.93)); q0=H[3]; n0,n1=round(q0*FPS),round(H[4]*FPS); P=phone(sc_=PS); C4=4*BEAT
    def fp(t):
        s=t-q0; i=int(cl(s/C4,0,2.999)); hit=s-i*C4-2*BEAT; sd=QA[i][5]; pv=QA[i-1][5] if i else 1; a=lerp(pv,sd,io((s-i*C4)/.7))*7
        return ((0,-.55+.16*max(0,kick(hit,1.4,13,7)),0),(math.radians(-3)-.085*max(-.3,kick(hit,1.5,13,6)),0,math.radians(a)+.05*kick(hit,sd,15,6)),PS)
    bake(P,n0-1,n1+1,fp)
    for i,(q,an,zs,za,zc,sd) in enumerate(QA):
        t0=q0+i*C4; hit=t0+2*BEAT; Q=bubble(q,.62,INK(),CREAM(),'l' if sd>0 else 'r'); zq=3.30
        def fq(t,t0=t0,hit=hit,zs=zs,zq=zq,sd=sd):
            u=(t-t0+.08)/.26; k=inn((t-hit+.20)/.20); z=lerp(zq+3.2,zq,back(u,1.7) if u>0 else 0)+.03*math.sin(t*5)
            return ((lerp(.12*sd,0,k),lerp(-1.35,-.72,k),lerp(z,zs,k)),(R90-.12+.35*k,math.radians(-5*sd)*(1-k),math.radians(6*sd)),lerp(1,.04,k**1.6))
        bake(Q,n0-1,n1+1,fq); show(Q,round((t0-.08)*FPS),round(hit*FPS)+1)
        A_=bubble(an,.60 if i!=1 else .50,GREEN(),TINK(),'r' if sd>0 else 'l'); ta=hit+(.95 if i==0 else .62 if i==1 else 1.75)*BEAT; te=t0+C4+(9 if i==2 else -.02)
        def fa(t,ta=ta,te=te,zs=zs,za=za,sd=sd):
            u=out((t-ta)/.32); return ((lerp(0,-.06*sd,u),lerp(-.72,-1.45,u),lerp(zs,za,u)+.025*math.sin(t*4)),(R90-.08,math.radians(4*sd)*(1+1.2*math.exp(-max(0,t-ta)*6)*math.cos(max(0,t-ta)*20)),math.radians(5*sd)),max(.02,back((t-ta)/.34,2.0)*(1-inn((t-te+.14)/.14))))
        bake(A_,n0-1,n1+1,fa); show(A_,round(ta*FPS),round(te*FPS)+1 if i<2 else None)
    c=cam(56,2.6)
    for f in range(n0-1,n1+2):
        s=f/FPS-q0; i=int(cl(s/C4,0,2.999)); e=io((s-i*C4)/.75); sd=lerp(QA[i-1][5] if i else 0,QA[i][5],e); zc=lerp(QA[i-1][4] if i else 2.40,QA[i][4],e); hit=s-i*C4-2*BEAT; sh=.03*kick(hit,1,60,9); u=cl(hit/1.0); d=lerp(10.0,9.45,out(u)*(1-inn((s-(i+1)*C4+.3)/.3) if i<2 else 1))
        aim(c,f,(-.95*sd,-d-.5,zc+.42+sh),(0,-.4,zc+sh*.6),d-.35)
    return n0,n1
# ------------------------------------------------------------ F : one phone, five of the studio's own sites
SITES=[('batla','محل ورد','#f2b8c2'),('khatwa','محل أحذية','#ef9f6e'),('volt','إلكترونيات','#c7df5a'),('qahwa-house','كوفي','#7fb9b0'),('shahda','محل عسل','#efc163'),]
def F():
    sd=stage(); lights(); area('front',(0,-9,5),(0,0,2.3),4,160,(1,.97,.93)); q0=H[4]; n0,n1=round(q0*FPS),round(H[5]*FPS); P=phone(sc_=PS); S2=2*BEAT; mt=M['sand'].node_tree.nodes['Principled BSDF'].inputs['Base Color']
    def fp(t):
        s=t-q0; i=int(cl(s/S2,0,4.999)); q=s-i*S2; u=cl((q+.0)/.46); hop=.55*math.sin(math.pi*cl(q/.40)); a0=7 if i==0 else (6 if i%2 else -6); a1=-6 if i%2==0 else 6
        return ((0,-.55,hop+.05*math.sin(math.pi*cl((q-.40)/.14))),(math.radians(-3),0,math.radians(lerp(a0,a1+360,out(u)*.985+.015*cl(q/S2)) if u<1 else a1)+.03*kick(q-.40,1,18,6)),PS)
    bake(P,n0-1,n1+1,fp)
    for i,(k,nm,col) in enumerate(SITES):
        t0=q0+i*S2; pop(nm,.50,m('sign','#16120f',.5),t0+.26,(0,-.4,5.28),t0+S2-.02 if i<4 else None,n0=n0-1,n1=n1+1)
        mt.default_value=(*lin(SITES[i-1][2] if i else SAND),1); mt.keyframe_insert('default_value',frame=round(t0*FPS)); mt.default_value=(*lin(col),1); mt.keyframe_insert('default_value',frame=round(t0*FPS)+5)
    c=cam(56,2.6)
    for f in range(n0-1,n1+2):
        s=f/FPS-q0; i=int(cl(s/S2,0,4.999)); q=s-i*S2; e=out(s/.8); d=lerp(9.6,10.9,e)-.35*out(q/1.1); sh=.035*kick(q-.40,1,60,9)
        aim(c,f,(lerp(-.95,.35*math.sin(s*1.1),e),-d-.5,lerp(2.2,3.0,e)+sh),(0,-.4,lerp(2.12,2.86,e)+sh*.6),d-.3)
    return n0,n1
# ------------------------------------------------------------ E : and yours?
def E():
    stage(); lights(); area('front',(0,-9,5),(0,0,2.3),4,120,(1,.97,.93)); q0=H[5]; n0,n1=round(q0*FPS),round(END*FPS); Z0=2.92
    pl=obj(slab('plinth',4.0,Z0+1,.16,1.6,.05),'plinth',m('stone','#e6d5bb',.55),None,(0,.5,(Z0-1)/2),(R90,0,0)); smooth(pl,40)
    P=phone(sc_=1)
    def fp(t): q=t-q0; u=out(q/.5); return ((0,.35,Z0+.5*math.sin(math.pi*cl(q/.42))),(math.radians(-3),0,math.radians(lerp(6,354,u))+math.radians(4)*math.sin(q*1.3)*u),1)
    bake(P,n0-1,n1+1,fp); K_=.56
    PR='من 300 إلى 800 درهم'; G=bubble('وموقعك بكم؟',K_,INK(),CREAM(),'l',.62,.7,back=PR,bs=.54); b2=bubble(PR,K_,GREEN(),TINK(),'r',.54,.7,back='وموقعك بكم؟',bs=.62); b2.parent=G; b2.location=(0,0,-.17*K_); b2.rotation_euler=(0,math.pi,0)
    fl=q0+2*BEAT
    def fn(t):
        u=cl((t-q0-.02)/.18); z=lerp(7.5,2.74,u*u); s=t-q0-.20
        if s>0: z=2.74+.18*math.sin(math.pi*cl(s/.24))*(s<.24)
        x=cl((t-fl+.12)/.62); a=math.pi*back(x,1.3); return ((0,-.85-1.2*math.sin(math.pi*x),z),(R90,math.radians(-4*(1-cl(s*3))),a),1)
    bake(G,n0-1,n1+1,fn)
    def grow(t,w,size,mt,n,t0,z):
        me,_,_=text_mesh(t,w,size,.022,.004); o=obj(me,n,mt,None,(0,-.32,z),(R90,0,0))
        bake(o,n0-1,n1+1,lambda t:((0,-.32,z-.2*(1-out((t-t0)/.35))),(R90,0,0),max(.001,back((t-t0)/.34,1.8))))
    grow('Fakhry Studio',700,.42,TINK(),'brand',q0+3*BEAT-.08,2.06); grow('مواقع للمحلات',700,.36,TINK(),'what',q0+3.5*BEAT-.08,1.60)
    B=bubble('راسلنا',.80,GREEN(),TINK(),'l',.62,1.3); t0=q0+4.5*BEAT
    def f2(t):
        u=cl((t-t0+.22)/.22); q=t-t0; pu=1+.045*max(0,math.sin((q-BEAT)*2*math.pi/(2*BEAT)))*(q>BEAT)
        return ((0,lerp(-10.5,-.62,u),lerp(-.6,.97,out(u))+.07*math.sin(math.pi*cl(q/.22))*(0<q<.22)),(R90+lerp(-.5,0,u),0,math.radians(-3*math.exp(-max(0,q)*6)*math.cos(q*18))),pu)
    bake(B,n0-1,n1+1,f2); show(B,round((t0-.22)*FPS)); c=cam(56,2.8)
    for f in range(n0-1,n1+2):
        t=f/FPS-q0; k=t/4.76; sh=.05*kick(t-.2,1,60,8); aim(c,f,(lerp(.5,-.12,out(k)),-14.5+.5*k,3.45+sh),(0,0,3.06+sh*.6),13.9)
    return n0,n1
n0,n1={'F':F,'A':A,'B':Bs,'C':C,'D':D,'E':E}[SHOT](); sc.frame_start,sc.frame_end=n0,n1-1
if arg('save',''): bpy.ops.file.pack_all() if arg('pack','') else 0; bpy.ops.wm.save_as_mainfile(filepath=f'{HERE}/blend/{SHOT}.blend',compress=True)
O=arg('out','out'); os.makedirs(O,exist_ok=True); W,K=map(int,arg('w','0/1').split('/')); F=arg('f',f'{n0}:{n1}'); print('RANGE',SHOT,n0,n1)
fs=[int(x) for x in F.split(',')] if ':' not in F else list(range(*map(int,F.split(':'))))
CR=arg('crop','')
if CR: a_,b_=map(float,CR.split(',')); sc.render.use_border=sc.render.use_crop_to_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=0,1,1-b_,1-a_
for f in fs[W::K]:
    p=os.path.abspath(f'{O}/{f:04d}.jpg')
    if os.path.exists(p): continue
    t=time.time(); sc.frame_set(f); sc.render.filepath=p[:-4]+'.t.jpg'; bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.t.jpg',p); print('F',f,round(time.time()-t,1),flush=True)
