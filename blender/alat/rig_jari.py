"""rig_jari.py <berkas.blend> ...   tambah tulang jari (3 ruas x 5 jari x 2 tangan) ke tokoh bertulang.
Jari dikenali dari pulau mesh yang terpisah di dalam grup 'tangan.L/R'. Aksi baru: genggam dan buka.
Aman dijalankan ulang (berkas yang sudah punya tulang jari dilewati)."""
import bpy, sys, math, collections, numpy as np
from mathutils import Vector
NAMA = ('jempol', 'telunjuk', 'tengah', 'manis', 'kelingking')
TEKUK = {'jempol': (18, 28, 28)}          # derajat per ruas saat menggenggam
BIASA = (65, 80, 55)

def pulau(me, V):
    par = {i: i for i in V}
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for e in me.edges:
        a, b = e.vertices
        if a in V and b in V: par[f(a)] = f(b)
    C = collections.defaultdict(list)
    for i in V: C[f(i)].append(i)
    return list(C.values())

def cari_jari(o, R, s):
    gi = o.vertex_groups['tangan.' + s].index
    V = {v.index for v in o.data.vertices if any(g.group == gi and g.weight > .5 for g in v.groups)}
    h = R.data.bones['tangan.' + s].head_local; d = (R.data.bones['tangan.' + s].tail_local - h).normalized()
    K = [c for c in pulau(o.data, V) if len(c) >= 20]
    if len(K) < 6: return None
    ke_rig = R.matrix_world.inverted() @ o.matrix_world
    P = [np.array([ke_rig @ o.data.vertices[i].co for i in c]) for c in K]
    telapak = min(range(len(K)), key=lambda i: (P[i] - np.array(h)).dot(np.array(d)).min())
    J = [(K[i], P[i]) for i in range(len(K)) if i != telapak]
    if len(J) != 5: return None
    hasil = []
    for c, p in J:
        m = p.mean(0); sumbu = np.linalg.svd(p - m)[2][0]
        if sumbu.dot(np.array(d)) < 0: sumbu = -sumbu
        t = (p - m) @ sumbu; lo, hi = t.min(), t.max(); L = hi - lo
        pangkal = p[t <= lo + .14 * L].mean(0); ujung = p[t >= hi - .10 * L].mean(0)
        hasil.append(dict(v=c, t=(t - lo) / L, a=Vector(pangkal), b=Vector(ujung), mulai=float((p - np.array(h)).dot(np.array(d)).min())))
    jempol = min(hasil, key=lambda q: q['mulai']); sisa = sorted((q for q in hasil if q is not jempol), key=lambda q: q['a'].y)   # tokoh menghadap -Y
    return [jempol] + sisa

def pasang(path):
    bpy.ops.wm.open_mainfile(filepath=path); bpy.context.preferences.filepaths.save_version = 0
    R = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    if any(b.name.startswith('jempol_1') for b in R.data.bones): return 'sudah ada'
    badan = [o for o in bpy.data.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers) and 'tangan.L' in o.vertex_groups]
    temu = {}
    for s in 'LR':
        for o in badan:
            j = cari_jari(o, R, s)
            if j: temu[s] = (o, j); break
        if s not in temu: return f'GAGAL: lima jari tangan {s} tidak terpisah'
    bpy.context.view_layer.objects.active = R; R.hide_set(False); R.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for s, (o, J) in temu.items():
        arah = sum((q['b'] - q['a'] for q in J[1:]), Vector()).normalized()
        lintang = (J[4]['a'] - J[1]['a']).normalized()
        n = arah.cross(lintang).normalized()                       # normal telapak: menghadap ke badan
        if n.x * (1 if s == 'L' else -1) > 0: n.negate()
        for nm, q in zip(NAMA, J):
            induk = R.data.edit_bones['tangan.' + s]
            for k in range(3):
                e = R.data.edit_bones.new(f'{nm}_{k + 1}.{s}')
                e.head = q['a'].lerp(q['b'], k / 3); e.tail = q['a'].lerp(q['b'], (k + 1) / 3)
                e.parent = induk; e.use_connect = k > 0; e.align_roll(n); induk = e
    bpy.ops.object.mode_set(mode='OBJECT')
    for s, (o, J) in temu.items():
        tangan = o.vertex_groups['tangan.' + s]
        for nm, q in zip(NAMA, J):
            g = [o.vertex_groups.new(name=f'{nm}_{k + 1}.{s}') for k in range(3)]
            for i, t in zip(q['v'], q['t']):
                mulus = lambda x: float(np.clip(x / .16 + .5, 0, 1))
                a, b, c = mulus(t - .08), mulus(t - 1 / 3), mulus(t - 2 / 3)
                w = [1 - a, a * (1 - b), a * b * (1 - c), a * b * c]    # telapak, ruas 1, 2, 3
                lama = next((x.weight for x in o.data.vertices[i].groups if x.group == tangan.index), 1.)
                tangan.add([i], w[0] * lama, 'REPLACE')
                for k in range(3): g[k].add([i], w[k + 1] * lama, 'REPLACE')
    aksi_lama = R.animation_data.action if R.animation_data else None
    slot = R.animation_data.action_slot if aksi_lama else None
    R.animation_data_create()
    for nama, kuat in (('buka', 0.), ('genggam', 1.)):
        a = bpy.data.actions.new(nama); a.use_fake_user = True; R.animation_data.action = a
        for s in 'LR':
            for nm in NAMA:
                for k in range(3):
                    pb = R.pose.bones[f'{nm}_{k + 1}.{s}']; pb.rotation_mode = 'XYZ'
                    pb.rotation_euler = (math.radians(TEKUK.get(nm, BIASA)[k]) * kuat, 0, 0); pb.keyframe_insert('rotation_euler', frame=1)
    for pb in R.pose.bones:
        if pb.name.rsplit('.', 1)[0].rsplit('_', 1)[0] in NAMA: pb.rotation_euler = (0, 0, 0)
    R.animation_data.action = aksi_lama
    if aksi_lama and slot: R.animation_data.action_slot = slot
    bpy.ops.wm.save_mainfile(compress=True)
    return f'ok, {len(R.data.bones)} tulang'

for f in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]):
    print('JARI', f.rsplit('/', 1)[-1], pasang(f), flush=True)
