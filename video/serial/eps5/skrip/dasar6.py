exec(open('/tmp/claude-0/s/171780634141/scratchpad/eps5/kerangka.py').read())
_t3 = e3['tokoh']; tokoh['ayah'] = _t3['ayah']; tokoh['ibu'] = _t3['ibu']; tokoh.pop('komandan')
# Paman Darsa: tukang anyam sandal, paruh baya, baju kerja silang berikat pinggang, ikat kepala tidak ada
tokoh['darsa'] = {'nama': 'Darsa', 'unsur': 'angin', 'senjata': None, 'mata': '#4a3a2a', 'rambut': {'gaya': 'cepak', 'w': '#4a3c30', 't': '#8a7660', 'dahi': 12}, 'jenggot': '#5a4a3c', 'jenggotTipis': 1, 'gaya': 'darsaDlaga', 'badan': {'jenis': 'silang', 'w': '#7a5a34', 'w2': '#c9a868', 'w3': '#3a2c1e'}, 'tua': 1, 'ramah': 1, 'jenisMata': 'sendu', 'rinci': 1, 'proporsi': {'t': .97, 'kp': .9, 'l': 1.02, 'd': 1.0, 'lg': .98, 'kk': 1, 'pg': .02, 'dd': .02, 'ot': .7, 'ph': .24}}
G = Lok(0, 4, .1, 1); GR = Lok(0, 4, -.1, -1); BR = Lok(-196, 17, -.15, -1)   # GR/BR: tempat yang sama dilihat dari arah sebaliknya
akhir = lambda i: T(i + 1) - .08 if i + 1 < len(TL) else DURASI

tokoh['darsa'].pop('ramah', None)
for _n in ('ayah', 'darsa'): tokoh[_n] = {k: v for k, v in tokoh[_n].items() if k not in ('jenggot', 'jenggotTipis')}   # wajah bersih, tidak brewok
def layar(L, a, k, by):
    """rentang mendatar satu tokoh di layar (-1..1 = tepi) dan jaraknya"""
    px, pz = k['p'][0], k['p'][2]; ke = by[k['ke']]['di'] if isinstance(k['ke'], str) else [k['ke'][0], k['ke'][2]]
    fx, fz = ke[0] - px, ke[1] - pz; l = math.hypot(fx, fz); fx /= l; fz /= l; dx, dz = a['di'][0] - px, a['di'][1] - pz; d = dx * fx + dz * fz
    if d < .25: return None
    h = math.tan(math.radians(k['fov'] / 2)) * 9 / 16 * d; x = (dx * -fz + dz * fx) / h; w = .27 / h; return x - w, x + w, d
def rapikan(L, ak, who, kk, dari=None):
    """tokoh lain yang hanya tampak sepotong di tepi atau bertumpuk dengan tokoh utama tidak ikut masuk bidikan"""
    by = {a['nama']: a for a in ak}; O = []
    for a in ak:
        if a['nama'] in (who, dari): O.append(a); continue
        ok = True
        for k in kk:
            q, u = layar(L, a, k, by), layar(L, by[who], k, by)
            if not q or q[1] < -1.05 or q[0] > 1.05: continue
            if q[0] < -1 or q[1] > 1 or (min(q[1], u[1]) - max(q[0], u[0]) > .06): ok = False
        if ok: O.append(a)
    return O
def ambil(i, L, buat, who, jenis, jam, isi, laku=None, t0=None, t1=None, sfx=None, nama=None, goyang=.12, **o):
    """satu bidikan wajah untuk baris i; laku menimpa gerak tokoh"""
    ak = buat(); a0 = T(i) - .08 if t0 is None else t0; a1 = akhir(i) if t1 is None else t1
    for a in ak:
        if laku and a['nama'] in laku: a['laku'] = laku[a['nama']]
    kk = shot(L, jenis, who, ak, a1 - a0, **o); ak = rapikan(L, ak, who, kk, o.get('dari'))
    return D(a0, nama or f'b{i}_{who}', jam, ak, kk, sfx, goyang=goyang, **isi)

def sil(L, nama, u, v, phi, rupa='tudung', laku=None, **kw): return {'kerja': 'tegak', 'nama': nama, 'di': L.w(u, v), 'arah': L.a(phi), 'angin': -20, 'siluet': {'rupa': rupa, 'kabur': .045, 'aura': .17, 'tebal': .004, 'rapi': 1, 'dasar': .10, 'mata': '#ff4a3a' if nama != 'dalang' else '#b8a0ff', 'kMata': 1.6, 'asap': .35, **kw.pop('sl', {})}, 'laku': laku or [[0, 'siaga']], '_u': (u, v, phi), **kw}

# ===== A. MAKAN MALAM =====
def meja(**k):
    q = {'ayah': [[0, 'duduk']], 'darsa': [[0, 'duduk']], 'kai': [[0, 'duduk']], 'kakak': [[0, 'duduk']], 'ibu': [[0, 'anggun']], **k}
    return [A(RUMAH, 'ayah', -1.20, -.15, 62, q['ayah'], angin=-4), A(RUMAH, 'darsa', 1.20, -.15, -62, q['darsa'], angin=-4), A(RUMAH, 'kai', -.52, -1.0, 12, q['kai'], angin=-4), A(RUMAH, 'kakak', .52, -1.0, -12, q['kakak'], angin=-4), A(RUMAH, 'ibu', 0, -1.55, 0, q['ibu'], angin=-4)]
uap = {'jenis': 'asap', 'di': RUMAH.w(0, -.35), 'naik': .95, 'luas': [.3, .02, .15], 'n': 18, 'umur': 1.8, 'laju': [0, .28, 0], 'sebar': .08, 'ukur': [.06, .22], 'warna': '#fff4e0', 'alfa': .16}
isiM = dict(benda=[B(RUMAH, 'mejaMakan', 0, -.25)] + [B(RUMAH, 'bangku', u, v, ar, isi={'l': .62}) for u, v, ar in ((-1.2, -.18, 62), (1.2, -.18, -62), (-.52, -1.03, 12), (.52, -1.03, -12))] + [B(RUMAH, 'guci', 2.0, -1.2), B(RUMAH, 'lentera', -2.0, -.9)],
            lampu=[lampu(RUMAH, -1.0, 2.2, .9, '#ffb060', .22), lampu(RUMAH, 1.2, 2.2, .5, '#ff9a50', .18)], semburan=[uap], terang=1.02)
def buku(): return [A(RUMAH, 'kai', -.55, 0, 45, [[0, 'baca', 'lembut', {'tl': [27, 90], 'tr': [29, 88]}]], pegang={'jenis': 'gulungan'}), A(RUMAH, 'kakak', .65, .05, -45, angin=-6)]
isiR = dict(lampu=[lampu(RUMAH, -1.9, 2.3, 1.2, '#ffa850', .18), lampu(RUMAH, 1.8, 2.4, -1.2, '#6a80ff', .14)], benda=[B(RUMAH, 'bangku', 0, -.8), B(RUMAH, 'guci', 1.7, -.6), B(RUMAH, 'lentera', -1.9, -.6)], terang=1.0)
bara = lambda L, u, v, y=2.4, n=70: {'jenis': 'percik', 'di': L.w(u, v), 'naik': y, 'luas': [2.4, 1.2, 1.6], 'n': n, 'umur': 2.4, 'laju': [.25, .9, 0], 'sebar': .45, 'ukur': [.008, .022], 'warna': '#ff9a3a', 'alfa': .95, 'terang': 2.8}
def api(kecil=None, k=1):
    P = [(-1.6, .9, 2.45, .40), (-.6, 1.3, 2.55, .50), (.5, 1.2, 2.6, .54), (1.5, .8, 2.4, .42), (0, 0, 3.65, .72), (-1.2, 0, 3.4, .58), (1.2, -.1, 3.45, .55), (-2.35, 1.75, .05, .36), (2.35, 1.7, .05, .34), (-1.75, 1.72, 1.0, .30), (1.7, 1.72, 1.2, .32), (-1.5, 2.45, .15, .22), (1.35, 2.65, .14, .20), (.25, 2.95, .10, .15), (-2.0, .4, 2.5, .40), (2.1, .3, 2.5, .40)]
    return [{'di': G.w(u, -5.6 + v), 'naik': y, 's': s, 'sinar': .5 if i in (1, 3, 7) else .28 if i in (11, 12) else 0, 'sinarR': 4.5 if i < 11 else 1.8, **({'kunci': [[0, k], [kecil, k * .35]]} if kecil else {'k': k})} for i, (u, v, y, s) in enumerate(P)]
asapG = [{'jenis': 'asap', 'di': G.w(u, -5.9), 'naik': 4.6, 'luas': [1.3, .3, .8], 'n': 60, 'umur': 3.8, 'laju': [.5, 1.5, 0], 'sebar': .45, 'ukur': [.45, 2.1], 'warna': w, 'alfa': a} for u, w, a in ((-1, '#241816', .5), (1, '#241816', .5), (0, '#4a2c24', .20))]
gudang = lambda: [B(G, 'gudang', 0, -5.6, 0, isi={'hangus': .35}), B(G, 'gerobak', 3.2, -2.6, 40), B(G, 'tumpuk', -3.2, -3.2), B(G, 'guci', 2.6, -3.4)]
lamG = [lampu(G, -1.6, 2.8, -2.4, '#ff7a28', .55), lampu(G, 1.8, 2.8, -2.2, '#ff8a30', .5), lampu(G, 0, 2.2, 2.4, '#ffb478', .30), lampu(G, -2.6, 2.4, 2.0, '#7a90ff', .12)]
isiG = lambda **k: dict(benda=gudang(), api=api(**k), semburan=asapG + [bara(G, 0, -3.6, 3.0, 110)], lampu=lamG, terang=1.0, tanpaRumput=[[0, 0, 7]])
isiGR = lambda: dict(benda=[B(GR, 'gerobak', -2.7, -2.4, 30), B(GR, 'tumpuk', 2.6, -2.6), B(GR, 'warung', -5.4, -5.5, 25)], semburan=[bara(GR, 0, .4, 1.8, 70)], lampu=[lampu(GR, -1.9, 2.6, 2.4, '#ff7a28', .17), lampu(GR, 2.0, 2.4, 2.2, '#ff9038', .13), lampu(GR, 0, 3, -2.4, '#6a80ff', .16)], terang=1.0, tanpaRumput=[[0, 4, 6]])
KER = [(12, -1.0, -.7, 12), (4, 1.0, -.9, -14), (9, .1, -1.35, 0), (16, -2.0, -1.5, 25), (1, 2.0, -1.6, -25), (7, -.75, -2.3, 8), (13, 1.3, -2.5, -8), (20, -2.8, -2.6, 30), (23, 2.9, -2.4, -30)]
def ramai(suara=None, **lk):
    L = []
    for i, (b, u, v, ph) in enumerate(KER):
        a = W(G, b, u, v, ph, lk.get(f'w{b}') or [[0, ('~tunjuk', '~angkat_bahu', 'tahanDiri', '~panggil', 'kaget')[i % 5], 3]])
        if suara and suara[0] == b: a['_s'] = suara[1]
        L.append(a)
    return L
lariW = lambda b, u, v, ph, lari, dur, s=None: {**W(G, b, u, v, ph, [[0, '~lari_kecil', int(dur / .5) + 2]], pindah=[[0, 0], [dur, lari * dur, 'lurus']]), **({'_s': s} if s else {})}
def kita(**k): return [A(GR, 'kai', -.15, .1, 0, k.get('kai')), A(GR, 'kenshin', .95, .35, -10, k.get('kenshin'), alat='w_katana'), A(GR, 'kakak', -1.15, -.35, 12, k.get('kakak'), angin=-22)]
def kita2(**k): return [A(GR, 'ayah', 0, 1.2, 0, k.get('ayah')), A(GR, 'kai', -.55, -.2, 5), A(GR, 'kenshin', 1.1, -.1, -10, [[0, 'siaga']], alat='w_katana'), A(GR, 'ibu', -1.35, .5, 15, k.get('ibu')), A(GR, 'kakak', .4, -.9, 0, angin=-22)]
airG = lambda u, m: {'jenis': 'percik', 'di': G.w(u, -3.8), 'naik': 1.6, 'luas': [.8, .4, .3], 'n': 240, 'umur': .8, 'laju': [0, 1.4, 0], 'sebar': 1.2, 'ukur': [.012, .04], 'warna': '#bfe2ff', 'alfa': .9, 'terang': 1.4, 'mulai': m}
def tiga(**k): return [A(GR, 'kai', -.6, .1, 40, k.get('kai')), A(GR, 'kakak', .6, -.15, -40, k.get('kakak'), angin=-22), A(GR, 'kenshin', 1.55, .45, -55, k.get('kenshin'), alat='w_katana')]
kabutB = {'jenis': 'asap', 'di': BUKIT.w(0, -3), 'naik': .15, 'luas': [5, .1, 3], 'n': 60, 'umur': 5, 'laju': [.3, .04, 0], 'sebar': .2, 'ukur': [.6, 1.7], 'warna': '#8a9ac8', 'alfa': .10}
bendaB = lambda L=BUKIT: [B(BUKIT, 'patok', -4.7, -4.2), B(BUKIT, 'patok', -5.0, -6.0), B(BUKIT, 'lentera', 4.2, -3.4), B(BUKIT, 'tumpuk', 5.2, -4.2)]
lamB = [lampu(BUKIT, 1.5, 2.0, .8, '#ffb060', .24), lampu(BUKIT, -2.0, 2.8, 1.6, '#8aa4ff', .26), lampu(BUKIT, .3, 2.6, -2.2, '#6a80ff', .22)]
isiB = lambda **k: dict(benda=bendaB() + k.pop('b', []), semburan=[kabutB] + k.pop('s', []), lampu=lamB, terang=1.06, **k)
lari = lambda dur, v=1.9: dict(pindah=[[0, 0], [dur, v * dur, 'lurus']])
def temu(**k):
    q = lambda n: k.get(n)
    return [A(BUKIT, 'ayah', -.75, .15, 52, q('ayah')), A(BUKIT, 'darsa', .85, -.15, -52, q('darsa') or [[0, 'lesu', 'lembut', {'senyum': -1.1, 'alis': 0}]]), A(BUKIT, 'kai', -1.65, -.5, 50, q('kai')), A(BUKIT, 'kakak', -.25, -1.25, 20, q('kakak'), angin=-22), A(BUKIT, 'kenshin', -2.6, .1, 55, q('kenshin'), alat='w_katana')]
LUMPUR = (-2.6, -1.4)
SL = {'incar1': ('pemburu', .3), 'incar2': ('pengintai', 1.7), 'incar3': ('penjagal', -1.4)}
lomp = lambda t0, h, l: dict(lompat=[[0, 1.2], [t0, 1.3], [t0 + .35, 1.3 + h, 'cepat'], [t0 + .85, 0, 'masuk']], pindah=[[0, 0], [t0, 0], [t0 + .85, l, 'lurus']])
batuL = [{'k': 'tebing', 'di': BUKIT.w(-4.6, -9.5), 's': 1.3, 'arah': 20}, {'k': 'bongkah', 'di': BUKIT.w(-5.2, -7.0), 's': 1.2, 'arah': 70}, {'k': 'runcing', 'di': BUKIT.w(5.0, -7.5), 's': 1.0, 'arah': 10}]
def tarung(**k):
    q = lambda n: k.get(n); L = [A(BUKIT, 'kenshin', .75, .5, -20, q('kenshin'), alat='w_katana'), A(BUKIT, 'kai', -.65, .45, 25, q('kai'))]
    return L + [sil(BUKIT, 'incar1', .1, -3.4, 0, 'pemburu', q('b') or [[0, 'siaga']]), sil(BUKIT, 'incar2', 1.7, -3.9, -10, 'pengintai', [[0, 'siaga']]), sil(BUKIT, 'incar3', -1.8, -3.6, 12, 'penjagal', [[0, 'siaga']])]
percikP = lambda u, v, y, t=0: [percik(BUKIT, u, v, y, '#a8b8ff', 90, t, .7), percik(BUKIT, u, v, y, '#ffffff', 40, t, .5)]
sambar = lambda u, v, t, y=1.3: {'dari': [BUKIT.w(u + .4, v - .6)[0], 11, BUKIT.w(u + .4, v - .6)[1]], 'ke': [BUKIT.w(u, v)[0], y, BUKIT.w(u, v)[1]], 'tebal': .05, 'warna': '#a8a0ff', 'kuat': 2.6, 'cabang': 5, 'jendela': [[t, .14, 2], [t + .2, .12, 3]], 'tanah': 1}
# ---- studio: jurus Kai dan Kenshin ----
LAT = 'dunia:dlaga_sawah'; REDUP = {'gr': [.62, .80, 1, 0], 'grB': [.03, .05, .12], 'grT': [.86, .92, 1.15]}
tokoh['guntur'] = {**{k: v for k, v in tokoh['kenshin'].items() if k != 'pedangPinggang'}, 'senjata': 'katana'}
def laga(t0, t1, kiri, kanan, urut, bidik, **kw):
    return studio(t0, latar=LAT, wargaBawaan=0, burung=0, kupu=0, udara='debu', fokus=4.5, malam=1, lakon={'kiri': kiri, 'kanan': kanan, 'dampak': 1, 'urut': urut, **kw.pop('lk', {})}, bidik=bidik, **kw)
asapH = lambda u, v, m, n=130: {'jenis': 'asap', 'di': BUKIT.w(u, v), 'naik': 1.15, 'luas': [.35, .55, .35], 'n': n, 'umur': 1.5, 'laju': [.1, .9, 0], 'sebar': .5, 'ukur': [.16, .62], 'warna': '#0c0a14', 'alfa': .6, 'mulai': m}
cip = lambda u, v, m, n=170: {'jenis': 'percik', 'di': BUKIT.w(u, v), 'naik': .12, 'luas': [.9, .1, .9], 'n': n, 'umur': 1.0, 'laju': [0, 1.8, 0], 'sebar': 1.1, 'ukur': [.018, .06], 'warna': '#4a3424', 'alfa': .95, 'terang': 1.0, 'mulai': m}
becek = lambda: [{'jenis': 'asap', 'di': BUKIT.w(LUMPUR[0], LUMPUR[1]), 'naik': .02, 'luas': [1.6, .03, 1.3], 'n': 60, 'umur': 2.4, 'laju': [0, .04, .1], 'sebar': .15, 'ukur': [.3, .7], 'warna': '#4a5a78', 'alfa': .22}]
u, v = LUMPUR
def usai(**k): q = lambda n: k.get(n); return [A(BUKIT, 'kai', -.6, .1, 48, q('kai')), A(BUKIT, 'kenshin', .65, .05, -48, q('kenshin'), alat='w_katana')]
def tanya(**k): return [A(BUKIT, 'kai', u + 1.35, v + .35, -48, k.get('kai')), A(BUKIT, 'kenshin', u + 2.35, v - .1, -55, [[0, 'siaga']], alat='w_katana'), {**sil(BUKIT, 'incar3', u, v, 45, 'penjagal', [[0, 'rem']], naik=-.34), '_s': 'bayangan'}]
def fajar(**k):
    q = lambda n: k.get(n)
    return [A(BUKIT, 'ayah', -.55, .1, 55, q('ayah')), A(BUKIT, 'darsa', .55, 0, -55, q('darsa')), A(BUKIT, 'ibu', 1.45, -.35, -40, q('ibu')), A(BUKIT, 'kai', -1.5, -.45, 45, q('kai')), A(BUKIT, 'kakak', -.1, -1.2, 5, angin=-22)]
isiF = lambda: dict(benda=bendaB()[:2] + bendaB()[3:], semburan=[{**kabutB, 'warna': '#ffe0c0', 'alfa': .12}])
BACA = [[0, 'baca', 'lembut', {'tl': [27, 90], 'tr': [29, 88]}]]
buka = lambda: [A(BUKIT, 'kai', -.45, .1, 28, BACA, pegang={'jenis': 'gulungan'}), A(BUKIT, 'kakak', .6, -.05, -40, angin=-22), A(BUKIT, 'ayah', -1.5, -.8, 35)]
P = Lok(-196, 11, .1, 1)
sos = lambda ph=20: sil(P, 'dalang', 0, 0, ph, 'tudung', BACA, sl={'tinggi': 1.2})
kertas = lambda uu, y, vv, s=1.0, ar=0: {'jenis': 'sobekan', 'di': P.w(uu, vv), 'naik': y, 'arah': P.a(ar), 's': s, 'gerak': 1}
isiH = lambda *b: dict(benda=list(b), semburan=[{**kabutB, 'di': P.w(0, -2), 'warna': '#5a6090', 'alfa': .16}], lampu=[lampu(P, -1.2, 2.6, -1.4, '#8a7aff', .3), lampu(P, 1.3, 1.6, 1.4, '#ff9a50', .16)], terang=1.0)
