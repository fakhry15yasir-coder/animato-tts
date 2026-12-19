import bpy, math, sys, os
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
MODE = args[0] if args else 'test'          # test | anim
F0 = int(args[1]) if len(args) > 1 else 1
F1 = int(args[2]) if len(args) > 2 else 1
RES = int(args[3]) if len(args) > 3 else 100
SAMP = int(args[4]) if len(args) > 4 else 64

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 240
sc.render.fps = 24

def mat(name, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m, b

def assign(o, m):
    o.data.materials.clear(); o.data.materials.append(m)

def bevel(o, w, seg=4):
    md = o.modifiers.new('bv', 'BEVEL'); md.width = w; md.segments = seg; md.limit_method = 'ANGLE'
    o.modifiers.new('wn', 'WEIGHTED_NORMAL') if False else None

def box(name, size, loc, m=None, bv=0.0, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bv: bevel(o, bv, seg)
    if m: assign(o, m)
    bpy.ops.object.shade_smooth()
    return o

def lathe(name, prof, loc, m, steps=64):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(r, 0, z) for r, z in prof], [(i, i + 1) for i in range(len(prof) - 1)], [])
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    o.location = loc
    s = o.modifiers.new('sc', 'SCREW'); s.steps = steps; s.render_steps = steps; s.use_merge_vertices = True; s.use_smooth_shade = True
    sub = o.modifiers.new('ss', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    assign(o, m)
    return o

# ---------------- materials ----------------
wood, wb = mat('wood', **{'Roughness': 0.38})
nt = wood.node_tree; N = nt.nodes; L = nt.links
tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 14, 1)
L.new(tc.outputs['Object'], mp.inputs['Vector'])
wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Y'
wv.inputs['Scale'].default_value = 3.0; wv.inputs['Distortion'].default_value = 7.0; wv.inputs['Detail'].default_value = 6
L.new(mp.outputs['Vector'], wv.inputs['Vector'])
nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 60; nz.inputs['Detail'].default_value = 8
L.new(mp.outputs['Vector'], nz.inputs['Vector'])
mx = N.new('ShaderNodeMix'); mx.data_type = 'FLOAT'
L.new(wv.outputs['Fac'], mx.inputs['A']); L.new(nz.outputs['Fac'], mx.inputs['B']); mx.inputs['Factor'].default_value = 0.35
cr = N.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].color = (0.055, 0.025, 0.012, 1); cr.color_ramp.elements[1].color = (0.20, 0.10, 0.045, 1)
L.new(mx.outputs['Result'], cr.inputs['Fac']); L.new(cr.outputs['Color'], wb.inputs['Base Color'])
bm = N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.08
L.new(mx.outputs['Result'], bm.inputs['Height']); L.new(bm.outputs['Normal'], wb.inputs['Normal'])
wb.inputs['Coat Weight'].default_value = 0.25; wb.inputs['Coat Roughness'].default_value = 0.2

plaster, pb = mat('plaster', **{'Base Color': (0.62, 0.52, 0.42, 1), 'Roughness': 0.9})
n2 = plaster.node_tree.nodes; l2 = plaster.node_tree.links
pn = n2.new('ShaderNodeTexNoise'); pn.inputs['Scale'].default_value = 9; pn.inputs['Detail'].default_value = 10
pbm = n2.new('ShaderNodeBump'); pbm.inputs['Strength'].default_value = 0.12
l2.new(pn.outputs['Fac'], pbm.inputs['Height']); l2.new(pbm.outputs['Normal'], pb.inputs['Normal'])
pc = n2.new('ShaderNodeValToRGB'); pc.color_ramp.elements[0].color = (0.62, 0.47, 0.34, 1); pc.color_ramp.elements[1].color = (0.74, 0.60, 0.46, 1)
l2.new(pn.outputs['Fac'], pc.inputs['Fac']); l2.new(pc.outputs['Color'], pb.inputs['Base Color'])

alu, _ = mat('alu', **{'Base Color': (0.16, 0.16, 0.17, 1), 'Metallic': 1.0, 'Roughness': 0.32})
alu_l, _ = mat('alu_l', **{'Base Color': (0.55, 0.55, 0.56, 1), 'Metallic': 1.0, 'Roughness': 0.45})
mouse_m, _ = mat('mouse', **{'Base Color': (0.82, 0.81, 0.79, 1), 'Roughness': 0.35, 'Coat Weight': 0.3})
blackp, _ = mat('blackp', **{'Base Color': (0.01, 0.01, 0.012, 1), 'Roughness': 0.4})
keymat, _ = mat('key', **{'Base Color': (0.86, 0.85, 0.83, 1), 'Roughness': 0.45})
ceram, _ = mat('ceram', **{'Base Color': (0.86, 0.83, 0.78, 1), 'Roughness': 0.12, 'Coat Weight': 0.6})
ceram2, _ = mat('ceram2', **{'Base Color': (0.32, 0.18, 0.11, 1), 'Roughness': 0.35})
coffee, _ = mat('coffee', **{'Base Color': (0.12, 0.05, 0.02, 1), 'Roughness': 0.08})
leaf, lb = mat('leaf', **{'Base Color': (0.06, 0.20, 0.05, 1), 'Roughness': 0.45, 'Subsurface Weight': 0.15})
paper, _ = mat('paper', **{'Base Color': (0.80, 0.77, 0.70, 1), 'Roughness': 0.8})
cover1, _ = mat('cover1', **{'Base Color': (0.10, 0.17, 0.13, 1), 'Roughness': 0.6})
cover2, _ = mat('cover2', **{'Base Color': (0.45, 0.20, 0.10, 1), 'Roughness': 0.6})
floor, _ = mat('floor', **{'Base Color': (0.10, 0.07, 0.05, 1), 'Roughness': 0.6})
soil, _ = mat('soil', **{'Base Color': (0.03, 0.02, 0.015, 1), 'Roughness': 1})

# screen
scr = bpy.data.materials.new('screen'); scr.use_nodes = True
sn = scr.node_tree.nodes; sl = scr.node_tree.links
sb = sn['Principled BSDF']
sb.inputs['Base Color'].default_value = (0.0, 0.0, 0.0, 1); sb.inputs['Roughness'].default_value = 0.5
sb.inputs['Coat Weight'].default_value = 1.0; sb.inputs['Coat Roughness'].default_value = 0.06
img = bpy.data.images.load(os.path.join(D, 'scr', 'f0001.jpg'))
img.source = 'SEQUENCE'
it = sn.new('ShaderNodeTexImage'); it.image = img
it.image_user.frame_duration = 240; it.image_user.frame_start = 1; it.image_user.use_auto_refresh = True
sl.new(it.outputs['Color'], sb.inputs['Emission Color']); sb.inputs['Emission Strength'].default_value = 1.7

# ---------------- room ----------------
box('desk', (1.7, 0.82, 0.04), (0, 0, 0.73), wood, 0.004)
box('legL', (0.05, 0.7, 0.71), (-0.78, 0, 0.355), alu)
box('legR', (0.05, 0.7, 0.71), (0.78, 0, 0.355), alu)
box('wall', (8, 0.1, 4), (0, 0.62, 2), plaster)
box('floor', (8, 8, 0.02), (0, -2, -0.01), floor)

# ---------------- monitor ----------------
W, H = 0.62, 0.3875
MC = Vector((0, 0.18, 0.75 + 0.135 + H / 2))
box('panel', (W + 0.016, 0.014, H + 0.016), (MC.x, MC.y + 0.008, MC.z), alu, 0.004)
box('bezel', (W + 0.008, 0.002, H + 0.008), (MC.x, MC.y - 0.0, MC.z), blackp, 0.001, 2)
bpy.ops.mesh.primitive_plane_add(size=1, location=(MC.x, MC.y - 0.0015, MC.z), rotation=(math.pi / 2, 0, 0))
s = bpy.context.object; s.name = 'screen'; s.scale = (W, H, 1); bpy.ops.object.transform_apply(scale=True)
assign(s, scr)
box('neck', (0.06, 0.02, 0.26), (MC.x, MC.y + 0.045, 0.75 + 0.13), alu, 0.006)
box('base', (0.24, 0.17, 0.008), (MC.x, MC.y + 0.03, 0.754), alu, 0.004)

# ---------------- keyboard + mouse ----------------
KY = -0.17
kb = box('kb', (0.305, 0.118, 0.009), (0, KY, 0.755), alu_l, 0.004)
kb.rotation_euler.x = math.radians(2)
bpy.ops.mesh.primitive_cube_add(size=1); k = bpy.context.object; k.name = 'key0'
k.scale = (0.0165, 0.0165, 0.004); bpy.ops.object.transform_apply(scale=True); bevel(k, 0.0025, 3); assign(k, keymat)
kme = k.data; bpy.data.objects.remove(k)
pitch = 0.0195
rows = [14, 14, 13, 12, 11]
for r, n in enumerate(rows):
    for c in range(n):
        o = bpy.data.objects.new('k', kme); bpy.context.collection.objects.link(o)
        x = (c - (n - 1) / 2) * pitch
        o.location = (x, KY + 0.045 - r * pitch, 0.763 + r * 0.0007)
        if o.modifiers.get('bv') is None:
            md = o.modifiers.new('bv', 'BEVEL'); md.width = 0.0025; md.segments = 3
sp = bpy.data.objects.new('space', kme); bpy.context.collection.objects.link(sp)
sp.location = (0, KY + 0.045 - 5 * pitch, 0.7635); sp.scale = (6, 1, 1)
md = sp.modifiers.new('bv', 'BEVEL'); md.width = 0.0025; md.segments = 3
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0.27, KY, 0.763), segments=48, ring_count=24)
ms = bpy.context.object; ms.scale = (0.03, 0.054, 0.014); assign(ms, mouse_m); bpy.ops.object.shade_smooth()

# ---------------- cup + saucer (foreground right) ----------------
CP = (0.58, -0.22, 0.75)
lathe('saucer', [(0, 0.0), (0.06, 0.0), (0.065, 0.004), (0.072, 0.01), (0.071, 0.012), (0.06, 0.007), (0.0, 0.006)], CP, ceram2)
lathe('cup', [(0.0, 0.008), (0.03, 0.008), (0.034, 0.012), (0.042, 0.06), (0.043, 0.075), (0.0405, 0.075), (0.0395, 0.062), (0.03, 0.016), (0.0, 0.015)], CP, ceram)
lathe('coffee', [(0.0, 0.064), (0.0405, 0.064)], CP, coffee)
bpy.ops.mesh.primitive_torus_add(major_radius=0.017, minor_radius=0.0045, location=(CP[0] + 0.052, CP[1], CP[2] + 0.047), rotation=(math.pi / 2, 0, 0))
h = bpy.context.object; assign(h, ceram); bpy.ops.object.shade_smooth()

# ---------------- books + notebook (left) ----------------
b1 = box('book1', (0.24, 0.17, 0.028), (-0.6, 0.05, 0.764), cover1, 0.002); b1.rotation_euler.z = math.radians(8)
b2 = box('book2', (0.21, 0.15, 0.022), (-0.6, 0.05, 0.789), cover2, 0.002); b2.rotation_euler.z = math.radians(-4)
nb = box('note', (0.15, 0.21, 0.008), (-0.36, -0.22, 0.754), paper, 0.002); nb.rotation_euler.z = math.radians(-14)
bpy.ops.mesh.primitive_cylinder_add(radius=0.004, depth=0.14, location=(-0.33, -0.24, 0.763), rotation=(math.pi / 2, 0, math.radians(70)))
pen = bpy.context.object; assign(pen, blackp)

# ---------------- plant on books ----------------
PP = Vector((-0.6, 0.05, 0.8))
lathe('pot', [(0, 0), (0.045, 0), (0.05, 0.01), (0.058, 0.095), (0.055, 0.097), (0.05, 0.09), (0.0, 0.088)], PP, ceram)
lathe('soil', [(0, 0.085), (0.051, 0.085)], PP, soil)
import random
random.seed(7)
def leaf_mesh(LN, WD):
    vs = []; fs = []
    NV, NU = 14, 7
    for i in range(NV):
        v = i / (NV - 1)
        w = (math.sin(math.pi * min(1, v * 1.08)) ** 0.85) * WD * (1 - 0.25 * v)
        for j in range(NU):
            u = j / (NU - 1) * 2 - 1
            vs.append((u * w, v * LN, abs(u * w) * 0.35))
    for i in range(NV - 1):
        for j in range(NU - 1):
            a = i * NU + j; fs.append((a, a + 1, a + NU + 1, a + NU))
    me = bpy.data.meshes.new('leaf'); me.from_pydata(vs, [], fs); return me
leaf2, _ = mat('leaf2', **{'Base Color': (0.10, 0.26, 0.06, 1), 'Roughness': 0.4, 'Subsurface Weight': 0.15})
for i in range(24):
    ang = i * 2.39996 + random.random() * 0.3
    tilt = math.radians(20 + (i / 24) * 45 + random.random() * 10)
    ln = 0.11 - (i / 24) * 0.04 + random.random() * 0.02
    me = leaf_mesh(ln, 0.028 + random.random() * 0.008)
    lf = bpy.data.objects.new('leaf', me); bpy.context.collection.objects.link(lf)
    sd = lf.modifiers.new('sd', 'SIMPLE_DEFORM'); sd.deform_method = 'BEND'; sd.angle = math.radians(-40 - random.random() * 30); sd.deform_axis = 'X'
    sub = lf.modifiers.new('ss', 'SUBSURF'); sub.levels = 1; sub.render_levels = 2
    so = lf.modifiers.new('so', 'SOLIDIFY'); so.thickness = 0.0008
    for p in me.polygons: p.use_smooth = True
    lf.data.materials.append(leaf if i % 3 else leaf2)
    # stem petiole
    st = 0.03 + random.random() * 0.04
    base = PP + Vector((0, 0, 0.088))
    dirv = Vector((math.cos(ang) * math.cos(tilt + 0.3), math.sin(ang) * math.cos(tilt + 0.3), math.sin(tilt + 0.3)))
    lf.location = base + dirv * st
    lf.rotation_euler = (tilt - math.pi / 2 + math.pi / 2, 0, ang - math.pi / 2)
    lf.rotation_euler = (tilt, 0, ang - math.pi / 2)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0018, depth=st, vertices=8)
    pt = bpy.context.object; pt.location = base + dirv * st / 2
    pt.rotation_euler = dirv.to_track_quat('Z', 'Y').to_euler(); assign(pt, leaf2)
# leaf color variation
lb.inputs['Base Color'].default_value = (0.05, 0.17, 0.045, 1)

# ---------------- window gobo + lights ----------------
# window frame (off camera, left) casting mullion shadows on wall/desk
for i, z in enumerate([1.1, 1.7, 2.3]):
    box(f'mz{i}', (0.06, 0.05, 2.2), (-2.0, -0.9 + i * 0.0, 0), None)
bpy.ops.object.select_all(action='DESELECT')
win = bpy.data.objects.new('winframe', None); bpy.context.collection.objects.link(win)
for o in [o for o in bpy.data.objects if o.name.startswith('mz')]:
    bpy.data.objects.remove(o)
def gobo(name, size, loc):
    o = box(name, size, loc, blackp)
    o.visible_camera = False; o.visible_glossy = False
    return o
WX = -1.6
gobo('w_below', (0.05, 6, 1.2), (WX, -1.0, 0.6))
gobo('w_above', (0.05, 6, 2.0), (WX, -1.0, 3.9))
gobo('w_front', (0.05, 3.0, 1.7), (WX, -3.0, 2.05))
gobo('w_back', (0.05, 2.0, 1.7), (WX, 1.3, 2.05))
for i in range(3):
    gobo(f'mull_v{i}', (0.05, 0.045, 1.7), (WX, -1.05 + i * 0.45, 2.05))
gobo('mull_h', (0.05, 1.8, 0.045), (WX, -0.6, 2.05))
bpy.ops.object.light_add(type='SUN', location=(-3, -2, 3))
sun = bpy.context.object; sun.data.energy = 5.5; sun.data.angle = math.radians(1.2)
sun.data.color = (1.0, 0.80, 0.60)
sun.rotation_euler = Vector((0.85, 0.45, -0.42)).normalized().to_track_quat('-Z', 'Y').to_euler()

bpy.ops.object.light_add(type='AREA', location=(0.4, -2.2, 2.0))
fill = bpy.context.object; fill.data.energy = 35; fill.data.size = 2.0; fill.data.color = (0.85, 0.9, 1.0)
fill.rotation_euler = (math.radians(55), 0, math.radians(10))

world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.42, 0.36, 0.30, 1); bg.inputs['Strength'].default_value = 0.22

# ---------------- camera ----------------
tgt = bpy.data.objects.new('tgt', None); bpy.context.collection.objects.link(tgt)
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); bpy.context.collection.objects.link(cam)
sc.camera = cam
cam_d.lens = 40; cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 2.2
foc = bpy.data.objects.new('foc', None); bpy.context.collection.objects.link(foc); foc.location = MC
cam_d.dof.focus_object = foc
tr = cam.constraints.new('TRACK_TO'); tr.target = tgt; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'

def key(obj, f, loc):
    obj.location = loc; obj.keyframe_insert('location', frame=f)
key(cam, 1, (0.62, -1.30, 1.06)); key(tgt, 1, (0.02, 0.1, 0.98))
key(cam, 240, (0.12, -0.92, MC.z + 0.01)); key(tgt, 240, (0.0, 0.18, MC.z))
for o in (cam, tgt):
    for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, 'fcurves') else []:
        for kp in fc.keyframe_points:
            kp.interpolation = 'BEZIER'; kp.easing = 'AUTO'

# ---------------- render settings ----------------
r = sc.render
r.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = SAMP
sc.cycles.adaptive_threshold = 0.03
sc.cycles.use_denoising = True
sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 3; sc.cycles.transmission_bounces = 4
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
if RES > 100:
    r.resolution_x, r.resolution_y, r.resolution_percentage = RES, RES * 9 // 16, 100
else:
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1920, 1080, RES
sc.view_settings.view_transform = 'AgX'
try:
    sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    pass
sc.view_settings.exposure = 0.2
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 94
r.film_transparent = False
r.use_persistent_data = True

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, 'desk.blend'))
os.makedirs(os.path.join(D, 'out'), exist_ok=True)
import time
for f in range(F0, F1 + 1):
    t = time.time()
    fp = os.path.join(D, 'out', f'{MODE}_{f:04d}.jpg')
    if os.path.exists(fp): continue
    sc.frame_set(f)
    r.filepath = fp
    bpy.ops.render.render(write_still=True)
    print('FRAME', f, round(time.time() - t, 1), flush=True)
