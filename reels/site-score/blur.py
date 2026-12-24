import sys,os,numpy as np;from PIL import Image;from multiprocessing import Pool
F=690;S='sub';mode=sys.argv[1]
def ld(k,sz=None):
    im=Image.open(f'{S}/{k}.jpg').convert('RGB');sz=sz or (1080,1920);return np.asarray(im if im.size==sz else im.resize(sz,Image.BOX))
def need(f):
    a=ld(f*32,(270,480)).astype(float);b=ld(f*32+16,(270,480)).astype(float);d=np.abs(a-b);m=np.sort(d.max(2).ravel())[-1300:].mean()
    return 1 if m<4 else 4 if m<14 else 8 if m<45 else 16
LUT=(np.linspace(0,1,256)**2.2).astype(np.float32)
def mk(a):
    f,n=a;o=f'out/{f:04d}.png'
    if n==1: Image.fromarray(ld(f*32)).save(o,compress_level=1);return
    acc=0
    for j in range(n): acc=acc+LUT[ld(f*32+j*16//n)]
    Image.fromarray((np.clip(acc/n,0,1)**(1/2.2)*255+.5).astype(np.uint8)).save(o,compress_level=1)
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    if mode=='list1': print('\n'.join(str(f*32+j) for f in range(F) for j in(0,16)))
    else:
        with Pool(4) as p:
            if mode=='list2':
                N=p.map(need,range(F));np.save('n.npy',N);print('\n'.join(str(f*32+j*16//n) for f,n in enumerate(N) for j in range(n)))
            else: p.map(mk,list(enumerate(np.load('n.npy').tolist())))
