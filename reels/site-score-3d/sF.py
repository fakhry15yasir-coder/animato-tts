from lib import *
N=66;s=reset(frames=N,samples=8);K=1/200
obj('fl',[(-40,-40,-.02),(40,-40,-.02),(40,40,-.02),(-40,40,-.02)],[(0,1,2,3)],mat(hx('#2f66ff'),rough=.55,spec=.3))
W=772*K;rig=empty('rig');base=rbox(4.36,5.75,.14,.06,4,[mat(hx('#dfe8ff'),rough=.4,coat=.3)],rig);base.location=(0,0,.07)
def slab(w,h,th,r,top,side,p):
    """rounded card lying flat, top textured"""
    o=card(w,h,r,th,mat(img=top,rough=.35,coat=.3),side,side,p);bv=o.modifiers.new('b','BEVEL');bv.width=.018;bv.segments=3;bv.limit_method='ANGLE';bv.angle_limit=.9
    o.rotation_euler=(-math.pi/2,0,0);return o
wh=mat(hx('#ffffff'),rough=.35,coat=.3);gr=mat(hx('#0f7a58'),rough=.25,coat=.5);s.render.use_persistent_data=False;R=[];Y=[2.2,1.12,.04,-1.04]
for i,y in enumerate(Y):
    h=empty('h',rig);h.location=(0,y,.3);o=slab(W,176*K,.16,.2,f'tx/p{i}.png',wh,h);R.append((h,y))
bh=empty('bh',rig);bh.location=(0,-2.2,.36);slab(W,158*K,.34,.39,'tx/p4.png',gr,bh)
def ringpts(w,h,r,z):
    P=[]
    for cx,cy,a0 in((w-r,h-r,0),(-w+r,h-r,90),(-w+r,-h+r,180),(w-r,-h+r,270)):
        for k in range(10):
            a=math.radians(a0+10*k);P.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
    return P
ring=empty('ring',R[2][0]);tube(ringpts(W/2+.03,176*K/2+.03,.22,.02),.05,gr,ring,True)
dot=empty('dot',R[2][0]);dot.location=(W/2-(38+25)*K,0,.09);bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=.085);[setattr(f,'smooth',True) for f in bm.faces];me=bpy.data.meshes.new('d');bm.to_mesh(me);bm.free();me.materials.append(gr);link(bpy.data.objects.new('d',me),dot)
# arrow pointer
cur=empty('cur');A=[(0,0),(0,-.92),(.21,-.72),(.36,-1.06),(.53,-.98),(.38,-.65),(.66,-.65)]
def poly(P,sc,z,th,m,bv):
    c=bpy.data.curves.new('a','CURVE');c.dimensions='2D';c.fill_mode='BOTH';sp=c.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=True
    for q,a in zip(sp.points,P):q.co=(a[0],a[1],0,1)
    c.extrude=th;c.bevel_depth=bv;c.bevel_resolution=3;c.materials.append(m);o=link(bpy.data.objects.new('a',c),cur);o.location=(0,0,z);o.scale=(sc,sc,1);return o
poly(A,1,0,.05,mat(hx('#17110f'),rough=.25,coat=.5),.075);poly(A,1,.07,.05,mat(hx('#ffffff'),rough=.25,coat=.5),.012)
c=cam(50);c.data.dof.use_dof=True;c.data.dof.aperture_fstop=.6
area((-5,3,7),(0,0,0),3,820,(1,.98,.96));area((6,-4,4),(0,0,0),3,240,(.8,.88,1));world((1,1,1),(.75,.85,1),.75)
F_=[(0,None)]
def f(t):
    O=[]
    for i,(h,y) in enumerate(R+[(bh,-2.2)]):
        u=eo(cl((t-.03*i+.06)/.62));z0=.3 if i<4 else .36;pr=0
        if i==2:pr=.09*math.sin(math.pi*seg(t,.86,1.02))
        if i==4:pr=.2*io2(seg(t,1.66,1.74))-.2*o3(seg(t,1.76,1.9))
        h.location=(mix((1.6 if i%2 else -1.6),0,u),y,z0+mix(2.6+.5*i,0,u)+(.13 if i==2 else 0)*bo(seg(t,.92,1.2))-pr);h.rotation_euler=(mix(.7,0,u),mix(-.5 if i%2 else .5,0,u),0);O.append(h)
    a=bo(seg(t,.93,1.18),2.4);ring.scale=(1,1,max(.001,a));ring.location=(0,0,.0 if a>.01 else -.3);dot.scale=(max(.001,a),)*3;O+=[ring,dot]
    k=keys(t,[(0,(3.6,-3.2,3.2)),(.42,(3.0,-2.6,2.6)),(.86,(-.28,-.06,.62)),(.93,(-.28,-.06,.5)),(1.1,(-.25,-.12,.85)),(1.58,(-1.6,-2.38,.95)),(1.67,(-1.6,-2.38,.62)),(1.74,(-1.6,-2.38,.45)),(1.9,(-3.2,-4.4,1.6))]);cur.location=k;cur.rotation_euler=(.12,-.16,.25);cur.scale=(.85,)*3;O.append(cur)
    e=io3(seg(t,0,1.02));e=eo(cl((t+.08)/1.05));L=mix((-2.6,-3.3,1.75),(.5,-6.9,10.6),e);T=mix((.6,.6,.35),(0,.85,.2),e)
    w=max(0,t-.3);L=(L[0]-1.5*w,L[1]+.25*w,L[2]-.55*w)
    m=io3(seg(t,1.12,1.68));L=mix(L,(0,-8.2,8.0),m);T=mix(T,(0,-.75,.3),m);p=i3(seg(t,1.78,2.13));L=mix(L,(1.6,-2.22,.95),p);T=mix(T,(1.6,-2.19,.3),p)
    look(c,L,T,mix(.42,0,e));fd=(Vector(L)-Vector(T)).length;c.data.dof.focus_distance=fd;c.data.keyframe_insert('dof.focus_distance',frame=round(t*30));O.append(c);return O
bake(f,N);run('F')
