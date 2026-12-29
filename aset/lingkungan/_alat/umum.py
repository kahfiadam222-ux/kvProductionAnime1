"""Alat bersama: derau yang bisa disambung, normal map, dan penulis GLB (tekstur tertanam, morph, animasi)."""
import io, json, os, struct
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def folder(nama):
    d = os.path.join(AKAR, nama); os.makedirs(os.path.join(d, 'tekstur'), exist_ok=True); return d

def derau2(n, skala, benih, oktaf=5, gigih=.55):
    """derau fraktal periodik n x n (0..1); skala = jumlah gelombang per sisi"""
    r = np.random.default_rng(benih); hasil = np.zeros((n, n)); amp = 1; tot = 0
    y, x = np.mgrid[0:n, 0:n] / n
    for o in range(oktaf):
        k = int(skala * 2 ** o)
        if k > n: break
        g = r.random((k, k))
        hasil += amp * map_coordinates(g, [y * k, x * k], order=3, mode='grid-wrap'); tot += amp; amp *= gigih
    h = hasil / tot; return np.clip((h - h.min()) / (np.ptp(h) + 1e-9), 0, 1)

def derau3(p, benih):
    """derau nilai 3D (p: N x 3) 0..1"""
    r = np.random.default_rng(benih); T = r.random((64, 64, 64))
    return map_coordinates(T, p.T % 64, order=1, mode='grid-wrap')

def fbm3(p, benih, oktaf=4):
    h = 0; a = 1; t = 0
    for o in range(oktaf): h = h + a * derau3(p * 2 ** o + 7.3 * o, benih); t += a; a *= .5
    return h / t

def normal_dari(tinggi, kuat):
    """normal map (konvensi glTF, +Y ke atas) dari peta tinggi periodik"""
    dx = (np.roll(tinggi, -1, 1) - np.roll(tinggi, 1, 1)) * kuat; dy = (np.roll(tinggi, 1, 0) - np.roll(tinggi, -1, 0)) * kuat
    n = np.dstack([-dx, -dy, np.ones_like(tinggi)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return ((n * .5 + .5) * 255).astype(np.uint8)

def warna(t, titik):
    """peta warna: t 0..1, titik = [(nilai, '#rrggbb'), ...]"""
    x = [a for a, _ in titik]; c = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for _, h in titik], float)
    return np.dstack([np.interp(t, x, c[:, i]) for i in range(3)])

def simpan(arr, path):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(path, **({'quality': 90} if path.endswith('.jpg') else {'optimize': True})); return path

def normal_verteks(V, F):
    N = np.zeros_like(V); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    for i in range(3): np.add.at(N, F[:, i], fn)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)

def lin(c):
    """sRGB 0..1 ke linear (warna verteks glTF harus linear)"""
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)

class GLB:
    def __init__(s):
        s.bin = bytearray(); s.g = {'asset': {'version': '2.0', 'generator': 'kvProductionAnime1'}, 'scene': 0, 'scenes': [{'nodes': []}], 'nodes': [], 'meshes': [], 'materials': [], 'accessors': [], 'bufferViews': [], 'textures': [], 'images': [], 'samplers': [{'magFilter': 9729, 'minFilter': 9987, 'wrapS': 10497, 'wrapT': 10497}]}; s._img = {}
    def _bv(s, data, target=None):
        while len(s.bin) % 4: s.bin.append(0)
        v = {'buffer': 0, 'byteOffset': len(s.bin), 'byteLength': len(data)}
        if target: v['target'] = target
        s.bin += data; s.g['bufferViews'].append(v); return len(s.g['bufferViews']) - 1
    def acc(s, a, tipe, target=None, minmax=False):
        a = np.asarray(a); idx = a.dtype.kind in 'ui'; a = a.astype(np.uint32 if idx else np.float32)
        d = {'bufferView': s._bv(a.tobytes(), target), 'componentType': 5125 if idx else 5126, 'count': a.size if tipe == 'SCALAR' else len(a), 'type': tipe}
        if minmax: d['min'] = np.atleast_2d(a.T).min(1).tolist() if tipe == 'SCALAR' else a.min(0).tolist(); d['max'] = np.atleast_2d(a.T).max(1).tolist() if tipe == 'SCALAR' else a.max(0).tolist()
        s.g['accessors'].append(d); return len(s.g['accessors']) - 1
    def tekstur(s, path):
        if path not in s._img:
            mime = 'image/png' if path.endswith('.png') else 'image/jpeg'
            s.g['images'].append({'bufferView': s._bv(open(path, 'rb').read()), 'mimeType': mime, 'name': os.path.basename(path)})
            s.g['textures'].append({'sampler': 0, 'source': len(s.g['images']) - 1}); s._img[path] = len(s.g['textures']) - 1
        return s._img[path]
    def bahan(s, nama, albedo=None, normal=None, kasar=.95, dua_sisi=False, warna=None, tanpa_cahaya=False, tembus=False, pancar=False):
        pbr = {'metallicFactor': 0, 'roughnessFactor': kasar}
        if albedo: pbr['baseColorTexture'] = {'index': s.tekstur(albedo)}
        if warna: pbr['baseColorFactor'] = warna
        m = {'name': nama, 'pbrMetallicRoughness': pbr, 'doubleSided': dua_sisi}
        if normal: m['normalTexture'] = {'index': s.tekstur(normal)}
        if tanpa_cahaya: m['extensions'] = {'KHR_materials_unlit': {}}; s.g['extensionsUsed'] = ['KHR_materials_unlit']
        if tembus: m['alphaMode'] = 'BLEND'
        s.g['materials'].append(m); return len(s.g['materials']) - 1
    def benda(s, nama, V, F, bahan, N=None, UV=None, C=None, morph=None, geser=None):
        at = {'POSITION': s.acc(V, 'VEC3', 34962, True), 'NORMAL': s.acc(normal_verteks(V, F) if N is None else N, 'VEC3', 34962)}
        if UV is not None: at['TEXCOORD_0'] = s.acc(UV, 'VEC2', 34962)
        if C is not None: at['COLOR_0'] = s.acc(C, 'VEC3', 34962)
        prim = {'attributes': at, 'indices': s.acc(F.reshape(-1).astype(np.uint32), 'SCALAR', 34963), 'material': bahan}
        mesh = {'name': nama, 'primitives': [prim]}
        if morph:
            prim['targets'] = [{'POSITION': s.acc(d, 'VEC3', 34962, True)} for d in morph]; mesh['weights'] = [0] * len(morph)
        s.g['meshes'].append(mesh); node = {'name': nama, 'mesh': len(s.g['meshes']) - 1}
        if geser is not None: node['translation'] = list(map(float, geser))
        s.g['nodes'].append(node); s.g['scenes'][0]['nodes'].append(len(s.g['nodes']) - 1); return len(s.g['nodes']) - 1
    def animasi(s, nama, node, waktu, nilai, jalur='weights'):
        a = {'name': nama, 'samplers': [{'input': s.acc(waktu, 'SCALAR', minmax=True), 'output': s.acc(np.asarray(nilai, np.float32).reshape(-1) if jalur == 'weights' else nilai, 'SCALAR' if jalur == 'weights' else 'VEC4'), 'interpolation': 'LINEAR'}], 'channels': [{'sampler': 0, 'target': {'node': node, 'path': jalur}}]}
        s.g.setdefault('animations', []).append(a)
    def tulis(s, path):
        while len(s.bin) % 4: s.bin.append(0)
        s.g['buffers'] = [{'byteLength': len(s.bin)}]
        for k in ('textures', 'images'):
            if not s.g[k]: del s.g[k]
        if 'textures' not in s.g: del s.g['samplers']
        j = json.dumps(s.g).encode(); j += b' ' * (-len(j) % 4)
        with open(path, 'wb') as f:
            f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(s.bin)) + struct.pack('<I4s', len(j), b'JSON') + j + struct.pack('<I4s', len(s.bin), b'BIN\0') + s.bin)
        print(path, round(os.path.getsize(path) / 1e6, 2), 'MB')
