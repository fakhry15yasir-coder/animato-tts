from lib import *
N=96;s=reset(frames=N,samples=8)
fm=mat(hx('#c9c7c4'),rough=.75,spec=.25);cyc(fm,y1=11);colkey(fm,[(0,'#cbc9c6'),(1.34,'#cbc9c6'),(1.95,'#ffb48a')])
ed=mat((.9,.9,.88),rough=.5);F=[mat(img=f'tx/d{i}.png',rough=.55) for i in range(10)];B=[mat(img=f'tx/c{i}.png',rough=.38,coat=.25) for i in range(10)]
order=[[3,6,0,1,8],[9,2,7,4],[5,1,8,3,6],[2,9,0,5],[7,4,1,9,2],[3,8,6,0]];K=[]
for j,r in enumerate(order):
    for i,n in enumerate(r):
        o=card(.98,.98*4/3,.09,.045,F[n],B[n],ed);K.append((o,(i-(len(r)-1)/2)*1.12,j*1.15))
sc=score();c=cam(46);c.data.shift_y=-.09
k1=area((-5,-6,7),(0,1,0),3.2,900,(1,.97,.94));k2=area((6,-3,4),(0,1,0),3,260,(1,.8,.75));world((1,.98,.96),(.9,.86,.84),.6)
SL=.52
def f(t):
    R=[]
    for o,x,y in K:
        d=math.hypot(x,y+1.6);u=t-SL-d*.055;hop=.34*math.exp(-u*5.5)*abs(math.sin(u*11)) if u>0 else 0
        v=seg(t,1.36+d*.075,1.36+d*.075+.62);e=io3(v);ov=.16*math.sin((t-1.36-d*.075-.5)*13)*math.exp(-(t-1.36-d*.075-.5)*6) if v>=.8 else 0
        o.location=(x,y,.655+hop+.62*math.sin(math.pi*v));o.rotation_euler=(-.13+.10*hop,0,math.pi*e+ov);R.append(o)
    z=.42
    if t<SL:z=.42+5.2*(1-seg(t,.2,SL)**2)
    u=t-SL;sq=1-.22*math.exp(-u*11)*math.cos(u*26) if u>0 else 1.06
    v=seg(t,1.62,2.08);z+=.95*math.sin(math.pi*v);w=t-2.08;sq*=1-.2*math.exp(-w*11)*math.cos(w*26) if w>0 else 1
    sc.location=(0,-1.75,z if t>.2 else 9);sc.rotation_euler=(math.pi/2*io2(v),0,mix(.16,-.1,io2(seg(t,.6,2.6))));sc.scale=(.8*(2-sq),.8,.8*sq);R.append(sc)
    a=eo(cl(t/.75));sh=.05*math.exp(-max(0,t-SL)*9)*math.sin(t*95) if t>SL else 0
    L=mix((0.0,-9.6,4.4),(-.5,-7.4,3.4),a);L=mix(L,(.5,-7.2,2.75),io2(seg(t,.45,2.75)));T=mix((0,1.0,1.4),(0,1.35,1.3),a)
    p=io3(seg(t,2.62,3.2));L=mix(L,(0,-1.0,1.02),p);T=mix(T,(0,0,.80),p**.7);L=(L[0],L[1],L[2]+.35*math.sin(math.pi*p)+sh)
    c.data.shift_y=-.09*(1-p);c.data.keyframe_insert('shift_y',frame=round(t*30));look(c,L,T,.02*math.sin(t*2)*(1-p));R.append(c);return R
bake(f,N);run('B')
