"""panggung.py <tokoh.blend> <folder hasil> --frame 80,30 [--putar 0,45,180] [--skala 50] [--dekat]   panggung uji: cahaya, lantai, kamera, lalu render gambar diam."""
import bpy, sys, os, math, time
from mathutils import Vector
A = sys.argv[1:]; opt = lambda k, d=None: A[A.index('--' + k) + 1] if '--' + k in A else d
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A[0])); S = bpy.context.scene; OB = next(o for o in S.objects if o.type == 'MESH'); os.makedirs(A[1], exist_ok=True)
def cahaya(nm, arah, kuat, w, sudut):
    l = bpy.data.lights.new(nm, 'SUN'); l.energy = kuat; l.color = w; l.angle = math.radians(sudut); o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.rotation_euler = Vector(arah).to_track_quat('-Z', 'Y').to_euler(); return l
cahaya('Matahari', (.85, .50, -.80), 3.1, (1, .97, .92), 1.5); cahaya('Tepi', (-.6, -.8, -.3), .7, (.75, .85, 1), 5).use_shadow = False
w = bpy.data.worlds.new('Langit'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.46, .62, .86, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .22
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; m = bpy.data.materials.new('Lantai'); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); q = T.nodes.new('ShaderNodeGroup'); q.node_tree = bpy.data.node_groups['TOON_KV']; q.inputs['Warna'].default_value = (.36, .44, .56, 1); q.inputs['Tepi'].default_value = 0; T.links.new(q.outputs[0], T.nodes.new('ShaderNodeOutputMaterial').inputs[0]); g.data.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 14, 0), rotation=(math.pi / 2, 0, 0)); d = bpy.context.object; m = bpy.data.materials.new('Belakang'); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); e = T.nodes.new('ShaderNodeEmission'); r = T.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.55, .70, .88, 1); r.color_ramp.elements[1].color = (.12, .28, .62, 1); r.color_ramp.elements[0].position = .5; r.color_ramp.elements[1].position = .65; t = T.nodes.new('ShaderNodeTexCoord'); s = T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(t.outputs['Generated'], s.inputs[0]); T.links.new(s.outputs[1], r.inputs[0]); T.links.new(r.outputs[0], e.inputs[0]); T.links.new(e.outputs[0], T.nodes.new('ShaderNodeOutputMaterial').inputs[0]); d.data.materials.append(m)
c = bpy.data.cameras.new('Kamera'); cam = bpy.data.objects.new('Kamera', c); S.collection.objects.link(cam); S.camera = cam; c.lens = 60
S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.render.resolution_percentage = int(opt('skala', 50)); S.eevee.taa_render_samples = int(opt('sampel', 16)); S.eevee.use_shadows = True
if '--klip' in A:   # klip utuh: kamera mengikuti dari agak samping. --langkah 2 = tiap dua frame
    t = bpy.data.objects.new('Sasaran', None); S.collection.objects.link(t); n = S.frame_end
    for f in (1, 14, 26, 34, 42, 48, n): S.frame_set(f); t.location = (OB.location.x + .1, 0, .95 if f < 45 else 1.02); t.keyframe_insert('location', frame=f)
    for f, dx, jr, z in ((1, 1.6, 5.6, 1.0), (40, 1.2, 5.0, 1.05), (n, .5, 3.4, 1.2)): S.frame_set(f); cam.location = (OB.location.x + dx, -jr, z); cam.keyframe_insert('location', frame=f)
    k = cam.constraints.new('TRACK_TO'); k.target = t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'; L = int(opt('langkah', 1)); S.frame_set(1)
    if '--simpan' in A:
        S.render.use_motion_blur = True; S.render.motion_blur_shutter = .35; pk = S.render.resolution_percentage; S.render.resolution_percentage = 100; S.eevee.taa_render_samples = 64; q = S.render.image_settings; q.media_type = 'VIDEO'; q.file_format = 'FFMPEG'; S.render.ffmpeg.format = 'MPEG4'; S.render.ffmpeg.codec = 'H264'; S.render.ffmpeg.constant_rate_factor = 'HIGH'; S.render.filepath = '//hasil_render.mp4'
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(opt('simpan')), compress=True, relative_remap=True); q.media_type = 'IMAGE'; q.file_format = 'PNG'; S.render.use_motion_blur = False; S.render.resolution_percentage = pk; S.eevee.taa_render_samples = int(opt('sampel', 16))
    if '--tanpa-render' in A: sys.exit()
    for f in range(int(opt('mulai', 1)), n + 1, L): S.frame_set(f); S.render.filepath = os.path.abspath(f'{A[1]}/k{f:03d}.png'); t0 = time.time(); bpy.ops.render.render(write_still=True); print('RENDER', f, round(time.time() - t0, 1), flush=True)
    sys.exit()
dk = '--dekat' in A
for f in map(int, opt('frame', '80').split(',')):
    S.frame_set(f); x = OB.location.x
    for p in map(float, opt('putar', '0').split(',')):
        a = math.radians(p); jr, tg = (2.3, 1.42) if dk else (5.4, .92); cam.location = (x + math.sin(a) * jr, -math.cos(a) * jr, tg + (.03 if dk else .12)); cam.rotation_euler = (Vector((x, 0, tg)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        t0 = time.time(); S.render.filepath = os.path.abspath(f'{A[1]}/f{f:03d}_{int(p):03d}{"d" if dk else ""}.png'); bpy.ops.render.render(write_still=True); print('RENDER', f, p, round(time.time() - t0, 1), flush=True)
