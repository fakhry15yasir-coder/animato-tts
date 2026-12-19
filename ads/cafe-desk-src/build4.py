import bpy, math, sys, os, random, time
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
MODE = args[0] if args else 'test'
F0 = int(args[1]) if len(args) > 1 else 1
F1 = int(args[2]) if len(args) > 2 else 1
W_RES = int(args[3]) if len(args) > 3 else 720
SAMP = int(args[4]) if len(args) > 4 else 32
NF = 480

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, NF
sc.render.fps = 24

def mat(name, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m

def assign(o, m):
    o.data.materials.clear(); o.data.materials.append(m)

def box(name, size, loc, m=None, bv=0.0, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bv:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bv; md.segments = seg; md.limit_method = 'ANGLE'
    if m: assign(o, m)
    bpy.ops.object.shade_smooth()
    return o

# materials
desk_m = mat('desk', **{'Base Color': (0.006, 0.0055, 0.005, 1), 'Roughness': 0.72})
dn = desk_m.node_tree.nodes; dl = desk_m.node_tree.links
nz = dn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 140; nz.inputs['Detail'].default_value = 6
bm = dn.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.05
dl.new(nz.outputs['Fac'], bm.inputs['Height']); dl.new(bm.outputs['Normal'], dn['Principled BSDF'].inputs['Normal'])
wall_m = mat('wall', **{'Base Color': (0.06, 0.06, 0.065, 1), 'Roughness': 0.95})
alu_d = mat('alu_d', **{'Base Color': (0.05, 0.05, 0.055, 1), 'Metallic': 1.0, 'Roughness': 0.35})
blackp = mat('blackp', **{'Base Color': (0.008, 0.008, 0.009, 1), 'Roughness': 0.45})
case_m = mat('case', **{'Base Color': (0.55, 0.56, 0.58, 1), 'Metallic': 1.0, 'Roughness': 0.38})
cap_m = mat('cap', **{'Base Color': (0.025, 0.026, 0.03, 1), 'Roughness': 0.5})
cap2_m = mat('cap2', **{'Base Color': (0.30, 0.32, 0.34, 1), 'Roughness': 0.5})
glow = bpy.data.materials.new('glow'); glow.use_nodes = True
gn = glow.node_tree.nodes; gb = gn['Principled BSDF']
gb.inputs['Base Color'].default_value = (0.02, 0.03, 0.03, 1)
gb.inputs['Emission Color'].default_value = (0.35, 1.0, 0.85, 1); gb.inputs['Emission Strength'].default_value = 0.9
pad_m = mat('pad', **{'Base Color': (0.012, 0.012, 0.013, 1), 'Roughness': 0.9})
mouse_m = mat('mouse', **{'Base Color': (0.02, 0.02, 0.022, 1), 'Roughness': 0.3, 'Coat Weight': 0.4})
cup_m = mat('cup', **{'Base Color': (0.75, 0.73, 0.70, 1), 'Roughness': 0.15, 'Coat Weight': 0.5})

# screen
scr = bpy.data.materials.new('screen'); scr.use_nodes = True
sn = scr.node_tree.nodes; sl = scr.node_tree.links
sb = sn['Principled BSDF']
sb.inputs['Base Color'].default_value = (0, 0, 0, 1); sb.inputs['Roughness'].default_value = 0.5
sb.inputs['Coat Weight'].default_value = 0.6; sb.inputs['Coat Roughness'].default_value = 0.15
img = bpy.data.images.load(os.path.join(D, 'scr2', 'f0001.jpg')); img.source = 'SEQUENCE'
it = sn.new('ShaderNodeTexImage'); it.image = img
it.image_user.frame_duration = NF; it.image_user.frame_start = 1; it.image_user.use_auto_refresh = True
sl.new(it.outputs['Color'], sb.inputs['Emission Color']); sb.inputs['Emission Strength'].default_value = 3.2

# room
box('desk', (1.9, 0.9, 0.035), (0, 0, 0.73), desk_m, 0.003)
box('wall', (8, 0.1, 4), (0, 0.75, 2), wall_m)
box('floor', (8, 8, 0.02), (0, -2, -0.01), wall_m)

import bmesh
# ---------- realistic monitor ----------
W, H = 0.82, 0.5125
MC = Vector((0, 0.26, 0.75 + 0.13 + H / 2))
gloss_blk = mat('glossblk', **{'Base Color': (0.004, 0.004, 0.005, 1), 'Roughness': 0.12, 'Coat Weight': 0.8, 'Coat Roughness': 0.05})
housing_m = mat('housing', **{'Base Color': (0.035, 0.036, 0.04, 1), 'Roughness': 0.55})
alu_s = mat('alu_s', **{'Base Color': (0.42, 0.43, 0.45, 1), 'Metallic': 1.0, 'Roughness': 0.28, 'Anisotropic': 0.6})
# front glass frame (thin bezel 7mm) and thin metal rim
box('panel', (W + 0.014, 0.008, H + 0.014), (MC.x, MC.y + 0.004, MC.z), gloss_blk, 0.002, 4)
box('rim', (W + 0.017, 0.006, H + 0.017), (MC.x, MC.y + 0.009, MC.z), alu_d, 0.0025, 4)
box('housing', (W * 0.96, 0.035, H * 0.93), (MC.x, MC.y + 0.028, MC.z), housing_m, 0.015, 6)
bpy.ops.mesh.primitive_plane_add(size=1, location=(MC.x, MC.y - 0.0003, MC.z), rotation=(math.pi / 2, 0, 0))
s = bpy.context.object; s.name = 'screen'; s.scale = (W, H, 1); bpy.ops.object.transform_apply(scale=True)
assign(s, scr)
# stand: slanted aluminium neck + thin foot
neck = box('neck', (0.09, 0.012, 0.36), (MC.x, MC.y + 0.09, 0.75 + 0.17), alu_s, 0.004, 4)
neck.rotation_euler.x = math.radians(-14)
box('foot', (0.24, 0.20, 0.008), (MC.x, MC.y + 0.07, 0.7515), alu_s, 0.004, 4)
for o in (bpy.data.objects['foot'],):
    o.modifiers['bv'].limit_method = 'NONE'

# ---------- desk mat (felt) ----------
felt = mat('felt', **{'Base Color': (0.02, 0.021, 0.023, 1), 'Roughness': 1.0, 'Sheen Weight': 0.6, 'Sheen Roughness': 0.5})
fn = felt.node_tree.nodes; fl = felt.node_tree.links
fz = fn.new('ShaderNodeTexNoise'); fz.inputs['Scale'].default_value = 1500; fz.inputs['Detail'].default_value = 8
fb = fn.new('ShaderNodeBump'); fb.inputs['Strength'].default_value = 0.25
fl.new(fz.outputs['Fac'], fb.inputs['Height']); fl.new(fb.outputs['Normal'], fn['Principled BSDF'].inputs['Normal'])
mt = box('deskmat', (0.95, 0.36, 0.003), (0.0, -0.25, 0.7490), felt, 0.0015, 3)

# ---------- realistic 75% mechanical keyboard ----------
U = 0.019
KC = Vector((-0.20, -0.235, 0.7505))
root = bpy.data.objects.new('kbroot', None); bpy.context.collection.objects.link(root)
root.location = KC; root.rotation_euler = (math.radians(4), 0, math.radians(-12))
def child(o, loc, rot=(0, 0, 0)):
    o.parent = root; o.location = loc; o.rotation_euler = rot; return o

case_dk = mat('case_dk', **{'Base Color': (0.06, 0.062, 0.068, 1), 'Metallic': 1.0, 'Roughness': 0.3, 'Anisotropic': 0.4})
plate_m = mat('plate', **{'Base Color': (0.02, 0.02, 0.022, 1), 'Metallic': 0.8, 'Roughness': 0.4})
sw_m = mat('switch', **{'Base Color': (0.015, 0.015, 0.017, 1), 'Roughness': 0.35})
def pbt(name, c):
    m = mat(name, **{'Base Color': (*c, 1), 'Roughness': 0.62, 'Specular IOR Level': 0.4})
    n = m.node_tree.nodes; l = m.node_tree.links
    z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 4000; z.inputs['Detail'].default_value = 4
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08
    l.new(z.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], n['Principled BSDF'].inputs['Normal'])
    return m
cap_a = pbt('cap_a', (0.028, 0.029, 0.032))
cap_m2 = pbt('cap_mod', (0.13, 0.135, 0.145))
cap_acc = pbt('cap_acc', (0.55, 0.57, 0.58))
leg_m = bpy.data.materials.new('legend'); leg_m.use_nodes = True
lb = leg_m.node_tree.nodes['Principled BSDF']
lb.inputs['Base Color'].default_value = (0.6, 0.65, 0.64, 1); lb.inputs['Roughness'].default_value = 0.5
lb.inputs['Emission Color'].default_value = (0.45, 1.0, 0.88, 1); lb.inputs['Emission Strength'].default_value = 1.4
leg_dark = mat('legend_dk', **{'Base Color': (0.03, 0.03, 0.035, 1), 'Roughness': 0.5})
led_m = bpy.data.materials.new('led'); led_m.use_nodes = True
eb = led_m.node_tree.nodes['Principled BSDF']; eb.inputs['Base Color'].default_value = (0, 0, 0, 1)
eb.inputs['Emission Color'].default_value = (0.3, 1.0, 0.82, 1); eb.inputs['Emission Strength'].default_value = 14

rows = [
    [(1, 'Esc')] + [(1, f'F{i}') for i in range(1, 13)] + [(1, 'PrtSc'), (1, 'Del')],
    [(1, '`')] + [(1, c) for c in '1234567890-='] + [(2, 'Back'), (1, 'Home')],
    [(1.5, 'Tab')] + [(1, c) for c in 'QWERTYUIOP[]'] + [(1.5, '\\'), (1, 'PgUp')],
    [(1.75, 'Caps')] + [(1, c) for c in "ASDFGHJKL;'"] + [(2.25, 'Enter'), (1, 'PgDn')],
    [(2.25, 'Shift')] + [(1, c) for c in 'ZXCVBNM,./'] + [(1.75, 'Shift'), (1, '↑'), (1, 'End')],
    [(1.25, 'Ctrl'), (1.25, 'Win'), (1.25, 'Alt'), (6.25, ''), (1, 'Alt'), (1, 'Fn'), (1, 'Ctrl'), (1, '←'), (1, '↓'), (1, '→')],
]
NR = len(rows); KW = 15 * U + U  # 16u wide incl. last column
BORDER = 0.011
CW, CD, CH = KW + 2 * BORDER, NR * U + 0.004 + 2 * BORDER, 0.022

# case with pocket (bmesh inset + extrude down)
me = bpy.data.meshes.new('kbcase'); bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1)
for v in bm.verts: v.co.x *= CW; v.co.y *= CD; v.co.z = (v.co.z + 0.5) * CH
top = [f for f in bm.faces if f.normal.z > 0.9][0]
r = bmesh.ops.inset_individual(bm, faces=[top], thickness=BORDER, depth=0)
r2 = bmesh.ops.extrude_discrete_faces(bm, faces=[top])
nf = r2['faces'][0]
for v in nf.verts: v.co.z -= 0.0075
bm.to_mesh(me); bm.free()
case = bpy.data.objects.new('kbcase', me); bpy.context.collection.objects.link(case); assign(case, case_dk)
bvm = case.modifiers.new('bv', 'BEVEL'); bvm.width = 0.0016; bvm.segments = 4; bvm.limit_method = 'ANGLE'
case.modifiers.new('wn', 'WEIGHTED_NORMAL')
for p in case.data.polygons: p.use_smooth = True
child(case, (0, 0, 0))
PZ = CH - 0.0075  # plate top
pl = box('kbplate', (KW + 0.002, NR * U + 0.002, 0.0015), (0, 0, 0), plate_m)
child(pl, (0, 0, PZ - 0.0007))

ROWH = [0.0105, 0.0095, 0.0088, 0.0085, 0.0090, 0.0092]
ROWT = [-9, -6, -3, 0, 5, 8]   # top tilt (deg) Cherry-ish profile
_cap_cache = {}
def cap_mesh(wu, r):
    k = (wu, r)
    if k in _cap_cache: return _cap_cache[k]
    w0 = wu * U - 0.0010; d0 = U - 0.0010; h = ROWH[r]
    wt = w0 - 0.0056; dt = d0 - 0.0060
    t = math.tan(math.radians(ROWT[r]))
    me = bpy.data.meshes.new(f'cap{wu}_{r}'); bm = bmesh.new()
    # bottom ring, top grid with cylindrical dish
    NXg, NYg = max(4, int(wu * 6)), 6
    vb = [bm.verts.new(p) for p in [(-w0/2, -d0/2, 0), (w0/2, -d0/2, 0), (w0/2, d0/2, 0), (-w0/2, d0/2, 0)]]
    grid = []
    for j in range(NYg + 1):
        rowv = []
        for i in range(NXg + 1):
            x = -wt/2 + wt * i / NXg; y = -dt/2 + dt * j / NYg + 0.0006
            dish = 0.0007 * (1 - (2 * i / NXg - 1) ** 2) if wu < 3 else 0.0003 * (1 - (2 * j / NYg - 1) ** 2)
            rowv.append(bm.verts.new((x, y, h + y * t - dish)))
        grid.append(rowv)
    for j in range(NYg):
        for i in range(NXg):
            bm.faces.new((grid[j][i], grid[j][i+1], grid[j+1][i+1], grid[j+1][i]))
    # sides: build rings from top-perimeter to bottom corners
    per = [grid[0][i] for i in range(NXg)] + [grid[j][NXg] for j in range(NYg)] + \
          [grid[NYg][i] for i in range(NXg, 0, -1)] + [grid[j][0] for j in range(NYg, 0, -1)]
    # map each perimeter vert to a bottom vert on the same side (projected)
    bot = []
    for v in per:
        x, y = v.co.x, v.co.y
        fx = x / (wt / 2) if wt else 0; fy = (y - 0.0006) / (dt / 2)
        bot.append(bm.verts.new((fx * w0 / 2, fy * d0 / 2, 0)))
    n = len(per)
    for i in range(n):
        bm.faces.new((bot[i], bot[(i+1) % n], per[(i+1) % n], per[i]))
    bm.faces.new(list(reversed(bot)))
    for v in vb: bm.verts.remove(v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    _cap_cache[k] = me
    return me

swm = bpy.data.meshes.new('sw'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
for v in bm.verts: v.co.x *= 0.0145; v.co.y *= 0.0145; v.co.z = (v.co.z + 0.5) * 0.005
bm.to_mesh(swm); bm.free()
ledme = bpy.data.meshes.new('led'); bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
for v in bm.verts: v.co.x *= 0.005; v.co.y *= 0.0028
bm.to_mesh(ledme); bm.free()

CAPZ = PZ + 0.0058
for r, row in enumerate(rows):
    x = -KW / 2
    y = (NR / 2 - 0.5 - r) * U
    if r == 0: y += 0.002
    for wu, lab in row:
        cx = x + wu * U / 2; x += wu * U
        is_mod = len(lab) > 1 or lab == '' or lab in '↑↓←→'
        m = cap_acc if lab in ('Esc', 'Enter') else (cap_m2 if is_mod and lab != '' else cap_a)
        if lab == '': m = cap_a
        o = bpy.data.objects.new('key', cap_mesh(wu, r)); bpy.context.collection.objects.link(o)
        if not o.data.materials: o.data.materials.append(cap_a)
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
        child(o, (cx, y, CAPZ))
        sw = bpy.data.objects.new('sw', swm); bpy.context.collection.objects.link(sw)
        if not swm.materials: swm.materials.append(sw_m)
        child(sw, (cx, y, PZ))
        ld = bpy.data.objects.new('led', ledme); bpy.context.collection.objects.link(ld)
        if not ledme.materials: ledme.materials.append(led_m)
        child(ld, (cx, y + 0.0055, PZ + 0.0002))
        if lab:
            cu = bpy.data.curves.new('lg', 'FONT'); cu.body = lab
            cu.size = 0.0052 if len(lab) == 1 else 0.0027
            cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
            lo = bpy.data.objects.new('lg', cu); bpy.context.collection.objects.link(lo)
            cu.materials.append(leg_dark if m is cap_acc else leg_m)
            h = ROWH[r]; t = math.tan(math.radians(ROWT[r]))
            ly = 0.0012 if len(lab) == 1 else 0.0
            child(lo, (cx, y + ly, CAPZ + h + ly * t + 0.00012), (math.radians(ROWT[r]), 0, 0))
# rotary knob top-right in border
bpy.ops.mesh.primitive_cylinder_add(radius=0.0085, depth=0.012, vertices=64)
kn = bpy.context.object; kn.name = 'knob'; assign(kn, alu_s)
kb_ = kn.modifiers.new('bv', 'BEVEL'); kb_.width = 0.0012; kb_.segments = 3; kb_.limit_method = 'ANGLE'
bpy.ops.object.shade_smooth()
child(kn, (KW / 2 - U / 2, (NR / 2 - 0.5) * U + 0.002, CAPZ + 0.006))
# hide the Del key under knob
for o in list(bpy.data.objects):
    if o.parent == root and o.name.startswith(('key', 'sw', 'led', 'lg')) and abs(o.location.x - (KW / 2 - U / 2)) < 1e-4 and o.location.y > (NR / 2 - 1) * U:
        bpy.data.objects.remove(o)
# rubber feet
for fx in (-1, 1):
    f = box('foot_r', (0.02, 0.01, 0.003), (0, 0, 0), housing_m, 0.001)
    child(f, (fx * (CW / 2 - 0.02), CD / 2 - 0.015, -0.0015))

# ---------- mouse ----------
mouse_m = mat('mouse2', **{'Base Color': (0.018, 0.018, 0.02, 1), 'Roughness': 0.38, 'Coat Weight': 0.3, 'Coat Roughness': 0.3})
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=64, ring_count=32)
ms = bpy.context.object; ms.name = 'mouse'
for v in ms.data.vertices:
    v.co.z = max(v.co.z, -0.15)
    if v.co.y > 0: v.co.x *= 0.92
ms.scale = (0.031, 0.062, 0.021); ms.location = (0.12, -0.30, 0.7505 + 0.0032)
ms.rotation_euler.z = math.radians(-6)
assign(ms, mouse_m); bpy.ops.object.shade_smooth()
ms.modifiers.new('ss', 'SUBSURF').levels = 1
bpy.ops.mesh.primitive_cylinder_add(radius=0.0055, depth=0.004, vertices=32, rotation=(0, math.pi / 2, 0))
wh = bpy.context.object; wh.name = 'wheel'; assign(wh, sw_m); bpy.ops.object.shade_smooth()
wh.location = (0.12 + 0.003, -0.30 + 0.03, 0.7505 + 0.0032 + 0.0185)

# cup right back
def lathe(name, prof, loc, m, steps=48):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(r, 0, z) for r, z in prof], [(i, i + 1) for i in range(len(prof) - 1)], [])
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc
    sw = o.modifiers.new('sc', 'SCREW'); sw.steps = steps; sw.render_steps = steps; sw.use_merge_vertices = True; sw.use_smooth_shade = True
    assign(o, m); return o
lathe('cup', [(0, 0.0), (0.035, 0.0), (0.04, 0.005), (0.044, 0.09), (0.041, 0.09), (0.038, 0.01), (0, 0.008)], (0.52, 0.02, 0.75), cup_m)

# world: near black
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.01, 0.01, 0.012, 1); bg.inputs['Strength'].default_value = 0.04

# camera: phone held low behind keyboard, slightly left of center, vertical frame
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); bpy.context.collection.objects.link(cam)
sc.camera = cam
cam_d.lens = 26; cam_d.sensor_fit = 'AUTO'; cam_d.sensor_width = 36
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 6.0
foc = bpy.data.objects.new('foc', None); bpy.context.collection.objects.link(foc); foc.location = MC
cam_d.dof.focus_object = foc
tgt = bpy.data.objects.new('tgt', None); bpy.context.collection.objects.link(tgt)
tr = cam.constraints.new('TRACK_TO'); tr.target = tgt; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
cam.location = (-0.0993, -0.7309, 1.1207); tgt.location = (-0.0611, 0.26, 1.0455)

# render
r = sc.render
r.engine = 'CYCLES'; sc.cycles.device = 'CPU'
sc.cycles.samples = SAMP; sc.cycles.adaptive_threshold = 0.03
sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 3
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
r.resolution_x, r.resolution_y, r.resolution_percentage = W_RES, W_RES * 16 // 9, 100
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.view_settings.exposure = 0.0
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 94
r.use_persistent_data = True

bpy.context.view_layer.update()
os.makedirs(os.path.join(D, 'out3'), exist_ok=True)
r.resolution_x, r.resolution_y = 1080, 1920
if MODE == 'kbtest':
    cam.constraints.clear(); cam.location=(-0.12,-0.52,0.93); cam.rotation_euler=(math.radians(52),0,math.radians(-8)); cam.data.lens=40
    cam.data.dof.use_dof=False
    r.resolution_x, r.resolution_y = 960, 720; sc.cycles.samples = SAMP
    r.filepath = os.path.join(D,'out3','kbtest.jpg'); bpy.ops.render.render(write_still=True)
if MODE == 'dbg':
    from bpy_extras.object_utils import world_to_camera_view as w2c
    for n in ['kbcase','pad','Sphere','cup','screen']:
        o=bpy.data.objects.get(n)
        if o: print('DBG',n,tuple(round(x,3) for x in o.matrix_world.translation),tuple(round(x,3) for x in w2c(sc,cam,o.matrix_world.translation)))
    print('DBG cam',tuple(cam.matrix_world.translation),cam.data.lens,cam.data.sensor_fit)
if MODE == 'plate':
    it.image = bpy.data.images.load(os.path.join(D, 'scr2', 'f0150.jpg'))
    sc.cycles.samples = SAMP
    r.filepath = os.path.join(D, 'out3', 'plate.png'); r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '16'
    sc.frame_set(150); bpy.ops.render.render(write_still=True)
elif MODE == 'uv':
    blk = bpy.data.materials.new('blk'); blk.use_nodes = True
    bb = blk.node_tree.nodes['Principled BSDF']; bb.inputs['Base Color'].default_value = (0, 0, 0, 1); bb.inputs['Specular IOR Level'].default_value = 0; bb.inputs['Roughness'].default_value = 1
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.name != 'screen':
            for sl_ in o.material_slots: sl_.material = blk
    um = bpy.data.materials.new('uvm'); um.use_nodes = True; un = um.node_tree.nodes; ul = um.node_tree.links
    for n in list(un): un.remove(n)
    tc = un.new('ShaderNodeTexCoord'); sp = un.new('ShaderNodeSeparateXYZ'); cb = un.new('ShaderNodeCombineXYZ')
    em = un.new('ShaderNodeEmission'); out = un.new('ShaderNodeOutputMaterial')
    ul.new(tc.outputs['UV'], sp.inputs[0]); ul.new(sp.outputs[0], cb.inputs[0]); ul.new(sp.outputs[1], cb.inputs[1]); cb.inputs[2].default_value = 1
    ul.new(cb.outputs[0], em.inputs['Color']); em.inputs['Strength'].default_value = 1; ul.new(em.outputs[0], out.inputs[0])
    bpy.data.objects['screen'].material_slots[0].material = um
    bg.inputs['Strength'].default_value = 0
    sc.cycles.samples = 64; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0
    r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '32'
    r.filepath = os.path.join(D, 'out3', 'uv.exr'); bpy.ops.render.render(write_still=True)
sys.exit(0)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, 'dark.blend'))
os.makedirs(os.path.join(D, 'out2'), exist_ok=True)
for f in range(F0, F1 + 1):
    t = time.time()
    fp = os.path.join(D, 'out2', f'{MODE}_{f:04d}.jpg')
    if os.path.exists(fp) and MODE == 'final': continue
    sc.frame_set(f); r.filepath = fp
    bpy.ops.render.render(write_still=True)
    print('FRAME', f, round(time.time() - t, 1), flush=True)
