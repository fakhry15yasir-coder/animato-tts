# place effects on the movements: (sound, time of the hit, gain dB, rate)
import json,subprocess,os,sys
P='/tmp/claude-0/s/630984714550/scratchpad/sfxdl/fastmotion-sfx-0.7.0/package/'
d=json.load(open(P+'sounds.json'));d=d if isinstance(d,list) else d['sounds'];S={x['id']:x for x in d}
B,Dd,E,F,G,H,J=1.7,4.9,6.6,8.7,10.9,12.2,15.7
C=[('appear-burst',.02,2,1),('impact-heavy-firm',.1,2,1),('pop-large-in',.12,1,1),('whoosh-slow-hard',1.48,1,1),
('impact-heavy-firm',B+.52,3,1),('boom-hit-medium',B+.52,0,1),('foley-card-touch',B+.58,-2,1),
('move-spin',B+1.40,-1,1),*[('appear-flip-quick',B+1.52+.07*i,-3-.5*i,1+.05*i) for i in range(6)],('impact-medium-firm',B+2.08,1,1.05),('whoosh-medium-hard',B+3.0,0,1),
('whoosh-fast-hard',Dd+.12,-3,1),('foley-paper-slide',Dd+.3,0,1),('foley-paper-slide',Dd+.72,1,1.1),('money-register',Dd+.98,0,1),('impact-light-firm',Dd+1.08,2,1),('whoosh-medium-hard',Dd+1.62,0,1.05),
('impact-medium-firm',E+.2,-1,1),*[(('impact-light-firm','foley-card-touch','pop-medium-in')[i%3],E+.42+.105*i,1-(i%2),.9+.03*i) for i in range(9)],('impact-medium-firm',E+1.6,1,1.1),('whoosh-medium-hard',E+2.05,0,1),
('pop-medium-in',F+.42,-2,1),('click-snap-firm',F+.93,3,1),('whoosh-fast-hard',F+1.42,-5,.9),('click-button-firm',F+1.72,5,1),('impact-light-firm',F+1.73,2,.9),('whoosh-medium-hard',F+2.12,-1,1),
('notification-success-sparkle',G+.36,2,1),*[('pop-medium-bubble',G+.44+.05*i,-3,1+.06*i) for i in range(4)],('whoosh-fast-hard',G+1.25,-1,1),
('cinematic-slam-big',H+.04,2,1),('celebration-popper',H+.05,1,1),('celebration-confetti',H+.25,2,1),('reverse-whoosh-short-strong',H+1.38,0,1),('impact-heavy-firm',H+1.42,3,1),('swipe-medium-firm',H+1.55,0,1),('swipe-fast-soft',H+2.12,1,1),('impact-light-firm',H+2.2,-2,.9),('swipe-fast-soft',H+2.95,1,1.05),('whoosh-medium-hard',H+3.4,0,1),
('pop-medium-in',J+.12,-1,1),('foley-plastic-slide',J+.2,-2,1),*[('keyboard-letter-medium',J+.46+.11*i,3,1+.03*i) for i in range(4)],('notification-message-out-clear',J+1.0,1,1),*[('pop-medium-bubble' if i%2 else 'pop-small-in',J+1.45+.09*i,-2-(i%3),.85+.04*(i%7)) for i in range(15)],('shimmer-short-sparkle',J+1.36,0,1)]
inp=[];fl=[]
for i,(n,t,g,r) in enumerate(C):
    x=S[n];st=max(0,t-x['sync']['at']/r);inp+=['-i',P+x['file']];fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,asetrate={int(48000*r)},aresample=48000,volume={g}dB,adelay={int(st*1000)}:all=1[a{i}]")
fl.append(''.join(f'[a{i}]' for i in range(len(C)))+f"amix=inputs={len(C)}:normalize=0,volume=5dB,alimiter=limit=.84:level=0:attack=2:release=60,apad,atrim=0:18.8,afade=t=out:st=18.5:d=0.3[o]")
subprocess.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map','[o]','-ar','48000','hf/sfx.wav'],check=True)
print(len(C),subprocess.run("ffmpeg -hide_banner -i hf/sfx.wav -af loudnorm=print_format=summary -f null - 2>&1 | grep -E 'Input'",shell=True,capture_output=True,text=True).stdout)
