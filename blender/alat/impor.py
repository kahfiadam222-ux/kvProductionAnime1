"""impor.py <folder ekspor> <keluaran.blend> --nama Kai   susun tokoh hasil ekspor.mjs menjadi berkas Blender (EEVEE, gaya anime).
Satu objek per tokoh: bahan toon, garis tepi (Solidify), gerak dari berkas .pc2 (Mesh Cache), wajah dari urutan gambar."""
import bpy, json, sys, os, base64, struct, shutil, numpy as np
A = sys.argv[1:]; D, OUT = A[0], os.path.abspath(A[1]); NAMA = A[A.index('--nama') + 1] if '--nama' in A else 'Tokoh'
J = json.load(open(f'{D}/tokoh.json')); M = J['mesh']; NF = J['frame']; ARR = lambda s, t, k=0: (lambda a: a.reshape(-1, k) if k else a)(np.frombuffer(base64.b64decode(s), t))
N = sum(m['n'] for m in M); P = np.fromfile(f'{D}/titik.bin', np.float32).reshape(NF, N, 3)[..., [0, 2, 1]] * np.array([.01, -.01, .01], np.float32)
DIR = os.path.dirname(OUT); TX = f'{DIR}/tekstur/{NAMA.lower()}'; GR = f'{DIR}/gerak'; os.makedirs(TX, exist_ok=True); os.makedirs(GR, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = 'BLENDER_EEVEE'; S.render.fps = J['fps']

def kelompok():
    """Grup simpul TOON_KV: bayangan bertingkat, kilap, dan cahaya tepi. Dipakai semua tokoh, jadi sekali diubah semua ikut."""
    g = bpy.data.node_groups.new('TOON_KV', 'ShaderNodeTree'); I = g.interface; n = g.nodes; L = g.links.new
    for nm, t, v in [('Warna', 'NodeSocketColor', (1, 1, 1, 1)), ('Bayangan', 'NodeSocketColor', (.50, .50, .72, 1)), ('Kilap', 'NodeSocketFloat', 0.), ('Kasar', 'NodeSocketFloat', .4), ('Tepi', 'NodeSocketFloat', .35), ('Nyala', 'NodeSocketColor', (0, 0, 0, 1)), ('Alfa', 'NodeSocketFloat', 1.), ('Timbul', 'NodeSocketFloat', 0.)]:
        s = I.new_socket(nm, in_out='INPUT', socket_type=t); s.default_value = v
    I.new_socket('Shader', in_out='OUTPUT', socket_type='NodeSocketShader'); i = n.new('NodeGroupInput'); o = n.new('NodeGroupOutput')
    bm = n.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .35; bm.inputs['Distance'].default_value = .004; L(i.outputs['Timbul'], bm.inputs['Height'])
    df = n.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = (1, 1, 1, 1); L(bm.outputs[0], df.inputs['Normal']); s1 = n.new('ShaderNodeShaderToRGB'); L(df.outputs[0], s1.inputs[0]); bw = n.new('ShaderNodeRGBToBW'); L(s1.outputs[0], bw.inputs[0])
    rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].position = .22; e[0].color = (0, 0, 0, 1); e[1].position = .30; e[1].color = (.62, .62, .62, 1); q = e.new(.62); q.color = (.72, .72, .72, 1); q = e.new(.72); q.color = (1, 1, 1, 1); L(bw.outputs[0], rp.inputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value if False else None; L(rp.outputs[0], mx.inputs[0]); L(i.outputs['Bayangan'], mx.inputs[6]); mx.inputs[7].default_value = (1.04, 1.02, .98, 1)
    k = n.new('ShaderNodeMix'); k.data_type = 'RGBA'; k.blend_type = 'MULTIPLY'; k.inputs[0].default_value = 1; L(i.outputs['Warna'], k.inputs[6]); L(mx.outputs[2], k.inputs[7])
    gl = n.new('ShaderNodeBsdfAnisotropic'); L(i.outputs['Kasar'], gl.inputs['Roughness']); L(bm.outputs[0], gl.inputs['Normal']); s2 = n.new('ShaderNodeShaderToRGB'); L(gl.outputs[0], s2.inputs[0]); b2 = n.new('ShaderNodeRGBToBW'); L(s2.outputs[0], b2.inputs[0]); r2 = n.new('ShaderNodeMapRange'); r2.interpolation_type = 'SMOOTHSTEP'; r2.inputs[1].default_value = .55; r2.inputs[2].default_value = .95; L(b2.outputs[0], r2.inputs[0]); m2 = n.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; L(r2.outputs[0], m2.inputs[0]); L(i.outputs['Kilap'], m2.inputs[1])
    lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; r3 = n.new('ShaderNodeMapRange'); r3.interpolation_type = 'SMOOTHSTEP'; r3.inputs[1].default_value = .55; r3.inputs[2].default_value = .85; L(lw.outputs['Facing'], r3.inputs[0]); m3 = n.new('ShaderNodeMath'); m3.operation = 'MULTIPLY'; L(r3.outputs[0], m3.inputs[0]); L(i.outputs['Tepi'], m3.inputs[1]); m4 = n.new('ShaderNodeMath'); m4.operation = 'MULTIPLY'; L(m3.outputs[0], m4.inputs[0]); L(rp.outputs[0], m4.inputs[1])
    sm = n.new('ShaderNodeMath'); L(m2.outputs[0], sm.inputs[0]); L(m4.outputs[0], sm.inputs[1])
    ad = n.new('ShaderNodeMix'); ad.data_type = 'RGBA'; ad.blend_type = 'SCREEN'; L(sm.outputs[0], ad.inputs[0]); L(k.outputs[2], ad.inputs[6]); ad.inputs[7].default_value = (.80, .88, 1, 1)
    ny = n.new('ShaderNodeMix'); ny.data_type = 'RGBA'; ny.blend_type = 'ADD'; ny.inputs[0].default_value = 1; L(ad.outputs[2], ny.inputs[6]); L(i.outputs['Nyala'], ny.inputs[7])
    em = n.new('ShaderNodeEmission'); L(ny.outputs[2], em.inputs[0]); tr = n.new('ShaderNodeBsdfTransparent'); ms = n.new('ShaderNodeMixShader'); L(i.outputs['Alfa'], ms.inputs[0]); L(tr.outputs[0], ms.inputs[1]); L(em.outputs[0], ms.inputs[2]); L(ms.outputs[0], o.inputs[0])
    for a, q in enumerate(n): q.location = (a % 8 * 220, -(a // 8) * 260)
    return g
TOON = kelompok(); GB = {}
def gambar(t):
    if t not in GB:
        ub = J['ubah'].get(str(t))
        if ub:   # wajah berubah tiap frame: urutan lengkap, frame yang diam menyalin frame sebelumnya
            kini = f'{D}/t{t}.png'
            for f in range(NF):
                if f in ub: kini = f'{D}/t{t}_{f:04d}.png'
                shutil.copy(kini, f'{TX}/t{t}_{f + 1:04d}.png')
            im = bpy.data.images.load(f'{TX}/t{t}_0001.png'); im.source = 'SEQUENCE'
        else: shutil.copy(f'{D}/t{t}.png', f'{TX}/t{t}.png'); im = bpy.data.images.load(f'{TX}/t{t}.png')
        im.name = f'{NAMA}_t{t}'; GB[t] = im
    return GB[t]
def bahan(m, i):
    b = bpy.data.materials.new(f'{NAMA}_{i:02d}'); b.use_nodes = True; T = b.node_tree; T.nodes.clear(); L = T.links.new; o = T.nodes.new('ShaderNodeOutputMaterial'); g = T.nodes.new('ShaderNodeGroup'); g.node_tree = TOON; L(g.outputs[0], o.inputs[0]); o.location = (300, 0)
    w = T.nodes.new('ShaderNodeVertexColor'); w.layer_name = 'Warna'; w.location = (-600, -200); x = T.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.location = (-300, 0); L(w.outputs[0], x.inputs[7]); L(x.outputs[2], g.inputs['Warna'])
    def tek(t, y):
        q = T.nodes.new('ShaderNodeTexImage'); q.image = gambar(t); q.location = (-700, y)
        if q.image.source == 'SEQUENCE': q.image_user.frame_duration = NF; q.image_user.frame_start = 1; q.image_user.use_auto_refresh = True
        return q
    if m['map'] >= 0: L(tek(m['map'], 200).outputs[0], x.inputs[6])
    else: x.inputs[6].default_value = (*m['warna'], 1)
    kulit = m['jenis'].startswith('polesk') or (m['warna'][0] > .85 and .6 < m['warna'][1] < .9 and m['warna'][2] < .75 and m['map'] < 0)
    kain = m['jenis'].endswith('K'); rambut = m['jenis'] == 'polesuU' and m['dua'] and m['map'] >= 0; g.inputs['Bayangan'].default_value = (.80, .50, .50, 1) if kulit else (.36, .37, .60, 1); g.inputs['Kilap'].default_value = 0 if kulit else .12 if rambut else .38 if m['logam'] > .25 else .03 if kain else .14; g.inputs['Kasar'].default_value = max(.12, m['kasar'] * .7); g.inputs['Tepi'].default_value = .16 if kulit else .40
    if kain and m['map'] >= 0:   # tenun halus dan lipatan lembut
        uv = T.nodes.new('ShaderNodeTexCoord'); ns = T.nodes.new('ShaderNodeTexNoise'); mp = T.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, 4, 1); ns.inputs['Scale'].default_value = 1.; ns.inputs['Detail'].default_value = 3; L(uv.outputs['UV'], mp.inputs[0]); L(mp.outputs[0], ns.inputs['Vector']); L(ns.outputs[0], g.inputs['Timbul'])
    if m['peta'] >= 0: L(tek(m['peta'], -500).outputs[0], g.inputs['Nyala'])
    elif m['nyala']: g.inputs['Nyala'].default_value = (*m['nyala'], 1)
    if m['opas'] < 1: g.inputs['Alfa'].default_value = m['opas']; b.surface_render_method = 'BLENDED'
    b.use_backface_culling = not m['dua']; return b

# titik kembar di jahitan disatukan supaya bayangan mulus; tepi tajam (arah normal beda) dibiarkan
peta = np.zeros(N, int); simpan = []; muka = []; UV = []; WR = []; MT = []; GS = []; mats = []; idB = {}; k0 = 0; U = [0, NF // 2, NF - 1]
for i, m in enumerate(M):
    n = m['n']; nr = ARR(m['nr'], np.float32, 3); uv = ARR(m['uv'], np.float32, 2); wr = ARR(m['w'], np.float32, 3); ix = ARR(m['ix'], np.uint32, 3).astype(int); jejak = {}; lok = np.zeros(n, int)
    pk = np.round(P[U, k0:k0 + n].transpose(1, 0, 2).reshape(n, -1) * 2e4).astype(int)
    for v in range(n):
        L_ = jejak.setdefault(tuple(pk[v]), [])
        for (w, a) in L_:
            if a @ nr[v] > .8: lok[v] = w; break
        else: L_.append((len(simpan), nr[v])); lok[v] = len(simpan); simpan.append(k0 + v); GS.append(0. if m['garis'] < .1 else .55 if m['n'] == 909 else 1.)
    f = lok[ix]; ok = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2]); muka.append(f[ok]); UV.append(uv[ix[ok]].reshape(-1, 2)); WR.append(wr[ix[ok]].reshape(-1, 3))
    if m['bahan'] not in idB: idB[m['bahan']] = len(mats); mats.append(bahan(m, i))
    MT.append(np.full(ok.sum(), idB[m['bahan']])); k0 += n
F = np.concatenate(muka); Q = P[:, simpan].copy(); wj = next((i for i, m in enumerate(M) if m['jenis'].startswith('polesk') and m['peta'] >= 0), -9)
for i, m in enumerate(M):
    f = muka[i]
    if m['jenis'] == 'poleslL' or (m['jenis'].endswith('L') and m['map'] >= 0 and m['dua']):   # pelindung lengan dan kaki sedikit dilonggarkan supaya kain tidak menembus
        no = np.zeros_like(Q); c = np.cross(Q[:, f[:, 1]] - Q[:, f[:, 0]], Q[:, f[:, 2]] - Q[:, f[:, 0]]); v = np.unique(f)
        for k in range(3): np.add.at(no, (slice(None), f[:, k]), c)
        Q[:, v] += no[:, v] / np.maximum(np.linalg.norm(no[:, v], axis=2, keepdims=True), 1e-12) * .0075
    if i == wj + 1 and m['map'] < 0:   # tepi kulit kepala bergerigi dihaluskan
        e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, jm = np.unique(e, axis=0, return_counts=True); u = u[jm == 1]; tt = {}
        for a, b in u: tt.setdefault(a, []).append(b); tt.setdefault(b, []).append(a)
        v = [a for a in tt if len(tt[a]) == 2]; nb = np.array([tt[a] for a in v]); ps = Q[:, np.unique(f)].mean(1, keepdims=True); r0 = np.linalg.norm(Q[:, v] - ps, axis=2, keepdims=True)
        for _ in range(14): Q[:, v] = Q[:, v] * .4 + (Q[:, nb[:, 0]] + Q[:, nb[:, 1]]) * .3
        d = Q[:, v] - ps; Q[:, v] = ps + d * r0 / np.linalg.norm(d, axis=2, keepdims=True)
me = bpy.data.meshes.new(NAMA); me.from_pydata(Q[0].tolist(), [], F.tolist()); ob = bpy.data.objects.new(NAMA, me); C = bpy.data.collections.new(NAMA); S.collection.children.link(C); C.objects.link(ob)
if len(me.polygons) != len(F): raise SystemExit('jumlah muka berubah')
l = me.uv_layers.new(name='UV'); l.data.foreach_set('uv', np.concatenate(UV).ravel()); c = me.color_attributes.new('Warna', 'FLOAT_COLOR', 'CORNER'); W = np.concatenate(WR); c.data.foreach_set('color', np.c_[W, np.ones(len(W))].ravel()); me.polygons.foreach_set('material_index', np.concatenate(MT)); me.shade_smooth()
import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.join_triangles(bm, faces=bm.faces, cmp_seam=False, cmp_sharp=False, cmp_uvs=True, cmp_materials=True, angle_face_threshold=.9, angle_shape_threshold=1.2); bm.to_mesh(me); bm.free()
for b in mats: me.materials.append(b)
gb = bpy.data.materials.new('GARIS_KV'); gb.use_nodes = True; T = gb.node_tree; T.nodes.clear(); e = T.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.012, .008, .018, 1); T.links.new(e.outputs[0], T.nodes.new('ShaderNodeOutputMaterial').inputs[0]); gb.use_backface_culling = True; gb.use_backface_culling_shadow = True; me.materials.append(gb)
vg = ob.vertex_groups.new(name='garis'); [vg.add([i for i, g in enumerate(GS) if g == q], q, 'REPLACE') for q in (.55, 1.)]
with open(f'{GR}/{NAMA.lower()}.pc2', 'wb') as h: h.write(b'POINTCACHE2\0' + struct.pack('<iiffi', 1, len(simpan), 1., 1., NF)); h.write(Q.astype('<f4').tobytes())
mc = ob.modifiers.new('Gerak', 'MESH_CACHE'); mc.cache_format = 'PC2'; mc.forward_axis = 'POS_Y'; mc.up_axis = 'POS_Z'; mc.frame_start = 1
sb = ob.modifiers.new('Halus', 'SUBSURF'); sb.levels = 0; sb.render_levels = 1; sb.boundary_smooth = 'PRESERVE_CORNERS'
so = ob.modifiers.new('Garis tepi', 'SOLIDIFY'); so.thickness = .0036; so.offset = 1; so.use_flip_normals = True; so.use_rim = False; so.material_offset = 999; so.vertex_group = 'garis'
# tempat di dunia: dari posisi layar dan kamera mesin
if J.get('C') and J['C'][0]:
    for f, (t, c) in enumerate(zip(J['tr'], J['C'])): ob.location.x = c.get('x', 0) + (t[4] - 135) / (t[0] * 100); ob.keyframe_insert('location', index=0, frame=f + 1)
S.frame_start = 1; S.frame_end = NF; S.view_settings.view_transform = 'Standard'
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); mc.filepath = f'//gerak/{NAMA.lower()}.pc2'
for im in bpy.data.images: im.filepath = bpy.path.relpath(im.filepath)
bpy.ops.wm.save_mainfile(compress=True); print(NAMA, len(simpan), 'titik dari', N, len(F), 'muka', len(mats), 'bahan', os.path.getsize(OUT) // 1024, 'KB')
