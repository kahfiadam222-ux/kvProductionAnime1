"""Tile rumput + tanah 4 x 4 m: rumpun rapat, kerikil, goyang angin (morph, loop 4 detik)."""
import numpy as np
from umum import *
D = folder('rumput_tanah'); T = D + '/tekstur/'; L = 4.0; R = np.random.default_rng(11); n = 1024
tinggi_t = derau2(256, 3, 5, 4)
def tanah_y(x, z): return .16 * (map_coordinates(tinggi_t, [np.atleast_1d(z) / L * 256, np.atleast_1d(x) / L * 256], order=3, mode='grid-wrap') - .5)
# rumpun: kisi yang diacak supaya rata, dengan bagian tanah yang dibiarkan terbuka
petak = derau2(256, 4, 9, 3)
G = 19; rumpun = []
for i in range(G):
    for j in range(G):
        x, z = (i + .1 + .8 * R.random()) * L / G, (j + .1 + .8 * R.random()) * L / G
        lebat = map_coordinates(petak, [[z / L * 256], [x / L * 256]], order=1, mode='grid-wrap')[0]
        if lebat > .28: rumpun.append((x, z, .45 + lebat))
V, F, UV, C, M = [], [], [], [], [[], [], [], []]; nv = 0; SEG = 4
pangkal = np.array([.24, .36, .10]); PUCUK = [np.array(c) for c in ((.55, .72, .22), (.42, .62, .18), (.68, .70, .28), (.72, .62, .32))]
for x, z, lebat in rumpun:
    for b in range(int(9 + 15 * lebat * R.random() + 6)):
        a = R.random() * 6.283; rad = .085 * R.random() ** .5; bx, bz = x + rad * np.cos(a), z + rad * np.sin(a)
        h = (.09 + .22 * R.random() ** 1.6) * (.6 + .6 * lebat); lb = .006 + .008 * R.random()
        arah = a + R.normal(0, .7); condong = h * (.12 + .55 * R.random() ** 2)
        d = np.array([np.cos(arah), 0, np.sin(arah)]); s_ = np.array([-d[2], 0, d[0]])
        y0 = float(tanah_y(bx, bz)[0]) - .012; dasar = np.array([bx, y0, bz]); puc = PUCUK[R.integers(4)] * (.85 + .3 * R.random())
        fase = 2 * np.pi * (bx + bz * .5) * 2 / L + R.normal(0, .35)   # gelombang angin periodik agar tile tersambung
        for k in range(SEG + 1):
            u = k / SEG
            pusat = dasar + np.array([0, h * (u - .18 * u * u * (condong / h) * 2), 0]) + d * condong * u * u
            w = lb * (1 - u ** 1.7) + .0006
            sisi = [-1, 1] if k < SEG else [0]
            for q in sisi:
                V.append(pusat + s_ * w * q); UV.append((.5 + .5 * q, 1 - u)); C.append(pangkal + (puc - pangkal) * u ** .8)
                lag = 1.5 * u; amp = .34 * h * u * u; f1 = fase + lag; f2 = 2.3 * fase + 2.4 * u
                for m, (fa, am) in enumerate(((f1, amp), (f2, amp * .28))):
                    ger = np.array([1.0, 0, .35]) * am
                    M[2 * m].append(ger * np.cos(fa) + np.array([0, -.25 * am * np.cos(fa) ** 2, 0])); M[2 * m + 1].append(ger * np.sin(fa))
        for k in range(SEG):
            o = nv + 2 * k
            if k < SEG - 1: F += [(o, o + 1, o + 3), (o, o + 3, o + 2)]
            else: F.append((o, o + 1, o + 2))
        nv += 2 * SEG + 1
V = np.array(V, np.float32); F = np.array(F); F = np.vstack([F, F[:, ::-1]])   # dua muka tanpa normal terbalik, jadi sisi belakang tidak hitam; M = [np.array(m, np.float32) for m in M]
# normal condong ke atas supaya rumput tidak belang hitam di satu sisi
N = normal_verteks(V, F[:len(F) // 2]); N[N[:, 1] < 0] *= -1; N = N * .35 + np.array([0, 1, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True)
# tekstur tanah (periodik) + bayangan di pangkal rumpun
h1 = derau2(n, 6, 21, 7, .62); h2 = derau2(n, 64, 22, 3, .6); butir = derau2(n, 256, 23, 2)
tg = .55 * h1 + .3 * h2 + .15 * butir
alb = warna(np.clip(.5 * h1 + .3 * h2 + .35 * butir - .05, 0, 1), [(0, '#2a1c10'), (.4, '#54391f'), (.7, '#7a5832'), (1, '#a58558')])
lumutan = np.clip((derau2(n, 5, 31, 5) - .5) * 3, 0, 1)[..., None]
alb = alb * (1 - .6 * lumutan) + warna(h2, [(0, '#27360f'), (1, '#5d7426')]) * .6 * lumutan
ao = np.zeros((n, n))
for x, z, lebat in rumpun: ao[int(z / L * n) % n, int(x / L * n) % n] += lebat
ao = gaussian_filter(ao, 13, mode='wrap'); ao /= ao.max()
alb *= (1 - .55 * np.clip(ao * 1.5, 0, 1))[..., None]
simpan(alb, T + 'tanah_albedo.jpg'); simpan(normal_dari(tg, 9.0), T + 'tanah_normal.png'); simpan(tg * 255, T + 'tanah_tinggi.png')
bil = warna(np.tile(np.linspace(1, 0, 256)[:, None], (1, 64)), [(0, '#c4d0ae'), (1, '#ffffff')])
bil *= (1 - .18 * np.exp(-((np.linspace(-1, 1, 64)) / .12) ** 2))[None, :, None]; simpan(bil, T + 'rumput_bilah.png')
# tanah bergelombang
K = 96; u = np.linspace(0, 1, K + 1); X, Z = np.meshgrid(u * L, u * L)
Vt = np.stack([X.ravel(), tanah_y(X.ravel(), Z.ravel()), Z.ravel()], 1)
Ft = []
for j in range(K):
    for i in range(K):
        a = j * (K + 1) + i; Ft += [(a, a + K + 1, a + 1), (a + 1, a + K + 1, a + K + 2)]
Ft = np.array(Ft); UVt = np.stack([X.ravel() / L, Z.ravel() / L], 1)
Nt = normal_verteks(Vt, Ft)
g = Nt.reshape(K + 1, K + 1, 3)   # normal tepi disamakan dengan tepi seberangnya: tanpa garis sambungan
for s1, s2 in (((slice(None), 0), (slice(None), K)), ((0, slice(None)), (K, slice(None)))):
    r = g[s1] + g[s2]; r /= np.linalg.norm(r, axis=-1, keepdims=True); g[s1] = r; g[s2] = r
# kerikil menonjol
def ikos(t):
    p = (1 + 5 ** .5) / 2
    v = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    v = [np.array(a, float) / np.linalg.norm(a) for a in v]
    for _ in range(t):
        c = {}; baru = []
        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in c: q = v[a] + v[b]; v.append(q / np.linalg.norm(q)); c[k] = len(v) - 1
            return c[k]
        for a, b, d_ in f:
            x, y, z = m(a, b), m(b, d_), m(d_, a); baru += [(a, x, z), (b, y, x), (d_, z, y), (x, y, z)]
        f = baru
    return np.array(v), np.array(f)
kv, kf = ikos(1); Vk, Fk, Ck = [], [], []; no = 0
for i in range(420):
    s = .008 + .05 * R.random() ** 4; x, z = R.uniform(.08, L - .08), R.uniform(.08, L - .08)
    v = kv * (1 + .45 * (R.random((len(kv), 1)) - .5)) * s * np.array([1, .55, .85]); c, sn = np.cos(a := R.random() * 6.3), np.sin(a)
    v = v @ np.array([[c, 0, -sn], [0, 1, 0], [sn, 0, c]]) + [x, float(tanah_y(x, z)[0]) + s * .18, z]
    Vk.append(v); Fk.append(kf + no); no += len(kv)
    dasar = np.array([(.42, .36, .29), (.33, .31, .28), (.52, .46, .36)][R.integers(3)]) * (.75 + .45 * R.random()); Ck.append(np.tile(dasar, (len(kv), 1)))
Vk = np.vstack(Vk); Fk = np.vstack(Fk); Ck = lin(np.vstack(Ck))
g = GLB(); pusat = [-L / 2, 0, -L / 2]
g.benda('tanah', Vt, Ft, g.bahan('tanah', T + 'tanah_albedo.jpg', T + 'tanah_normal.png', 1.0), Nt, UVt, geser=pusat)
g.benda('kerikil', Vk, Fk, g.bahan('kerikil', kasar=.85), C=Ck, geser=pusat)
nr = g.benda('rumput', V, F, g.bahan('rumput', T + 'rumput_bilah.png', kasar=.8), N, np.array(UV), lin(np.clip(np.array(C), 0, 1)), M, geser=pusat)
t = np.linspace(0, 4, 49); w = 2 * np.pi * t / 4
g.animasi('angin', nr, t, np.stack([np.cos(w), np.sin(w), np.cos(2 * w), np.sin(2 * w)], 1))
g.tulis(D + '/rumput_tanah.glb'); print(len(rumpun), 'rumpun,', len(V), 'titik rumput')
