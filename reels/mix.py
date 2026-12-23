# python3 mix.py episode.json out.wav : original synthesized sound, no licensed audio.
import sys,json,wave,numpy as np
ep=json.load(open(sys.argv[1]));SR=48000;L=int(ep['len']*SR);o=np.zeros(L+SR*2);rng=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
def ding():
    t=T(.55);r=np.zeros_like(t)
    for f,s,g in((1175,0,.6),(1568,.09,.7)):
        q=np.clip(t-s,0,None);r+=g*(np.sin(2*np.pi*f*q)+.25*np.sin(4*np.pi*f*q))*np.exp(-q*11)*(t>=s)*np.clip(q*400,0,1)
    return r*.42
def noise(d,k):
    n=rng.normal(size=int(d*SR));c=np.ones(k)/k;return np.convolve(n,c,'same')*np.sqrt(k)
def whoosh():t=T(.38);return noise(.38,14)*np.sin(np.pi*t/.38)**2*.2
def thud():t=T(.3);return np.sin(2*np.pi*(55*t+3*(1-np.exp(-t*30))))*np.exp(-t*14)*.8
def boom():t=T(1.0);return np.tanh(1.8*np.sin(2*np.pi*(42*t+6*(1-np.exp(-t*22))))*np.exp(-t*4.5))*.95+np.r_[noise(.05,3)*.5*np.linspace(1,0,int(.05*SR)),np.zeros(len(t)-int(.05*SR))]
def heart():t=T(.5);b=lambda s:np.where(t>=s,np.sin(2*np.pi*58*(t-s))*np.exp(-np.clip(t-s,0,None)*22),0);return (b(0)+.7*b(.17))*.95
def leave():
    t=T(.7);r=np.zeros_like(t)
    for f,s in((660,0),(494,.14),(330,.28)):q=np.clip(t-s,0,None);r+=np.sin(2*np.pi*f*q)*np.exp(-q*9)*(t>=s)*np.clip(q*300,0,1)
    return r*.36
def pop():t=T(.12);return np.sin(2*np.pi*(380*t+1400*t*t))*np.exp(-t*30)*.6
def pluck(f,d=.42):
    n=int(SR/f);b=rng.uniform(-1,1,n);b=np.convolve(b,[.25,.5,.25],'same');r=np.empty(int(d*SR))
    for i in range(0,len(r),n):
        k=min(n,len(r)-i);r[i:i+k]=b[:k];b=.992*(b+np.roll(b,1))/2
    return r*np.exp(-T(d)[:len(r)]*4)
bank=dict(ding=ding,whoosh=whoosh,thud=thud,boom=boom,heart=heart,leave=leave,pop=pop)
# sneaky pizzicato walk with finger snaps; ep['key'] and ep['bpm'] vary per episode
key=ep.get('key',0);beat=60/ep.get('bpm',112);seq=ep.get('riff',[0,None,3,None,5,6,5,3,0,None,-2,None,-5,-2,0,None])
for a,b in ep.get('music',[]):
    i=0;t=a
    while t<b-.05:
        n=seq[i%len(seq)]
        if n is not None:
            for oc,g in((0,.34),(12,.13)):
                p=pluck(146.8*2**((n+key+oc)/12));s=int(t*SR);o[s:s+len(p)]+=p*g
        if i%4==2:
            p=noise(.07,2)*np.exp(-T(.07)*70)*.13;s=int(t*SR);o[s:s+len(p)]+=p
        i+=1;t+=beat/2
for e in ep['sfx']:
    x=bank[e[1]]()*(e[2] if len(e)>2 else 1);s=int(e[0]*SR);o[s:s+len(x)]+=x
o=np.tanh(o[:L]*1.05);f=int(.25*SR);o[-f:]*=np.linspace(1,0,f)
w=wave.open(sys.argv[2],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(np.repeat((o*31000).astype('<i2'),2).tobytes())
