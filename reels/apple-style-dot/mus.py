import subprocess,numpy as np,wave
from scipy.signal import butter,sosfilt
sr=48000;P=60/118;raw=np.frombuffer(subprocess.run('ffmpeg -v error -i ../mu/t/736.mp3 -f f32le -ar 48000 -ac 2 -',shell=True,capture_output=True).stdout,np.float32).reshape(-1,2)
at=lambda b:.055+b*P
N=int(615/30*sr);o=np.zeros((N,2));J=int(8*P*sr);x=int(.012*sr)
a=raw[int(at(8)*sr):][:J+x].copy();b=raw[int(at(32)*sr)-x:][:N-J+x].copy()
r=np.sin(np.linspace(0,np.pi/2,2*x))[:,None];a[-2*x:]*=r[::-1];b[:2*x]*=r;a=a[:J+x];o[:J+x]+=a;o[J-x:J-x+len(b)]+=b[:N-J+x]
t=np.arange(N)/sr;o*=np.clip((N/sr-t)/2.0,0,1)[:,None]**1.5;o[:240]*=np.linspace(0,1,240)[:,None]
w=wave.open('m0.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i m0.wav -af loudnorm=I=-15:TP=-1.5:LRA=20 -ar 48000 mus.wav',shell=True,check=True)
z=o.mean(1);l=sosfilt(butter(4,120,'low',fs=sr,output='sos'),z);q=lambda x,t:round(20*np.log10(np.sqrt((x[int(t*sr):int((t+.12)*sr)]**2).mean())+1e-6))
print('low',[q(l,k*P) for k in range(39)]);print('all',[q(z,k*P) for k in range(39)]);print('jump at splice',abs(np.diff(z[J-x-50:J+x+50])).max(),abs(np.diff(z)).max())
