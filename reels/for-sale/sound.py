"""Soundtrack for the 'order your website' reel: beat + hits + voice, 16.0 s, 48 kHz stereo.
usage: mix.py <voice take .mp3 or -> <take name> <out.wav>"""
import sys,os,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;FPS=30;N=16*SR;rng=np.random.default_rng(7)
HIT=[8,84,146,208,228,247,265,282];LEAP=[None,71,133,196,218,238,257,275];CITY,CUT,END,CTA=290,362,375,408
t_=lambda f:f/FPS
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(float)
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
def norm(x):return x/(np.abs(x).max()+1e-9)
def trim(x,th=.03):
    e=np.abs(x).max(1);i=np.argmax(e>th*e.max());return x[max(0,i-48):]
def peak(x):return int(np.argmax(np.abs(x) if x.ndim==1 else np.abs(x).max(1)))
def fx(n):
    p=f'fx/{n}.wav';return norm(trim(load(p))) if os.path.exists(p) else None
def decay(x,hold,tau):
    t=np.arange(len(x))/SR;return x*np.exp(-np.maximum(0,t-hold)/tau)[:,None] if x.ndim==2 else x*np.exp(-np.maximum(0,t-hold)/tau)
WRAP=False
def put(bus,x,t,g=1,pan=0,anchor=0):
    x=np.repeat(x[:,None],2,1) if x.ndim==1 else x
    i=int(t*SR)-anchor;x=x*g*np.array([min(1,1-pan),min(1,1+pan)])
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:bus[i:i+n]+=x[:n]
    if WRAP and len(x)>n>0:m=min(len(x)-n,N);bus[:m]+=x[n:n+m]   # tails carry over into the next loop
def env(n,a,d):
    t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
# ---- drums and bass, written out in code
def kick(d=.42):
    n=int(d*SR);t=np.arange(n)/SR;f=47+120*np.exp(-t/.022);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.16)
    x[:200]+=rng.normal(0,.25,200)*np.linspace(1,0,200);return np.tanh(1.8*x)
def clap():
    n=int(.28*SR);x=np.zeros(n)
    for d,g in((0,.7),(.011,.8),(.023,1)):
        i=int(d*SR);x[i:]+=g*rng.normal(0,1,n-i)*env(n-i,.0004,.012 if d<.02 else .075)
    return norm(filt(x,900,7500))
def hat(d=.03):
    n=int(.16*SR);return norm(filt(rng.normal(0,1,n)*env(n,.0003,d),7500))
def bass(f,d):
    n=int(d*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*f*t))+.25*np.sin(4*np.pi*f*t)
    return np.tanh(1.5*x)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)*np.exp(-t/(d*1.6))
def growl(x):   # the part of the bass a phone speaker can play
    return filt(np.tanh(4*x),220,1500,2)
def knock(f=1.,d=.22):   # wood and metal body of the sign, 200-900 Hz
    n=int(d*SR);t=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*q*f*t+q)*np.exp(-t/k) for q,a,k in((228,1,.055),(371,.8,.045),(563,.6,.032),(842,.35,.02)))
    return norm(x+.9*filt(rng.normal(0,1,n),250,1100)*np.exp(-t/.022))
def pluck(f,d=.5):
    n=int(d*SR);t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*(5+3*k))/k for k in(1,2,3,4,6));return norm(x*np.minimum(1,t/.002))
def rev(x,s=1.1,m=.2):
    n=int(s*SR);h=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR/(s/5))[:,None];h=filt(h,250,6000);h/=np.sqrt((h**2).sum(0))
    y=np.repeat(x[:,None],2,1) if x.ndim==1 else x
    w=np.stack([fftconvolve(y[:,c],h[:,c])[:len(y)+n//2] for c in(0,1)],1);o=w*m;o[:len(y)]+=y;return o
drum=np.zeros((N,2));bas=np.zeros((N,2));mus=np.zeros((N,2));sfx=np.zeros((N,2));vo=np.zeros((N,2))
B=15.5                       # frames per beat: exactly four beats between hits two, three and four (116 bpm)
K,C,H,HO=kick(),clap(),hat(),hat(.09)
R=[43.65,43.65,51.91,38.89]  # F1 F1 Ab1 Eb1
CH=[(349.2,415.3,523.3),(349.2,415.3,523.3),(311.1,415.3,523.3),(311.1,392.0,466.2)]
mus_keep=0
def beatblock(f0,beats,full=1,skip=()):
    for b in range(beats):
        f=f0+b*B;bar=(b//4)%4
        if b%4 in(0,) or b%4==2 or (full and b%8==5):put(drum,K,t_(f+(B/2 if b%8==5 else 0)),.85)
        if b%2==1:put(drum,C,t_(f),.46*full+.1)
        for q in range(4):
            if q!=0:put(drum,HO if q==2 else H,t_(f+q*B/4),(.15 if q==2 else .075)*(.6+.4*full),pan=.25*(-1)**q)
        put(bas,bass(R[bar],B/FPS*(.9 if b%2==0 else .45)),t_(f+(0 if b%2==0 else B/2)),.42)
        ch=CH[bar];put(mus,rev(pluck(ch[(b*2)%3]*(2 if b%4==3 else 1)),1.2,.35),t_(f),.27,pan=-.3);put(mus,rev(pluck(ch[(b*2+1)%3]),1.2,.35),t_(f+B/2),.2,pan=.3)
beatblock(84-15.5*4,4,.35);beatblock(84,8,1)
# five fast drops: the drums follow the cuts
fast=HIT[3:]+[CITY+8]
for a,b in zip(fast,fast[1:]):
    d=b-a;put(drum,K,t_(a),.9);put(drum,C,t_(a+d/2),.55)
    for q in(1,2,3):put(drum,H,t_(a+q*d/4),.13)
    i=fast.index(a);put(bas,bass([43.65,49,51.91,58.27,65.41][i],d/FPS*.85),t_(a),.46)
# the crowd of sites: half-time pulse and a roll that speeds up into the cut
for k in range(4):put(drum,K,t_(298+k*B),.55);put(bas,bass(43.65,.42),t_(298+k*B),.34)
f=300.;st=B/2
while f<CUT-1:
    u=(f-300)/62;put(drum,filt(C,300),t_(f),.05+.30*u**1.5);f+=st;st=max(B/8,st*.9)
beatblock(END,7,1)
# the fast run gets its chords too, one stab a site
for a,c in zip(fast[:-1],[CH[0],CH[2],CH[3],CH[2],CH[0]]):
    for q in c:put(mus,rev(pluck(q),1.0,.3),t_(a),.15)
for k in range(4):
    for q in(174.6,CH[0][k%3]):put(mus,rev(pluck(q),1.2,.4),t_(298+k*B),.17)
BUILD=t_(296)
# ---- hits and passes
WRAP=True
def noise_pass(d,up=1):
    n=int(d*SR);u=np.linspace(0,1,n);x=rng.normal(0,1,n);y=np.zeros(n);bl=512
    for i in range(0,n,bl):pass
    lo=filt(x,250,1400);hi=filt(x,1500,7000);w=np.sin(np.pi*u**1.6)**2;return norm((lo*(1-u*.6)+hi*u*.9)*w)
def boom(d=1.3):
    n=int(d*SR);t=np.arange(n)/SR;f=36+70*np.exp(-t/.05);return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.33)+.5*filt(rng.normal(0,1,n),60,900)*np.exp(-t/.05))
for i,h in enumerate(HIT+[END]):
    big=i==0 or h==END;a=1 if big else(.82 if i<4 else .62)
    x=fx('barrel')
    if big:put(sfx,boom(1.5),t_(h),.75)   # the library's long impact swells slowly, so the weight is added here
    x=boom() if x is None else decay(x[max(0,peak(x)-int(.06*SR)):] if peak(x)>.25*SR else x,.22 if big else .15,.42 if big else .3)
    put(sfx,x,t_(h),1.05*a,anchor=min(peak(x),int(.06*SR)))
    if big or i<4:
        s=fx('subdrop' if big else 'subbass');put(sfx,decay(s,.25,.35) if s is not None else boom(.9),t_(h),.5*a)
    put(sfx,knock(1 if big else 1.12-.03*i),t_(h),.62 if big else(.55 if i<4 else .8))
    s=fx('stone')
    if s is not None:put(sfx,s,t_(h),.5*a)
    s=fx('crumble')
    if s is not None and(big or i<4):put(sfx,s,t_(h+1.5),.22*a)
for i,l in enumerate(LEAP):
    if l is None:continue
    d=HIT[i]-l;n='lasso' if False else('punch' if i>3 else 'bigwhoosh');x=fx(n)
    if x is None or i<=3:x=noise_pass((d+3)/FPS)
    put(sfx,x,t_(HIT[i])-len(x)/SR if i<=3 or fx(n) is None else t_(l+2),.42 if i<=3 else .5,pan=.25*(-1)**i)
    s=fx('swish')
    if s is not None:put(sfx,s,t_(l),.3)
def opt(n,f,g,end=False,mx=None):
    x=fx(n)
    if x is None:return
    if mx:x=x[-int(mx*SR):] if end else x[:int(mx*SR)]
    if mx:k=min(len(x)//3,2400);w=np.ones(len(x));w[:k]=np.linspace(0,1,k);w[-k:]=np.linspace(1,0,k);x=x*w[:,None]
    put(sfx,x,t_(f)-(len(x)/SR if end else 0),g)
put(sfx,knock(1.7,.14),t_(109),.38);put(sfx,noise_pass(.27),0,.3);opt('click',91,.35);opt('swish',104,.28);opt('subbass',109,.28);opt('clink',150,.3)
opt('riser',CUT,.42,True);opt('revcym',END,.4,True);opt('strings',CUT,.30,True,3.2)
opt('shimmer',END+4,.22);opt('bubble',CTA,.55);x=fx('revcym');put(sfx,x,16+t_(8)-len(x)/SR,.42)
# ---- voice: one line per moment. (take words start, end, place in film)
TAKE={'h1':[(0.06,2.42),(3.58,6.2),(6.78,8.34),(9.38,11.62),(12.55,16.6)],
      'h2':[(0.06,2.36),(3.42,5.86),(6.8,8.19),(8.78,11.14),(11.74,15.6)],
      'k1':[(0.05,2.48),(3.46,5.78),(6.64,8.02),(8.54,10.98),(11.58,15.6)],
      'k2':[(0.06,2.48),(3.26,5.7),(6.46,7.97),(9.02,11.5),(12.35,16.6)]}
AT=[.42,2.9,7.05,9.85,12.6];LIM=[2.72,6.75,9.35,12.2,15.95]
if sys.argv[1]!='-':
    v=load(sys.argv[1]);v=filt(v,85)
    for (a,b),at,lim in zip(TAKE[sys.argv[2]],AT,LIM):
        x=v[int(a*SR):int((b+.12)*SR)].copy();e=np.abs(x).max(1);on=np.flatnonzero(e>.03*e.max());x=x[max(0,on[0]-480):on[-1]+2400]
        k=240;x[:k]*=np.linspace(0,1,k)[:,None];x[-960:]*=np.linspace(1,0,960)[:,None]
        if at in(AT[1],AT[-1]):   # long breaths inside these two lines are shortened, so the words meet the picture
            e=np.convolve(np.abs(x).max(1),np.ones(960)/960,'same');q=e<.035*e.max();out=[];i=0
            while i<len(x):
                j=i
                while j<len(x) and q[j]==q[i]:j+=1
                g=x[i:j]
                if q[i] and i>0 and j<len(x) and j-i>int(.1*SR):h=int(.05*SR);g=np.concatenate([g[:h]*np.linspace(1,0,h)[:,None],g[-h:]*np.linspace(0,1,h)[:,None]]);print('breath',round((j-i)/SR,2),'to 0.10')
                out.append(g);i=j
            x=np.concatenate(out)
        if at==AT[-1]:   # a touch quicker, same pitch, so the offer ends before the loop
            r=1.05;print('last line speed',round(r,3))
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'atempo={r}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float).copy()
        x/=np.sqrt((x**2)[np.abs(x).max(1)>.05*np.abs(x).max()].mean())/.13
        print(f'line at {at:.2f} length {len(x)/SR:.2f} ends {at+len(x)/SR:.2f} limit {lim}',"OVER" if at+len(x)/SR>lim else '')
        put(vo,x,at)
    c=np.abs(vo).max(1);g=np.maximum(1,(c/.35)**.35);vo/=g[:,None]
# the voice pushes everything else down while it speaks
e=np.abs(vo).max(1);k=int(.09*SR);e=np.convolve(e,np.ones(k)/k,'same');k=int(.12*SR);d=np.clip(e/.05,0,1);d=np.convolve(d,np.hanning(k)/np.hanning(k).sum(),'same')
kd=np.zeros(N)
tt=np.arange(N)/SR;hold=np.where((tt>10.2)&(tt<12.05),.36,1.);k=int(.04*SR);hold=np.convolve(np.pad(hold,k,'edge'),np.ones(k)/k,'same')[k:-k]   # the build waits for the voice, then jumps
edge=np.ones(N);edge[-240:]=np.linspace(1,0,240)
low=(drum*.62+bas*.55+growl(bas)*.24)*edge[:,None]
BG=(low+mus*1.05)*((1-.40*d)*hold)[:,None]+sfx*.62*((1-.36*d)*hold)[:,None]
if sys.argv[1]!='-':
    for at,lim in zip(AT,LIM):
        i,j=int(at*SR),int(lim*SR);m=np.abs(vo[i:j]).max(1)>.03;b=lambda q:np.sqrt((filt(q[i:j],300,4000)[m]**2).mean());print('voice over the rest, speech band, dB',round(20*np.log10(b(vo*1.75)/b(BG)),1))
BG=filt(BG,28);BG=np.tanh(BG*.8)*.8            # beat and hits are rounded off on their own, so the voice stays clean
p=filt(BG,700,3800,1);BG=BG-.22*d[:,None]*p     # and leave room for speech while it talks
V=vo*1.75;V=V+.35*filt(V,2500,9000,1)
mix=BG*.8+V*.8
import wave
o=(np.clip(mix*(.9 if np.abs(mix).max()<1.1 else .99/np.abs(mix).max()),-1,1)*32767).astype('<i2')
with wave.open(sys.argv[3],'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
np.save('stems.npy',np.stack([np.abs(s).max(1)[::480] for s in(drum,bas,mus,sfx,vo)]))
