import bpy,math,json,random,os,sys,bmesh
import numpy as np
from mathutils import Vector,Matrix,Euler,Quaternion
D=os.path.dirname(os.path.abspath(__file__));GL=json.load(open(f'{D}/glyphs.json'));COL=json.load(open(f'{D}/cols.json'))
lin=lambda c:tuple(((v/255/12.92) if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for v in c)
hx=lambda h:lin(tuple(int(h[i:i+2],16) for i in(1,3,5)))
def reset(fps=30,frames=30,samples=14,res=100):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=samples;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=3;c.transparent_max_bounces=6;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4
    r=s.render;r.resolution_x,r.resolution_y=1080,1920;r.resolution_percentage=res;r.fps=fps;r.use_motion_blur=True;r.motion_blur_shutter=.5;r.use_persistent_data=False;r.image_settings.file_format='PNG';r.image_settings.color_depth='8';r.image_settings.compression=30
    s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.look='None';s.frame_start=0;s.frame_end=frames-1
    return s
def link(o,p=None):
    bpy.context.scene.collection.objects.link(o)
    if p:o.parent=p
    return o
def empty(n='e',p=None):return link(bpy.data.objects.new(n,None),p)
_m={}
def mat(col=(1,1,1),rough=.5,metal=0,sheen=0,coat=0,aniso=0,img=None,emit=0,alpha=False,bump=0,bscale=30,trans=0,name='m',spec=.5,vec=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*col[:3],1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Sheen Weight'].default_value=sheen;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Anisotropic'].default_value=aniso;I['Transmission Weight'].default_value=trans;I['Specular IOR Level'].default_value=spec
    if img:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{D}/{img}' if not img.startswith('/') else img,check_existing=True);t.image.colorspace_settings.name='sRGB';t.extension='EXTEND';t.interpolation='Cubic' if False else 'Linear';nt.links.new(t.outputs['Color'],I['Base Color'])
        if alpha:nt.links.new(t.outputs['Alpha'],I['Alpha'])
        if emit:nt.links.new(t.outputs['Color'],I['Emission Color']);I['Emission Strength'].default_value=emit
    elif emit:I['Emission Color'].default_value=(*col[:3],1);I['Emission Strength'].default_value=emit
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bscale;n.inputs['Detail'].default_value=3;u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.05
        if vec:mp.inputs['Scale'].default_value=vec
        nt.links.new(tc.outputs['Object' if not vec else 'UV'],mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector']);nt.links.new(n.outputs['Fac'],u.inputs['Height']);nt.links.new(u.outputs[0],I['Normal'])
    return m
def grad(cols,axis='X',a=-1,b=1,rough=.28,coat=.6,ang=0,emit=0):
    """object-space colour ramp"""
    m=bpy.data.materials.new('g');m.use_nodes=True;nt=m.node_tree;P=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,ang,0);sx=nt.nodes.new('ShaderNodeSeparateXYZ');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=a;mr.inputs[2].default_value=b;cr=nt.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements
    while len(e)<len(cols):e.new(.5)
    for i,c in enumerate(cols):e[i].position=i/(len(cols)-1);e[i].color=(*hx(c),1)
    cr.color_ramp.interpolation='B_SPLINE' if len(cols)>3 else 'EASE'
    nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],sx.inputs[0]);nt.links.new(sx.outputs[axis],mr.inputs[0]);nt.links.new(mr.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],P.inputs['Base Color'])
    if emit:nt.links.new(cr.outputs[0],P.inputs['Emission Color']);P.inputs['Emission Strength'].default_value=emit
    lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;fm=nt.nodes.new('ShaderNodeMapRange');fm.inputs[1].default_value=.55;fm.inputs[2].default_value=.85;fm.inputs[3].default_value=coat*.3;fm.inputs[4].default_value=0;f2=nt.nodes.new('ShaderNodeMapRange');f2.inputs[1].default_value=.55;f2.inputs[2].default_value=.85;f2.inputs[3].default_value=.25;f2.inputs[4].default_value=0;nt.links.new(lw.outputs['Facing'],fm.inputs[0]);nt.links.new(lw.outputs['Facing'],f2.inputs[0]);nt.links.new(fm.outputs[0],P.inputs['Coat Weight']);nt.links.new(f2.outputs[0],P.inputs['Specular IOR Level'])
    P.inputs['Roughness'].default_value=rough;P.inputs['Coat Weight'].default_value=coat*.22;P.inputs['Coat IOR'].default_value=1.35;P.inputs['Specular IOR Level'].default_value=.08;P.inputs['Coat Roughness'].default_value=.06;m['mr']=1
    return m
HOT=['#ffa028','#ff5a26','#f01e58','#d8127a']
def obj(name,verts,faces,m=None,uv=None,smooth=True,p=None):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    if uv is not None:
        l=me.uv_layers.new(name='UVMap')
        for i,lp in enumerate(me.loops):l.data[i].uv=uv[lp.vertex_index]
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me)
    if m:me.materials.append(m)
    return link(o,p)
def rbox(w,d,h,r=.04,seg=4,mats=None,p=None,name='box'):
    """box centred at origin; mats=[side,top,bottom]; top face uv 0..1"""
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts)
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r,segments=seg,profile=.5,affect='EDGES');uv=bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        f.smooth=True;n=f.normal;f.material_index=1 if n.z>.9 and len(mats or[])>1 else 2 if n.z<-.9 and len(mats or[])>2 else 0
        for l in f.loops:
            c=l.vert.co;l[uv].uv=(c.x/w+.5,c.y/d+.5) if abs(n.z)>.5 else ((c.x/w+.5,c.z/h+.5) if abs(n.y)>.5 else (c.y/d+.5,c.z/h+.5))
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    for m in mats or[]:me.materials.append(m)
    o=bpy.data.objects.new(name,me);wn=o.modifiers.new('w','WEIGHTED_NORMAL');wn.keep_sharp=False
    return link(o,p)
def _poly(key,size):
    """glyph outlines as one clean shapely area, centred"""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    g=GL[key];x0,y0,x1,y1=g['b'];cx,cy=(x0+x1)/2,(y0+y1)/2;U=[]
    for G in g['c']:
        A=None
        for S in G:
            P=[]
            for s in S:
                q=s[1:];n=1 if s[0]=='L' else 14
                for k in range(n):
                    t=k/n;u=1-t
                    P.append(q[0] if s[0]=='L' else (tuple(u*u*q[0][i]+2*u*t*q[1][i]+t*t*q[2][i] for i in(0,1)) if s[0]=='Q' else tuple(u**3*q[0][i]+3*u*u*t*q[1][i]+3*u*t*t*q[2][i]+t**3*q[3][i] for i in(0,1))))
            P.append(S[-1][-1])
            if len(P)<3:continue
            p=Polygon([((x-cx)*size,(y-cy)*size) for x,y in P]).buffer(0);A=p if A is None else A.symmetric_difference(p)
        U.append(A.buffer(size*.0005))
    return unary_union(U),(x1-x0)*size,(y1-y0)*size
def text(key,size=1,depth=.2,bev=.02,m=None,p=None,name=None,res=10,thin=False):
    """extruded text facing -Y, centred, with rounded corners so the bevel never folds over itself"""
    A,w,h_=_poly(key,size);r=max(bev*1.25,.022*size)
    if thin:r=max(bev*1.1,.02*size)
    A=A.buffer(-r,quad_segs=10).buffer(r,quad_segs=10)
    A=A.buffer(r*.6,quad_segs=8).buffer(-r*.6,quad_segs=8).buffer(-bev,quad_segs=10).simplify(size*.0004)
    cu=bpy.data.curves.new(name or key,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    for g in(A.geoms if hasattr(A,'geoms') else [A]):
        for ring in[g.exterior,*g.interiors]:
            c=list(ring.coords)[:-1];sp=cu.splines.new('POLY');sp.points.add(len(c)-1);sp.use_cyclic_u=True;sp.use_smooth=True
            for q,(x,y) in zip(sp.points,c):q.co=(x,y,0,1)
    cu.extrude=depth/2-bev;cu.bevel_depth=bev;cu.bevel_resolution=5
    if m:cu.materials.append(m)
    h=link(bpy.data.objects.new(name or key,cu),p);h.rotation_euler=(math.pi/2,0,0);h['w']=w;h['h']=h_
    return h
def strip(pts,w,m,p=None,up=None,name='rib',wf=None,sub=1,th=.006):
    """ribbon: centre points, width direction per point"""
    n=len(pts);V=[];U=[];K=9
    for i,(c,d) in enumerate(pts):
        t=i/(n-1);W=(w*wf(t)) if wf else w;c=Vector(c);d=Vector(d).normalized()
        for k in range(K):
            s=k/(K-1)-.5;V.append(tuple(c+d*s*W));U.append((k/(K-1),t))
    F=[(i*K+k,i*K+k+1,(i+1)*K+k+1,(i+1)*K+k) for i in range(n-1) for k in range(K-1)]
    o=obj(name,V,F,m,U,True,p);so=o.modifiers.new('s','SOLIDIFY');so.thickness=th
    return o
def satin(c,rough=.44):
    m=mat(lin(c),rough=rough,sheen=.25,aniso=.4,bump=.1,bscale=2.2,vec=(5,.7,1),name='satin',spec=.4);return m
_g={}
def gift_mesh(g):
    """unit gift 1x1x.52 with a modelled satin bow; joined into one mesh so copies are cheap"""
    if g in _g:return _g[g]
    c=COL[g];rb=[min(255,int(v*(.93 if g in('wedding','mom','baby','bday') else .8))) for v in c['rib']];side=mat(lin(c['base']),rough=.52,bump=.05,bscale=60);top=mat(img=f'a/top-{g}.png',rough=.5,bump=.03,bscale=60);sa=satin(rb);H=.52
    P=[rbox(1,1,H,.022,3,[side,top,side])]
    # ribbon round the box
    e=.004;x0=0 if g!='wedding' else 0
    for ax in(0,1):
        L=[(-.5-e,-H/2-e),(-.5-e,H/2+e),(.5+e,H/2+e),(.5+e,-H/2-e)];pts=[]
        for a,b in zip(L[:-1],L[1:]):
            for t in np.linspace(0,1,8,endpoint=False):pts.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
        pts.append(L[-1]);pts=[((x,0,z),(0,1,0)) if ax==0 else ((0,x,z),(1,0,0)) for x,z in pts];P.append(strip(pts,.135,sa,th=.008))
    z=H/2+.012
    for s in(-1,1):
        q=[]
        for u in np.linspace(0,1,34):
            r=math.sin(math.pi*u)**.72;lift=.5-.5*math.cos(2*math.pi*u*.5);x=s*(.015+.36*r);zz=z+.035+.055*r+(.17*math.sin(math.pi*u)**1.1*(u**.8) if u>.0 else 0)
            zz=z+.03+(.02+.20*u*math.sin(math.pi*min(1,u*1.02))**.6 if u<1 else .02);y=.045*r*(1 if s>0 else 1)
            tw=.28*s*r;q.append(((x,y+.03*math.sin(u*6),zz),(math.sin(tw),math.cos(tw),.12*math.sin(u*5))))
        P.append(strip(q,.25,sa,wf=lambda t:.34+.86*math.sin(math.pi*t)**.7,th=.007))
        q=[]
        for u in np.linspace(0,1,20):
            a=math.radians(-52 if s>0 else -128);x=.40*u*math.cos(a)*1.12;y=.40*u*math.sin(a)*1.0;q.append(((x,y,z+.03+.045*math.sin(u*math.pi*1.6)*(1-u*.5)+.004*(1-u)),(-math.sin(a+.25*u*s),math.cos(a+.25*u*s),.25*math.sin(u*4+s))))
        P.append(strip(q,.15,sa,wf=lambda t:.45+.75*t**.6,th=.007))
    q=[]
    for u in np.linspace(0,1,16):
        a=math.pi*2*u;q.append(((.052*math.sin(a),0,z+.062+.058*math.cos(a)),(0,1,0)))
    P.append(strip(q,.105,sa,wf=lambda t:1+.12*math.sin(t*12),th=.012))
    dg=bpy.context.evaluated_depsgraph_get();bm=bmesh.new();mats=[]
    for o in P:
        ev=o.evaluated_get(dg);me=ev.to_mesh();me.transform(o.matrix_world);off=len(mats)
        k0=len(bm.faces);bm.from_mesh(me);bm.faces.ensure_lookup_table()
        for f in bm.faces[k0:]:f.material_index+=off
        mats+=[m for m in o.data.materials];ev.to_mesh_clear()
    me=bpy.data.meshes.new('gift-'+g);bm.to_mesh(me);bm.free()
    for m in mats:me.materials.append(m)
    for o in P:bpy.data.objects.remove(o)
    _g[g]=me;return me
def gift(g,p=None,s=1):
    o=link(bpy.data.objects.new('gift',gift_mesh(g)),p);o.scale=(s,s,s);return o
def cut(n,h=1,p=None):
    """cut-out product photo on a plane facing -Y"""
    im=bpy.data.images.load(f'{D}/a/{n}.webp',check_existing=True);w,hh=im.size;W=h*w/hh;m=mat(img=f'a/{n}.webp',alpha=True,rough=.6,emit=.35,spec=.2);return obj(n,[(-W/2,0,-h/2),(W/2,0,-h/2),(W/2,0,h/2),(-W/2,0,h/2)],[(0,1,2,3)],m,[(0,0),(1,0),(1,1),(0,1)],False,p)
def area(loc,tgt,size,power,col=(1,1,1),spread=None):
    l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=col
    o=link(bpy.data.objects.new('l',l));o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def world(top,bot,st=1,cam=None):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;b=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.6;mr.inputs[2].default_value=.8;cr.color_ramp.elements[0].color=(*bot,1);cr.color_ramp.elements[1].color=(*top,1);nt.links.new(tc.outputs['Generated'],sx.inputs[0]);nt.links.new(sx.outputs[2],mr.inputs[0]);nt.links.new(mr.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],b.inputs[0]);b.inputs[1].default_value=st
    if cam is not None:
        lp=nt.nodes.new('ShaderNodeLightPath');b2=nt.nodes.new('ShaderNodeBackground');b2.inputs[0].default_value=(*cam,1);mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);nt.links.new(b.outputs[0],mx.inputs[1]);nt.links.new(b2.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
    return w
def cam(lens=50):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_start=.02;o=link(bpy.data.objects.new('cam',c));bpy.context.scene.camera=o;return o
def look(o,loc,tgt,roll=0):
    q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll);o.matrix_world=Matrix.Translation(loc)@q.to_matrix().to_4x4();return o
# --- easing + baking
cl=lambda x,a=0,b=1:min(b,max(a,x))
mix=lambda a,b,t:a+(b-a)*t if not isinstance(a,(tuple,list,Vector)) else tuple(p+(q-p)*t for p,q in zip(a,b))
def seg(t,a,b):return cl((t-a)/(b-a))
eo=lambda x:1-2**(-10*x) if x<1 else 1
eio=lambda x:0 if x<=0 else 1 if x>=1 else (2**(20*x-10)/2 if x<.5 else (2-2**(-20*x+10))/2)
io3=lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2
io2=lambda x:2*x*x if x<.5 else 1-(-2*x+2)**2/2
o3=lambda x:1-(1-x)**3
i3=lambda x:x**3
def bo(x,s=1.7):return 1+(s+1)*(x-1)**3+s*(x-1)**2
def el(x,a=1,p=.4):return 0 if x<=0 else 1 if x>=1 else 2**(-9*x)*math.sin((x-p/4)*2*math.pi/p)*a+1
def keys(t,K):
    """[(time,value,ease)...] piecewise"""
    if t<=K[0][0]:return K[0][1]
    for (a,u,*_),(b,v,*e) in zip(K,K[1:]):
        if t<=b:return mix(u,v,(e[0] if e else io3)((t-a)/(b-a)))
    return K[-1][1]
def bake(fn,frames,sub=1):
    """fn(t) sets transforms and returns list of objects to key. linear keys each frame (+-1)"""
    for f in range(-1,frames+1):
        for o in fn(f/30):
            o.rotation_mode='QUATERNION' if o.rotation_mode=='QUATERNION' else o.rotation_mode
            for c in('location','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler','scale'):o.keyframe_insert(c,frame=f)
    lin_all()
def lin_all():
    for a in bpy.data.actions:
        for l in a.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points:k.interpolation='LINEAR'
def run(name):
    """python x.py -- still 3,10 | anim a b step"""
    s=bpy.context.scene;A=sys.argv[1:];out=f'{D}/r/{name}';os.makedirs(out,exist_ok=True);import time
    if A[0]=='draft':
        s.cycles.samples=5;s.cycles.max_bounces=2;T_=s.render.film_transparent;s.render.resolution_percentage=50 if T_ else 25;s.render.image_settings.file_format='PNG' if T_ else 'JPEG';os.makedirs(f'{D}/dr/{name}',exist_ok=True)
        for f in range(2*int(A[1] if len(A)>1 else 0),s.frame_end+1,2*int(A[2] if len(A)>2 else 1)):s.frame_set(f);s.render.filepath=f'{D}/dr/{name}/{f:04d}.{"png" if T_ else "jpg"}';bpy.ops.render.render(write_still=True)
        print('DRAFT',name)
    elif A[0]=='still':
        s.render.resolution_percentage=int(A[2]) if len(A)>2 else 50
        fr=[int(x) for x in A[1].split(',')];pre=f'{D}/t/{name}';os.makedirs(pre,exist_ok=True)
        for f in fr:
            t=time.time();s.frame_set(f);s.render.filepath=f'{pre}/{f:03d}.png';bpy.ops.render.render(write_still=True);print('STILL',f,round(time.time()-t,1),flush=True)
    else:
        a,b=(int(A[1]),int(A[2])) if len(A)>2 else (s.frame_start,s.frame_end)
        for f in range(a,b+1):
            p=f'{out}/{f:04d}.png'
            if os.path.exists(p):continue
            t=time.time();s.frame_set(f);s.render.filepath=p;bpy.ops.render.render(write_still=True);print('FRAME',name,f,round(time.time()-t,1),flush=True)

def card(w,h,r,th,mf,mb,edge,p=None):
    """rounded card standing up, front to -Y (mf) and back to +Y (mb)"""
    pt=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(9):
            a=math.radians(a0+k*90/8);pt.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    n=len(pt);bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap');A=[bm.verts.new((x,-th/2,z)) for x,z in pt];B=[bm.verts.new((x,th/2,z)) for x,z in pt]
    f=bm.faces.new(A[::-1]) ;f.material_index=0
    if f.calc_center_median and True:
        f.normal_update()
        if f.normal.y>0:f.normal_flip()
    for l in f.loops:l[uv].uv=(l.vert.co.x/w+.5,l.vert.co.z/h+.5)
    f=bm.faces.new(B);f.normal_update()
    if f.normal.y<0:f.normal_flip()
    f.material_index=1
    for l in f.loops:l[uv].uv=(.5-l.vert.co.x/w,l.vert.co.z/h+.5)
    for i in range(n):
        q=bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]));q.material_index=2;q.smooth=True
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[2:]);me=bpy.data.meshes.new('card');bm.to_mesh(me);bm.free()
    for m in(mf,mb,edge):me.materials.append(m)
    return link(bpy.data.objects.new('card',me),p)
def score(skip=None,p=None):
    """rolling score block: 2,4,6,8 out of ten on its four long sides"""
    e=empty('score',p);w=mat(hx('#ffffff'),rough=.32,coat=.5);rbox(2.36,1,1,.17,6,[w],e);gr=mat(hx('#5d534c'),rough=.45)
    for k,n in enumerate((2,4,6,8)):
        if n==skip:continue
        g=empty('face',e);g.rotation_euler=(-math.pi/2*k,0,0);a=text(f'd{n}',.84,.06,.012,grad(['#ff8a1f','#f0244f'],'Y',-.32,.32,rough=.3),g);b=text('/10',.62,.06,.012,gr,g);T=a['w']+b['w']+.1;a.location=(-T/2+a['w']/2,-.5,0);b.location=(T/2-b['w']/2,-.5,-.0)
    return e
def cyc(m,y0=-14,y1=7,h=14,r=4,w=40):
    P=[(y0,0)]+[(y1-r+r*math.sin(a),r-r*math.cos(a)) for a in np.linspace(0,math.pi/2,24)]+[(y1,h)];V=[(x,y,z) for y,z in P for x in(-w/2,w/2)];return obj('cyc',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],m)
def colkey(m,K):
    b=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
    for t,c in K:b.default_value=(*hx(c),1);b.keyframe_insert('default_value',frame=t*30)
def tube(pts,r,m,p=None,cyc=False):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=cyc
    for q,c in zip(sp.points,pts):q.co=(*c,1)
    cu.materials.append(m);sp.use_smooth=True;return link(bpy.data.objects.new('t',cu),p)
def simkeys(objs,npz,scale=None):
    """per-frame transforms from the physics run"""
    P,Q=npz['p'],npz['q']
    for i,o in enumerate(objs):
        o.rotation_mode='QUATERNION';prev=None
        for f in range(P.shape[0]):
            q=Quaternion(Q[f,i]);
            if prev is not None and prev.dot(q)<0:q.negate()
            prev=q;o.location=P[f,i];o.rotation_quaternion=q;o.keyframe_insert('location',frame=f-1);o.keyframe_insert('rotation_quaternion',frame=f-1)

def portal(img,x,z,w,h,y,t0,t1,frames):
    """image shown in screen space through a hole; rises between t0 and t1"""
    m=bpy.data.materials.new('po');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();tc=nt.nodes.new('ShaderNodeTexCoord');ti=nt.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(f'{D}/{img}');ti.extension='EXTEND';e=nt.nodes.new('ShaderNodeEmission');e.inputs['Strength'].default_value=1.0;o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(tc.outputs['Window'],ti.inputs[0]);nt.links.new(ti.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],o.inputs[0])
    p=obj('portal',[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],m,None,False);p.visible_shadow=False;p.visible_diffuse=False;p.visible_glossy=False
    for f in range(-1,frames+1):
        u=io3(seg(f/30,t0,t1));p.location=(x,y,z-h/2);p.scale=(1,1,max(.0001,u));p.keyframe_insert('location',frame=f);p.keyframe_insert('scale',frame=f)
    return p
