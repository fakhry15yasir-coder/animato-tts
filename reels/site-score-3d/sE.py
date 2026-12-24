from lib import *
N=63;s=reset(frames=N,samples=8)
cyc(mat(hx('#ffc22e'),rough=.7,spec=.25),y1=9)
W,D,H=1.42,1.0,1.3;pk=mat(hx('#f0245a'),rough=.28,coat=.35);bk=empty('bk')
def rr(w,d,r,z,n=8):
    P=[]
    for cx,cy,a0 in((w-r,d-r,0),(-w+r,d-r,90),(-w+r,-d+r,180),(w-r,-d+r,270)):
        for k in range(n+1):
            a=math.radians(a0+90*k/n);P.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
    return P
for z,r in((H,.075),(H*.68,.04),(H*.36,.04),(.07,.075)):
    q=1-(H-z)*.05;tube(rr((W+.05)*q,(D+.05)*q,.2,z),r,pk,bk,True)
def bar(x,y):tube([(x,y,H),(x*.95,y*.95,.07)],.036,pk,bk)
for x in np.linspace(-1.2,1.2,11):
    for y in(-D-.05,D+.05):bar(float(x),y)
for y in np.linspace(-.78,.78,7):
    for x in(-W-.05,W+.05):bar(x,float(y))
b=rbox(2*W*.95,2*D*.95,.08,.03,3,[pk],bk);b.location=(0,0,.05)
hd=[];hp=empty('hp',bk);hp.location=(0,0,H)
for a in np.linspace(0,math.pi,32):hd.append(((W+.05)*math.cos(a),0,1.35*math.sin(a)**.8))
tube(hd,.065,mat(hx('#ffffff'),rough=.3,coat=.4),hp)
G=['bday','baby','ramadan','eid','wedding','corp','mom','thanks','bday','eid'];o=[gift(g,s=.80) for g in G];simkeys(o,np.load(f'{os.path.dirname(os.path.abspath(__file__))}/simE.npz'))
for sx in(-1,1):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=20,radius=.125);[setattr(q,'smooth',True) for q in bm.faces];me=bpy.data.meshes.new('j');bm.to_mesh(me);bm.free();me.materials.append(pk);link(bpy.data.objects.new('j',me),bk).location=(sx*(W+.05),0,H)
sc=score(2);c=cam(48);c.data.shift_y=-.11
area((-5,-6,7),(0,0,1),3,950,(1,.97,.92));area((6,-3,4),(0,0,1),3,300,(1,.8,.6));world((1,.97,.9),(1,.85,.6),.6)
def f(t):
    hp.rotation_euler=(-1.42-.04*math.sin(t*14)*math.exp(-t*1.2),0,0)
    # basket reacts to the landings
    k=.02*math.sin(t*30)*(1 if .3<t<1.4 else math.exp(-max(0,t-1.4)*6));bk.rotation_euler=(0,k*.25,0)
    v=seg(t,1.18,1.6);w=t-1.6;sq=1-.2*math.exp(-w*11)*math.cos(w*26) if w>0 else 1
    sc.location=(0,-2.35,mix(5,.36,eo(seg(t,0,.45)))+.62*math.sin(math.pi*v)) if t<.45 else (0,-2.35,.36+.62*math.sin(math.pi*v));sc.rotation_euler=(math.pi+math.pi/2*io2(v),0,.08*math.sin(t*2));sc.scale=(.7*(2-sq),.7,.7*sq)
    a=eo(cl((t+.1)/.9));L=mix((1.6,-5.4,6.4),(-.7,-8.6,3.7),a);L=mix(L,(.55,-8.3,3.35),io2(seg(t,.5,2.1)));T=mix((0,0,1.2),(0,0,1.55),a)
    p=i3(seg(t,1.72,2.1));L=mix(L,(0,-.4,3.6),p*.8);T=mix(T,(0,0,1.2),p);look(c,L,T,(1-a)*.25);return[hp,bk,sc,c]
bake(f,N);run('E')
