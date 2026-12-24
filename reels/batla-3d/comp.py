# scene + words with a soft shadow -> comp.mp4 : comp.py draft|final
import cv2,numpy as np,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as Pool
cv2.setNumThreads(1);DR=sys.argv[1]=='draft';N=522;W,H=(540,960) if DR else (1080,1920)
def one(f):
    g=f//2*2 if DR else f;b=cv2.imread(f'dr/W/{g:04d}.jpg' if DR else f'r/W/{f:04d}.png');t=cv2.imread(f'{"dr" if DR else "r"}/T/{g:04d}.png',-1);assert b is not None and t is not None and t.shape[2]==4,f
    if DR:b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LANCZOS4)
    b=b.astype(np.float32);al=t[...,3:].astype(np.float32)/255
    if al.max()>0:
        q=W/1080;s=cv2.GaussianBlur(cv2.warpAffine(al[...,0],np.float32([[1,0,9*q],[0,1,24*q]]),(W,H)),(0,0),17*q)[...,None];c=b.mean((0,1))*.45;b=b*(1-.42*s)+c*.42*s;b=b*(1-al)+t[...,:3].astype(np.float32)*al
    return np.clip(b+.5,0,255).astype(np.uint8).tobytes()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','14' if DR else '7','-g','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','comp.mp4'],stdin=subprocess.PIPE)
with Pool(4) as P:
    for fr in P.map(one,range(N)):p.stdin.write(fr)
p.stdin.close();print('comp',p.wait())
