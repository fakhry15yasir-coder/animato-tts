from lib import *
N=39;s=reset(frames=N,samples=8)
cyc(mat(hx('#0f7a58'),rough=.7,spec=.25),y1=6)
P=[(-1.5,0,1.72),(-.55,0,.72),(1.55,0,3.05)]
def path(n=90):
    # rounded tick with a sweeping lead-in
    r=.4;cx,cz=-.5,.62+r*math.sqrt(2);q=r/math.sqrt(2);t0=(cx-q,0,cz-q);t1=(cx+q,0,cz-q)
    A=[(-4.6,-1.5,4.9),(-2.7,-.5,cz-q+(cx-q+2.7)+.1),(-1.4,0,cz-q+(cx-q+1.4)),t0,(t0[0]+.6,0,t0[2]-.6)];out=[]
    for i in range(3):
        p0,p1,p2,p3=[Vector(A[max(0,i+k)]) for k in(-1,0,1,2)]
        for u in np.linspace(0,1,14,endpoint=False):
            u=float(u);out.append(tuple(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)))
    for a in np.linspace(-.75*math.pi,-.25*math.pi,22):out.append((cx+r*math.cos(a),0,cz+r*math.sin(a)))
    ex=1.45
    for u in np.linspace(0,1,16)[1:]:out.append((t1[0]+(ex-t1[0])*u,0,t1[2]+(ex-t1[0])*u))
    return out
m=grad(['#ffb02e','#ff5a26','#f0245a'],'X',-1.6,1.6,rough=.22,coat=.8);tc=[n for n in m.node_tree.nodes if n.type=='TEX_COORD'][0];ge=m.node_tree.nodes.new('ShaderNodeNewGeometry');mp=[n for n in m.node_tree.nodes if n.type=='MAPPING'][0];m.node_tree.links.new(ge.outputs['Position'],mp.inputs[0]);tk=tube(path(),.30,m);cu=tk.data;cu.bevel_resolution=8;cu.use_fill_caps=True;cu.bevel_factor_mapping_start=cu.bevel_factor_mapping_end='SPLINE'
capm=[]
G=[('mom',-1.45,-1.9,.5,.68),('bday',1.35,-1.6,.42,.66),('baby',1.5,.9,.4,.6),('wedding',-1.5,1.2,.42,.62),('ramadan',.35,-2.1,.36,.55)];gs=[(gift(g,s=z),x,y,h,z,i) for i,(g,x,y,h,z) in enumerate(G)]
c=cam(48);c.data.shift_y=-.02;area((-5,-6,7),(0,0,1),3,950,(1,1,1));area((6,-3,3),(0,0,1),3,260,(1,.9,.75));world((1,1,1),(.8,1,.92),.7)
S=path();sp=[Vector(p) for p in S];ends=[link(bpy.data.objects.new('cap',bpy.data.meshes.new('c')))for _ in(0,1)]
for e in ends:
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=.293);[setattr(f,'smooth',True) for f in bm.faces];bm.to_mesh(e.data);bm.free();e.data.materials.append(m)
L_=[0]
for a,b in zip(sp,sp[1:]):L_.append(L_[-1]+(b-a).length)
TL=0
for i,p in enumerate(sp):
    if abs(p.y)<1e-6 and p.x>=-1.41:TL=L_[i]/L_[-1];break
def at(u):
    d=u*L_[-1]
    for i in range(len(sp)-1):
        if d<=L_[i+1]:return sp[i].lerp(sp[i+1],(d-L_[i])/max(1e-6,L_[i+1]-L_[i]))
    return sp[-1]
m2=m
def f(t):
    h=o3(seg(t,-.05,.46));tl=mix(0,TL,io3(seg(t,.10,.52)));cu.bevel_factor_start=tl;cu.bevel_factor_end=max(h,tl+.004);cu.keyframe_insert('bevel_factor_start',frame=round(t*30));cu.keyframe_insert('bevel_factor_end',frame=round(t*30))
    ends[0].location=at(tl);ends[1].location=at(max(h,tl+.004));R=ends[:]
    for o,x,y,z,sz,i in gs:
        a=el(cl((t-.34-i*.035)/.6),1,.42);o.scale=(max(.001,sz*a),)*3;o.location=(x,y,sz*.27+1.0*math.sin(math.pi*seg(t,.32+i*.035,.72+i*.035)));o.rotation_euler=(0,0,.5*i+2.2*(1-eo(seg(t,.3,.95))));R.append(o)
    q=eo(cl(t/.9));p=i3(seg(t,.98,1.3));look(c,mix(mix((-.9,-7.2,2.9),(.35,-9.6,3.1),q),(0,-2.0,1.9),p),(0.05,0,mix(1.95,1.8,p)));R.append(c);return R
bake(f,N);run('G')
