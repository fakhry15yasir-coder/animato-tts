from lib import *
N=51;s=reset(frames=N,samples=8)
# satin backdrop
n=520;xs=np.linspace(-7,7,n);X,Z=np.meshgrid(xs,xs)
W=X+.55*np.sin(Z*.55+.6)+.25*np.sin(Z*1.3+X*.4);H=.34*np.sin(W*2.1+.3*np.sin(Z*.8))+.2*np.sqrt(np.sin(W*3.3+1+.35*Z)**2+.03)+.09*np.sin(W*7.5+Z*1.1)
V=[(float(a),float(1.55+b),float(c2)) for a,b,c2 in zip(X.ravel(),-H.ravel(),Z.ravel())];Fc=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)]
sm=mat(hx('#e0144f'),rough=.33,sheen=.6,aniso=.35,spec=.7);bk=obj('satin',V,Fc,sm)
bx=empty('bx');g=gift('eid',bx,2.35)
pv=empty('pv');sw=empty('sw',pv);tg=empty('tg',sw);cd=mat(hx('#f6efe2'),rough=.6)
e=mat(hx('#fff4dd'),rough=.6);tc=card(2.35,2.35*9/16,.2,.05,mat(img='tx/tag0.png',rough=.55),mat(img='tx/tag1.png',rough=.45,coat=.2),e,tg);tc.location=(0,0,-1.35)
tube([(0,.95*(1-u)**2,.40-1.16*u-.12*math.sin(math.pi*u)) for u in np.linspace(0,1,16)],.022,cd,sw);ey=bpy.ops
tor=[(.09*math.cos(a),0,-.80+.09*math.sin(a)) for a in np.linspace(0,2*math.pi,28,endpoint=False)];tube(tor,.036,mat(hx('#d9a441'),rough=.25,metal=1),tg,True)
sc=score();c=cam(52);c.data.shift_y=-.05;c.data.dof.use_dof=True;c.data.dof.aperture_fstop=.3
area((-4,-6,5),(0,0,0),2.2,640,(1,.95,.9));kl=area((5,-3,3),(0,1,0),1.4,330,(1,.72,.6));area((0,-2,-5),(0,1,0),3,90,(1,.4,.6));world((1,.93,.9),(.8,.5,.55),.42)
def f(t):
    a=eo(cl((t+.12)/.8));out=i3(seg(t,1.30,1.72))
    bx.location=(0,.25,mix(-.35,.62,a)+.03*math.sin(t*2.2));bx.rotation_euler=(mix(1.5,1.12,a),mix(-.35,.05,a),mix(.9,-.12,a)+.10*t)
    pv.location=(bx.location.x,-1.42,bx.location.z-.12)
    u=t-.05;ang=.95*math.exp(-u*2.1)*math.cos(u*6.6) if u>0 else .95
    spin=2*math.pi-.55*math.exp(-t*3)*math.cos(t*7)+math.pi*io3(seg(t,.60,1.02));wob=.16*math.sin((t-1.02)*9)*math.exp(-(t-1.02)*4) if t>1.12 else 0
    sw.rotation_euler=(-.10*math.sin(t*4),ang*(1-out),0);tg.rotation_euler=(0,0,(spin+wob))
    tg.location=(0,-out*5.4,out*1.62);tg.scale=(1+out*.5,)*3
    v=seg(t,.68,1.08);y=-1.42;w=t-1.08;sq=1-.2*math.exp(-w*11)*math.cos(w*26) if w>0 else 1
    sc.location=(mix(3.4,0,eo(seg(t,.12,.6))),y,-2.13-.24*math.sin(math.pi*v)-out*3);sc.rotation_euler=(math.pi/2*(1+io2(v))-.06,0,.10*math.sin(t*2));sc.scale=(.72*(2-sq),.72,.72*sq)
    mz=eo(cl((t+.05)/.72));LL=(mix(.9,-.35,io2(seg(t,0,1.4)))*(1-out),-11.3+.35*t,mix(.9,.25,a)*(1-out));look(c,mix((.55,-3.1,1.25),LL,mz),mix((0,-.4,.85),(0,0,0),mz),mix(.35,0,mz));c.data.dof.focus_distance=mix(2.7,9.75,mz);c.data.dof.keyframe_insert('focus_distance',frame=round(t*30))
    return[bx,pv,sw,tg,sc,c]
bake(f,N);run('D')
