import sys,cv2,numpy as np
v,a,b,st,n,w,out=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7];c=cv2.VideoCapture(v);h=w*16//9;L=[];f=0
while 1:
    ok,i=c.read()
    if not ok or f>b:break
    if f>=a and (f-a)%st==0:
        i=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA);cv2.putText(i,str(f),(5,18),0,.55,(0,0,0),4);cv2.putText(i,str(f),(5,18),0,.55,(255,255,255),1);L.append(i)
    f+=1
while len(L)%n:L.append(np.zeros_like(L[0]))
cv2.imwrite(out,np.vstack([np.hstack(L[k:k+n]) for k in range(0,len(L),n)]))
