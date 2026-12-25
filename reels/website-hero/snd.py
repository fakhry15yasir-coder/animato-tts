import json,numpy as np,subprocess,wave,sys
sr=48000; B=60/107.1; H=[n*B for n in(0,4,7,11,25,35,43.5)]; END=round(43.5*B*24)/24
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ar',str(sr),'-ac','2','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
m=rd('../mu/t/752.mp3'); e=np.abs(m).max(1)
# hit onsets in the source (attack = first sample over threshold near the expected time)
def onset(t): 
    a=int((t-.35)*sr); w=e[max(0,a):int((t+.35)*sr)]; n=480; q=np.array([w[i:i+n].max() for i in range(0,len(w)-n,120)]); d=q[4:]-q[:-4]; return (max(0,a)+int(np.argmax(d)*120)+240)/sr
hs=[.04,4.655,9.0]  # downbeats measured in the track (107.1 BPM)
o=np.zeros((int(END*sr)+sr,2)); X=int(.02*sr)
def lay(src0,dst0,dst1):
    n=int((dst1-dst0)*sr)+X; a=int(src0*sr)-X; g=m[max(0,a):max(0,a)+n+X].copy()
    if a<0: g=np.vstack([np.zeros((-a,2)),g])[:n+X]
    g[:X]*=np.linspace(0,1,X)[:,None]; g[-X:]*=np.linspace(1,0,X)[:,None]; d=int(dst0*sr)-X; s=max(0,-d); o[d+s:d+len(g)]+=g[s:]
lay(hs[0],H[0],H[1]-.15); lay(hs[1]-.15,H[1]-.15,H[2]); lay(hs[2],H[2],END+.5)
music=o[:int(END*sr)].copy()
# recorded one-shots (CC0): soft impacts for every landing
D='/home/user/barty-bart/motion-graphics/skills/sound-effects/sfx/'
L={k:rd(D+v) for k,v in dict(th0='impact/kenney-impact-impactsoft-heavy-000.ogg',th1='impact/kenney-impact-impactsoft-heavy-001.ogg',pu='impact/kenney-impact-impactpunch-heavy-000.ogg',pop='pop/fs-447910-plop.ogg',tick='click/kenney-interface-select-001.ogg',ding='ding/kenney-interface-confirmation-001.ogg').items()}
for k in L: L[k]/=np.abs(L[k]).max()+1e-9
fx=np.zeros_like(music); rng=np.random.RandomState(3)
def hit(k,t,g,r=1,pan=0):
    s=L[k]; i=np.arange(0,len(s)-1,r); s=np.stack([np.interp(i,np.arange(len(s)),s[:,c]) for c in(0,1)],1)*g*np.array([1-max(0,pan),1+min(0,pan)]); a=int(t*sr); n=min(len(s),len(fx)-a); fx[a:a+n]+=s[:n]
P=json.load(open('sim/pile.json')); ev=[]
for k,d in enumerate(P):
    z=np.array([v[11] for v in d]); x=np.array([v[3] for v in d]); vz=np.diff(z)*24; dv=np.diff(vz); 
    if k==0: ev.append((.26,1.0,-.2)); continue
    j=[i for i in range(1,len(dv)) if dv[i]>5 and vz[i]<-3]
    if j: ev.append(((j[0]+2)/24,min(1,-vz[j[0]]/14),x[j[0]]/4))
print(len(ev),'landings')
for t,v,p in ev:
    g=.75*v if t<H[1] else .22*v; hit(rng.choice(['th0','th1']),t,g,rng.uniform(.85,1.2),p)
C,D,F,E=H[2:6]
hit('pu',C+.02,.8); hit('th0',C+.63,.8,.9); hit('pop',C+B,.3); hit('pop',C+1.7*B,.4,1.15)
for i in range(3): hit('pop',D+4*i*B+.05,.3,.85); hit('th1',D+(4*i+2)*B,.55); hit('pop',D+(4*i+2+(.95,.62,1.75)[i])*B+.03,.4,1.2)
for k in(22,54,97,190,226): hit('tick',C+k/24+.12,.32)
for i in range(5): hit('th1',F+2*i*B+.40,.5,rng.uniform(.95,1.1)); hit('pop',F+2*i*B+.27,.22,1.1)
hit('th0',E+.20,.6,.9); hit('pop',E+2*B+.1,.4,1.1); hit('pop',E+3*B,.25); hit('pop',E+3.5*B,.25,1.1); hit('th0',E+4.5*B,.7,.95)
t=np.arange(len(music))/sr; f=np.clip((END-t)/.9,0,1)[:,None]
def wr(n,x):
    x=x*f; w=wave.open('/tmp/claude-0/s/743148152573/scratchpad/bk/'+n+'0.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x/max(1,np.abs(x).max()/.97),-1,1)*32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',n+'0.wav','-af',f'loudnorm=I={-15 if n=="mix" else -20}:TP=-1.5:LRA=20','-ar','48000',n+'.wav'],check=True)
wr('mix',music*.8+fx*.55); wr('sfx',fx*.7)
