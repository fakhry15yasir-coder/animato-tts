import bpy,math,random,uharfbuzz as hb
from mathutils import Vector,Matrix,Euler
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
import pathops
from fontTools.pens.transformPen import TransformPen
_F={}
def font(n):
    if n not in _F:
        p=f'fonts/{n}.ttf'; t=TTFont(p); _F[n]=(hb.Font(hb.Face(hb.Blob.from_file_path(p))),t.getGlyphSet(),t.getGlyphOrder(),t['head'].unitsPerEm,t.getBestCmap())
    return _F[n]
def shape(text,w):
    """RTL line -> list of (glyph pen ops, x, y) in em, visual order; digits/latin runs kept LTR"""
    runs=[];
    for ch in text:
        k='la' if ch.isdigit() or ch.isascii() and ch.isalpha() else ('ar' if ch!=' ' or not runs else runs[-1][0])
        if runs and runs[-1][0]==k: runs[-1][1]+=ch
        else: runs.append([k,ch])
    if any('\u0600'<=c<='\u06ff' for c in text):
        for a,b in zip(runs,runs[1:]):  # in an Arabic line, spaces next to a number belong to the Arabic run
            if a[0]=='la' and a[1].endswith(' '): a[1]=a[1][:-1]; b[1]=' '+b[1]
        runs=runs[::-1]
    path=pathops.Path();x=0
    for k,s in runs:
        f,gs,order,upm,_=font(f'{k}{w}'); b=hb.Buffer(); b.add_str(s); b.guess_segment_properties()
        if k=='ar': b.direction='rtl'; b.script='Arab'
        hb.shape(f,b)
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            gs[order[i.codepoint]].draw(TransformPen(path.getPen(glyphSet=gs),(1,0,0,1,x+p.x_offset,p.y_offset))); x+=p.x_advance
    path.simplify(fix_winding=True); r=DecomposingRecordingPen(None); path.draw(r)
    return [(r.value,0,0,upm)],x/upm
def curve(name,ops_list,scale=1,extrude=.02,bevel=.004,res=6):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=extrude; cu.bevel_depth=bevel; cu.bevel_resolution=2; cu.resolution_u=res
    for ops,ox,oy,upm in ops_list:
        T=lambda p:Vector((p[0]/upm+ox,p[1]/upm+oy,0))*scale
        cont=[]
        def flush():
            if len(cont)<2:return
            pts=cont[:]
            if (pts[0][1]-pts[-1][1]).length<1e-6 and len(pts)>2: pts[0]=(pts[-1][0],pts[0][1],pts[0][2]); pts.pop()
            sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=True
            for bp,(l,c,r) in zip(sp.bezier_points,pts): bp.handle_left_type=bp.handle_right_type='FREE'; bp.co=c; bp.handle_left=l if l else c; bp.handle_right=r if r else c
        for op,a in ops:
            if op=='moveTo': cont=[(None,T(a[0]),None)]
            elif op=='lineTo':
                p=T(a[0]); l,c,_=cont[-1]; cont[-1]=(l,c,c.lerp(p,1/3)); cont.append((p.lerp(c,1/3),p,None))
            elif op=='curveTo':
                c1,c2,p=map(T,a); l,c,_=cont[-1]; cont[-1]=(l,c,c1); cont.append((c2,p,None))
            elif op=='qCurveTo':
                if a[-1] is None:
                    q=a[:-1]; m=((q[0][0]+q[-1][0])/2,(q[0][1]+q[-1][1])/2); cont=[(None,T(m),None)]; a=(*q,m)
                pts=[T(q) for q in a]
                for i in range(len(pts)-1):
                    q=pts[i]; e=pts[i+1] if i==len(pts)-2 else (pts[i]+pts[i+1])/2
                    l,c,_=cont[-1]; cont[-1]=(l,c,c.lerp(q,2/3)); cont.append((e.lerp(q,2/3),e,None))
            elif op in('closePath','endPath'):
                c0=cont[0][1]; l,c,_=cont[-1]
                if (c-c0).length>1e-6: cont[-1]=(l,c,c.lerp(c0,1/3)); cont[0]=(c0.lerp(c,1/3),c0,cont[0][2])
                flush()
    return cu
def mesh_of(cu,name):
    o=bpy.data.objects.new('tmp',cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.name=name; bpy.data.objects.remove(o); return me
def text_mesh(text,w=700,size=1,extrude=.03,bevel=.006):
    ops,W=shape(text,w); cu=curve(text,ops,size,extrude,bevel); me=mesh_of(cu,'txt '+text)
    xs=[v.co.x for v in me.vertices]; ys=[v.co.y for v in me.vertices]; cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    me.transform(Matrix.Translation((-cx,-cy,0))); return me,max(xs)-min(xs),max(ys)-min(ys)
def mat(name,col,rough=.35,metal=0,coat=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    c=lin(col); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def lin(h):
    if not isinstance(h,str): return h
    h=h.lstrip('#'); return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (0,2,4))
def obj(me,name,mt=None,parent=None,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if mt: me.materials.clear(); me.materials.append(mt)
    if parent: o.parent=parent
    return o
def rrect(w,h,r,tail=None):
    """rounded-rect outline ops in units; tail='l'/'r' adds a chat-bubble corner"""
    k=.5523*r; a,b=w/2,h/2; o=[('moveTo',((a-r,-b),)),('curveTo',((a-r+k,-b),(a,-b+r-k),(a,-b+r))),('lineTo',((a,b-r),)),('curveTo',((a,b-r+k),(a-r+k,b),(a-r,b))),('lineTo',((-a+r,b),)),('curveTo',((-a+r-k,b),(-a,b-r+k),(-a,b-r)))]
    if tail:
        o+=[('lineTo',((-a,-b+r*.55),)),('curveTo',((-a,-b+r*.15),(-a-.03*h,-b-.10*h),(-a-.17*h,-b-.17*h))),('curveTo',((-a+.02*h,-b-.19*h),(-a+r*.55,-b-.10*h),(-a+r*.95,-b)))]
    else: o+=[('lineTo',((-a,-b+r),)),('curveTo',((-a,-b+r-k),(-a+r-k,-b),(-a+r,-b)))]
    return o+[('closePath',())]
def slab(name,w,h,r,d,bevel,tail=None):
    cu=curve(name,[(rrect(w-2*bevel,h-2*bevel,max(.01,r-bevel),tail),0,0,1)],1,max(0,d/2-bevel),bevel,10); cu.bevel_resolution=5; me=mesh_of(cu,name)
    me.shade_smooth() ; return me
def smooth(o,ang=35):
    for p in o.data.polygons:p.use_smooth=True
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)); o.select_set(False)
def area(name,loc,to,size,power,col=(1,1,1),sy=None):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
