from lib import *
N=93;s=reset(frames=N,samples=8);HD=os.path.dirname(os.path.abspath(__file__))
obj('w',[(-20,1.6,-5),(20,1.6,-5),(20,1.6,20),(-20,1.6,20)],[(0,1,2,3)],mat(hx('#ffe3d3'),rough=.8,spec=.2))
obj('f',[(-20,-9,0),(20,-9,0),(20,1.7,0),(-20,1.7,0)],[(0,1,2,3)],mat(hx('#ffe3d3'),rough=.8,spec=.2))
z=np.load(f'{HD}/simJ.npz');PAL=[('#f0245a','#ffffff'),('#ffffff','#f0245a'),('#ff8a1f','#ffffff'),('#0f6b4f','#ffffff'),('#ffc22e','#1c1512')]
base=text('mwq',1,.05,.008,None,name='mw');O=[]
P=[(mat(hx(a),rough=.3,coat=.3),mat(hx(b),rough=.4)) for a,b in PAL]
for i,q in enumerate(z['s']):
    q=float(q);m,tm=P[(i*3+i//5)%5];b=rbox(1.48*q,.28,.72*q,.13,6,[m]);w=base['w'];k=1.02*q/w
    cu=base.data.copy();cu.materials.clear();cu.materials.append(tm);h=link(bpy.data.objects.new('t',cu),b);h.rotation_euler=(math.pi/2,0,0);h.scale=(k,k,1);h.location=(0,-.145,0);g2=link(h.copy(),b);g2.rotation_euler=(math.pi/2,0,math.pi);g2.location=(0,.145,0);tl=obj('tail',[(.36*q,-.1,-.3*q),(.62*q,-.1,-.3*q),(.60*q,-.1,-.52*q),(.36*q,.1,-.3*q),(.62*q,.1,-.3*q),(.60*q,.1,-.52*q)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],m,None,False,b);bv=tl.modifiers.new('b','BEVEL');bv.width=.02;bv.segments=3;O.append(b)
base.location=(0,50,0)
simkeys(O,z)
c=cam(48);area((-4,-7,8),(0,0,3),3,900,(1,.97,.94));area((6,-5,3),(0,0,2),3,260,(1,.8,.75));world((1,.97,.95),(1,.85,.78),.7)
def f(t):
    look(c,mix((0,-9.6,3.45),(0,-9.1,3.4),io2(cl(t/3))),(0,0,3.35));return[c]
bake(f,N);run('J')
