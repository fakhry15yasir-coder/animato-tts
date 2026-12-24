import json,re,subprocess,numpy as np
S='/tmp/claude-0/s/032620650438/scratchpad/';C=json.loads(re.search(r'COUNTS (\[.*?\])',open(S+'comps.txt').read()).group(1))
W,H=1080,1920
def reader():
    for s in range(4):
        r=subprocess.Popen(['ffmpeg','-v','error','-i',S+f'seg{s}.mp4','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8);k=0
        while len(d:=r.stdout.read(W*H*3))==W*H*3:k+=1;yield d
        print('seg',s,k)
R=reader()
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','12','-preset','fast','-g','15','-pix_fmt','yuv420p',S+'worlds.mp4'],stdin=subprocess.PIPE)
acc=np.zeros(W*H*3,np.uint16);n=0
for i,f in enumerate(C):
    acc+=np.frombuffer(next(R),np.uint8);n+=1
    if i+1==len(C) or C[i+1]!=f:w.stdin.write(((acc+n//2)//n).astype(np.uint8).tobytes());acc[:]=0;n=0
assert next(R,None) is None;w.stdin.close();w.wait();print('frames',C[-1]+1,'samples',len(C))
