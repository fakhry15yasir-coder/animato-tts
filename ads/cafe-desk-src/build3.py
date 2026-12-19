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

# big monitor 16:10
W, H = 0.82, 0.5125
MC = Vector((0, 0.26, 0.75 + 0.13 + H / 2))
box('panel', (W + 0.012, 0.02, H + 0.012), (MC.x, MC.y + 0.011, MC.z), alu_d, 0.004)
bpy.ops.mesh.primitive_plane_add(size=1, location=(MC.x, MC.y - 0.0005, MC.z), rotation=(math.pi / 2, 0, 0))
s = bpy.context.object; s.name = 'screen'; s.scale = (W, H, 1); bpy.ops.object.transform_apply(scale=True)
assign(s, scr)
box('neck', (0.07, 0.03, 0.28), (MC.x, MC.y + 0.06, 0.75 + 0.14), alu_d, 0.006)
box('base', (0.30, 0.2, 0.01), (MC.x, MC.y + 0.04, 0.755), alu_d, 0.004)

# mechanical keyboard (75%) close to camera, left
KC = Vector((-0.20, -0.235, 0.75))
kb = box('kbcase', (0.33, 0.125, 0.025), (KC.x, KC.y, KC.z + 0.0125), case_m, 0.004)
bpy.ops.mesh.primitive_cube_add(size=1); k = bpy.context.object
k.scale = (0.0175, 0.0175, 0.011); bpy.ops.object.transform_apply(scale=True)
md = k.modifiers.new('bv', 'BEVEL'); md.width = 0.003; md.segments = 3
kme = k.data; kme.materials.append(cap_m); bpy.data.objects.remove(k)
pitch = 0.0191
random.seed(3)
rows = [15, 15, 15, 14, 14, 10]
for r, n in enumerate(rows):
    for c in range(n):
        x = KC.x - 0.145 + c * pitch + (0.004 if r == 3 else 0)
        y = KC.y + 0.052 - r * pitch
        o = bpy.data.objects.new('key', kme); bpy.context.collection.objects.link(o)
        o.location = (x, y, KC.z + 0.031)
        mm = cap2_m if (c == n - 1 or r == 0 and c % 4 == 0) else cap_m
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = mm
        # small glowing legend on some keys
        if random.random() < 0.35:
            bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y + 0.004, KC.z + 0.0422))
            lg = bpy.context.object; lg.scale = (0.006, 0.0016, 1); assign(lg, glow)
bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.014, location=(KC.x + 0.15, KC.y + 0.052, KC.z + 0.036))
assign(bpy.context.object, case_m)

# mouse pad + mouse right
box('pad', (0.40, 0.30, 0.003), (0.16, -0.27, 0.7515), pad_m, 0.001)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0.10, -0.31, 0.765), segments=48, ring_count=24)
ms = bpy.context.object; ms.scale = (0.032, 0.06, 0.018); assign(ms, mouse_m); bpy.ops.object.shade_smooth()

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
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 4.0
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

# group keyboard parts and rotate around keyboard center
kb_objs = [o for o in bpy.data.objects if o.name.startswith(('kbcase', 'key', 'Plane', 'Cylinder'))]
ang = math.radians(-12)
for o in kb_objs:
    d = o.location - KC
    o.location = KC + Vector((d.x * math.cos(ang) - d.y * math.sin(ang), d.x * math.sin(ang) + d.y * math.cos(ang), d.z))
    o.rotation_euler.z += ang
bpy.context.view_layer.update()
os.makedirs(os.path.join(D, 'out3'), exist_ok=True)
r.resolution_x, r.resolution_y = 1080, 1920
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
