import mujoco,numpy as np,math,sys
def box(n,hs,mass=1):return f'<body name="{n}" pos="0 0 -50"><freejoint/><geom type="box" size="{hs[0]} {hs[1]} {hs[2]}" mass="{mass}"/></body>'
def make(static,bodies,g=-14,fr=.7):
    x=f'<mujoco><option timestep="0.001" gravity="0 0 {g}" integrator="implicitfast" cone="elliptic"/><default><geom friction="{fr} .01 .002" solref=".004 .9" solimp=".95 .99 .001" condim="4"/></default><worldbody>{static}{"".join(bodies)}</worldbody></mujoco>'
    m=mujoco.MjModel.from_xml_string(x);return m,mujoco.MjData(m)
def eq(e):
    q=np.zeros(4);mujoco.mju_euler2Quat(q,np.array(e,float),'xyz');return q
def rec(m,d,n,frames,ev,step=None,warm=0):
    P=[];Q=[];done=set()
    for f in range(-1,frames+2):
        P.append(d.qpos.reshape(n,7)[:,:3].copy());Q.append(d.qpos.reshape(n,7)[:,3:].copy())
        for k in range(33 if f%3 else 34):
            t=d.time
            for i,(te,fn) in enumerate(ev):
                if i not in done and t>=te:done.add(i);fn(d)
            if step:step(d,t)
            mujoco.mj_step(m,d)
    return np.array(P),np.array(Q)
def place(d,i,p,e,v=(0,0,0),w=(0,0,0)):
    d.qpos[i*7:i*7+3]=p;d.qpos[i*7+3:i*7+7]=eq(e);d.qvel[i*6:i*6+3]=v;d.qvel[i*6+3:i*6+6]=w
R=np.random.default_rng(4)
def E():
    S=.80;n=10;W,D,H=1.42,1.0,1.3;st='<geom type="plane" size="20 20 .1"/>'
    for x,y,z,a,b,c in((W+.05,0,H/2,.05,D+.1,H/2),(-W-.05,0,H/2,.05,D+.1,H/2),(0,D+.05,H/2,W+.1,.05,H/2),(0,-D-.05,H/2,W+.1,.05,H/2),(0,0,.06,W,D,.06),(W+.05,0,4.3,.05,2,3),(-W-.05,0,4.3,.05,2,3),(0,D+.05,4.3,3,.05,3),(0,-D-.05,4.3,3,.05,3)):st+=f'<geom type="box" pos="{x} {y} {z}" size="{a} {b} {c}" friction=".1 .01 .001"/>'
    m,d=make(st,[box(f'b{i}',(S/2,S/2,S*.52/2),.6) for i in range(n)],g=-19)
    for i in range(n):place(d,i,(20+i*3,30,.3),(0,0,0))
    ev=[]
    for i in range(9):
        t=-.0+i*.10;p=((-1)**i*(.62 if i%3 else .2)*(1 if i<7 else .5),.3*((i%3)-1),5.2+.12*i) if i<n-1 else (.05,-.1,5.5);e=(R.uniform(-.8,.8),R.uniform(-.8,.8),R.uniform(0,3)) if i<n-1 else (.35,.15,.3)
        ev.append((t,lambda d,i=i,p=p,e=e:place(d,i,p,e,(0,0,-7.5),tuple(R.uniform(-3,3,3)))))
    np.savez('simE.npz',**dict(zip('pq',rec(m,d,n,63,ev))))
def H():
    n=17;st='<geom type="plane" size="30 30 .1"/><geom type="box" pos="0 0 .75" size="1.62 .3 .75"/><geom type="box" pos="0 -2.6 2" size="1.38 1.9 2" friction="0 0 0"/><geom type="box" pos="0 5.2 3" size="9 .1 3"/>'
    sz=np.array([.8,.72,.78,.7,.76,.66,.78,.74,.8,.7,.76,.78,.68,.78,.72,.78,.7])
    m,d=make(st,[box(f'b{i}',(s/2,s/2,s*.26),.6) for i,s in enumerate(sz)],g=-11)
    for i in range(n):place(d,i,(30+i*3,30,.5),(0,0,0))
    ev=[(1.40,lambda d:kick(d))];X=(-1.95,-.56,.56,1.95)
    for i in range(n):
        w=i//4;k=i%4;x=X[k];front=(k in(0,3)) and w<4
        v=(x*(.10+.25*R.random()) if not front else R.uniform(-.05,.05),(-1.3-.42*w) if front else R.uniform(.1,.9),8.1-w*.9+R.uniform(-.25,.25))
        ev.append((w*.13,lambda d,i=i,x=x,v=v,e=tuple(R.uniform(-.2,.2,3)),r=tuple(R.uniform(-5,5,3)):place(d,i,(x,1.15,1.25),e,v,r)))
    def kick(d):
        for i in range(n):
            p=d.qpos[i*7:i*7+3];c=abs(p[0])<1.75 and p[1]>-.4;d.qvel[i*6+2]=max(d.qvel[i*6+2],0)*.3+(3.0 if c else 1.6)*R.uniform(.85,1.15);d.qvel[i*6]=(1 if p[0]>0 else -1)*(3.6 if c else .1);d.qvel[i*6+1]*=.2;d.qvel[i*6+3:i*6+6]=R.uniform(-2.6,2.6,3)
    np.savez('simH.npz',s=sz,**dict(zip('pq',rec(m,d,n,105,ev))))
def J():
    n=38;st='<geom type="plane" size="30 30 .1" pos="0 0 0"/>'+''.join(f'<geom type="box" pos="{x} {y} 8" size="{a} {b} 9" friction=".05 0 0"/>' for x,y,a,b in((2.07,0,.1,2),(-2.07,0,.1,2),(0,.42,3,.1),(0,-.42,3,.1)))
    sz=R.uniform(.62,.86,n);m,d=make(st,[box(f'b{i}',(s*.74,.14,s*.36),.5) for i,s in enumerate(sz)],g=-17,fr=.45)
    for i in range(n):place(d,i,(30+i*3,30,.5),(0,0,0))
    ev=[(1.02+i*.036,lambda d,i=i:place(d,i,((-1.27,0,1.27)[i*2%3]+R.uniform(-.04,.04),0,7.4),(0,R.uniform(-.5,.5),0),(0,0,-9.5),(0,R.uniform(-3,3),0))) for i in range(n)]
    np.savez('simJ.npz',s=sz,**dict(zip('pq',rec(m,d,n,93,ev))))
for k in sys.argv[1:]:R=np.random.default_rng(7);globals()[k]()
for k in sys.argv[1:]:
    z=np.load(f'sim{k}.npz');print(k,z['p'].shape,'end',np.round(z['p'][-1][:4],2).tolist(),'maxspeed end',np.abs(z['p'][-1]-z['p'][-2]).max().round(3),'minz',z['p'][:,:,2].min().round(2))
