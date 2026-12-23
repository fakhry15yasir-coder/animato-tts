import bpy,sys,glob,numpy as np
for f in glob.glob(sys.argv[1]+'/*.exr'):
    i=bpy.data.images.load(f); i.colorspace_settings.name='Non-Color'; w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); a=a.reshape(h,w,4)[::-1][...,[2,1,0,3]]; np.save(f[:-4]+'.npy',a.copy())
