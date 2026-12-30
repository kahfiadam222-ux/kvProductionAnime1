"""Langit panorama: gradasi, cakrawala berkabut, awan bervolume (raymarch) di lapisan terpisah yang berputar pelan."""
import numpy as np
from scipy.ndimage import map_coordinates
from umum import *
D = folder('langit'); T = D + '/tekstur/'; W, H = 3072, 1536; HA = H // 2
el = np.linspace(np.pi / 2, -np.pi / 2, H)
grad = warna(np.tile((el / (np.pi / 2))[:, None], (1, W)), [(-1, '#8c9aa2'), (-.04, '#c3d2dc'), (0, '#dfe8ee'), (.06, '#cbdff0'), (.2, '#9cc4ec'), (.5, '#619fe0'), (1, '#2f6cbc')])
az = np.linspace(0, 2 * np.pi, W, endpoint=False)
MATAHARI = np.array([np.cos(.62) * np.sin(.9), np.sin(.62), np.cos(.62) * np.cos(.9)])
ea = el[:HA]; A, E = np.meshgrid(az, ea)
arah = np.stack([np.cos(E) * np.sin(A), np.sin(E), np.cos(E) * np.cos(A)], -1)
dk = np.clip(arah @ MATAHARI, -1, 1)
grad[:HA] += (np.exp((dk - 1) * 60)[..., None] * [70, 55, 30] + np.exp((dk - 1) * 1800)[..., None] * [200, 180, 130])
simpan(grad, T + 'langit_gradasi.png')
R = np.random.default_rng(7); TB = R.random((96, 96, 96))
def fbm(p, okt=5):
    h = 0; a = .5; t = 0
    for o in range(okt):
        h = h + a * map_coordinates(TB, (p * 2.03 ** o + 17.1 * o).T % 96, order=1, mode='grid-wrap'); t += a; a *= .52
    return h / t
def rapat(p, okt=5):
    y = (p[:, 1] - 1.0) / .55
    bentuk = fbm(p * 1.15, okt) + .22 * (fbm(p * .35 + 40, 3) - .5)
    profil = np.clip(y * 6, 0, 1) * np.clip((1 - y) * 1.6, 0, 1)
    return np.clip((bentuk - .555 - .08 * np.clip(y, 0, 1)) * 9, 0, 1) * profil
d = arah.reshape(-1, 3); naik = d[:, 1]; pakai = naik > .025
o = d[pakai]; N = len(o); T0 = 1.0 / o[:, 1]; T1 = np.minimum(1.55 / o[:, 1], T0 + 4.5); S = 44; dt = (T1 - T0) / S
tembus = np.ones(N); cahaya = np.zeros(N); acak = R.random(N)
for i in range(S):
    hid = tembus > .02
    p = o[hid] * (T0[hid] + (i + acak[hid]) * dt[hid])[:, None]
    r = rapat(p); isi = r > 0
    idx = np.flatnonzero(hid)[isi]
    if len(idx):
        q = p[isi]; bayang = sum(rapat(q + MATAHARI * s, 3) * w for s, w in ((.05, .07), (.13, .1), (.27, .16)))
        terang = np.exp(-bayang * 9)
        a = 1 - np.exp(-r[isi] * dt[idx] * 16)
        cahaya[idx] += tembus[idx] * a * terang; tembus[idx] *= 1 - a
alfa = 1 - tembus; t = np.divide(cahaya, alfa, out=np.zeros(N), where=alfa > 1e-4)
rgb = warna(t[None], [(0, '#8796ac'), (.25, '#a9b7ca'), (.55, '#dbe2ea'), (.8, '#fbf6ec'), (1, '#fffdf6')])[0]
jauh = np.exp(-o[:, 1] * 7)[:, None]
rgb = rgb * (1 - jauh) + np.array([213, 227, 238]) * jauh
alfa = alfa * np.clip((o[:, 1] - .025) / .11, 0, 1)
P = np.zeros((HA * W, 4)); P[:] = [226, 233, 240, 0]; P[pakai, :3] = rgb; P[pakai, 3] = alfa * 255
P = gaussian_filter(P.reshape(HA, W, 4), (.6, .6, 0), mode='wrap')
full = np.zeros((H, W, 4)); full[:] = [226, 233, 240, 0]; full[:HA] = P
simpan(full, T + 'awan_rgba.png')
al = full[..., 3:] / 255; simpan(grad * (1 - al) + full[..., :3] * al, T + 'langit_panorama.png')

def kubah(radius, NU=96, NV=64):
    u = np.linspace(0, 1, NU + 1); v = np.linspace(0, 1, NV + 1); U, Vv = np.meshgrid(u, v)
    a = U * 2 * np.pi; e = np.pi / 2 - Vv * np.pi
    P = np.stack([np.cos(e) * np.sin(a), np.sin(e), np.cos(e) * np.cos(a)], -1).reshape(-1, 3) * radius
    i = np.arange((NV + 1) * (NU + 1)).reshape(NV + 1, NU + 1)
    q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    F = np.vstack([q[:, [0, 1, 2]], q[:, [0, 2, 3]]])
    fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    if (fn * P[F].mean(1)).sum() > 0: F = F[:, ::-1]   # hadap ke dalam
    return P, F, -P / radius, np.stack([U, Vv], -1).reshape(-1, 2)
g = GLB()
P, F, Nn, UV = kubah(900)
g.benda('langit', P, F, g.bahan('langit', T + 'langit_gradasi.png', tanpa_cahaya=True), Nn, UV)
P, F, Nn, UV = kubah(880)
na = g.benda('awan', P, F, g.bahan('awan', T + 'awan_rgba.png', tanpa_cahaya=True, tembus=True), Nn, UV)
LAMA = 480; t = np.linspace(0, LAMA, 9); s = np.pi * t / LAMA
g.animasi('awan_bergeser', na, t, np.stack([0 * s, np.sin(s), 0 * s, np.cos(s)], 1), 'rotation')
g.tulis(D + '/langit.glb')
