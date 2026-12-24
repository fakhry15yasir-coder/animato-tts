from lib import *
N=51;s=reset(frames=N,samples=8)
wm=mat(hx('#fff1df'),rough=.8,spec=.2);obj('w',[(-30,2.0,-30),(30,2.0,-30),(30,2.0,30),(-30,2.0,30)],[(0,1,2,3)],wm);colkey(wm,[(0,'#fff1df'),(1.36,'#fff1df'),(1.6,'#d6d4d1')])
dg=empty('d');G=grad(HOT,'X',-1.15,1.15,rough=.24,coat=.8);t10=text('10',2.12,.62,.05,G,dg);q=text('q',1.62,.5,.045,grad(['#d8127a','#f01e58'],'X',-.4,.4,rough=.24,coat=.8),dg)
T=t10['w']+q['w']+.16;t10.location.x=T/2-t10['w']/2;q.location.x=-T/2+q['w']/2
w0=(GL['0']['b'][2]-GL['0']['b'][0])*2.12;Z0=T/2-w0/2
P=[('eid',-1.12,-1.75,.95,(1.15,.25,-.4)),('ramadan',1.05,-1.95,.92,(1.05,-.3,.5)),('bday',.0,-2.62,.86,(1.2,.1,.2)),('wedding',-.98,2.72,.74,(1.25,.3,.5)),('baby',1.0,2.78,.76,(1.1,-.4,-.4)),('corp',1.42,1.72,.52,(1.2,.1,-.7))]
C=[('teddy',1.32,-2.95,1.0),('dallah',-1.3,-2.85,.95),('roses',.05,2.0,.95),('choco',-1.4,1.78,.46)]
gs=[(gift(g,s=z),x,zz,z,r,i) for i,(g,x,zz,z,r) in enumerate(P)]+[(cut(n,h),x,zz,1,(0,0,0),i+7) for i,(n,x,zz,h) in enumerate(C)]
c=cam(50);area((-4,-6,5),(0,0,0),3,520,(1,.95,.9));area((5,-4,-1),(0,0,0),3,170,(1,.75,.75));world((1,.97,.94),(1,.88,.82),.62)
def f(tt):
    t=tt+.17;k=mix(.55,1,eo(cl(t/.75)));out=i3(seg(tt,1.05,1.62))
    dg.rotation_euler=(mix(-.16,.05,eo(cl(t/.8)))*(1-out),0,(mix(-.75,.13,eo(cl(t/.95)))+.2*(t-.5))*(1-io2(seg(tt,.95,1.3))));dg.scale=(mix(1.10,1,bo(cl(tt/.24),2.2)),)*3;dg.location=(0,0,-.32+.02*math.sin(t*5))
    R=[dg]
    for o,x,z,sz,r,i in gs:
        a=.05*math.sin(t*2.4+i);o.location=(x*k+x*.9*out,mix(1.3,-.35-.12*(i%4),eo(cl(t/.8)))-out*(5+i%3),z*k+a+z*.8*out)
        w=(1-eo(cl(t/1.0)))*3.2+out*1.6
        if i<7:o.rotation_euler=(r[0]+w*(.6 if i%2 else -.5)+.12*math.sin(t*2+i),r[1]+w*.4,r[2]+w*(-.5 if i%2 else .6)+.25*t*(1 if i%2 else -1))
        else:o.rotation_euler=(0,.10*math.sin(t*2.1+i)+w*.18*(1 if i%2 else -1),.2*math.sin(t*1.7+i))
        o.scale=(sz*mix(.6,1,eo(cl(t/.5))),)*3;R.append(o)
    t=tt;d=io3(seg(t,.98,1.72));y=mix(mix(-9.6,-8.8,cl(t/1.1)),-.37,d);sh=.07*math.sin(t*95)*math.exp(-max(0,t-.1)*9)*(t>.09);look(c,(mix(0,Z0,io2(seg(t,.98,1.35))),y,sh+mix(.0,-.32,io2(seg(t,.98,1.35)))),(mix(0,Z0,io2(seg(t,.98,1.35))),3+y+4,mix(0,-.32,io2(seg(t,.98,1.35)))));R.append(c);return R
portal('tx/B0.png',Z0,-.32,.86,1.35,.36,.86,1.04,N)
bake(f,N);run('A')
