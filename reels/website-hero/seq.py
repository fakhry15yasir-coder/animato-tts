# one screen image per film frame: site recordings (390x800) under a 44px status inset -> seq/NNNN.jpg
import os; from PIL import Image; from multiprocessing import Pool
B=60/107.1; R='rec25/'; fr=lambda n:round(n*B*24); c0=fr(7)
def src(f):
    for k,s in reversed(list(enumerate(('batla','khatwa','volt','qahwa-house','shahda','end')))):
        a=fr(25+2*k)+(2 if k<5 else 3)
        if f>=a:
            i=f-a
            return {'batla':('batla',min(79,int(20+i*1.9))),'khatwa':('khatwa',min(33,8+i)),'volt':('volt',min(33,int(3+i*1.15))),'qahwa-house':('qahwa-house',min(33,int(2+i*1.1))),'shahda':('shahda',min(59,int(18+i*1.3))),'end':('dar-al-oud',min(79,int(i*.7)))}[s]
    i=min(245,max(0,f-c0)); return 'dar-al-oud',(min(162,i+8) if 144<=i<163 else i)
def one(f):
    s,i=src(f); im=Image.open(R+f'{s}/{i:04d}.jpg').convert('RGB').resize((975,2000)); o=Image.new('RGB',(975,2110)); o.paste(im.crop((0,1,975,3)).resize((975,110)),(0,0)); o.paste(im,(0,110)); o.save(f'seq/{f:04d}.jpg',quality=92)
if __name__=='__main__':
    os.makedirs('seq',exist_ok=True)
    for x in os.listdir('seq'): os.remove('seq/'+x)
    with Pool(4) as p: p.map(one,range(c0-2,592))
    print(c0,len(os.listdir('seq')))
