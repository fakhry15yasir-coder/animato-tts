import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; DUR=15.3; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(3)
def t_(d): return np.arange(int(d*SR))/SR
def add(sig,at,pan=0.0,g=1.0):
    i=int(at*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def env(n,a,r,s=None):
    e=np.ones(n); na=max(1,int(a*SR)); e[:na]=np.linspace(0,1,na)
    nr=int(r*SR)
    if nr: e[-nr:]*=np.linspace(1,0,nr)**2
    return e
def m2f(m): return 440*2**((m-69)/12)
# chords (midi): Fmaj9, Em7, Dm9, Cmaj7  (romantic, warm)
CH=[[53,57,60,64,67],[52,55,59,62,67],[50,53,57,60,64],[48,52,55,59,64]]
ROOT=[41,40,38,36]
def pad(notes,d,amp=.06):
    t=t_(d); s=np.zeros(len(t))
    for m in notes:
        for det in (-.12,0,.12):
            f=m2f(m+det*0.1)
            s+=np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t+.5)
    s=lp(s,1800)*env(len(t),.6,.8)
    return s*amp/len(notes)
def keys(m,d=1.6,amp=.18):
    t=t_(d); f=m2f(m)
    s=(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t)+.15*np.sin(2*np.pi*3*f*t))*np.exp(-t*3.2)
    return s*env(len(t),.003,.2)*amp
# ---- intro 0..6.4: dreamy pad + rhodes arps
for k,c in enumerate([0,1,2,3]):
    at=k*1.6
    p=pad(CH[c],2.2); add(p,at,-.3); add(p,at+.012,.3)
    arp=[CH[c][1],CH[c][2],CH[c][3],CH[c][4]]
    for q,m in enumerate(arp):
        add(keys(m+12,1.4,.08),at+q*.4,(q%2-.5)*.6)
# message ding at 0.12 and 0.55 (sent)
def ding(f,amp):
    t=t_(.5); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*12)*amp
add(ding(1318,.22),.12,.2); add(ding(1760,.2),.55,-.2); add(ding(2093,.12),.62,-.2)
# whoosh into close-up at 2.333
def whoosh(d,f0,f1,amp,rev=False):
    n=int(d*SR); x=rng.standard_normal(n); out=np.zeros(n); seg=512
    for i in range(0,n,seg):
        u=i/n; f=f0*(f1/f0)**u; out[i:i+seg]=bp(x[i:i+seg],max(60,f*.7),min(SR/2-100,f*1.3))
    e=np.sin(np.pi*np.linspace(0,1,n))**2
    if rev: e=np.linspace(0,1,n)**3
    return out*e*amp
add(whoosh(.45,400,3000,.35),2.333-.32)
# riser 4.9 -> 6.4
add(whoosh(1.5,200,9000,.28,rev=True),4.9)
t=t_(1.5); add(np.sin(2*np.pi*(110+300*(t/1.5)**2)*t)*(t/1.5)**2*.05,4.9)
# ---- drop 6.4.. 120bpm
B=.5; T0=6.4
def kick():
    t=t_(.45); f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)*.9
def clap():
    t=t_(.25); x=bp(rng.standard_normal(len(t)),900,4000)
    e=np.exp(-t*22)+.0
    for o in (0.0,.011,.022): pass
    return x*e*.35
def hat(d=.06,amp=.12):
    t=t_(d); return hp(rng.standard_normal(len(t)),7000)*np.exp(-t*60)*amp
def bass(m,d):
    t=t_(d); f=m2f(m)
    s=np.sin(2*np.pi*f*t)+.35*np.sign(np.sin(2*np.pi*f*t))
    return lp(s,500)*env(len(t),.005,.06)*.32
def stab(c,d=.22,amp=.09):
    t=t_(d); s=np.zeros(len(t))
    for m in CH[c]: s+=np.sin(2*np.pi*m2f(m+12)*t)+.2*np.sin(2*np.pi*m2f(m+24)*t)
    return lp(s,3500)*np.exp(-t*9)*amp/len(CH[c])*3
end=15.3
breakA,breakB=13.85,14.333
beat=0
tb=T0
while tb<end-.05:
    inbreak=breakA<=tb<breakB
    c=int((tb-T0)//1.0)%4
    if not inbreak:
        add(kick(),tb)
        if beat%2==1: add(clap(),tb,.1)
        add(hat(),tb+B/2,.35)
        add(hat(.03,.06),tb+B*.75,-.35)
        add(bass(ROOT[c]+12 if beat%2 else ROOT[c],B*.9),tb)
        add(stab(c),tb+B/2,(-.4 if beat%2 else .4))
    beat+=1; tb=T0+beat*B
# impact at drop and at return
def impact(amp=.5):
    t=t_(1.2); return (lp(rng.standard_normal(len(t)),2500)*.4+np.sin(2*np.pi*50*t))*np.exp(-t*4)*amp
add(impact(.55),T0); add(impact(.4),14.333)
# break: reverse swell
add(whoosh(.48,300,6000,.22,rev=True),breakA)
# sustained pad under drop
for k in range(9):
    c=k%4; add(pad(CH[c],1.25,.05),T0+k,0)
# soft cut ticks on every site change
for ct in [7.4,8.4,9.4,10.333,11.367,12.3,13.4]:
    add(whoosh(.18,1500,6000,.08),ct-.09)
# master
mix=np.stack([L,R],1)
fade=int(.35*SR); mix[-fade:]*=np.linspace(1,0,fade)[:,None]
mix=np.tanh(mix*1.4)/np.tanh(1.4)
mix/=np.max(np.abs(mix))*1.06
wavfile.write('music.wav',SR,(mix*32767).astype(np.int16))
print('ok')
