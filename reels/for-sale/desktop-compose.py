import json,glob,numpy as np;from PIL import Image
J=json.load(open('layers.json'));UI={k:Image.open(f'ui_{k}.png') for k in'dw'};C={};L={};B={}
for s,v in J.items():
    for n in v['L']:
        f=f't/{s}_{n}.png';i=Image.open(f).convert('RGBA');bb=i.getchannel('A').point(lambda x:255*(x>6)).getbbox();D=v['D'];bb=(max(0,bb[0]-6),max(0,bb[1]-6),min(i.width,bb[2]+6),min(i.height,bb[3]+6));i.crop(bb).save(f'out/m_{s}_{n}.png');L.setdefault(s,{})[n]=[bb[0]/D,bb[1]/D+90,(bb[2]-bb[0])/D,(bb[3]-bb[1])/D];r=v['L'][n];B.setdefault(s,{})[n]=[r[0],r[1]+90,r[2],r[3]]
        if n in('btn','rq'):
            q=i.crop(bb);b=Image.new('RGBA',q.size,tuple(int(x) for x in np.median(np.asarray(q)[...,:][np.asarray(q)[...,3]>250],0)[:3])+(255,));b.alpha_composite(q);b.convert('RGB').save(f'out/m_{s}_{n}_f.png');C[s+'_'+n]='#%02x%02x%02x'%b.getpixel((0,0))[:3]
    for t in(['','_base'] if v['L'] else['']):
        im=Image.open(f't/{s}{t}.png').convert('RGB');k=im.width/1440;a=np.asarray(im);top=np.median(a[:3].reshape(-1,3),0);o=Image.new('RGB',(im.width,round(900*k)));o.paste(im,(0,round(90*k)));o.paste(tuple(int(x) for x in top),(0,0,im.width,round(90*k)));u=UI['d' if np.dot(top,(.3,.59,.11))>120 else'w'].resize((im.width,round(90*k)),Image.LANCZOS);o.paste(u,(0,0),u);o.save(f'out/m_{s}{t}.png')
json.dump({'L':L,'B':B,'C':C,'K':json.load(open('keys.json'))},open('out/metam.json','w'));Image.open('t/keys.png').convert('RGB').save('out/m_keys.png');print(C)
a=Image.open('out/m_shahda.png').resize((1000,625));b=Image.open('out/m_keys.png');b=b.resize((1000,round(b.height*1000/b.width)));S=Image.new('RGB',(1000,625+b.height));S.paste(a,(0,0));S.paste(b,(0,625));S.save('u.jpg')
