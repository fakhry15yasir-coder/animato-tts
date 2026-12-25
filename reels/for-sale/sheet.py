import sys;from PIL import Image,ImageDraw
d,fr,out,cols,w=sys.argv[1],sys.argv[2].split(','),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]);h=w*16//9;s=Image.new('RGB',(cols*(w+4),-(-len(fr)//cols)*(h+4)));D=ImageDraw.Draw(s)
for i,f in enumerate(fr):
    x,y=i%cols*(w+4),i//cols*(h+4);s.paste(Image.open(f'{d}/{int(f):04d}.jpg').resize((w,h)),(x,y));D.text((x+4,y+4),f,fill='red')
s.save(out,quality=90)
