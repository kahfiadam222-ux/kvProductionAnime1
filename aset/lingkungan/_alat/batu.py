"""Empat batu besar bersudut dan berlapis, retakan dalam, sedikit lumut."""
import numpy as np
from scipy.spatial import cKDTree
from umum import *
D = folder('batu'); T = D + '/tekstur/'; n = 1024
a = derau2(n, 4, 41, 7, .6); b = derau2(n, 24, 42, 4, .6); c = derau2(n, 160, 43, 2)
retak = np.clip(1 - np.abs(derau2(n, 5, 44, 5, .55) - .5) * 38, 0, 1) * np.clip((derau2(n, 3, 45) - .35) * 3, 0, 1)
tg = .5 * a + .28 * b + .12 * c - .35 * retak
alb = warna(np.clip(.55 * a + .3 * b + .35 * c - .1, 0, 1), [(0, '#3d3a37'), (.35, '#66605a'), (.65, '#8a8378'), (1, '#b7ad9c')])
karat = np.clip((derau2(n, 3, 46, 5) - .55) * 3, 0, 1)[..., None]
alb = alb * (1 - .45 * karat) + np.array([130, 92, 56]) * .45 * karat
alb *= (1 - .65 * retak)[..., None]
simpan(alb, T + 'batu_albedo.jpg'); simpan(normal_dari(tg, 14.0), T + 'batu_normal.png'); simpan((tg - tg.min()) / np.ptp(tg) * 255, T + 'batu_displacement.png')

def bola(m):
    """kubus yang dibulatkan, m kotak per sisi"""
    u = np.linspace(-1, 1, m + 1); U, W = np.meshgrid(u, u); V, F = [], []; no = 0
    for sumbu in range(3):
        for s in (-1, 1):
            p = np.empty((m + 1, m + 1, 3)); p[..., sumbu] = s; p[..., (sumbu + 1) % 3] = U if s > 0 else W; p[..., (sumbu + 2) % 3] = W if s > 0 else U
            V.append(p.reshape(-1, 3)); i = np.arange((m + 1) ** 2).reshape(m + 1, m + 1) + no
            q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); F.append(np.vstack([q[:, [0, 1, 2]], q[:, [0, 2, 3]]])); no += (m + 1) ** 2
    V = np.vstack(V); F = np.vstack(F)
    _, pertama, balik = np.unique(np.round(V, 5), axis=0, return_index=True, return_inverse=True)
    V = V[pertama]; F = balik.ravel()[F]
    return V / np.linalg.norm(V, axis=1, keepdims=True), F

def voronoi(p, benih, jarak):
    r = np.random.default_rng(benih); titik = r.uniform(-4, 4, (int((8 / jarak) ** 3), 3))
    d, _ = cKDTree(titik).query(p, 2); return d[:, 1] - d[:, 0]


BENTUK = [('batu_bongkah', (1.25, .95, 1.05), 1), ('batu_tebing', (.95, 1.55, .85), 2), ('batu_lempeng', (1.6, .55, 1.15), 3), ('batu_runcing', (1.05, 1.2, .9), 4)]
for no, (nama, ukur, benih) in enumerate(BENTUK):
    R = np.random.default_rng(100 + benih); d, F = bola(56); rad = np.full(len(d), 1.0)
    for _ in range(26):   # irisan bidang: permukaan bersudut
        nn = R.normal(size=3); nn /= np.linalg.norm(nn); jarak = R.uniform(.66, .98); dot = d @ nn
        rad = np.where(dot > .05, np.minimum(rad, jarak / np.maximum(dot, .05)), rad)
    V = d * rad[:, None] * ukur
    V += d * ((fbm3(V * 2.2, benih) - .5) * .28 + (fbm3(V * 7, benih + 9) - .5) * .07)[:, None]
    miring = V[:, 1] + .18 * V[:, 0] + .12 * V[:, 2] + (fbm3(V * 1.6, benih + 3) - .5) * .25
    lapis = (miring * 4.6) % 1.0
    V += d * (np.array([1, .15, 1]) * (np.where(lapis < .12, -.075, .02 * np.sin(np.floor(miring * 4.6) * 2.4)))[:, None])
    pecah = voronoi(V + (fbm3(V * 3, benih + 5)[:, None] - .5) * .5, benih, .95)
    dalam = np.clip(1 - pecah / .045, 0, 1) * np.clip((fbm3(V * 1.3, benih + 7) - .42) * 5, 0, 1)
    V -= d * (.13 * dalam)[:, None]
    V[:, 1] = np.maximum(V[:, 1], -.62 * ukur[1]); V[:, 1] -= V[:, 1].min()
    Ns = normal_verteks(V, F)
    lumut = np.clip((Ns[:, 1] - .45) * 2.2, 0, 1) * np.clip((fbm3(V * 2.6, benih + 11) - .52) * 6, 0, 1) + np.clip((fbm3(V * 9, benih + 12) - .66) * 6, 0, 1) * np.clip(1 - V[:, 1] / .5, 0, 1)
    lumut = np.clip(lumut, 0, 1)[:, None]
    ao = (1 - .7 * dalam) * (.55 + .45 * np.clip(V[:, 1] / .55, 0, 1)) * (1 - .25 * (lapis < .12))
    warna_v = np.clip((1 - lumut) * 1.0 + lumut * np.array([.42, .60, .16]) * (.7 + .6 * fbm3(V * 14, benih + 13))[:, None], 0, 1) * ao[:, None]
    # UV kotak per segitiga supaya tekstur tidak melar
    tri = V[F]; fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); sb = np.argmax(np.abs(fn), 1)
    UV = np.empty((len(F), 3, 2))
    for s, (i, j) in enumerate(((2, 1), (0, 2), (0, 1))):
        m = sb == s; UV[m] = np.stack([tri[m][:, :, i], -tri[m][:, :, j]], -1) / 1.4
    kunci = F.ravel() * 3 + np.repeat(sb, 3); _, satu_, balik = np.unique(kunci, return_index=True, return_inverse=True); idx = F.ravel()[satu_]; Fb = balik.ravel().reshape(-1, 3); UVb = UV.reshape(-1, 2)[satu_]
    satu = GLB(); bs = satu.bahan('batu', T + 'batu_albedo.jpg', T + 'batu_normal.png', .93)
    satu.benda(nama, V[idx], Fb, bs, Ns[idx], UVb, lin(warna_v[idx])); satu.tulis(f'{D}/{nama}.glb')

