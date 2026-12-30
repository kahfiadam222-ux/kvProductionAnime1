"""Efek suara dan musik orisinal, disintesis dengan numpy (bebas dipakai, tanpa sampel pihak ketiga)."""
import re, numpy as np
SR = 44100
T = lambda d: np.arange(int(d * SR)) / SR
def _filt(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))
def _n(d, s=0): return np.random.default_rng(s).standard_normal(int(d * SR))
def _norm(x, p=0.8): return (x / (np.max(np.abs(x)) + 1e-9) * p).astype(np.float32)
def _env(t, a, d): return np.minimum(t / a, 1) * np.exp(-np.maximum(t - a, 0) / d)

def wus(d=.42):
    t = T(d); n = _n(d, 1); a = _filt(n, 250, 900); b = _filt(n, 900, 4200); k = np.sin(np.pi * t / d) ** 2; return _norm((a * (1 - t / d) + b * t / d) * k, .7)
def pop():
    t = T(.13); return _norm(np.sin(2 * np.pi * np.cumsum(320 + 620 * np.exp(-((t - .05) / .035) ** 2)) / SR) * _env(t, .004, .035), .7)
def ting():
    t = T(1.1); return _norm(sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in [(1568, 1, .32), (3136, .5, .2), (4710, .25, .1), (2349, .4, .28)]) * np.minimum(t / .002, 1), .6)
def duk():
    t = T(.4); return _norm(np.sin(2 * np.pi * np.cumsum(58 + 95 * np.exp(-t / .03)) / SR) * np.exp(-t / .09) + .25 * _filt(_n(.4, 2), 100, 1400) * np.exp(-t / .02), .85)
def langkah():
    t = T(.12); return _norm(_filt(_n(.12, 3), 90, 900) * np.exp(-t / .018) + .6 * np.sin(2 * np.pi * 105 * t) * np.exp(-t / .025), .6)
def tulis_():
    d = 1.0; t = T(d); g = np.clip(np.sin(2 * np.pi * 6.3 * t) * .6 + np.sin(2 * np.pi * 3.7 * t + 1) * .5, 0, 1); return _norm(_filt(_n(d, 4), 1800, 7000) * g, .4)
def boing():
    t = T(.6); return _norm(np.sin(2 * np.pi * np.cumsum(190 + 130 * t / .6 + 60 * np.exp(-t / .2) * np.sin(2 * np.pi * 17 * t)) / SR) * _env(t, .004, .19), .6)
def gong():
    t = T(2.6); return _norm(sum(a * np.sin(2 * np.pi * f * t + .6 * np.sin(2 * np.pi * 2.2 * t)) * np.exp(-t / d) for f, a, d in [(92, 1, 1.1), (185, .5, .7), (251, .35, .5), (377, .2, .35), (522, .12, .25)]) * np.minimum(t / .006, 1), .8)
def jengjeng():
    t = T(1.3); x = 0
    for f in (110, 138.6, 164.8, 220): x = x + np.sign(np.sin(2 * np.pi * f * t)) * .3 + np.sin(2 * np.pi * f * t)
    return _norm(_filt(x, 60, 1800) * (np.exp(-t / .1) * (t < .2) + _env(np.maximum(t - .2, 0), .004, .45) * (t >= .2)), .7)
def krik():
    t = T(1.5); g = (np.sin(2 * np.pi * 22 * t) > 0) * ((t % .5) < .22); return _norm(np.sin(2 * np.pi * 4300 * t) * g * .5, .25)
def tada():
    out = np.zeros(int(1.5 * SR))
    for st, fs, d in [(0, (392, 494, 587), .12), (.17, (523, 659, 784, 1047), .5)]:
        t = T(1.3); x = sum(np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + .25 * np.sin(6 * np.pi * f * t) for f in fs) * _env(t, .012, d); i = int(st * SR); out[i:i + len(x)] += x[:len(out) - i]
    return _norm(out, .7)
# --- bunyi pertarungan ---
def _nada(f): return np.cumsum(f) / SR * 2 * np.pi
def sabet():
    d = .3; t = T(d); return _norm(_filt(_n(d, 11), 1800, 9000) * np.exp(-((t - .06) / .035) ** 2) + .5 * np.sin(_nada(2600 - 5200 * t)) * np.exp(-((t - .09) / .05) ** 2) + .3 * np.sin(2 * np.pi * 3900 * t) * np.exp(-t / .07), .75)
def ledak():
    d = 1.5; t = T(d); return _norm(np.tanh(1.6 * np.sin(_nada(42 + 120 * np.exp(-t / .05))) * np.exp(-t / .3) + 1.1 * _filt(_n(d, 12), 40, 1100) * np.exp(-t / .26) + .7 * _filt(_n(d, 13), 900, 7000) * np.exp(-t / .05)), .95)
def _butir(d, n, seed, f, dd, awal=0., pangkat=1.):
    """Butiran bunyi pendek yang jatuh acak: f(R) -> frekuensi, dd(R) -> lama luruh."""
    x = np.zeros(int(d * SR)); R = np.random.default_rng(seed)
    for _ in range(n):
        s = int((awal + (d - awal) * .92 * R.random() ** pangkat) * SR); k = dd(R); q = T(min(k * 6, .25)); m = min(len(q), len(x) - s); fr = f(R); x[s:s + m] += (np.sin(_nada(fr * np.ones_like(q)) if np.isscalar(fr) else _nada(fr[0] + fr[1] * q)) * np.exp(-q / k) * R.uniform(.3, 1))[:m]
    return x
def _gelombang(d, seed, n, lo=.35):
    """Naik turun acak yang halus, supaya desau tidak datar."""
    return lo + (1 - lo) * np.interp(T(d), np.linspace(0, d, n), np.random.default_rng(seed).random(n))
def api():
    d = 1.7; t = T(d); deru = _filt(_n(d, 14), 45, 620) * _gelombang(d, 4, 26) + .35 * _filt(_n(d, 141), 500, 2600) * _gelombang(d, 5, 60, .1); x = deru * np.minimum(t / .05, 1) * np.exp(-np.maximum(t - .12, 0) / .55)
    retih = _butir(d, 110, 21, lambda R: R.uniform(1400, 7600), lambda R: R.uniform(.0006, .0035), .05, 1.3); return _norm(x / np.std(x) + .9 * retih / np.std(retih) * np.exp(-t / 1.1), .8)
def air():
    d = 1.6; t = T(d); x = _filt(_n(d, 15), 260, 5200) * _gelombang(d, 6, 40, .5) * np.minimum(t / .03, 1) * np.exp(-np.maximum(t - .1, 0) / .30) + .8 * _filt(_n(d, 151), 70, 380) * np.exp(-t / .22)
    tetes = _butir(d, 70, 23, lambda R: (R.uniform(420, 1700), R.uniform(3000, 16000)), lambda R: R.uniform(.006, .022), .12, 1.4); return _norm(x / np.std(x) + .75 * tetes / np.std(tetes), .75)
def desis():
    d = 1.5; t = T(d); return _norm(_filt(_n(d, 50), 2300, 11000) * _gelombang(d, 7, 90, .55) * np.minimum(t / .015, 1) * np.exp(-np.maximum(t - .05, 0) / .38) + .5 * _filt(_n(d, 51), 120, 700) * np.exp(-t / .12), .6)
def guntur():
    d = 3.0; t = T(d); x = np.zeros(len(t)); R = np.random.default_rng(52)
    for k in (0, .028, .061, .10, .17):
        i = int(k * SR); q = T(.5); x[i:i + len(q)] += _filt(_n(.5, 60 + int(k * 1000)), 500, 12000) * np.exp(-q / R.uniform(.012, .05)) * R.uniform(.5, 1)
    return _norm(np.tanh(1.5 * x / np.std(x) * .35) + 2.2 * _filt(_n(d, 53), 28, 170) * _gelombang(d, 8, 16, .2) * np.minimum(t / .03, 1) * np.exp(-t / .85), .95)
def beku():
    d = 1.3; x = _butir(d, 130, 54, lambda R: R.uniform(2600, 9800), lambda R: R.uniform(.002, .020), 0, 1.7); y = _butir(d, 46, 55, lambda R: R.uniform(500, 1700), lambda R: R.uniform(.002, .007), 0, 1.5); t = T(d); return _norm(x / np.std(x) + .9 * y / np.std(y) + .5 * _filt(_n(d, 56), 3000, 12000) * np.exp(-t / .09), .6)
def lava():
    d = 1.6; t = T(d); x = _butir(d, 34, 57, lambda R: (R.uniform(48, 130), R.uniform(250, 900)), lambda R: R.uniform(.03, .075)); y = _filt(_n(d, 58), 45, 420) * _gelombang(d, 9, 22, .3); return _norm(np.tanh(1.3 * (x / np.std(x) + 1.1 * y / np.std(y)) * .6) * np.minimum(t / .03, 1) * np.exp(-np.maximum(t - .3, 0) / .55), .85)
def dentam():
    d = 1.6; t = T(d); return _norm(np.tanh(1.7 * np.sin(_nada(33 + 62 * np.exp(-t / .045))) * np.exp(-t / .42)) + .5 * _filt(_n(d, 59), 45, 320) * np.exp(-t / .10) + .25 * _filt(_n(d, 60), 900, 5000) * np.exp(-t / .008), .95)
def bilah():
    d = 1.1; t = T(d); x = sum(a * np.sin(2 * np.pi * f * t + 5 * a) * np.exp(-t / k) for f, a, k in [(1873, .5, .16), (2741, 1, .34), (3967, .8, .26), (5230, .6, .20), (6911, .4, .14), (8653, .25, .09)]); return _norm(.55 * x * np.minimum(t / .012, 1) + 1.3 * _filt(_n(d, 61), 4200, 14000) * np.exp(-((t - .035) / .03) ** 2), .5)
def tarik():
    d = 1.0; t = T(d); u = t / d; x = sum(_filt(_n(d, 62 + i), 180 * 2 ** i, 420 * 2 ** i) * np.exp(-((u * 5.2 - i) / .9) ** 2) for i in range(6)); return _norm((x / np.std(x) + .8 * np.sin(_nada(70 * 2 ** (2.2 * u ** 1.6)))) * u ** 1.8 * np.minimum((d - t) / .015, 1), .6)
def lentur():
    d = 1.2; t = T(d); f = 74 + 58 * np.exp(-t / .5) * np.sin(2 * np.pi * 2.1 * t) ** 2 + 11 * np.exp(-t / .35) * np.sin(2 * np.pi * 9 * t); return _norm((np.sin(_nada(f)) + .4 * np.sin(_nada(2 * f)) + .15 * np.sin(_nada(3 * f))) * np.exp(-t / .32) * np.minimum(t / .02, 1) + 1.1 * _filt(_n(d, 70), 220, 1500) * np.exp(-((t - .11) / .085) ** 2), .8)
def akar():
    d = 1.3; t = T(d); R = np.random.default_rng(71); x = np.zeros(len(t)); s = 0.
    while s < d - .1: x[int(s * SR)] = R.uniform(.4, 1); s += 1 / (26 + 70 * abs(np.sin(s * 5.2)) * R.uniform(.6, 1.4))
    kayu = np.convolve(x, (np.sin(2 * np.pi * 410 * T(.02)) + .6 * np.sin(2 * np.pi * 1130 * T(.02))) * np.exp(-T(.02) / .003))[:len(t)]; daun = _filt(_n(d, 72), 2400, 9000) * _gelombang(d, 11, 46, 0) ** 2; return _norm((kayu / np.std(kayu) + .7 * daun / np.std(daun)) * np.minimum(t / .03, 1) * np.exp(-np.maximum(t - .35, 0) / .35), .65)
def setrum():
    d = .8; t = T(d); R = np.random.default_rng(7); g = np.repeat(R.random(80) ** 3, int(np.ceil(len(t) / 80)))[:len(t)]; return _norm(np.tanh(3 * (_filt(_n(d, 16), 700, 9000) * g + .6 * np.sign(np.sin(2 * np.pi * 110 * t)) * g)) * np.exp(-t / .3) + _filt(_n(d, 17), 1500, 12000) * np.exp(-t / .02) * 2, .7)
def angin():
    d = 1.0; t = T(d); return _norm(_filt(_n(d, 18), 300, 1500) * (.5 + .5 * np.sin(2 * np.pi * 5 * t)) * np.sin(np.pi * t / d) + .5 * _filt(_n(d, 19), 1500, 4000) * np.sin(np.pi * t / d) ** 3, .6)
def batu():
    d = .9; x = np.zeros(int(d * SR)); R = np.random.default_rng(8)
    for i in range(9):
        s = int(R.random() ** 1.5 * .6 * SR); q = T(.2); n = min(len(q), len(x) - s); x[s:s + n] += ((np.sin(2 * np.pi * (60 + 70 * R.random()) * q) + _filt(_n(.2, 20 + i), 80, 1500)) * np.exp(-q / .05))[:n]
    return _norm(x, .85)
def kaca():
    d = .9; t = T(d); R = np.random.default_rng(9); x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / dd) for f, dd in zip(R.uniform(2200, 8200, 14), R.uniform(.05, .3, 14))); return _norm(x + 2 * _filt(_n(d, 30), 3000, 13000) * np.exp(-t / .03), .55)
def suci():
    d = 1.3; t = T(d); return _norm(sum(np.sin(2 * np.pi * f * t) * np.minimum(np.maximum(t - i * .05, 0) / .03, 1) * np.exp(-np.maximum(t - i * .05, 0) / .4) for i, f in enumerate((784, 988, 1175, 1568, 1976))), .5)
def hampa():
    d = 1.2; t = T(d); return _norm(np.sin(_nada(170 - 105 * t / d + 14 * np.sin(2 * np.pi * 9 * t))) * np.sin(np.pi * t / d) + .6 * _filt(_n(d, 31), 60, 500) * (t / d) ** 2, .8)
def gelembung():
    d = .9; x = np.zeros(int(d * SR)); R = np.random.default_rng(10)
    for i in range(15):
        s = int(R.random() * .75 * SR); q = T(.1); n = min(len(q), len(x) - s); x[s:s + n] += (np.sin(_nada(170 + 350 * R.random() + 3200 * q)) * np.exp(-q / .03))[:n]
    return _norm(x, .6)
def tonjok():
    t = T(.45); return _norm(np.tanh(2 * np.sin(_nada(50 + 160 * np.exp(-t / .02))) * np.exp(-t / .1) + 1.4 * _filt(_n(.45, 32), 200, 3500) * np.exp(-t / .03)), .95)
def karet():
    t = T(.7); return _norm(np.sin(_nada(130 + 420 * np.minimum(t / .28, 1) ** 2 * (t < .3) + (t >= .3) * (170 + 130 * np.sin(2 * np.pi * 21 * t) * np.exp(-(t - .3) / .15)))) * np.minimum(t / .02, 1) * np.where(t < .3, .6, np.exp(-(t - .3) / .15)), .6)
def digital():
    d = .7; t = T(d); R = np.random.default_rng(12); f = np.repeat(R.choice([440, 660, 880, 1320, 1760], 14), int(np.ceil(len(t) / 14)))[:len(t)]; return _norm(_filt(np.sign(np.sin(_nada(f))), 200, 5000) * np.sin(np.pi * t / d), .4)
def isi():
    d = 1.0; t = T(d); return _norm((np.sin(_nada(110 * 2 ** (3 * t / d))) + .5 * np.sin(_nada(165 * 2 ** (3 * t / d)))) * (t / d) ** 1.5 * (.7 + .3 * np.sin(2 * np.pi * (8 + 20 * t) * t)) * np.minimum((d - t) / .02, 1), .6)
# ---- laga: dirancang dari ukuran bunyi referensi (hantaman 60-70% di bawah 300 Hz, luruh 60-600 ms, sering didahului hening) ----
def _tumpuk(d, *L):
    x = np.zeros(int(d * SR)); 
    for t0, y in L: i = int(t0 * SR); n = min(len(y), len(x) - i); x[i:i + n] += y[:n]
    return x
def _dorong(f0, f1, tj, d, luruh): t = T(d); return np.sin(_nada(f1 + (f0 - f1) * np.exp(-t / tj))) * np.exp(-t / luruh) * np.minimum(t / .001, 1)
def _derau(d, s, lo, hi, luruh, naik=.0008): t = T(d); q = _filt(_n(d, s), lo, hi); return q / (np.std(q) * 2.6) * np.exp(-t / luruh) * np.minimum(t / naik, 1)
def hantam_ringan():
    return _norm(np.tanh(1.7 * _tumpuk(.30, (0, 1.1 * _dorong(230, 82, .016, .28, .055)), (0, 1.5 * _derau(.12, 201, 700, 5200, .012)), (.004, 1.1 * _derau(.2, 202, 160, 900, .035)))), .85)
def hantam():
    return _norm(np.tanh(2.2 * _tumpuk(.55, (0, 1.4 * _dorong(260, 58, .022, .5, .11)), (0, 1.8 * _derau(.15, 211, 900, 7000, .010)), (.003, 1.5 * _derau(.3, 212, 120, 800, .055)), (.018, .7 * _derau(.2, 213, 400, 2400, .03)))), .95)
def hantam_berat():
    return _norm(np.tanh(2.6 * _tumpuk(1.5, (0, 1.7 * _dorong(300, 38, .035, 1.4, .30)), (0, 2.0 * _derau(.2, 221, 700, 8000, .014)), (.004, 1.9 * _derau(.6, 222, 80, 620, .10)), (.03, 1.0 * _derau(.5, 223, 250, 1800, .07)), (.07, .55 * _derau(1.3, 224, 60, 420, .34, .02)))), .98)
def desing():
    d = .20; t = T(d); u = t / d; f = 700 + 2600 * np.sin(np.pi * u ** .8); a = _filt(_n(d, 231), 500, 7000); b = np.sin(_nada(f)) * .10; return _norm((a * (.4 + .6 * np.sin(_nada(f * .02))) + b) * np.sin(np.pi * u ** .7) ** 2.2, .55)
def desing_berat():
    d = .38; t = T(d); u = t / d; return _norm((1.4 * _filt(_n(d, 241), 90, 900) + .5 * _filt(_n(d, 242), 900, 4200)) * np.sin(np.pi * u ** 1.5) ** 2.4, .75)
def kibas():
    d = .26; t = T(d); return _norm(_filt(_n(d, 251), 180, 2600) * (np.exp(-((t - .05) / .022) ** 2) + .7 * np.exp(-((t - .12) / .026) ** 2) + .35 * np.exp(-((t - .19) / .03) ** 2)), .42)
def gesekan():
    d = .62; t = T(d); return _norm(_filt(_n(d, 261), 350, 5200) * (.55 + .45 * np.abs(_filt(_n(d, 262), 8, 60)) / .1).clip(0, 1.6) * np.minimum(t / .02, 1) * np.exp(-t / .26), .5)
def mendarat():
    return _norm(_tumpuk(.4, (0, 1.2 * _dorong(130, 52, .02, .35, .06)), (0, .9 * _derau(.35, 271, 120, 1500, .06)), (.03, .4 * _derau(.35, 272, 900, 5000, .09))), .7)
def tapak():
    return _norm(_tumpuk(.14, (0, _dorong(150, 75, .012, .13, .025)), (0, .9 * _derau(.12, 281, 500, 4200, .018))), .5)
def hisap():
    """Udara tersedot lalu putus mendadak: hening tepat sebelum hantaman besar."""
    d = .50; t = T(d); u = t / d; return _norm((_filt(_n(d, 291), 200, 3800) * u ** 3.2 + .7 * np.sin(_nada(60 + 240 * u ** 2)) * u ** 2.4) * np.minimum((d - t) / .006, 1), .6)
def kilatan():
    d = .5; t = T(d); return _norm(_filt(np.sign(np.sin(_nada(1400 + 2600 * np.exp(-t / .05)))) * .4 + _n(d, 301), 1500, 9000) * np.exp(-t / .06) + .35 * np.sin(_nada(3100 * np.ones(len(t)))) * np.exp(-t / .16), .5)
def denting():
    d = .9; t = T(d); return _norm(sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / k) for f, a, k in ((2310, 1, .16), (3470, .8, .11), (5230, .6, .07), (7110, .4, .05), (1180, .5, .09))) * np.minimum(t / .0006, 1) + .8 * _filt(_n(d, 311), 2500, 9000) * np.exp(-t / .008), .6)
def gemuruh():
    d = 2.2; t = T(d); return _norm(_filt(_n(d, 321), 24, 160) * np.exp(-t / .7) * np.minimum(t / .02, 1) + .25 * _filt(_n(d, 322), 160, 900) * np.exp(-t / .3), .8)
SFX = dict(hantam_ringan=hantam_ringan, hantam=hantam, hantam_berat=hantam_berat, desing=desing, desing_berat=desing_berat, kibas=kibas, gesekan=gesekan, mendarat=mendarat, tapak=tapak, hisap=hisap, kilatan=kilatan, denting=denting, gemuruh=gemuruh, desis=desis, guntur=guntur, beku=beku, lava=lava, dentam=dentam, bilah=bilah, tarik=tarik, lentur=lentur, akar=akar, sabet=sabet, ledak=ledak, api=api, air=air, setrum=setrum, angin=angin, batu=batu, kaca=kaca, suci=suci, hampa=hampa, gelembung=gelembung, tonjok=tonjok, karet=karet, digital=digital, isi=isi, wus=wus, pop=pop, ting=ting, duk=duk, langkah=langkah, tulis=tulis_, boing=boing, gong=gong, jengjeng=jengjeng, krik=krik, tada=tada)

# ---- rekaman pengguna di aset/sfx: nama_1.wav, nama_2.wav, ... menggantikan bunyi sintetis bernama sama, dipakai bergiliran supaya tidak terdengar berulang ----
SINTETIS = dict(SFX)
def pakai_rekaman(folder=None):
    import pathlib, re, wave
    kel = {}
    for f in sorted(pathlib.Path(folder or pathlib.Path(__file__).resolve().parent.parent / "aset/sfx").glob("*.wav")):
        with wave.open(str(f)) as w:
            if w.getframerate() != SR or w.getsampwidth() != 2: raise SystemExit(f"{f.name}: harus WAV 16 bit {SR} Hz")
            y = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1) / 32768
        kel.setdefault(re.sub(r"_\d+$", "", f.stem), []).append(y.astype(np.float32))
    def giliran(L):
        n = [-1]
        def ambil(): n[0] = (n[0] + 1) % len(L); return L[n[0]]
        return ambil
    for nm, L in kel.items(): SFX[nm] = giliran(L)
    # nama lama diarahkan ke rekaman yang sejenis
    for lama, baru in dict(dentam="hantam_berat", ledak="hantam_berat", tonjok="hantam_ringan", duk="mendarat", langkah="tapak", wus="desing_berat", sabet="bilah", angin="desing_berat").items():
        if baru in kel: SFX[lama] = giliran(kel[baru])
    return sorted(kel)
pakai_rekaman()
# ---- pustaka buatan AI di aset/sfx_ai: dipanggil dengan awalan ai_ (ai_petir_serang), tidak pernah menggantikan rekaman pengguna ----
def _muat_ai():
    import pathlib, wave
    simpan = {}
    def baca(f):
        def ambil():
            if f not in simpan:
                with wave.open(str(f)) as w: simpan[f] = (np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1) / 32768).astype(np.float32)
            return simpan[f]
        return ambil
    for f in (pathlib.Path(__file__).resolve().parent.parent / "aset/sfx_ai").glob("*.wav"): SFX["ai_" + f.stem] = baca(f)
_muat_ai()

def _petik(f, d=.55, terang=.5):
    N = int(SR / f); b = np.random.default_rng(int(f)).uniform(-1, 1, N); b = b * terang + np.roll(b, 1) * (1 - terang); n = int(d * SR); out = np.empty(n); 
    # Karplus-Strong per blok (vektor)
    i = 0
    while i < n:
        m = min(N, n - i); out[i:i + m] = b[:m]; i += m; b = .4975 * (b + np.roll(b, -1))
    return out * np.minimum(np.arange(n) / 60, 1) * np.minimum((n - np.arange(n)) / 800, 1)
def _bilah(f, d=.8):
    t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .05) + .2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .02)) * np.exp(-t / .22)

def musik(durasi, bpm=108, seed=3):
    """Musik jenaka: petikan + bilah bernuansa pentatonik, berulang mulus tiap 8 birama."""
    R = np.random.default_rng(seed); q = 60 / bpm; L = np.zeros(int((32 * q + 3) * SR)); Rr = L.copy()
    def taruh(x, t, g, pan=0.): i = int(t * SR); n = min(len(x), len(L) - i); L[i:i + n] += x[:n] * g * (1 - pan) / 1; Rr[i:i + n] += x[:n] * g * (1 + pan)
    skala = [261.6, 293.7, 329.6, 392.0, 440.0, 523.3, 587.3, 659.3]; akar = [130.8, 110.0, 146.8, 98.0] * 2; motif = [[0, 2, 3, 4, 3, 2], [4, 3, 2, 0, 2, 3], [1, 3, 4, 5, 4, 3], [3, 2, 1, 3, 5, 3]]
    kick = duk() * .5; shk = _filt(_n(.07, 9), 4500, 12000) * np.exp(-T(.07) / .015)
    for bar in range(8):
        b = bar * 4 * q; taruh(_petik(akar[bar], .5, .4), b, .5); taruh(_petik(akar[bar] * 1.5, .4, .4), b + 2 * q, .42)
        for k in (1, 3):
            for f, p in ((2, -.35), (3, .35)): taruh(_petik(akar[bar] * f, .16, .7), b + k * q, .2, p)
        m = motif[bar % 4]
        for i, s in enumerate(m):
            if bar % 4 == 3 and i > 3: continue
            taruh(_bilah(skala[min(7, s + (2 if bar >= 4 else 0))]), b + i * q * .5 + (q if bar % 2 else 0), .17, R.uniform(-.4, .4))
        taruh(kick, b, .35); taruh(kick, b + 2 * q, .25)
        for k in range(8): taruh(shk, b + k * q / 2 + (.02 if k % 2 else 0), .1 if k % 2 else .05, .3)
    n = int(32 * q * SR); s = np.stack([L, Rr], 1); s[:len(s) - n] += s[n:]; s = s[:n]  # ekor dilipat ke awal -> loop mulus
    s = s / np.max(np.abs(s)) * .8; k = int(np.ceil(durasi * SR / n)); return np.tile(s, (k, 1))[:int(durasi * SR)].astype(np.float32)

def musik_aksi(durasi, bpm=150, seed=2):
    """Musik pertarungan: power chord, drum cepat, melodi minor. Mulus tiap 8 birama."""
    q = 60 / bpm; n = int(32 * q * SR); L = np.zeros(n + 2 * SR); Rr = L.copy()
    def taruh(x, t, g, pan=0.): i = int(t * SR); m = min(len(x), len(L) - i); L[i:i + m] += x[:m] * g * (1 - pan); Rr[i:i + m] += x[:m] * g * (1 + pan)
    def gitar(f, d, redam): t = T(d); x = sum(2 * ((f * k * dt * t) % 1) - 1 for k in (1, 1.5, 2) for dt in (1, 1.006)); return _filt(np.tanh(1.6 * x), 90, 3000) * np.exp(-t / (.05 if redam else .5)) * np.minimum((d - t) / .01, 1)
    def gesek(f, d): t = T(d); return _filt(sum(2 * ((f * dt * (t + .0007 * np.sin(2 * np.pi * 5.5 * t))) % 1) - 1 for dt in (1, 1.004, .996)), 200, 4200) * np.minimum(t / .03, 1) * np.minimum((d - t) / .05, 1)
    kick = tonjok(); sn = _norm(_filt(_n(.22, 40), 700, 8000) * np.exp(-T(.22) / .06) + .8 * np.sin(2 * np.pi * 190 * T(.22)) * np.exp(-T(.22) / .04)); hh = _filt(_n(.05, 41), 7000, 15000) * np.exp(-T(.05) / .012); cr = _filt(_n(1.6, 42), 3500, 14000) * np.exp(-T(1.6) / .5)
    akar = [110, 110, 87.3, 98, 110, 110, 130.8, 98]; mel = [[440, 523, 659, 587], [523, 440, 494, 523], [698, 659, 523, 440], [494, 587, 494, 392], [880, 784, 659, 587], [659, 784, 880, 1047], [1047, 988, 784, 659], [587, 784, 988, 1175]]
    for b in range(8):
        t0 = b * 4 * q; taruh(gitar(akar[b], 1.4 * q, False), t0, .11, -.3); taruh(gitar(akar[b], 1.4 * q, False), t0 + 2 * q, .1, .3)
        for k in (3, 6, 7): taruh(gitar(akar[b], .4 * q, True), t0 + k * q / 2, .12, .2 * (-1) ** k)
        for k, f in enumerate(mel[b]): taruh(gesek(f, q * .95), t0 + k * q, .075, .15)
        for k in (0, 1.5, 2, 2.75): taruh(kick, t0 + k * q, .42)
        for k in (1, 3): taruh(sn, t0 + k * q, .4)
        for k in range(8): taruh(hh, t0 + k * q / 2, .24 if k % 2 else .13, .3)
        if b in (0, 4): taruh(cr, t0, .2)
        if b % 4 == 3:
            for k in range(4): taruh(sn, t0 + (3 + k / 4) * q, .2 + .06 * k)
    s = np.stack([L, Rr], 1); s[:len(s) - n] += s[n:]; s = s[:n]; s = np.tanh(s * 1.3); s = s / np.max(np.abs(s)) * .8; return np.tile(s, (int(np.ceil(durasi * SR / n)), 1))[:int(durasi * SR)].astype(np.float32)

def musik_sinema(durasi, bpm=88, seed=5, hentak=(), fase=None):
    """Musik pertarungan gelap: dengung rendah, tambur besar, gesek pendek berulang, bilah dan gong berlaras pelog.
    hentak = detik pukulan besar (otomatis dari puncak tiap duel). fase = [[detik, kuat 0..1], ...]: seberapa ramai musiknya."""
    q = 60 / bpm / 4; N = int(durasi * SR); L = np.zeros(N + 6 * SR); Rr = L.copy(); R = np.random.default_rng(seed); fase = fase or [[0, .3], [4, .9]]; ft, fk = [float(a) for a, _ in fase], [float(b) for _, b in fase]; kuat = lambda t: float(np.interp(t, ft, fk))
    def taruh(x, t, g, pan=0.): i = int(max(0, t) * SR); m = min(len(x), len(L) - i); L[i:i + m] += x[:m] * g * (1 - pan); Rr[i:i + m] += x[:m] * g * (1 + pan)
    gergaji = lambda f, t: 2 * ((f * t) % 1) - 1
    def gesek(f): t = T(.34); return _norm(_filt(sum(gergaji(f * d, t + p) for d, p in ((1, 0), (1.005, .3), (.995, .7))), 60, 1700) * np.minimum(t / .006, 1) * np.exp(-t / .085), 1)
    def tambur(f, d=1.1): t = T(d); return _norm(np.sin(_nada(f * (1 + .9 * np.exp(-t / .022)))) * np.exp(-t / (.30 * 62 / f + .05)) + .45 * _filt(_n(d, int(f)), 60, 900) * np.exp(-t / .03) + .10 * _filt(_n(d, int(f) + 1), 1500, 6000) * np.exp(-t / .008), 1)
    def saron(f): t = T(2.2); return _norm(sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / k) for r, a, k in ((1, 1, .75), (1.004, .6, .7), (2.76, .35, .28), (5.4, .16, .10))) * np.minimum(t / .002, 1), 1)
    def terompet(f): t = T(2.0); x = sum(gergaji(f * r * d, t) for r in (1, 1.5, 2) for d in (1, 1.007)); return _norm(np.tanh(.7 * (_filt(x, 40, 380) + _filt(x, 380, 1600) * np.exp(-t / .22) * .8)) * np.minimum(t / .02, 1) * np.exp(-np.maximum(t - .15, 0) / .5), 1)
    gg = np.interp(np.arange(0, 2.6 * SR, .72), np.arange(int(2.6 * SR)), gong()[:int(2.6 * SR)]); t = T(durasi + 1); dg = _filt(gergaji(36.7, t) + .8 * gergaji(36.93, t) + .8 * gergaji(55.0, t) + .5 * gergaji(73.6, t), 24, 190) * (.75 + .25 * np.sin(2 * np.pi * t / 7.3)); dg = dg / np.std(dg) * .10; kk = np.interp(t, ft, fk); L[:len(dg)] += dg * (.55 + .45 * kk); Rr[:len(dg)] += np.roll(dg, 900) * (.55 + .45 * kk)
    pola = [73.4, 73.4, 146.8, 73.4, 155.6, 73.4, 110.0, 73.4, 73.4, 146.8, 73.4, 116.5, 73.4, 155.6, 110.0, 87.3]; gs = {f: gesek(f) for f in set(pola)}; tb, tk, tc = tambur(56), tambur(84, .6), tambur(132, .35); balungan = [587.3, 0, 622.3, 440.0, 0, 466.2, 349.2, 0, 587.3, 698.5, 0, 622.3, 440.0, 0, 349.2, 293.7]; sr = {f: saron(f) for f in set(balungan) if f}
    for i in range(int(durasi / q)):
        t0 = i * q; k = kuat(t0); p = i % 16; br = i // 16; h = R.uniform(.85, 1.1)
        if k > .5 and i % 2 == 0: taruh(gs[pola[(i // 2 + 8 * (br % 2)) % 16]], t0, .15 * h * (k - .3) * (1.25 if p in (0, 6, 12) else .8), -.25)
        if k > .8 and i % 2: taruh(gs[73.4], t0, .055 * h, .3)
        if k > .3 and p in ((0, 10) if k < .7 else (0, 6, 10) if br % 2 else (0, 3, 8, 11)): taruh(tb, t0, .55 * k * h)
        if k > .6 and p in (4, 7, 12, 14, 15): taruh(tk, t0, .22 * k * h * (.6 if p in (7, 14) else 1), -.3 if p % 2 else .25)
        if k > .75 and p in (2, 5, 9, 13): taruh(tc, t0, .10 * h, .35)
        if i % 4 == 0 and balungan[(i // 4) % 16]: taruh(sr[balungan[(i // 4) % 16]], t0, .075 + .03 * (1 - k), .2 * (-1) ** (i // 4))
        if i % 64 == 0: taruh(gg, t0, .30)
    tp = terompet(36.7)
    for h in hentak: taruh(tp, h, .34); taruh(tb, h, .5)
    s = _gaung(np.stack([L, Rr], 1), .16)[:N]; s = np.tanh(s * 1.15); return (s / np.max(np.abs(s)) * .8).astype(np.float32)

def _gaung(x, k, luruh=.42, benih=90):
    """Gema ruang besar: derau meluruh, beda kiri dan kanan. x (n, 2) atau (n,)."""
    x = x if x.ndim == 2 else np.stack([x, x], 1); d = luruh * 4.5; t = T(d); n = len(x) + len(t); m = 1 << int(np.ceil(np.log2(n))); y = np.zeros((n, 2))
    for c in (0, 1): i = _filt(_n(d, benih + c), 170, 5200) * np.exp(-t / luruh); i[:int(.016 * SR)] = 0; i /= np.sqrt(np.sum(i ** 2)); y[:, c] = np.fft.irfft(np.fft.rfft(x[:, c], m) * np.fft.rfft(i, m), m)[:n]
    y *= k; y[:len(x)] += x; return y

def _rata(x, w):
    """Rata-rata bergeser selebar w lewat jumlah berjalan (sama dengan np.convolve(x, ones(w) / w, "same"), tapi cepat)."""
    c = np.cumsum(np.concatenate([[0], np.pad(np.asarray(x, np.float64), (w - 1 - (w - 1) // 2, (w - 1) // 2))])); return (c[w:] - c[:-w]) / w

def campur(vo, acara, durasi, musik_db=-19, sfx_db=-9, lagu=None, ruang=0, mantap=0, gelegar=0):
    """vo mono, acara [(t, nama, gain)]. Musik otomatis mengecil saat ada suara. Bawaan kering tanpa gema; ruang > 0 (kunci "ruang" pada episode): efek diberi gema dan sedikit mengalah pada suara."""
    N = int(durasi * SR); v = np.zeros(N, np.float32); m = min(N, len(vo)); v[:m] = vo[:m]; g = lambda d: 10 ** (d / 20)
    e = _rata(_rata(np.abs(v), int(.12 * SR)), int(.25 * SR)); duck = 1 - .5 * np.clip(e / .03, 0, 1)
    mus = lagu if lagu is not None else musik(durasi); mus = mus[:N] * g(musik_db + 6) * duck[:len(mus), None]; f = int(.8 * SR); mus[-f:] *= np.linspace(1, 0, f)[:, None]
    if mantap:  # musik menyingkir tepat sebelum hantaman lalu kembali pelan, supaya pukulan punya ruang
        tk = np.ones(N, np.float32); BERAT = dict(gelegar=1.15, hantam_berat=1, dentam=1, ledak=1, guntur=.8, hantam=.8, hantam_ringan=.5, tonjok=.5, kilatan=.5, batu=.4, gemuruh=.4)
        for t, nm, gg in acara:
            if nm in BERAT:
                a = min(.85, BERAT[nm] * .8 * min(1.1, gg) * mantap); i = int(max(0, t - .05) * SR); u = np.arange(min(int(.75 * SR), max(0, N - i))) / SR; tk[i:i + len(u)] = np.minimum(tk[i:i + len(u)], 1 - a * np.clip(u / .04, 0, 1) * np.exp(-np.maximum(0, u - .14) / .17))
        mus = mus * tk[:len(mus), None]
    s = np.zeros((N, 2), np.float32); s[:len(mus)] += mus; s += v[:, None]
    pisah = ruang or gelegar; fx = np.zeros((N, 2)) if pisah else s
    pk = np.zeros(N); PUKUL = re.compile(r'hantam|gelegar|tonjok|tanah_retak|ai_(renyah|pukul|boom|dahsyat|puing|sayat|palu_hantam|tendang|uppercut|tangkis_lengan|bilah_cakar|tebas_kilat|dentam|mendarat_kuat|hantam_pamungkas|roh_\w+_serang)')
    for t, nm, gg in acara:
        if nm not in SFX: raise SystemExit(f"SFX tidak dikenal: {nm}. Pilihan: {', '.join(SFX)}")
        x = SFX[nm](); i = int(max(0, t) * SR); n = min(len(x), N - i)
        if nm.startswith("ai_suasana_"):  # suasana kota berhenti saat suasana berikutnya mulai
            n = min(N - i, int((min([q[0] for q in acara if q[1].startswith("ai_suasana_") and q[0] > t + .01] or [durasi]) - t) * SR)); sl = min(int(1.2 * SR), len(x) // 4); w = np.linspace(0, 1, sl)
            while len(x) < n: x0 = SFX[nm](); x = np.concatenate([x[:-sl], x[-sl:] * np.sqrt(1 - w) + x0[:sl] * np.sqrt(w), x0[sl:]])  # suasana pendek disambung halus sampai suasana berikutnya
            h = min(int(.35 * SR), n // 3); x = x[:n].copy(); x[:h] *= np.linspace(0, 1, h); x[-h:] *= np.linspace(1, 0, h)
        if n > 0 and gelegar and PUKUL.search(nm): pk[i:i + n] += x[:n] * g(sfx_db) * gg
        elif n > 0: fx[i:i + n] += (x[:n] * g(sfx_db) * gg)[:, None]
    if gelegar and np.abs(pk).max() > 1e-3:  # jalur pukulan sendiri: nada rendah diberi harmonik supaya terdengar di speaker HP, bagian tajam diangkat, bunyi lain menyingkir
        keras = [(t, gg) for t, nm, gg in acara if re.search(r'hantam_berat|gelegar$|ai_(boom|dahsyat|dentam|hantam_pamungkas)', nm)]; sing = np.ones(N)
        for t, gg in keras:
            u = np.arange(N)[int(max(0, t - .16) * SR):int((t + .7) * SR)]; r = u / SR - t; k = 1 - .82 * gelegar * np.where(r < 0, np.clip((r + .16) / .06, 0, 1), np.exp(-np.maximum(0, r - .16) / .2)); sing[u] = np.minimum(sing[u], k)
        fx *= sing[:, None]
        if fx is not s: s *= (.35 + .65 * sing)[:, None]
        bawah = _filt(pk, 28, 170); a0 = np.abs(bawah).max() + 1e-9; harm = _filt(np.tanh(bawah / a0 * 7) * a0, 110, 700); tajam = _filt(pk, 1500, 15000); dasar = _filt(pk, 5, 52)
        pk = pk + gelegar * (.95 * harm + 1.7 * tajam - .38 * dasar); q = np.percentile(np.abs(pk[np.abs(pk) > 1e-4]), 99.7) * 1.15; pk = np.tanh(pk / q) * q
        fx += pk[:, None] * 1.25
    s = (s + (_gaung(fx, ruang)[:N] if ruang else fx) * (.62 + .38 * duck[:, None])).astype(np.float32) if pisah else s
    return s * .4 if mantap else s  # sisakan ruang puncak; akhir() yang menaikkan

def akhir(berkas, target=-14):
    """Penguatan tetap + pembatas puncak. Berbeda dari loudnorm sekali jalan, tidak menekan pukulan keras dan tidak menaikkan bagian sunyi."""
    import re, subprocess
    ukur = lambda f: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(berkas), "-af", f + "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
    batas = lambda g: f"volume={g:.2f}dB,aresample=176400,alimiter=limit=0.82:attack=1.5:release=60:level=0:latency=1,aresample=44100"
    g = target - ukur("")
    for _ in range(3): g += target - ukur(batas(g) + ",")
    return batas(g)
