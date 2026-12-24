import glob,os,sys
from PIL import Image
for f in sorted(glob.glob(sys.argv[1]+'/*.raw')):
    if os.path.getsize(f)==1080*1920*4:Image.frombytes('RGBA',(1080,1920),open(f,'rb').read()).convert('RGB').save('frames3/'+os.path.basename(f)[:-3]+'png',compress_level=1)
