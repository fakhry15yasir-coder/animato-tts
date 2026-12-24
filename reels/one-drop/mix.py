# lays the recorded sounds on the picture; every line: file, film time of the hit, gain dB, options
import subprocess,sys,numpy as np
SR=48000;DUR=float(sys.argv[1]);out=np.zeros((int(DUR*SR)+SR,2))
def load(i):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'm_{i}.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float);return a/abs(a).max()
def pk(a):
    w=480;e=np.array([np.sqrt((a[k:k+w]**2).mean()) for k in range(0,len(a)-w,w)]);return e.argmax()*w
def put(i,t,db,hit=None,a=0,b=None,fin=.01,fout=.12,rate=1,pan=0,lp=None):
    x=load(i)
    if rate!=1:n=int(len(x)/rate);x=np.stack([np.interp(np.arange(n)*rate,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    x=x[int(a*SR):int(b*SR) if b else None].copy()
    if lp:
        F=np.fft.rfft(x,axis=0);f=np.fft.rfftfreq(len(x),1/SR);x=np.fft.irfft(F*(1/(1+(f/lp)**4))[:,None],len(x),axis=0)
    p=pk(x) if hit is None else int(hit*SR);s=int(t*SR)-p
    if s<0:x=x[-s:];s=0
    n=min(int(fin*SR),len(x));x[:n]*=np.linspace(0,1,n)[:,None];n=min(int(fout*SR),len(x));x[-n:]*=np.linspace(1,0,n)[:,None]
    x*=10**(db/20)*np.array([1-max(pan,0),1+min(pan,0)]);x=x[:len(out)-s];out[s:s+len(x)]+=x
exec(open('cues.py').read())
o=out[:int(DUR*SR)];o[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
o=np.tanh(o*1.05)/1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=14','-ar',str(SR),'sfx.wav'],input=o.astype(np.float32).tobytes())
