# gift tops: paint the photographed bow out (a modelled bow sits there), keep pattern and flat ribbon
import cv2,numpy as np,json
from PIL import Image
G=['baby','bday','corp','eid','grad','mom','ramadan','thanks','wedding'];C={}
for g in G:
    im=np.array(Image.open(f'a/f-{g}.webp').convert('RGB'))[4:578,8:582];im=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_CUBIC)
    k=1024/574
    m=np.zeros((1024,1024),np.uint8);wd=g=='wedding'
    if not wd: P=np.array([[35,85],[95,60],[118,100],[150,60],[208,75],[212,125],[165,140],[205,205],[190,222],[118,140],[50,222],[25,205],[75,140],[30,125]])*2.5
    else: P=np.array([[0,20],[55,60],[120,10],[185,25],[180,85],[120,90],[180,165],[150,185],[60,95],[40,180],[0,190]])*2.5
    P=((P-[8,4])*k).astype(int);cv2.fillPoly(m,[P],255);m=cv2.dilate(m,np.ones((15,15),np.uint8)) # tailfix
    if not wd:
        for q in([(28,165),(110,165),(110,232),(48,252),(28,242)],[(205,165),(264,165),(272,248),(205,228)],[(46,82),(100,82),(100,115),(46,115)]):cv2.fillPoly(m,[(np.array(q)*1024/300).astype(int)],255)
    rb=im[8:60,470:560].reshape(-1,3).mean(0) if not wd else im[300:340,900:1000].reshape(-1,3).mean(0)
    base=np.median(im[930:1010,60:300].reshape(-1,3),0)
    r=np.full_like(im,0);yy=np.linspace(0,1,1024)[:,None,None];ed=np.concatenate([im[20:40],im[985:1005]]);rg=cv2.dilate(m,np.ones((45,45),np.uint8))-m;rg[:,400:630]=0;rg[400:630,:]=0;b2=np.median(im[rg>0],0) if (rg>0).sum()>99 else base;r[:]=(b2 if g not in('mom','wedding') else base).astype(np.uint8)
    a=(cv2.GaussianBlur(m,(0,0),16)/255.)[...,None];out=im*(1-a)+r*a
    Image.fromarray(out.astype(np.uint8)).save(f'a/top-{g}.png');C[g]=dict(base=[int(v) for v in base],rib=[int(v) for v in rb]);print(g,C[g])
json.dump(C,open('cols.json','w'))
W=Image.new('RGB',(9*200,200))
for i,g in enumerate(G):W.paste(Image.open(f'a/top-{g}.png').resize((200,200)),(i*200,0))
W.save('tops.jpg')
