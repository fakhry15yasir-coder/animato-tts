from lib import *
N=105;s=reset(frames=N,samples=8);HD=os.path.dirname(os.path.abspath(__file__))
cyc(mat(hx('#ff4f3a'),rough=.6,spec=.3),y1=5.2,r=3)
wh=mat(hx('#ffffff'),rough=.22,coat=.4,emit=.28);gd=mat(hx('#ffc22e'),rough=.25,coat=.4)
z=np.load(f'{HD}/simH.npz');G=['eid','bday','baby','ramadan','wedding','corp','mom','thanks','grad'];o=[gift(G[(i*4)%9],s=float(q)) for i,q in enumerate(z['s'])];simkeys(o,z)
A=empty('A');t1=text('10',1.5,.6,.05,wh,A);t2=text('/10',.76,.45,.04,gd,A);T=t1['w']+t2['w']+.1;t1.location=(-T/2+t1['w']/2,0,t1['h']/2);t2.location=(T/2-t2['w']/2,0,t2['h']/2)
B=empty('B');t5=text('500',1.5,.6,.05,gd,B);t5.location=(0,0,t5['h']/2)
ph=empty('ph');dk=mat(hx('#17110f'),rough=.22,coat=.6);PW,PH=1.38,1.38*2.0513
bd=card(PW+.13,PH+.13,.27,.16,dk,dk,dk,ph);bv=bd.modifiers.new('b','BEVEL');bv.width=.035;bv.segments=4;bv.limit_method='ANGLE';bv.angle_limit=.9
sm=mat((1,1,1),rough=.12,coat=.0,spec=.2);nt=sm.node_tree;ti=nt.nodes.new('ShaderNodeTexImage');im=bpy.data.images.load(f'{HD}/tx/ph/0000.jpg');im.source='SEQUENCE';ti.image=im;ti.image_user.frame_duration=66;ti.image_user.frame_start=int(1.40*30);ti.image_user.frame_offset=-1;ti.image_user.use_auto_refresh=True;ti.extension='EXTEND';q=nt.nodes['Principled BSDF'].inputs;q['Base Color'].default_value=(.02,.02,.02,1);nt.links.new(ti.outputs[0],q['Emission Color']);q['Emission Strength'].default_value=.96
scn=card(PW,PH,.21,.01,sm,dk,dk,ph);scn.location=(0,-.087,0)
c=cam(48);area((-5,-6,7),(0,0,1),3,980,(1,1,1));area((6,-4,3),(0,0,1),3,330,(1,.8,.7));world((1,1,1),(1,.88,.82),.75)
C=1.40
def f(t):
    a=el(cl(t/.8),1,.42);x=i3(seg(t,C-.22,C));A.scale=(max(.001,mix(.55,1,a))*(1+.12*x),max(.001,mix(.55,1,a)),max(.001,mix(.3,1,a)*(1-.98*x)));A.location=(0,0,.001 if t<C else -9);A.rotation_euler=(0,0,mix(.35,-.08,eo(cl(t/1)))+.03*t)
    u=t-C;e=el(cl(u/.85),1,.4) if u>0 else 0;B.scale=(mix(.8,1,e),)*2+(max(.001,e),);B.location=(0,0,.001 if u>=0 else -9);B.rotation_euler=(0,0,.14*(1-eo(cl(u/1.3))))
    q=eo(cl((t+.08)/.9));L=mix((0,-5.2,.7),(-.8,-8.7,2.5),q);L=mix(L,(.05,-8.2,1.9),io3(seg(t,.35,C)));k=eo(cl(u/.7)) if u>0 else 0;L=mix(L,(1.1,-9.0,2.9),k);L=mix(L,(-.5,-8.7,2.4),io2(seg(t,C+.3,3.6)));T=mix((0,0,1.0),(0,0,1.05),q)
    p=io3(seg(t,2.86,3.48));L=mix(L,(-.04,-.10,.526),p);T=mix(T,(-.04,4,.526),min(1,p*1.6))
    sh=.06*math.sin(t*90)*(math.exp(-t*9)+(math.exp(-u*9) if u>0 else 0));look(c,(L[0],L[1],L[2]+sh),T);r=eo(cl((u-.02)/.8)) if u>0 else 0;ph.location=(0,1.45,mix(-2.4,1.52,r) if u>0 else -9);ph.rotation_euler=(-.05,0,mix(-1.1,.10,r)+.05*math.sin(t*2));return[A,B,c,ph]
portal('tx/J0.png',-.04,.526,.5,.82,.35,2.62,2.84,N)
bake(f,N);run('H')
