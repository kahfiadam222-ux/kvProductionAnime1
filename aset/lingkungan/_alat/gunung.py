"""Tiga lapis pegunungan (dekat, tengah, jauh) dengan punggungan, lembah, tebing, hutan, dan kabut."""
import numpy as np
from umum import *
D = folder('pegunungan'); T = D + '/tekstur/'; n = 1024
def punggung(skala, benih):
    h = 0; a = 1; bobot = 1; t = 0
    for o in range(6):
        r = 1 - np.abs(derau2(512, skala * 2 ** o, benih + o, 1) * 2 - 1); r = r * r
        h = h + a * r * bobot; bobot = np.clip(r * 1.8, 0, 1); t += a; a *= .52
    return h / t
KABUT = np.array([176, 196, 214], float)
LAPIS = [('dekat', 340, 110, 42, -150, .14, 7, 61, 5200), ('tengah', 700, 170, 100, -340, .50, 5, 71, 2600), ('jauh', 1300, 260, 200, -700, .76, 4, 81, 0)]
g = GLB()
for nama, lebar, dalam, tinggi, z0, pudar, skala, benih, pohon in LAPIS:
    R = np.random.default_rng(benih)
    h = punggung(skala, benih); h = (h - h.min()) / np.ptp(h)
    K = (320, 110) if nama == 'dekat' else (280, 90)
    u = np.linspace(0, 1, K[0] + 1); v = np.linspace(0, 1, K[1] + 1); U, W = np.meshgrid(u, v)
    bukit = np.sin(np.pi * np.clip(W * 1.05, 0, 1)) ** .8   # kaki di depan, puncak di tengah
    def tinggi_di(uu, ww):
        hh = map_coordinates(h, [ww * 511 * dalam / lebar * 2, uu * 511], order=1, mode='grid-wrap')
        bk = np.sin(np.pi * np.clip(ww * 1.05, 0, 1)) ** .8
        pinggir = np.clip(np.minimum(uu, 1 - uu) / .09, 0, 1)
        return tinggi * bk * (.25 + .9 * hh ** 1.25) * (.35 + .65 * pinggir)
    Y = tinggi_di(U, W)
    X = (U - .5) * lebar; Z = z0 + (.5 - W) * dalam
    V = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); F = []
    for j in range(K[1]):
        i = np.arange(K[0]) + j * (K[0] + 1)
        F.append(np.stack([i, i + 1, i + K[0] + 2], 1)); F.append(np.stack([i, i + K[0] + 2, i + K[0] + 1], 1))
    F = np.vstack(F); N = normal_verteks(V, F)
    if N[:, 1].mean() < 0: F = F[:, ::-1]; N = -N
    # v = panjang permukaan dari depan ke belakang: tebing curam mendapat baris tekstur lebih banyak (tidak melar)
    P3 = V.reshape(K[1] + 1, K[0] + 1, 3); S = np.vstack([np.zeros(K[0] + 1), np.cumsum(np.linalg.norm(np.diff(P3, axis=0), axis=2), axis=0)]); Wv = S / S[-1]
    # tekstur dibuat dari ketinggian dan kemiringan yang sama
    tu, tw = np.meshgrid(np.linspace(0, 1, 2048), np.linspace(0, 1, 1024))
    vk = np.linspace(0, 1, 1024); wv = np.stack([np.interp(vk, Wv[:, i], v) for i in range(K[0] + 1)], 1)
    tw = np.stack([np.interp(tu[0], u, wv[j]) for j in range(1024)])
    ty = tinggi_di(tu, tw)
    e_ = .003; curam = np.hypot((tinggi_di(tu + e_, tw) - ty) / (e_ * lebar), (tinggi_di(tu, tw + e_) - ty) / (e_ * dalam))
    d1 = np.tile(derau2(1024, 12, benih + 20, 6, .6), (1, 2)); d2 = np.tile(derau2(1024, 90, benih + 21, 3), (1, 2))
    batu = warna(np.clip(.6 * d1 + .5 * d2 - .05 + .16 * np.sin(ty / tinggi * 46 + d1 * 6), 0, 1), [(0, '#3f3a36'), (.5, '#776c60'), (1, '#b3a591')])
    hutan = warna(np.clip(.4 * d1 + .7 * d2 - .05, 0, 1), [(0, '#142510'), (.45, '#2b4a1c'), (.75, '#4c6a26'), (1, '#8a9440')])
    m = np.clip((curam - np.percentile(curam, 58) + (d2 - .5) * .5) * 2.4, 0, 1)[..., None]
    alb = hutan * (1 - m) + batu * m
    puncak = np.clip((ty / ty.max() - .74 + (d1 - .5) * .25) * 5, 0, 1)[..., None]; alb = alb * (1 - .7 * puncak) + batu * .7 * puncak * 1.12
    lembah = np.clip((gaussian_filter(ty, 12) - ty) / (tinggi * .035), 0, 1)[..., None]; alb *= 1 - .45 * lembah
    kab = np.clip(pudar + (.55 if nama != 'dekat' else .25) * np.clip(1 - ty / (tinggi * .45), 0, 1) * (pudar + .2), 0, .92)[..., None]
    alb = alb * (1 - kab) + KABUT * kab
    simpan(alb, T + f'gunung_{nama}_albedo.jpg'); simpan(normal_dari(d1[:, :2048] * .7 + d2 * .3, 5 * (1 - pudar)), T + f'gunung_{nama}_normal.png')
    UV = np.stack([U.ravel(), Wv.ravel()], 1)
    g.benda(f'gunung_{nama}', V, F, g.bahan(f'gunung_{nama}', T + f'gunung_{nama}_albedo.jpg', T + f'gunung_{nama}_normal.png', 1.0), N, UV)
    if pohon:
        sisi = 6; pv = []
        for tk, (r, y0, y1) in enumerate(((1.0, .15, .72), (.72, .45, 1.0))):
            lingkar = [(r * np.cos(i / sisi * 6.283), y0, r * np.sin(i / sisi * 6.283)) for i in range(sisi)]
            pv += lingkar + [(0, y1, 0)]
        pv = np.array(pv); pf = np.array([(k * (sisi + 1) + (i + 1) % sisi, k * (sisi + 1) + i, k * (sisi + 1) + sisi) for k in range(2) for i in range(sisi)])
        hutanmap = derau2(512, 9, benih + 40, 4)
        cu, cw = R.random(pohon * 3), R.uniform(.02, .62, pohon * 3)
        cy = tinggi_di(cu, cw); e = .004
        lereng = np.hypot((tinggi_di(cu + e, cw) - cy) / (e * lebar), (tinggi_di(cu, cw + e) - cy) / (e * dalam))
        ok = (map_coordinates(hutanmap, [cw * 511, cu * 511], order=1) > .42) & (lereng < np.percentile(lereng, 72)) & (cy < tinggi * .72)
        ids = np.flatnonzero(ok)[:pohon]; VV, FF, CC = [], [], []; no = 0
        for i in ids:
            s = R.uniform(.9, 2.3) * (lebar / 320); lb = s * R.uniform(.3, .46)
            p = pv * [lb, s * 2.1, lb] + [(cu[i] - .5) * lebar, cy[i] - .35, z0 + (.5 - cw[i]) * dalam]
            VV.append(p); FF.append(pf + no); no += len(pv)
            c = np.array([(.11, .22, .08), (.17, .30, .10), (.25, .36, .12), (.09, .18, .09)][R.integers(4)]) * R.uniform(.8, 1.25)
            c = c * (1 - pudar) + KABUT / 255 * pudar
            CC.append(c[None] * (.6 + .55 * np.clip(pv[:, 1:2], 0, 1)))
        g.benda(f'pohon_{nama}', np.vstack(VV), np.vstack(FF), g.bahan(f'pohon_{nama}', kasar=1.0), C=lin(np.clip(np.vstack(CC), 0, 1)))
        print(nama, len(ids), 'pohon')
g.tulis(D + '/pegunungan.glb')
