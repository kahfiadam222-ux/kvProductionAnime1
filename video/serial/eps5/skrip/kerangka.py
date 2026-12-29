import json, math, sys, subprocess
sys.path.insert(0, '/tmp/claude-0/s/171780634141/scratchpad/gabung/skill/kartun-kisah/scripts'); import suara, numpy as np
K = '/tmp/claude-0/s/171780634141/scratchpad/gabung/skill/kartun-kisah/contoh/'; S = '/tmp/claude-0/s/171780634141/scratchpad/eps5/'
e3 = json.load(open(K + 'serial_eps3.json')); tokoh = {k: e3['tokoh'][k] for k in ('kai', 'kakak')}
polos = {'unsur': 'angin', 'senjata': None, 'sepatu': '#3a2a20', 'polosKain': 1}
tokoh['kenshin'] = {**tokoh['kai'], 'nama': 'Kenshin', 'unsur': 'petir', 'senjata': None, 'mata': '#7a6ae8', 'rambut': {'gaya': 'kuncir', 'w': '#1c1a33', 't': '#565690'}, 'gaya': 'samurai', 'badan': {'jenis': 'silang', 'w': '#20264a', 'w2': '#c8a24a', 'w3': '#0f1022'}, 'jubah': {'w': '#2c2a5e', 'd': '#14122c', 'n': 5, 'p': 92}, 'jenisMata': 'tajam', 'besar': 1.08}
for k in ('kacamata', 'proporsi', 'gayaPenuh', 'polos'): tokoh['kenshin'].pop(k, None)
tokoh['komandan'] = {**polos, 'nama': 'Komandan', 'mata': '#3a2418', 'rambut': {'gaya': 'cepak', 'w': '#2a1a14', 't': '#4a3428', 'dahi': 14}, 'jenggot': '#2a1c14', 'badan': {'jenis': 'zirah', 'w': '#7a4a24', 'w2': '#c89048', 'w3': '#3a2414'}, 'besar': 1.14, 'jenisMata': 'berani'}
tokoh['kai'] = {**tokoh['kai'], 'jenisMata': 'berani', 'mataT': .82, 'alisT': 1.75, 'rona': 0}  # Kai laki-laki: mata lebih tegas, alis tebal, tanpa rona
tokoh['kenshin'] = {**tokoh['kenshin'], 'pedangPinggang': 2}

# ---- suara: waktu baris dan tingkat mulut per 1/12 detik ----
TL = json.load(open(S + 'timeline_eps5.json'))
raw = suara.baca(S + 'vo_eps5.mp3'); rp = suara.rapikan(raw)
SR = suara.SR; n30 = int(.03 * SR); en = np.sqrt(np.mean(raw[:len(raw) // n30 * n30].reshape(-1, n30) ** 2, 1)); amb = max(.12 * np.percentile(en, 95), 2.5 * np.percentile(en, 5)); i0 = np.flatnonzero(en > min(amb, .5 * en.max()))[0]
OFF = .15 - max(0, (i0 - 2) * n30) / SR
x = np.concatenate([np.zeros(int(.15 * SR), np.float32), rp]); FPS = 12; L12 = int(SR / FPS)
E = np.array([np.sqrt(np.mean(x[i:i + L12] ** 2)) for i in range(0, len(x) - L12, L12)]); P95 = np.percentile(E, 95)
for r in TL: r['a'] = round(r['mulai'] + OFF, 2); r['z'] = round(r['selesai'] + OFF, 2)
T = lambda i: TL[i]['a']
DURASI = round(TL[-1]['z'] + 1.7, 2)
def mulut(nama):
    v = ['0'] * (int(DURASI * FPS) + 24)
    for r in TL:
        if r['s'] != nama: continue
        for k in range(int(r['a'] * FPS), min(len(E), int(r['z'] * FPS) + 1)):
            v[k] = '2' if E[k] > .55 * P95 else '1' if E[k] > .14 * P95 else '0'
    return ''.join(v)
MULUT = {n: mulut(n) for n in ('kai','kyui','kenshin','ayah','ibu','darsa','warga','bayangan')}
ALIS = {n: [(r['a'] - .1, 1.0 if r['teks'].endswith('!') else -.35 if r['teks'].endswith('?') else .45) for r in TL if r['s'] == n] for n in MULUT}

# ---- lokasi: C = pusat, F = arah ke kamera ----
class Lok:
    def __init__(s, cx, cz, fx, fz):
        l = math.hypot(fx, fz); s.C = (cx, cz); s.F = (fx / l, fz / l); s.R = (s.F[1], -s.F[0])
    def w(s, u, v): return [round(s.C[0] + u * s.R[0] + v * s.F[0], 3), round(s.C[1] + u * s.R[1] + v * s.F[1], 3)]
    def a(s, phi): p = math.radians(phi); d = (math.sin(p) * s.R[0] + math.cos(p) * s.F[0], math.sin(p) * s.R[1] + math.cos(p) * s.F[1]); return round(math.degrees(math.atan2(d[0], d[1])), 1)
AIR = Lok(28, -284, 1, .25); ALUN = Lok(0, 4, .1, 1); LATIH = Lok(30, 40, 1, .25); BUKIT = Lok(-196, 17, .15, 1); TEMPUR = Lok(-196, 4, .1, 1); RUMAH = Lok(-16, 66.5, -.75, -.7)

SUARA_TOKOH = {'kai': 'kai', 'kakak': 'kyui', 'kenshin': 'kenshin', 'ayah': 'ayah', 'ibu': 'ibu', 'darsa': 'darsa'}
def A(L, nama, u, v, phi, laku=None, tk=None, **kw):
    a = {'kerja': 'tegak', 'nama': nama, 'di': L.w(u, v), 'arah': L.a(phi), 'angin': -18, '_u': (u, v, phi), **kw}
    if (tk or nama) in tokoh: a['tokoh'] = tk or nama
    if nama in SUARA_TOKOH: a['_s'] = SUARA_TOKOH[nama]
    a['laku'] = laku or [[0, 'tegak']]
    return a
def W(L, benih, u, v, phi, laku=None, **kw): a = A(L, f'w{benih}', u, v, phi, laku, benih=benih, **kw); a['isi'] = {}; return a

adegan = []
def cam(L, p, atas, ke, fov, naik=1.25, t=0, mr=0):
    k = {'t': t, 'p': [L.w(*p)[0], 0, L.w(*p)[1]], 'atas': atas, 'fov': fov, 'naik': naik, 'ke': ke}
    if isinstance(ke, (list, tuple)): q = L.w(ke[0], ke[2]); k['ke'] = [q[0], ke[1], q[1]]; k['keTanah'] = 1
    if mr: k['miring'] = mr
    return k
def shot(L, jenis, who, aktor, dur, **o):
    """kamera dekat setinggi mata; dorong pelan tanpa melayang"""
    by = {a['nama']: a for a in aktor}; u, v, phi = by[who]['_u'] if who in by else (0, 0, 0); sx = math.sin(math.radians(phi)); cz = math.cos(math.radians(phi)); side = o.get('side', 1)
    def two(p, atas, fov, naik=1.25, ke=who, k=.9, mr=0):
        kv = (u, v) if ke == who else None
        p2 = ((p[0] - u) * k + u, (p[1] - v) * k + v)
        return [cam(L, p, atas, ke, fov, naik, 0, mr), cam(L, p2, atas, ke, fov - 1, naik, dur, mr)]
    if jenis == 'cu': return two((u + 1.2 * sx, v + 1.75), 1.45, 34, 1.33)
    if jenis == 'ecu': return two((u + .7 * sx, v + 1.5), 1.45, 27, 1.42, k=.93)
    if jenis == 'med': return two((u + 1.1 * sx + .2 * side, v + 2.4), 1.3, 41, 1.3 if who == 'komandan' else 1.15)
    if jenis == 'low': return two((u + .9 * sx + .5 * side, v + 1.7), .35, 46, 1.15, k=.86)
    if jenis == 'dutch': return two((u + 1.0 * sx + .4 * side, v + 1.8), 1.0, 40, 1.2, mr=9 * side)
    if jenis == 'ots':
        ou, ov, _ = by[o['dari']]['_u']; dx, dv = ou - u, ov - v; l = math.hypot(dx, dv) or 1
        return two((ou + dx / l * 1.1, ov + dv / l * 1.1 + 1.3), 1.65, 34, 1.25, k=.95)
    if jenis == 'dua': return [cam(L, (o.get('cx', 0) + o.get('ox', .3), o.get('cv', 0) + o.get('d', 3.4)), 1.3, [o.get('cx', 0), 1.05, o.get('cv', 0)], 42), cam(L, (o.get('cx', 0) + o.get('ox', .3) * .5, o.get('cv', 0) + o.get('d', 3.4) * .9), 1.3, [o.get('cx', 0), 1.08, o.get('cv', 0)], 41, t=dur)]
    raise ValueError(jenis)

def D(mulai, nama, jam, aktor, kamera, sfx=None, goyang=.12, potong=1, **kw):
    a = {'mulai': round(mulai, 2), 'drone': {'nama': f'{len(adegan) + 1:02d}_{nama}', 'jam': jam, 'kupu': 0, 'burung': 0 if jam in ('malam', 'senja') else 1, 'kabur': 0, 'aktor': aktor, 'kamera': {'goyang': goyang, 'rendah': .12, 'kunci': kamera}, **kw}}
    if potong: a['potong'] = 1
    q1 = aktor[0]['di'] if aktor else [0, 0]
    for L_, T_ in ((AIR, (('bongkah', -2.4, -2.8, .9), ('tebing', 2.8, -3.6, 1.2), ('lempeng', -.3, -6.5, 1.5))), (BUKIT, (('runcing', -4.0, -4.5, 1.0), ('bongkah', 4.4, -5.5, 1.1))), (TEMPUR, (('tebing', -7.8, -4.0, 1.7), ('runcing', 7.8, -3.5, 1.5), ('bongkah', -4.5, -9.5, 1.6)))):
        if math.hypot(q1[0] - L_.C[0], q1[1] - L_.C[1]) < 9: a['drone']['batu'] = [{'k': k, 'di': L_.w(u, v), 's': sk, 'arah': 40 * i} for i, (k, u, v, sk) in enumerate(T_)]
    q0 = aktor[0]['di'] if aktor else [0, 0]
    for L_, r_ in ((TEMPUR, 9), (BUKIT, 3.5)):
        if math.hypot(q0[0] - L_.C[0], q0[1] - L_.C[1]) < 9: a['drone'].setdefault('tanpaRumput', []).append([L_.C[0], L_.C[1] - (2 if L_ is TEMPUR else 0), r_])
    if sfx: a['sfx'] = [{'t': t, 'n': n, 'g': g} for t, n, g in sfx]
    adegan.append(a); return a
def studio(mulai, **kw):
    a = {'mulai': round(mulai, 2), 'potong': 1, **kw}; adegan.append(a); return a

def hujan(L, u=0, v=0): q = L.w(u, v); return {'jenis': 'percik', 'di': q, 'naik': 2.6, 'luas': [2.6, .8, 2.6], 'n': 520, 'umur': .45, 'laju': [.4, -6.2, 0], 'sebar': .08, 'ukur': [.005, .011], 'warna': '#b8ccff', 'alfa': .65, 'terang': 1.3}
def percik(L, u, v, naik, warna='#cfe0ff', n=90, mulai=0, laju=.4): return {'jenis': 'percik', 'di': L.w(u, v), 'naik': naik, 'luas': [.3, .3, .3], 'n': n, 'umur': 1.2, 'laju': [0, laju, 0], 'sebar': 1.1, 'ukur': [.008, .026], 'warna': warna, 'alfa': .95, 'terang': 2.4, 'mulai': mulai}
def debu(L, u, v, mulai=0, warna='#a08060', n=70): return {'jenis': 'percik', 'di': L.w(u, v), 'naik': .15, 'luas': [1.0, .2, 1.0], 'n': n, 'umur': 1.0, 'laju': [0, .9, 0], 'sebar': 1.1, 'ukur': [.014, .04], 'warna': warna, 'alfa': .85, 'terang': 1.0, 'mulai': mulai}
def B(L, jenis, u, v, arah=0, **kw): return {'jenis': jenis, 'di': L.w(u, v), 'arah': L.a(arah), **kw}
def lampu(L, u, y, v, w='#ff9a60', k=.3): q = L.w(u, v); return {'di': [q[0], y, q[1]], 'w': w, 'k': k, 'kedip': .08, 'tanah': 1}
MALAM = {'terang': .98}

