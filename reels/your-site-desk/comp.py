# python3 comp.py <framesDir> <outDir> <k/n | t1,t2,...>   desk plate + captured screen -> finished 1080x1920 frames
# PHONE=<dir with hi/ and desk/ from iphone.py> PHFR=<phone framesDir>: adds the iPhone below the monitor, on the right
import cv2, numpy as np, os, sys, json
cv2.setNumThreads(1)
FR,OUT,SEL=sys.argv[1:4]; FPS=30; B0,BT=5.13,.5445; H=1920
P=cv2.resize(cv2.imread('g1.png').astype(np.float32)/255,(1080,H),interpolation=cv2.INTER_CUBIC); PAD=60; W=1080+PAD
P=cv2.copyMakeBorder(P,0,0,0,PAD,cv2.BORDER_REFLECT); b,g,r=P[...,0],P[...,1],P[...,2]
key=np.clip((g-np.maximum(r,b)-.25)/.35,0,1); m=cv2.morphologyEx((key>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); M=np.zeros_like(m); cv2.drawContours(M,[max(cs,key=cv2.contourArea)],-1,1,-1); key=key*cv2.dilate(M,np.ones((9,9),np.uint8))
XL=np.where(M.any(0))[0].min(); cols=np.arange(XL+3,1076)
tp,bt=np.array([np.argmax(M[:,x]) for x in cols],float),np.array([H-1-np.argmax(M[::-1,x]) for x in cols],float); ex=np.arange(1076,W); nx=(cols-540)/540; ok=cols>XL+24
fit=lambda v:np.concatenate([np.full(XL+3,np.nan),np.polyval(np.polyfit(nx[ok],v[ok],4),nx),np.polyval(np.polyfit(cols[-160:],v[-160:],1),ex)])
T,B=[np.where(np.isnan(v),v[XL+3],v).astype(np.float32) for v in(fit(tp)-1.5,fit(bt)+1.5)]; print('edge err',np.abs(T[cols]+1.5-tp)[ok].max(),np.abs(B[cols]-1.5-bt)[ok].max(),file=sys.stderr); hh=np.maximum(B-T,1); XE=1010
c_=np.concatenate([[0],np.cumsum(1/hh[XL:XE])]); uu=np.ones(W,np.float32); uu[:XL]=0; uu[XL:XE]=c_[:-1]/c_[-1]
YY=np.arange(H,dtype=np.float32)[:,None]; XX=np.arange(W,dtype=np.float32)[None]
# green light on the desk becomes a light map, tinted every frame by what the screen shows
gd=np.minimum(g,np.maximum(r,b)*1.05); lum=.3*r+.59*g+.11*b; spill=np.clip(lum-(.3*r+.59*gd+.11*b),0,1)
dark=((YY>B[None]+9)&(YY<B[None]+140)).astype(np.float32); dark[:,:XL+1]=np.maximum(dark[:,:XL+1],(YY>B[None]+2)[:,:XL+1])
dark=1-.88*cv2.GaussianBlur(dark,(0,0),3); base=np.stack([b,gd,r],-1)*dark[...,None]; spill*=dark
ring=cv2.GaussianBlur(cv2.dilate((key>.01).astype(np.float32),np.ones((9,9))),(0,0),1.2)[...,None]; base=base*(1-ring)+np.minimum(cv2.erode(base,np.ones((15,15))),.012)*ring; spill*=1-ring[...,0]  # no key fringe on the bezel
MM=cv2.copyMakeBorder(cv2.imread('mmask.png',0),0,0,0,PAD,cv2.BORDER_CONSTANT)
mm=np.exp(-(((XX-915)/150)**2+((YY-1690)/120)**2)); full=base+spill[...,None]*np.array([.85,.92,1],np.float32)*.9
spr=full+(np.clip(full,0,1)**.8-full)*.9*mm[...,None]+full*.35*mm[...,None]; ma=cv2.GaussianBlur(MM.astype(np.float32)/255,(0,0),1.2)
hole=cv2.dilate(MM,np.ones((13,13),np.uint8)); hm=cv2.GaussianBlur(hole.astype(np.float32)/255,(0,0),6)
def heal(I):
    three=I.ndim==3; J=cv2.inpaint((np.clip(I,0,1)*255).astype(np.uint8),hole,9,cv2.INPAINT_TELEA).astype(np.float32)/255
    s=cv2.warpAffine(I,np.float32([[1,0,205],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT); h=hm[...,None] if three else hm
    return J*(1-h)+(s-cv2.GaussianBlur(s,(0,0),25)+cv2.GaussianBlur(J,(0,0),25))*h
base_h,spill_h=heal(base),heal(spill); shm=cv2.GaussianBlur(MM.astype(np.float32)/255,(0,0),14)
alpha=np.clip(cv2.GaussianBlur(cv2.dilate(key,np.ones((3,3))),(0,0),.8),0,1); al3=alpha[...,None]; vv=(YY-T[None])/hh[None]; vig=(1-.12*np.clip(vv,0,1)**2)[...,None].astype(np.float32)
hook,cta=[cv2.imread(f+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255 for f in('hook','cta')]; TY=int(B[540]+42)
PHD=os.environ.get('PHONE'); PKG=float(os.environ.get('PKG','1.25'))
if PHD:
    import json as _j
    hook,cta=[cv2.imread(f+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255 for f in('hookp','ctap')]
    L=lambda d,n:np.nan_to_num(np.load(f'{PHD}/{d}/{n}.npy')); g=_j.load(open(PHD+'/hi/geo.json')); px,py=g['crop'][:2]; pM,pK,pS,pm=[L('hi',n) for n in('M','K','S','mask')]
    ph,pw=pM.shape[:2]; pa=np.clip(pM[...,3:],0,1); pm=np.clip(pm[...,:1],0,1); pM,pK,pS=pM[...,:3],pK[...,:3],pS[...,:3]*(1-pm)   # light the screen throws on itself is not real
    pq=np.float32([[(x-px)*2,(y-py)*2] for x,y in g['screen']])
    d0,d1,ds=[L('desk',n) for n in('D0','D1','DS')]; gx,gy=_j.load(open(PHD+'/desk/geo.json'))['crop'][:2]; dh,dw=d0.shape[:2]; dc=(slice(gy,gy+dh),slice(gx,gx+dw))
    cov=cv2.erode((d1[...,3:]>.98).astype(np.float32),np.ones((3,3)))[...,None]; base0=np.maximum(cv2.GaussianBlur(d0[...,:3],(0,0),3),2e-3)
    fe=np.clip(np.minimum(np.arange(dw)[None]/90,np.arange(dh)[:,None]/60),0,1)[...,None].astype(np.float32); fe=np.where(np.arange(dw)[None,:,None]>dw/2,np.minimum(1,np.arange(dh)[:,None,None]/60),fe).astype(np.float32)
    shd=1-(1-np.clip(d1[...,:3].mean(-1,keepdims=True)/base0.mean(-1,keepdims=True),0,1))*cov*fe*.82; glow=np.clip(ds[...,:3]/base0,0,4)*cov*fe
    shd=cv2.GaussianBlur(shd,(0,0),1.5)[...,None]; glow=cv2.GaussianBlur(glow,(0,0),2)
CUR=json.load(open(FR+'/cur.json')); N=len(CUR); END=N/FPS
def shake(t): return (9*np.sin(t*.83+1)+5*np.sin(t*1.9+2)+2*np.sin(t*4.1), 8*np.sin(t*.71+3)+4*np.sin(t*2.3+1)+2*np.sin(t*3.7+4), .35*np.sin(t*.6+.5)+.12*np.sin(t*1.7))
def bloom(I,s,k=4): return cv2.resize(cv2.GaussianBlur(cv2.resize(I,(W//k,H//k),interpolation=cv2.INTER_AREA),(0,0),s/k),(W,H),interpolation=cv2.INTER_LINEAR)
if '/' in SEL: k,n=map(int,SEL.split('/')); todo=[i for i in range(N) if i*n//N==k-1]
else: todo=[round(float(v)*FPS) for v in SEL.split(',')]
os.makedirs(OUT,exist_ok=True)
for i in todo:
    t=i/FPS; s=cv2.imread(f'{FR}/{i:04d}.jpg').astype(np.float32)/255; sh,sw=s.shape[:2]
    scr=cv2.remap(s,np.broadcast_to(uu[None]*(sw-1),(H,W)).astype(np.float32),(vv*(sh-1)).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    scr=(cv2.GaussianBlur(scr,(0,0),.5)*.95+.015)*vig; lit=scr*al3; mean=lit.sum((0,1))/alpha.sum()
    tint=np.clip(mean/.55,.12,1.5)*2.5
    cx,cy=CUR[i]; ox,oy=215+(cx-800)*.06,20+(cy-330)*.07; Tm=np.float32([[1,0,ox],[0,1,oy]])
    sp=cv2.warpAffine(spr,Tm,(W,H))*np.clip(.45+.55*mean/.6,.45,1.15); a=cv2.warpAffine(ma,Tm,(W,H))[...,None]; sd=cv2.warpAffine(shm,Tm+np.float32([[0,0,6],[0,0,12]]),(W,H))[...,None]
    bg=(base_h+spill_h[...,None]*tint.astype(np.float32))*(1-.55*sd); bg=bg*(1-a)+sp*a
    out=bg*(1-al3)+lit; out=1-(1-out)*(1-bloom(lit,12,2)*.12)*(1-bloom(lit,60)*.13)
    if PHD:
        f=(cv2.imread(f"{os.environ['PHFR']}/{i:04d}.jpg").astype(np.float32)/255)**2.2; fh,fw=f.shape[:2]; mp=f.mean((0,1)); mon=np.maximum(mean,.02)**2.2
        pe=0 if i<90 else 1-(1-min(1,(i-89)/9))**4; d=np.clip(out[dc],0,1)**2.2; out[dc]=(d*(1+(shd-1)*pe)+(d+.0012)*glow*pe*mp/np.maximum(mon,.06)*.55)**(1/2.2)
        q4=cv2.getPerspectiveTransform(np.float32([[0,0],[fw,0],[fw,fh],[0,fh]]),pq); sc=cv2.warpPerspective(cv2.GaussianBlur(f,(0,0),.45),q4,(pw,ph),flags=cv2.INTER_LINEAR)*pm
        lay=pM*mon*1.4+pK*PKG*np.float32([.86,.95,1])*(1-.6*pm)+pS*mp*1.7+sc*.93; pbl=cv2.GaussianBlur(cv2.resize(sc,(pw//8,ph//8),interpolation=cv2.INTER_AREA),(0,0),4)
    for im,t0,t1 in((hook,-1,89/30+.07),(cta,13.65,END+1)):
        q=min((t-t0)/.14,(t1-t)/.14,1)
        if q>0: A=im[...,3:]*q; hh_,ww_=im.shape[:2]; X_=22 if PHD else 0; Y_=TY-8 if PHD else TY; out[Y_:Y_+hh_,X_:X_+ww_]=out[Y_:Y_+hh_,X_:X_+ww_]*(1-A)+im[...,:3]*A
    sx,sy,rot=shake(t); A=cv2.getRotationMatrix2D((540,960),rot,1.045+.03*t/END); A[0,2]+=sx; A[1,2]+=sy
    out=cv2.warpAffine(out,A,(1080,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if PHD and pe>0:   # phone enters with the site; laid in at its own resolution, straight into the finished frame, so its text stays crisp
        T2=np.vstack([A,[0,0,1]])@np.array([[.5,0,px-.25],[0,.5,py-.25],[0,0,1]]); T8=np.vstack([A,[0,0,1]])@np.array([[4,0,px],[0,4,py],[0,0,1]]); T2[1,2]+=(1-pe)*900; T8[1,2]+=(1-pe)*900
        l=cv2.warpAffine(lay,T2[:2],(1080,H),flags=cv2.INTER_LINEAR); al=cv2.warpAffine(pa,T2[:2],(1080,H),flags=cv2.INTER_LINEAR)[...,None]; gl=cv2.warpAffine(pbl,T8[:2],(1080,H),flags=cv2.INTER_LINEAR)
        out=np.clip((np.clip(out,0,1)**2.2)*(1-al)+l+gl*.010,0,1)**(1/2.2)
    n=cv2.GaussianBlur(np.random.default_rng(i).normal(0,.014,(H,1080)).astype(np.float32),(0,0),.8)
    cv2.imwrite(f'{OUT}/{i:04d}.jpg',(np.clip(out+n[...,None],0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,96])
