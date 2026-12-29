import json, math, sys, subprocess
sys.path.insert(0, '/home/user/kvproductionanime1/skill/kartun-kisah/scripts'); import suara, numpy as np
K = '/home/user/kvproductionanime1/skill/kartun-kisah/contoh/'; S = '/tmp/claude-0/s/968748328240/scratchpad/eps4/'
e3 = json.load(open(K + 'serial_eps3.json')); tokoh = {k: e3['tokoh'][k] for k in ('kai', 'kakak')}
polos = {'unsur': 'angin', 'senjata': None, 'sepatu': '#3a2a20', 'polosKain': 1}
tokoh['kenshin'] = {**tokoh['kai'], 'nama': 'Kenshin', 'unsur': 'petir', 'senjata': None, 'mata': '#7a6ae8', 'rambut': {'gaya': 'kuncir', 'w': '#1c1a33', 't': '#565690'}, 'gaya': 'samurai', 'badan': {'jenis': 'silang', 'w': '#20264a', 'w2': '#c8a24a', 'w3': '#0f1022'}, 'jubah': {'w': '#2c2a5e', 'd': '#14122c', 'n': 5, 'p': 92}, 'jenisMata': 'tajam', 'besar': 1.08}
for k in ('kacamata', 'proporsi', 'gayaPenuh', 'polos'): tokoh['kenshin'].pop(k, None)
tokoh['komandan'] = {**polos, 'nama': 'Komandan', 'mata': '#3a2418', 'rambut': {'gaya': 'cepak', 'w': '#2a1a14', 't': '#4a3428', 'dahi': 14}, 'jenggot': '#2a1c14', 'badan': {'jenis': 'zirah', 'w': '#7a4a24', 'w2': '#c89048', 'w3': '#3a2414'}, 'besar': 1.14, 'jenisMata': 'berani'}
tokoh['kai'] = {**tokoh['kai'], 'jenisMata': 'berani', 'mataT': .82, 'alisT': 1.75, 'rona': 0}  # Kai laki-laki: mata lebih tegas, alis tebal, tanpa rona
tokoh['kenshin'] = {**tokoh['kenshin'], 'pedangPinggang': 2}

# ---- suara: waktu baris dan tingkat mulut per 1/12 detik ----
TL = json.load(open(S + 'timeline_eps4_renggang.json'))
raw = suara.baca(S + 'vo_eps4_renggang.mp3'); rp = suara.rapikan(raw)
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
MULUT = {n: mulut(n) for n in ('kai', 'kyui', 'kenshin', 'komandan', 'warga')}
ALIS = {n: [(r['a'] - .1, 1.0 if r['teks'].endswith('!') else -.35 if r['teks'].endswith('?') else .45) for r in TL if r['s'] == n] for n in MULUT}

# ---- lokasi: C = pusat, F = arah ke kamera ----
class Lok:
    def __init__(s, cx, cz, fx, fz):
        l = math.hypot(fx, fz); s.C = (cx, cz); s.F = (fx / l, fz / l); s.R = (s.F[1], -s.F[0])
    def w(s, u, v): return [round(s.C[0] + u * s.R[0] + v * s.F[0], 3), round(s.C[1] + u * s.R[1] + v * s.F[1], 3)]
    def a(s, phi): p = math.radians(phi); d = (math.sin(p) * s.R[0] + math.cos(p) * s.F[0], math.sin(p) * s.R[1] + math.cos(p) * s.F[1]); return round(math.degrees(math.atan2(d[0], d[1])), 1)
AIR = Lok(28, -284, 1, .25); ALUN = Lok(0, 4, .1, 1); LATIH = Lok(30, 40, 1, .25); BUKIT = Lok(-196, 17, .15, 1); TEMPUR = Lok(-196, 4, .1, 1); RUMAH = Lok(-16, 66.5, -.75, -.7)

SUARA_TOKOH = {'kai': 'kai', 'kakak': 'kyui', 'kenshin': 'kenshin', 'komandan': 'komandan'}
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

# ===== 1. PEMBUKA: detail pedang, mata, wajah =====
kn = A(AIR, 'kenshin', 0, 0, 0, [[0, 'tegak']])
def pedang(u, v, y, arah=90, **kw): return {'jenis': 'pedang', 'di': AIR.w(u, v), 'y': None, 'arah': AIR.a(arah), 'isi': {'l': 1.0}, **kw}
kn = A(AIR, 'kenshin', 0, 0, 0, [[0, 'siaga']], alat='w_katana')
D(0, 'pedang_hujan', 'malam', [kn], [cam(AIR, (-.45, 1.35), .75, [-.25, .85, .2], 34), cam(AIR, (.1, 1.5), .95, [-.1, 1.0, .2], 30, t=2.5)], semburan=[hujan(AIR, 0, .5), percik(AIR, -.3, .4, .9, n=60)], lampu=[lampu(AIR, -.6, 1.6, 1.0, '#8ab0ff', .14)], sfx=[(.05, 'guntur', .9), (.1, 'desing', .7)], potong=0, **MALAM)
D(2.3, 'mata_kenshin', 'malam', [A(AIR, 'kenshin', 0, 0, 0, [[0, 'tegak', 'lurus', {'mata': .12}], [1.1, 'tegak', 'lurus', {'mata': .12}], [1.35, 'tegak', 'cepat', {'mata': 1.15, 'alis': 1}]])], [cam(AIR, (.05, 1.35), 1.45, 'kenshin', 24, 1.55), cam(AIR, (.03, 1.15), 1.45, 'kenshin', 22, 1.55, 2.6)], semburan=[hujan(AIR)], kilatan=[[1.3, .22, .8]], lampu=[lampu(AIR, -.7, 1.9, 1.0, '#a890ff', .1)], sfx=[(1.3, 'gelegar', .9)], **MALAM)
D(T(1) - .1, 'wajah_kenshin', 'malam', [A(AIR, 'kenshin', 0, 0, 0, [[0, 'siaga', 'lurus', {'mata': 1.1, 'alis': 1}]], alat='w_katana')], [cam(AIR, (.7, 2.1), .7, 'kenshin', 40, 1.2), cam(AIR, (.35, 1.75), .9, 'kenshin', 36, 1.28, 2.6)], semburan=[hujan(AIR), percik(AIR, -.5, .2, .2, '#8ab0ff', 80, .2, 1.4), percik(AIR, .5, .2, .2, '#8ab0ff', 80, .5, 1.4)], kilatan=[[.15, .4, 1.3]], kilat=[{'dari': [AIR.w(-3, -6)[0], 20, AIR.w(-3, -6)[1]], 'ke': [AIR.w(-1.5, -3)[0], 0, AIR.w(-1.5, -3)[1]], 'tebal': .06, 'warna': '#a0b0ff', 'kuat': 2.4, 'cabang': 4, 'jendela': [[.15, .16, 2], [.36, .12, 3]], 'tanah': 1}], sfx=[(.15, 'guntur', 1), (.2, 'dentam', .8)], lampu=[lampu(AIR, .8, 2.0, 1.2, '#b0c0ff', .14)], **MALAM)

# ===== 2. PERCAKAPAN DI DEKAT AIR TERJUN, bergantian bahu =====
def duaK(lk=None, lj=None): return [A(AIR, 'kai', -.75, 0, 62, lk), A(AIR, 'kenshin', .75, 0, -62, lj, alat='w_katana')]
isiAir = dict(semburan=[hujan(AIR)], lampu=[lampu(AIR, -1.9, 2.4, 1.4, '#ffb070', .16), lampu(AIR, 1.9, 2.4, .8, '#8ab0ff', .12)], benda=[B(AIR, 'lentera', -1.6, -.5), B(AIR, 'patok', 1.7, -.8)], **MALAM)
def bicara(i, L, buat, who, dari, jenis, jam, isi, laku=None, nama=None, sampai=None, **kw):
    ak = buat(); dur = (sampai or (T(i + 1) - .08 if i + 1 < len(TL) else DURASI)) - (T(i) - .08)
    if laku:
        for a in ak:
            if a['nama'] in laku: a['laku'] = laku[a['nama']]
    D(T(i) - .08, nama or f'b{i}', jam, ak, shot(L, jenis, who, ak, dur, dari=dari, **kw), **isi)
bicara(2, AIR, duaK, 'kenshin', 'kai', 'ots', 'malam', isiAir, {'kenshin': [[0, 'tegak'], [.3, '~tunjuk']]})
bicara(3, AIR, duaK, 'kai', 'kenshin', 'ots', 'malam', isiAir)
bicara(4, AIR, duaK, 'kenshin', None, 'cu', 'malam', isiAir, {'kenshin': [[0, 'tegak'], [1.2, '~sedekap']]})
bicara(5, AIR, duaK, 'kai', None, 'cu', 'malam', isiAir)
bicara(6, AIR, duaK, 'kenshin', None, 'low', 'malam', isiAir)
bicara(7, AIR, duaK, 'kai', None, 'dua', 'malam', isiAir, {'kai': [[0, '~ulur_tangan']]}, d=5.0)

# ===== 3. PAGI: orang saling curiga di alun-alun =====
def warga(): return [W(ALUN, 12, -1.5, -.4, 35, [[0, '~tunjuk'], [2.9, '~angkat_bahu']]), W(ALUN, 4, -.4, -.9, 10, [[0, 'kaget'], [2, 'geleng']]), W(ALUN, 9, .8, -.7, -25, [[0, '~sedekap']]), W(ALUN, 16, 1.8, -.2, -50, [[0, 'sinis']]), W(ALUN, 1, -2.4, .3, 60, [[0, 'dengar']]), W(ALUN, 7, 2.6, -1.3, -40, [[0, '~garuk_kepala']]), W(ALUN, 13, .1, -2.0, 0, [[0, 'pikir']])]
isiAlun = dict(benda=[B(ALUN, 'gerobak', 3.0, -2.2, 40), B(ALUN, 'mejaBeras', -2.6, -2.0, 20), B(ALUN, 'tumpuk', 1.6, -2.8), B(ALUN, 'jemuran', -.6, -3.6)])
ak = warga(); D(T(8) - .15, 'pasar_curiga', 'pagi', ak, [cam(ALUN, (-2.0, 2.4), 1.45, [-.5, 1.05, -.6], 44), cam(ALUN, (.9, 2.3), 1.4, [.5, 1.05, -.6], 44, t=T(9) - T(8))], potong=0, **isiAlun)
ak = warga(); ak[0]['_s'] = 'warga'; D(T(9) - .08, 'warga_tuduh', 'pagi', ak, shot(ALUN, 'low', 'w12', ak, T(10) - T(9)), **isiAlun)
ak = warga(); ak[2]['_s'] = 'warga'; ak[2]['laku'] = [[0, '~tunjuk']]; D(T(10) - .08, 'warga_tunjuk', 'pagi', ak, shot(ALUN, 'dutch', 'w9', ak, T(11) - T(10)), **isiAlun)

# ===== 4. KAI DAN KYUI di tempat latihan =====
def duaY(): return [A(LATIH, 'kai', -.65, 0, 62), A(LATIH, 'kakak', .65, 0, -62, angin=-22)]
isiL = dict(benda=[B(LATIH, 'bangku', -1.7, -1.0, 20), B(LATIH, 'tumpuk', 1.9, -1.2), B(LATIH, 'lentera', 1.4, -.5), B(LATIH, 'pagar', -.2, -1.8)])
bicara(11, LATIH, duaY, 'kakak', 'kai', 'ots', 'siang', isiL, {'kakak': [[0, '~ulur_tangan']]})
bicara(12, LATIH, duaY, 'kai', None, 'cu', 'siang', isiL, {'kai': [[0, 'tegak'], [1.1, 'kacamata']]})
bicara(13, LATIH, duaY, 'kakak', None, 'med', 'siang', isiL, {'kakak': [[0, '~angkat_bahu']]})
bicara(14, LATIH, duaY, 'kai', None, 'low', 'siang', isiL, {'kai': [[0, '~tunjuk']]}, sampai=T(15) - .1)

# ===== 5. BUKIT: patok segaris (drone diperlukan), jejak sandal =====
def tiga(): return [A(BUKIT, 'kai', -1.0, .2, 58), A(BUKIT, 'kakak', .1, -.35, 20, angin=-22), A(BUKIT, 'kenshin', 1.15, .15, -58, alat='w_katana')]
patok = [B(BUKIT, 'patok', -.2 + .02 * i, 1.0 - i * 1.15) for i in range(9)]
isiB = dict(benda=patok + [B(BUKIT, 'jejakSandal', .75, 1.0, 15), B(BUKIT, 'tumpuk', -2.6, -1.4), B(BUKIT, 'gerobak', 2.9, -1.8, -35)])
ak = tiga(); d = T(16) - T(15); D(T(15) - .1, 'patok_dari_atas', 'siang', ak, [cam(BUKIT, (.6, 3.0), 6.6, [0, 0, -3.6], 46), cam(BUKIT, (1.6, 3.4), 2.0, [0, .4, -1.2], 46, t=d)], sfx=[(.1, 'kibas', .5)], potong=0, **isiB)
ak = tiga(); d = T(17) - T(16); D(T(16) - .08, 'satu_garis', 'siang', ak, [cam(BUKIT, (-.55, 2.6), .7, [-.1, .55, -2.5], 40), cam(BUKIT, (-.4, 2.2), .75, [-.1, .55, -3.5], 36, t=d)], **isiB)
bicara(17, BUKIT, tiga, 'kai', None, 'cu', 'siang', isiB, {'kai': [[0, 'tegak'], [.2, '~tunjuk']]})
bicara(18, BUKIT, tiga, 'kenshin', 'kai', 'ots', 'siang', isiB)
bicara(19, BUKIT, tiga, 'kakak', None, 'med', 'siang', isiB, {'kakak': [[0, '~angkat_bahu']]})
bicara(20, BUKIT, tiga, 'kai', 'kakak', 'ots', 'siang', isiB)
bicara(21, BUKIT, tiga, 'kenshin', None, 'low', 'siang', isiB)
ak = tiga(); ak[1]['laku'] = [[0, '~jongkok']]; d = T(23) - T(22); D(T(22) - .08, 'kyui_jejak', 'siang', ak, [cam(BUKIT, (-.5, 2.2), 1.2, 'kakak', 40, .9), cam(BUKIT, (-.3, 1.9), .95, 'kakak', 36, .8, d)], **isiB)
ak = tiga(); d = T(24) - T(23); D(T(23) - .08, 'jejak_dekat', 'siang', ak, [cam(BUKIT, (1.35, 1.95), .8, [.75, .04, .55], 30), cam(BUKIT, (1.15, 1.6), .65, [.75, .04, .55], 24, t=d)], **isiB)
bicara(24, BUKIT, tiga, 'kai', None, 'ecu', 'siang', isiB, sampai=T(25) - .1)

# ===== 6. MESIN TEMPA DATANG DAN BERTARUNG =====
MESIN = [(-3.0, -2.6, 25), (2.8, -2.8, -25), (-5.0, -5.0, 30), (.2, -5.6, 0), (5.0, -5.2, -30), (-1.6, -8.0, 10)]
def mesin(maju=0, amblas=None, mati=0):
    L = []
    for i, (u, v, ar) in enumerate(MESIN):
        m = B(TEMPUR, 'mesinGali', u, v + maju * .0, ar, gerak=1)
        if amblas is not None: m['naik'] = [[0, amblas[0]], [amblas[1], amblas[2], 'masuk']]
        L.append(m)
        if i >= mati: q = TEMPUR.w(u + .25 * math.sin(math.radians(ar)), v + .9); L.append({'jenis': 'lampuMesin', 'di': q, 'naik': 2.05 + (amblas[2] if amblas else 0), 'arah': TEMPUR.a(ar)})
    return L
PENAMBANG = [(-3.8, -1.6), (3.9, -1.8), (-1.9, -3.6), (2.0, -4.0)]
def diggers(): return [W(TEMPUR, 21 + i, u, v, 0, [[0, k]]) for i, ((u, v), k) in enumerate(zip(PENAMBANG, ('~sedekap', '~pinggang', 'dengar', '~sedekap')))]
def kabur_lari(dur): return [W(TEMPUR, 21 + i, u, v, 180 + (-25 if u < 0 else 25), [[0, '~lari_kecil', int(dur / .68) + 2]], pindah=[[0, 0], [dur, 1.1 * dur, 'lurus']]) for i, (u, v) in enumerate(PENAMBANG)]
asapM = [{'jenis': 'asap', 'di': TEMPUR.w(u - .4, v - .5), 'naik': 1.9, 'luas': [.1, .1, .1], 'n': 16, 'umur': 2.2, 'laju': [0, .8, 0], 'sebar': .2, 'ukur': [.2, .8], 'warna': '#3a3438', 'alfa': .45} for u, v, _ in MESIN[:4]]
def kom(): return A(TEMPUR, 'komandan', 1.1, -1.2, -15, [[0, '~pinggang']])
def tim(kl=None, kn=None, yl=None): return [A(TEMPUR, 'kai', -.55, 1.0, 140, kl), A(TEMPUR, 'kenshin', .65, .8, 180, kn, alat='w_katana'), A(TEMPUR, 'kakak', -1.7, 1.5, 150, yl, angin=-22), kom()] + diggers()
isiT = lambda mati=0, **kw: dict(benda=mesin(mati=mati), semburan=asapM + [debu(TEMPUR, 0, -3.5, 0, n=90)] + kw.get('s', []))
studio(T(25) - .1, latar='badai', udara='bara', klip={'nama': 'petir', 't': .05, 'y': .1, 'skala': 1.4, 'depan': .3}, kamera=[{'t': 0, 'x': 0, 'y': 1.5, 'lebar': 3}, {'t': .6, 'x': 0, 'y': 1.5, 'lebar': 2.4}], kilasan=[[.15, .7, .15]], sfx=[{'t': .05, 'n': 'guntur', 'g': .8}])
ak = tim(); d = T(26) - T(25) - .5; D(T(25) + .4, 'tanah_getar', 'senja', ak, [cam(TEMPUR, (.3, 1.9), .45, [0, 1.0, -3.0], 52), cam(TEMPUR, (-.2, 1.5), .6, [0, 1.1, -3.0], 50, t=d)], guncang=[[0, d, .07]], sfx=[(0, 'gemuruh', 1), (1.2, 'hantam_berat', .7)], potong=0, **isiT(s=[debu(TEMPUR, -2, -1, 0), debu(TEMPUR, 2, -1.2, .6)]))
def maju(i, who, jenis, kw_l=None, mati=0, jam='senja', dari=None, sampai=None, **o):
    ak = tim(); dur = (sampai or T(i + 1) - .08) - (T(i) - .08)
    if kw_l:
        for a in ak:
            if a['nama'] in kw_l: a['laku'] = kw_l[a['nama']]
    by = next(a for a in ak if a['nama'] == who); u, v, phi = by['_u']
    # menghadap lawan bicara: putar badan ke kamera untuk bidikan wajah
    if who in ('kai', 'kenshin', 'kakak'): by['arah'] = TEMPUR.a(40 if who == 'kai' else -40 if who == 'kenshin' else 60); by['_u'] = (u, v, 40 if who == 'kai' else -40 if who == 'kenshin' else 60)
    D(T(i) - .08, f't{i}_{who}', jam, ak, shot(TEMPUR, jenis, who, ak, dur, dari=dari, **o), goyang=.2, **isiT(mati))
maju(26, 'komandan', 'low', {'komandan': [[0, '~tunjuk']]})
maju(27, 'kai', 'cu', {'kai': [[0, 'tegak'], [1.2, '~tunjuk']]})
maju(28, 'komandan', 'med', {'komandan': [[0, '~panggil']]})
adegan[-1]['drone']['kilatan'] = [[.9, .35, .9]]
maju(29, 'kai', 'med', {'kai': [[0, '~ulur_tangan']]})
maju(30, 'kenshin', 'cu', {'kenshin': [[0, 'siaga']]})
maju(31, 'kai', 'low', {'kai': [[0, '~tunjuk']]})
maju(32, 'kenshin', 'dutch', {'kenshin': [[0, 'siaga']]})
maju(33, 'kai', 'med', {'kai': [[0, 'tegak'], [.35, 'angkat', 'cepat', {'alis': 1}]]}, sampai=T(34) - .1)
next(x for x in adegan[-1]['drone']['aktor'] if x['nama'] == 'kai')['alat'] = 'w_katana'
adegan[-1]['drone']['kamera']['kunci'] = [cam(TEMPUR, (1.2, 3.4), 1.25, [-.45, 1.15, 1.0], 40), cam(TEMPUR, (1.0, 3.0), 1.2, [-.45, 1.2, 1.0], 37, t=T(34) - .1 - (T(33) - .08))]

def tebas(mulai, nama, dur, jenis, sasar, mati, lambat=True, extra=None):
    """tebasan Kenshin: ancang, tebas, susulan; diperlambat di benturan dengan hentakan singkat"""
    lk = [[0, 'siaga'], [.25, 'ancang', 'cepat', {'alis': 1}], [.55, 'ancang'], [.66, 'tebas', 'cepat', {'mulut': .6, 'alis': 1}], [.80, 'tebas'], [1.6, 'tebas', 'lurus'], [2.1, 'siaga']] if lambat else [[0, 'siaga'], [.2, 'ancang', 'cepat'], [.42, 'tebas', 'cepat', {'mulut': .6}], [1.1, 'siaga']]
    kn = A(TEMPUR, 'kenshin', sasar[0] + 1.3, sasar[1] + .7, 290, lk, alat='w_katana', pindah=[[0, 0], [.25, 0], [.66, .55, 'masuk']])
    ak = [kn, A(TEMPUR, 'kai', -3.6, .2, 120, [[0, 'tegak']])] + diggers()
    u, v = sasar; kena = .68
    cams = {'samping': [cam(TEMPUR, (u + .2, v + 3.4), 1.0, [u + .55, 1.05, v + .6], 44, mr=7), cam(TEMPUR, (u + .5, v + 3.0), .8, [u + .5, 1.05, v + .6], 38, t=dur, mr=-4)],
            'bawah': [cam(TEMPUR, (u + 1.3, v + 3.0), .3, [u + .6, 1.2, v + .6], 48, mr=-9), cam(TEMPUR, (u + 1.0, v + 2.6), .35, [u + .5, 1.2, v + .6], 44, t=dur, mr=-4)],
            'bahu': [cam(TEMPUR, (u - .8, v + 2.8), 1.65, [u + .5, 1.0, v + .5], 40), cam(TEMPUR, (u - .5, v + 2.5), 1.5, [u + .5, 1.0, v + .5], 36, t=dur)]}[jenis]
    a = D(mulai, nama, 'senja', ak, cams, goyang=.3, benda=mesin(mati=mati), semburan=asapM + [percik(TEMPUR, u, v + .4, 1.25, '#dfe8ff', 150, kena, .3), percik(TEMPUR, u, v + .4, 1.1, '#ffd060', 110, kena + .04, .8), debu(TEMPUR, u + .8, v + .8, kena, n=110)], kilatan=[[kena, .22, 1.1]], guncang=[[kena, .45, .09]], kilat=[{'dari': [TEMPUR.w(u + .2, v + .3)[0], 6, TEMPUR.w(u + .2, v + .3)[1]], 'ke': [TEMPUR.w(u, v + .4)[0], 1.0, TEMPUR.w(u, v + .4)[1]], 'tebal': .045, 'warna': '#b8a0ff', 'kuat': 2.6, 'cabang': 5, 'jendela': [[kena, .14, 4], [kena + .2, .1, 5]], 'tanah': 1}], sfx=[(.2, 'wus', .9), (kena - .12, 'hisap', .7), (kena, 'guntur', .8), (kena + .02, 'bilah', 1), (kena + .1, 'hantam_berat', .9)], **(extra or {}))
    return a
# narator "satu tebasan": studio kilat, lalu benturan di dunia
ak = [A(TEMPUR, 'kenshin', -.6, .4, 20, [[0, 'siaga', 'lembut', {'mata': 1.1, 'alis': 1}], [.3, 'ancang', 'cepat', {'alis': 1}], [1.2, 'ancang']], alat='w_katana')] + diggers()
studio(T(34) - .1, latar='badai', udara='bara', klip={'nama': 'petir', 't': .05, 'y': .1, 'skala': 1.4, 'depan': .3}, kamera=[{'t': 0, 'x': 0, 'y': 1.5, 'lebar': 3}, {'t': .6, 'x': 0, 'y': 1.5, 'lebar': 2.4}], kilasan=[[.15, .7, .15]], sfx=[{'t': .05, 'n': 'guntur', 'g': .8}])
D(T(34) + .3, 'angkat_pedang', 'senja', ak, [cam(TEMPUR, (-.1, 2.3), .3, [-.6, 1.3, .4], 46, mr=-8), cam(TEMPUR, (-.3, 1.9), .35, [-.6, 1.4, .4], 40, t=.7, mr=-3)], benda=mesin(mati=0), semburan=asapM + [percik(TEMPUR, -.6, .5, 1.7, '#dfe8ff', 130, .2, .6)], kilatan=[[.2, .3, 1.1]], guncang=[[.2, .4, .06]], kilat=[{'dari': [TEMPUR.w(-.9, -1.0)[0], 9, TEMPUR.w(-.9, -1.0)[1]], 'ke': [TEMPUR.w(-.6, .3)[0], 1.9, TEMPUR.w(-.6, .3)[1]], 'tebal': .05, 'warna': '#b8a0ff', 'kuat': 2.6, 'cabang': 5, 'jendela': [[.2, .16, 2], [.42, .14, 3]], 'tanah': 1}], sfx=[(.15, 'bilah', 1), (.2, 'guntur', .8)])
a = tebas(T(34) + 1.0, 'tebas_satu', T(35) - .08 - (T(34) + 1.0), 'samping', (-2.4, -.3), 0)
a['drone']['kamera']['kunci'] = [cam(TEMPUR, (-2.2, 3.3), 1.5, [-2.4, 1.3, -.3], 48), cam(TEMPUR, (-2.3, 2.9), 1.35, [-2.4, 1.3, -.3], 45, t=T(35) - .08 - (T(34) + 1.0))]
next(b for b in a['drone']['benda'] if b['jenis'] == 'lampuMesin')['hilang'] = .68
a['drone']['semburan'].append(percik(TEMPUR, -2.9, -1.7, 2.05, '#ffd060', 160, .68, .6))
maju(35, 'kakak', 'med', {'kakak': [[0, '~tunjuk']]}, mati=1, sampai=T(36) - .45)
def roda(dari, ke, t0, t1, busur): return {'jenis': 'roda', 'isi': {'r': .42}, 'di': TEMPUR.w(dari[0], dari[2]), 'gerak': 1, 'terbang': {'t0': t0, 't1': t1, 'dari': [TEMPUR.w(dari[0], dari[2])[0], dari[1], TEMPUR.w(dari[0], dari[2])[1]], 'ke': [TEMPUR.w(ke[0], ke[2])[0], ke[1], TEMPUR.w(ke[0], ke[2])[1]], 'busur': busur, 'salto': 12, **({'tinggal': 1} if t1 > 1.0 else {})}}
ak = [A(TEMPUR, 'kai', -.15, 1.0, 0, [[0, '~elak_runduk']]), A(TEMPUR, 'kenshin', .95, .55, -40, [[0, 'siaga'], [.45, 'ancang', 'cepat', {'alis': 1}], [.9, 'tebas', 'cepat', {'alis': 1}], [1.6, 'tebas']], alat='w_katana')] + diggers()
D(T(36) - .45, 't36_menunduk', 'senja', ak, [cam(TEMPUR, (1.1, 4.4), 1.15, [.2, 1.05, .9], 52), cam(TEMPUR, (1.0, 4.0), 1.05, [.25, 1.05, .9], 50, t=T(37) - .08 - (T(36) - .45))], goyang=.2, benda=mesin(mati=1) + [roda((-2.0, 1.75, -2.2), (.6, 1.45, 1.05), .05, .92, .06), roda((.6, 1.45, 1.05), (2.0, .2, .2), .92, 1.45, .25), roda((.6, 1.45, 1.05), (1.6, .2, 2.4), .92, 1.45, .2)], semburan=asapM + [percik(TEMPUR, .6, 1.05, 1.45, '#ffd060', 140, .92, .5)], kilatan=[[.92, .18, .9]], guncang=[[.92, .35, .08]], sfx=[(.1, 'wus', 1), (.9, 'bilah', 1), (.95, 'hantam_berat', .9)])
d = T(38) - .08 - (T(37) - .08); tebas(T(37) - .08, 'tebas_dua', 1.45, 'bawah', (2.1, -.3), 2)
a = tebas(T(37) - .08 + 1.45, 'roda_belah', d - 1.45, 'bahu', (2.1, -.3), 2, False)
a['drone']['benda'] += [{'jenis': 'roda', 'isi': {'r': .46}, 'di': TEMPUR.w(2.1, .1), 'gerak': 1, 'terbang': {'t0': .4, 't1': 1.3, 'dari': [TEMPUR.w(2.1, -.1)[0], .6, TEMPUR.w(2.8, -2.6)[1]], 'ke': [TEMPUR.w(3.4 + 0.7 * s, 1.0)[0], .1, TEMPUR.w(3.4, 1.0 - .5 * s)[1]], 'busur': .8, 'tinggal': 1}} for s in (-1, 1)]
maju(38, 'kenshin', 'med', {'kenshin': [[0, 'siaga']]}, mati=2)

# ===== 7. PETA TAKTIS (drone untuk peta) =====
def peta(lapis, muncul=0): return {'jenis': 'petaTaktis', 'isi': {'lapis': lapis}, 'di': TEMPUR.w(-.55, 1.75), 'naik': .98, 'arah': TEMPUR.a(0), 'rx': .12, 's': .62, 'muncul': muncul, 'gerak': 1}
def rencana(i, nama, kam, lapis, laku_kai, sampai=None):
    ak = [A(TEMPUR, 'kai', -.55, 1.05, 0, laku_kai), A(TEMPUR, 'kenshin', .75, 1.0, -50, [[0, 'siaga']], alat='w_katana')] + diggers()
    D(T(i) - .08, nama, 'senja', ak, kam((sampai or T(i + 1) - .08) - (T(i) - .08)), benda=mesin(mati=2) + [peta(*l) for l in lapis], semburan=asapM, sfx=[(.05, 'kilatan', .5)])
rencana(39, 'peta_muncul', lambda d: [cam(TEMPUR, (-.25, 4.0), 1.75, [-.45, 1.3, 1.4], 42), cam(TEMPUR, (-.4, 3.6), 1.7, [-.5, 1.3, 1.4], 40, t=d)], [('dasar', .2), ('musuh', 1.0)], [[0, '~tunjuk']])
bicara_ken = lambda: [A(TEMPUR, 'kai', -.55, 1.05, 50), A(TEMPUR, 'kenshin', .65, 1.0, -50, alat='w_katana')] + diggers()
ak = bicara_ken(); D(T(40) - .08, 't40_ken', 'senja', ak, shot(TEMPUR, 'ots', 'kenshin', ak, T(41) - T(40), dari='kai'), benda=mesin(mati=2), semburan=asapM)
rencana(41, 'peta_jalur', lambda d: [cam(TEMPUR, (-.55, 2.55), 2.35, [-.55, .98, 1.7], 40), cam(TEMPUR, (-.55, 2.4), 2.2, [-.5, .98, 1.7], 34, t=d)], [('dasar', 0), ('musuh', 0), ('jalur', .25)], [[0, '~tunjuk']])
bicara(42, TEMPUR, lambda: [A(TEMPUR, 'kai', -.55, 1.05, 50), A(TEMPUR, 'kakak', -1.6, 1.1, 40, angin=-22)] + diggers(), 'kakak', None, 'cu', 'senja', dict(benda=mesin(mati=2), semburan=asapM))
bicara(43, TEMPUR, lambda: [A(TEMPUR, 'kai', -.55, 1.05, -30, [[0, 'tegak'], [.6, 'kacamata']]), A(TEMPUR, 'kakak', -1.6, 1.1, 40, angin=-22)] + diggers(), 'kai', None, 'low', 'senja', dict(benda=mesin(mati=2), semburan=asapM), sampai=T(44) - .1)
d = T(45) - .08 - (T(44) - .1); a = tebas(T(44) - .1, 'delapan_belas', d, 'samping', (-3.4, -1.2), 3, False)
k = next(x for x in a['drone']['aktor'] if x['nama'] == 'kai'); k.update(di=TEMPUR.w(-2.2, 1.0), arah=-124.0, pindah=[[0, 0], [d, 2.1 * d, 'lurus']], laku=[[0, '~lari_kecil', int(d / .68) + 2]])
a['drone']['kamera']['kunci'] = [cam(TEMPUR, (-1.4, 4.8), 1.3, [-2.9, 1.05, .2], 52), cam(TEMPUR, (-2.0, 4.4), 1.2, [-3.2, 1.05, .1], 50, t=d)]

# ===== 8. PINTU AIR =====
q = dict(irigasi={'x': -208.2, 'z': -4, 'buka': .45}, tanpaRumput=[[-208.2, -4, 2]])
ak = [{'kerja': 'tegak', 'nama': 'kai', 'tokoh': 'kai', 'alat': 'w_katana', 'di': [-207.3, -.6], 'arah': 187, 'angin': -18, 'laku': [[0, 'ancang'], [.35, 'tebas', 'cepat', {'alis': 1, 'mulut': .8}], [1.4, 'siaga']], '_s': 'kai'}]
D(T(45) - .08, 'buka_pintu', 'senja', ak, [{'t': 0, 'p': [-205.3, 0, -1.8], 'atas': 1.0, 'ke': [-207.4, 1.0, -.8], 'keTanah': 1, 'fov': 54, 'naik': 1.0}, {'t': T(46) - T(45), 'p': [-205.6, 0, -1.6], 'atas': .95, 'ke': [-207.4, 1.0, -.8], 'keTanah': 1, 'fov': 50, 'naik': 1.0}], sfx=[(.35, 'hantam_berat', .9), (.55, 'air', 1)], semburan=[{'jenis': 'percik', 'di': [-207.5, -2.0], 'naik': .15, 'luas': [.8, .2, .3], 'n': 260, 'umur': .9, 'laju': [0, 1.8, 1.2], 'sebar': .9, 'ukur': [.012, .04], 'warna': '#cfeaff', 'alfa': .9, 'terang': 1.4, 'mulai': .45}], **q)
def air(n, u, v, mulai=0, naik=.3): return {'jenis': 'percik', 'di': TEMPUR.w(u, v), 'naik': naik, 'luas': [1.2, .2, 1.2], 'n': n, 'umur': 1.0, 'laju': [0, 1.6, 0], 'sebar': 1.2, 'ukur': [.014, .05], 'warna': '#bfe2ff', 'alfa': .9, 'terang': 1.2, 'mulai': mulai}
def lumpur(u, v, mulai=0): return {'jenis': 'percik', 'di': TEMPUR.w(u, v), 'naik': .15, 'luas': [1.2, .1, 1.2], 'n': 120, 'umur': 1.1, 'laju': [0, 1.1, 0], 'sebar': 1.0, 'ukur': [.02, .06], 'warna': '#5a3c22', 'alfa': .95, 'terang': 1.0, 'mulai': mulai}
genang = [{'jenis': 'asap', 'di': TEMPUR.w(u, v), 'naik': .02, 'luas': [1.6, .05, 1.6], 'n': 70, 'umur': 2.2, 'laju': [0, .05, .2], 'sebar': .2, 'ukur': [.3, .8], 'warna': '#4a6a80', 'alfa': .22} for u, v in [(-2.5, -3), (2.5, -3), (0, -5)]]
sem = genang + [air(200, u, v + .6, .2 + .15 * i) for i, (u, v, _) in enumerate(MESIN[:4])] + [lumpur(u, v + .8, .3 + .15 * i) for i, (u, v, _) in enumerate(MESIN[:4])]
d = T(47) - .08 - (T(46) - .08)
D(T(46) - .08, 'amblas_atas', 'senja', kabur_lari(d), [cam(TEMPUR, (1.0, 2.6), 4.2, [0, .4, -3.6], 50), cam(TEMPUR, (-.6, 2.4), 3.4, [0, .5, -3.4], 46, t=d)], benda=mesin(amblas=(0, 2.4, -.85), mati=3), semburan=sem, sfx=[(.1, 'air', 1), (.5, 'gemuruh', .9), (1.4, 'dentam', .8)], guncang=[[.3, 1.6, .05]], potong=0)
amb = lambda: mesin(amblas=(-.85, 1, -.9), mati=3)
ak = [A(TEMPUR, 'komandan', .4, -1.0, 10, [[0, '~tunjuk']])] + kabur_lari(T(48) - T(47))
D(T(47) - .08, 'mundur', 'senja', ak, shot(TEMPUR, 'med', 'komandan', ak, T(48) - T(47), side=-1), benda=amb(), semburan=genang + [air(90, .4, -1.4)], goyang=.25)
dk = lambda: [A(TEMPUR, 'kai', -.6, 1.0, 55), A(TEMPUR, 'kenshin', .65, .95, -55, alat='w_katana')]
for i, who, dari in ((48, 'kenshin', 'kai'), (49, 'kai', 'kenshin')):
    ak = dk(); D(T(i) - .08, f'usai{i}', 'senja', ak, shot(TEMPUR, 'ots', who, ak, (T(i + 1) - .1) - (T(i) - .08), dari=dari), benda=amb(), semburan=genang)

# ===== 9. MALAM DI RUMAH: halaman terlipat, bayangan lewat =====
def rumah(bayang=None):
    L = [A(RUMAH, 'kai', -.55, 0, 45, [[0, 'baca', 'lembut', {'tl': [27, 90], 'tr': [29, 88]}]], pegang={'jenis': 'gulungan'}), A(RUMAH, 'kakak', .65, .05, -45, [[0, 'tegak']], angin=-6)]
    if bayang: L.append({'kerja': 'tegak', 'nama': 'bayang', 'di': RUMAH.w(bayang[0], -2.9), 'arah': RUMAH.a(90), 'angin': -20, 'siluet': {'rupa': 'jubah', 'kabur': .008, 'aura': 0, 'tebal': .01}, 'benih': 5, 'laku': [[0, '~jalan_mengendap', 4]], 'pindah': [[0, 0], [bayang[2], bayang[3], 'lurus']], '_u': (bayang[0], -2.9, 90)})
    return L
isiR = dict(lampu=[lampu(RUMAH, -1.9, 2.3, 1.2, '#ffa850', .16), lampu(RUMAH, 1.8, 2.4, -1.2, '#6a80ff', .14)], benda=[B(RUMAH, 'bangku', 0, -.8), B(RUMAH, 'guci', 1.7, -.6), B(RUMAH, 'tumpuk', -2.1, -1.2)], terang=.95)
ak = rumah(); d = T(51) - T(50); D(T(50) - .12, 'halaman', 'malam', ak, [cam(RUMAH, (-.55, 1.9), 1.5, [-.5, 1.2, 0], 32), cam(RUMAH, (-.2, 2.8), 1.45, [0, 1.15, 0], 42, t=d)], sfx=[(.2, 'gesekan', .6)], potong=0, **isiR)
bicara(51, RUMAH, rumah, 'kai', None, 'cu', 'malam', isiR)
bicara(52, RUMAH, rumah, 'kakak', 'kai', 'ots', 'malam', isiR)
bicara(53, RUMAH, rumah, 'kai', 'kakak', 'ots', 'malam', isiR)
bicara(54, RUMAH, rumah, 'kakak', None, 'cu', 'malam', isiR)
ak = rumah(); bicara(55, RUMAH, rumah, 'kai', None, 'ecu', 'malam', isiR)
bicara(56, RUMAH, rumah, 'kakak', None, 'ecu', 'malam', isiR)
ak = rumah((-4.1, 0, 4.2, 6.3)); d = DURASI - (T(57) - .08)
D(T(57) - .08, 'bayangan', 'malam', ak, [cam(RUMAH, (-.2, 2.8), 1.35, [-.3, 1.2, -.4], 44), cam(RUMAH, (-.3, 2.4), 1.35, [-.42, 1.3, -.3], 40, t=d)], sfx=[(.6, 'hampa', .8), (2.3, 'dentam', 1)], **isiR)

# ---- rakit: mulut, alis, gerak lambat, grading ----
G50 = json.load(open(S + 'gerak50.json'))
adegan.sort(key=lambda a: a['mulai'])
for i, a in enumerate(adegan):
    t0 = a['mulai']
    if 'drone' not in a: continue
    d = a['drone']
    for ak in d['aktor']:
        s = ak.pop('_s', None); ak.pop('_u', None)
        if s: ak['bicara'] = {'v': MULUT[s], 't0': round(-t0, 2), 'fps': FPS, 'alis': [[round(t - t0, 2), v] for t, v in ALIS[s]]}
        if ak.get('nama') in ('kai', 'kakak', 'kenshin', 'komandan') and ak['laku'] == [[0, 'tegak']]: ak['laku'] = [[0, 'tegak', 'lurus', {'hy': 88, 'kl': [-6, 0], 'kr': [7, 0]}]]
    for b in d.get('benda', []): b.pop('y', None) if b.get('y', 0) is None else None
    d['benda'] = d.get('benda', [])
    if d['jam'] in ('senja', 'senja'): a['gr'] = {'gr': [1.0, .84, 1, 1], 'grB': [.02, .03, .07], 'grT': [.95, 1.0, 1.12]}
    elif d['jam'] == 'malam': a['gr'] = {'gr': [1.08, 1.0, 1, 0], 'grB': [.03, .05, .11], 'grT': [1, 1, 1]}
nas = [{'id': f'n{i}', 'teks': r['teks'], 'jeda': .25} for i, r in enumerate(TL)]
ep = {'nama': 'eps4', 'gaya': 'sinema', 'fps': 24, 'durasi': DURASI, 'gayaSubtitle': {'y': .845, 'ukuran': 56},
      'musik': {'bpm': 92, 'fase': [[0, .35], [T(8), .3], [T(15), .4], [T(25), .95], [T(34), 1], [T(46), .7], [T(50), .28], [T(57), .5]]},
      'musikDb': -20, 'sfxDb': -6, 'hidup': 1, 'lincah': 1, 'mantap': .8, 'kaburGerak': 1, 'lebur': .2, 'jumlahCek': 36, 'tokoh': tokoh, 'naskah': nas, 'adegan': adegan}
# ancang-ancang gaya hasso: kedua tangan di depan bahu, bilah tegak condong ke belakang
ANCANG = {'ancang': {'tr': [8, 108], 'tl': [6, 97], 'th': 1.95}}
# pedang digenggam dua tangan setiap kuda-kuda dan tebasan
for a in ep['adegan']:
    for x in a.get('drone', {}).get('aktor', []):
        if x.get('alat') != 'w_katana': continue
        x['laku'] = [[l[0], l[1], l[2] if len(l) > 2 else 'lembut', {**(l[3] if len(l) > 3 else {}), 'dua': 1, **ANCANG.get(l[1], {})}] if l[1] in ('siaga', 'ancang', 'tebas', 'angkat') else l for l in x['laku']]
json.dump(ep, open(K + 'serial_eps4.json', 'w'), ensure_ascii=False, indent=1)
print(len(adegan), 'adegan', DURASI, 'detik, offset', round(OFF, 3))
