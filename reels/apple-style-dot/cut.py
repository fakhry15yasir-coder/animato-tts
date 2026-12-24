import numpy as np;from PIL import Image,ImageFilter;from scipy import ndimage as nd;import os
os.makedirs('fl',exist_ok=True)
for n in ['00','01','03','10','11','12','13']:
  im=Image.open(f'site/demos/dar-al-oud/assets/ing{n}.webp').convert('RGB');a=np.asarray(im)/255.;mx,mn=a.max(2),a.min(2);s=(mx-mn)/(mx+1e-6)
  m=(s>(.2 if n[0]=='0' else .42))|(mx<.42);m=nd.binary_closing(m,iterations=3);m=nd.binary_opening(m,iterations=2);l,k=nd.label(m);z=nd.sum(m,l,range(1,k+1));m=nd.binary_fill_holes(l==1+int(np.argmax(z)));m=nd.binary_erosion(m,iterations=2)
  al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.3));im.putalpha(al);c=Image.new('RGBA',(400,400));c.paste(im,((400-im.width)//2,(400-im.height)//2));c.save(f'fl/{n}.png')
