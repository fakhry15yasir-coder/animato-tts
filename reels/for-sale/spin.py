import numpy as np;from PIL import Image
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor as P
def cut(a):
    w=a.min(2);H,W=w.shape;ink=w<.86;ink=nd.binary_opening(ink,iterations=1);l,n=nd.label(nd.binary_dilation(ink,iterations=3));z=nd.sum(ink,l,range(1,n+1));k=np.isin(l,1+np.where(z>z.max()*.02)[0])&ink
    sat=(a.max(2)-w)>.25;ys=np.where(k.any(1))[0];y0,y1=ys[0],ys[-1];h=y1-y0;L=np.full(H,np.nan);R=np.full(H,np.nan)
    for y in ys:x=np.where(k[y])[0];L[y],R[y]=x[0],x[-1]
    # body side lines from the upper half of the glass, where there is no floor shadow
    b0,b1=int(y0+h*.36),int(y0+h*.62);bl,br=np.nanpercentile(L[b0:b1],25),np.nanpercentile(R[b0:b1],75);sh=int(y0+h*.315);foot=y1-int(h*.018);rad=h*.028
    m=np.zeros((H,W),bool);Y,X=np.mgrid[:H,:W]
    for A in(L,R):v=np.nan_to_num(A[y0:sh+1],nan=np.nanmedian(A[y0:sh+1]));n1=int(h*.225);v[:n1]=nd.median_filter(v[:n1],size=61,mode='nearest');A[y0:sh+1]=v
    for y in range(y0,sh+1):
        if not np.isnan(L[y]):m[y,int(L[y]):int(R[y])+1]=1
    q=(X>=bl)&(X<=br)&(Y>=sh)&(Y<=foot);dx=np.maximum(np.maximum(bl+rad-X,X-br+rad),0);dy=np.maximum(np.maximum(sh+rad*.5-Y,Y-foot+rad),0);q&=(dx*dx+dy*dy<=rad*rad)|(dy==0);m|=q
    s=np.clip((nd.gaussian_filter(m.astype(float),1.1)-.5)/.45,0,1);d=np.clip((1-w)*2.6,0,1);cap=Y<sh
    return np.dstack([a,s*np.where(cap,np.clip(.35+d,0,1),.34+.66*d)])
def go(i):
    a=np.asarray(Image.open(f'tmp/s{i:03d}.png').convert('RGB'))/255.;Image.fromarray((cut(a)*255).astype('uint8'),'RGBA').save(f'spin/{i:03d}.png')
if __name__=='__main__':
    with P(4) as e:list(e.map(go,range(1,121)))
    S=Image.new('RGB',(8*230,460),(60,26,18))
    for i in range(8):q=Image.open(f'spin/{1+i*15:03d}.png').resize((225,456));S.paste(q,(i*230,2),q)
    S.save('sp.jpg')
