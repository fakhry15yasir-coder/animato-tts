import bpy, numpy as np, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
bpy.ops.wm.open_mainfile(filepath='dark.blend')
sc=bpy.context.scene; cam=sc.camera; tgt=bpy.data.objects['tgt']
for o in (cam,tgt): o.animation_data_clear()
cam.data.lens=26
W,H=0.82,0.5125; MC=Vector((0,0.26,0.75+0.13+H/2))
C={'tl':MC+Vector((-W/2,0,H/2)),'bl':MC+Vector((-W/2,0,-H/2)),'tr':MC+Vector((W/2,0,H/2)),'br':MC+Vector((W/2,0,-H/2))}
T={'tl':(0.02,0.735),'bl':(0.04,0.395),'tr':(1.12,0.735),'br':(1.10,0.42)}
def err(p):
    cam.location=p[:3]; tgt.location=(p[3],0.26,p[4]); bpy.context.view_layer.update()
    e=0
    for k,v in C.items():
        q=world_to_camera_view(sc,cam,v); e+=(q.x-T[k][0])**2+(q.y-T[k][1])**2
    return e
rng=np.random.default_rng(0)
best=np.array([-0.2,-0.6,1.0,0.0,0.95]);be=err(best)
for it in range(4000):
    s=0.08 if it<2000 else 0.02
    c=best+rng.normal(0,s,5)
    e=err(c)
    if e<be: best,be=c,e
print('BEST',list(np.round(best,4)),be)
err(best)
for k,v in C.items(): print(k,tuple(round(x,3) for x in world_to_camera_view(sc,cam,v)[:2]))
# keyboard: find desk point projecting to (0.25,0.08)
import math
cam.location=best[:3]; tgt.location=(best[3],0.26,best[4]); bpy.context.view_layer.update()
mw=cam.matrix_world; fr=[mw@v for v in cam.data.view_frame(scene=sc)]
# frame corners order: tr, br, bl, tl
tr_,br_,bl_,tl_=fr
def pt(u,v,z):
    p=bl_+(br_-bl_)*u+(tl_-bl_)*v; d=(p-mw.translation).normalized(); t=(z-mw.translation.z)/d.z; return mw.translation+d*t
for uv in [(0.25,0.07),(0.0,0.16),(0.55,0.16),(0.8,0.05)]:
    print('P',uv,tuple(round(x,3) for x in pt(*uv,0.78)))
