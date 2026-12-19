import bpy, numpy as np, os
D=os.path.dirname(os.path.abspath(__file__))
im=bpy.data.images.load(os.path.join(D,'out3','uv.exr'))
w,h=im.size; a=np.array(im.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1,:,:3]
np.save(os.path.join(D,'out3','uv.npy'),a); print('OK',a.shape,a[...,2].max())
