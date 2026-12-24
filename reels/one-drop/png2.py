import glob,os,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def go(a):
    f,o,w,h=a;Image.frombytes('RGBA',(w,h),open(f,'rb').read()).convert('RGB').resize((1080,1920)).save(o+'/'+os.path.basename(f)[:-3]+'png',compress_level=1)
if __name__=='__main__':
    s,o,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    with ProcessPoolExecutor(3) as e:list(e.map(go,[(f,o,w,h) for f in glob.glob(s+'/*.raw') if os.path.getsize(f)==w*h*4]))
