import json,subprocess,sys
P='/tmp/claude-0/s/630984714550/scratchpad/sfxdl/fastmotion-sfx-0.7.0/package/';d=json.load(open(P+'sounds.json'));d=d if isinstance(d,list) else d['sounds'];S={x['id']:x for x in d}
def F(*w):
    c=[k for k in S if all(q in k for q in w)];assert c,w;return min(c,key=len)
T0,TE=6.75,17.4;C=[('time-clock',.05,-8,1),(F('impact-medium-firm'),.12,-1,1),(F('lock-light'),.72,2,1),(F('shutter-heavy'),.98,5,1),(F('impact-heavy-firm'),1.02,0,1),(F('whoosh-slow-hard'),1.4,0,1),('props-shop-bell',1.66,3,1),
*[(F('foley-wood-touch'),1.35+.075*i,-4,.9+.05*i) for i in range(7)],(F('impact-light-firm'),1.95,1,1),(F('impact-light-firm'),2.05,0,1.08),
*[(F('pop-medium-in'),1.8+.10*i,-7,.85+.05*i) for i in range(8)],*[(F('pop-medium-bubble'),1.85+.12*i,-3,.95+.08*i) for i in range(4)],*[(F('impact-light-soft'),2.5+.12*i,2,1+.05*i) for i in range(4)],
(F('foley-wood-slide'),2.65,0,1),(F('whoosh-medium-medium'),4.3,-4,1),(F('foley-wood-slide'),4.8,0,1.05),(F('pop-large-in'),5.05,0,1.1),(F('money-register'),5.15,-5,1.1),(F('swipe-medium-soft'),5.6,-2,1),(F('pop-large-in'),6.0,0,1.2),(F('whoosh-medium-hard'),6.45,-4,1),
(F('switch-heavy'),T0+.02,5,1),(F('boom-drop-soft'),T0+.1,-2,1),(F('error-soft') if 0 else F('ratchet-light'),T0+.42,-2,1.3),(F('shimmer-short-bright'),T0+.55,0,1),(F('shimmer-short-soft'),T0+.86,-1,1.1),
*[(F('whoosh-fast-medium'),T0+.95+.45*i,-6,1+.04*i) for i in range(3)],*[('notification-message-in-soft',T0+1.05+.45*i,2,1+.07*i) for i in range(3)],
(F('swipe-medium-soft'),9.22,-2,1),(F('reverse-whoosh-medium-strong'),9.65,2,1),(F('boom-drop-soft'),10.1,0,1),(F('shimmer-medium-soft'),9.9,-3,1),(F('mechanical-switch-heavy'),10.37,4,1.05),(F('celebration-confetti'),10.5,0,1),(F('whoosh-medium-hard'),10.65,-1,1),(F('cinematic-slam-big'),10.97,2,1),
(F('swipe-fast-soft'),10.67,-2,1),(F('impact-light-firm'),11.05,0,1),('click-tap-medium',11.2,3,1),(F('swipe-fast-soft'),11.75,-6,1.1),(F('pop-large-in'),11.97,3,1),(F('money-register'),12.1,-1,1),(F('whoosh-fast-hard'),14.3,-1,1),(F('impact-medium-firm'),14.6,2,1),
*[(F('pop-medium-bubble'),14.8+.32*i,-1,.9+.06*i) for i in range(4)],(F('notification-message-out-clear'),16.2,1,1),(F('shimmer-medium-soft'),16.3,-3,1)]
inp=[];fl=[]
for i,(n,t,g,r) in enumerate(C):
    x=S[n];st=max(0,t-x['sync']['at']/r);inp+=['-i',P+x['file']];fl.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,asetrate={int(48000*r)},aresample=48000,volume={g}dB,adelay={int(st*1000)}:all=1[a{i}]")
fl.append(''.join(f'[a{i}]' for i in range(len(C)))+f"amix=inputs={len(C)}:normalize=0,volume=5dB,alimiter=limit=.84:level=0:attack=2:release=60,apad,atrim=0:{TE},afade=t=out:st={TE-.4}:d=0.4[o]")
subprocess.run(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(fl),'-map','[o]','-ar','48000','sfx.wav'],check=True)
print(sorted({c[0] for c in C}));print(subprocess.run("ffmpeg -hide_banner -i sfx.wav -af loudnorm=print_format=summary -f null - 2>&1 | grep -E 'Input'",shell=True,capture_output=True,text=True).stdout)
