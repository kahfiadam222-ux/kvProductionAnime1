"""Gaya sinema: makro duel, jangkar waktu di mana saja, dan bunyi otomatis tiap unsur. Dipakai oleh buat.py bila "gaya": "sinema"."""
import re
from pathlib import Path
B = lambda j, **k: {"jenis": j, **k}
# duel -> tokoh bawaan, latar, dan dua serangan pembuka (klip satu unsur + bendanya)
DUEL = {
    "api_air":      dict(kiri="bara", kanan="tirta", latar="gerbang", udara="bara", solo=[("api", []), ("air", [])], benda=[]),
    "petir_angin":  dict(kiri="guntur", kanan="bayu", latar="badai", udara="hujan", solo=[("petir", [B("kilat")]), ("angin", [])], benda=[B("kilat")]),
    "tanah_es":     dict(kiri="wira", kanan="salju", latar="puncak", udara="salju", solo=[("tanah", [B("batu", pecah=99)]), ("es", [B("kristal", pecah=99)])], benda=[B("batu"), B("kristal")], rendah=1, depan=.22),
    "cahaya_gelap": dict(kiri="surya", kanan="malam", latar="gerhana", udara="abu", solo=[("cahaya", [B("sinar", sampai=1.4)]), ("gelap", [])], benda=[B("sinar")], impak=.85),
    "alam_magma":   dict(kiri="rimba", kanan="kawah", latar="rimba", udara="bara", solo=[("alam", [B("akar", bakar=False)]), ("magma", [])], benda=[B("akar")]),
    "cermin_racun": dict(kiri="mira", kanan="upas", latar="balairung", udara="spora", solo=[(None, [B("panel"), B("cermin", pecah=99)]), ("racun", [])], benda=[B("cermin")]),
    "kuat_lentur":  dict(kiri="baja", kanan="liuk", latar="gelanggang", udara="debu", solo=[("kuat", [B("pukulan")]), ("lentur", [B("pita")])], benda=[B("pita"), B("pukulan")]),
}
# bunyi per klip: (detik dari awal klip, nama, keras)
BUNYI = {
    "api": [(-.04, "bilah", .5), (0, "api", .9), (.03, "wus", .6), (.32, "api", .7)], "air": [(-.02, "wus", .6), (.02, "air", .9), (.32, "air", .8)],
    "petir": [(.07, "guntur", .85), (.12, "setrum", .7), (.55, "setrum", .5)], "angin": [(-.02, "angin", .9), (.06, "bilah", .4), (.32, "angin", .8)],
    "tanah": [(.08, "dentam", .8), (.13, "batu", 1), (.45, "batu", .5)], "es": [(.08, "dentam", .5), (.12, "beku", .9)],
    "cahaya": [(-.25, "tarik", .35), (.12, "suci", .8), (.42, "ledak", .5)], "gelap": [(-.02, "hampa", .9), (.05, "bilah", .5), (.3, "hampa", .6)],
    "alam": [(.06, "akar", .9), (.2, "akar", .6)], "magma": [(0, "lava", .9), (.03, "api", .6), (.17, "dentam", .7)], "cermin": [(-.3, "beku", .5), (.0, "ting", .4)],
    "racun": [(.0, "wus", .5), (.04, "gelembung", .8), (.18, "desis", .6)], "kuat": [(.0, "wus", .7), (.10, "tonjok", .9), (.50, "tonjok", .8)], "lentur": [(.0, "lentur", .9), (.32, "lentur", .7)],
    "api_air": [(-.03, "bilah", .5), (0, "api", .8), (.02, "air", .7), (.17, "dentam", .9), (.20, "desis", .8), (.31, "wus", .6), (.44, "ledak", .8), (.46, "desis", 1), (.7, "air", .5)],
    "petir_angin": [(0, "angin", .8), (.08, "guntur", 1), (.14, "setrum", .7), (.34, "angin", .9), (.62, "setrum", .5), (.9, "angin", .8), (1.15, "guntur", .4)],
    "tanah_es": [(.09, "dentam", .8), (.12, "batu", .9), (.13, "beku", .7), (.46, "ledak", 1), (.47, "kaca", .8), (.52, "batu", .9), (1.0, "batu", .4)],
    "cahaya_gelap": [(-.02, "hampa", .8), (.11, "suci", .7), (.32, "hampa", .6), (.75, "tarik", .7), (1.30, "ledak", 1), (1.30, "suci", .5)],
    "alam_magma": [(.0, "lava", .8), (.06, "akar", .7), (.17, "dentam", .9), (.2, "lava", .8), (.48, "api", 1), (.95, "api", .8)],
    "cermin_racun": [(.0, "wus", .5), (.04, "gelembung", .7), (.16, "desis", .7), (.31, "wus", .5), (.48, "gelembung", .6), (.61, "kaca", 1), (.62, "dentam", .8), (.7, "desis", .7)],
    "kuat_lentur": [(.03, "wus", .7), (.19, "tonjok", 1), (.21, "lentur", .9), (.47, "wus", .7), (.61, "tonjok", 1), (.63, "lentur", 1)],
    "pusaran": [(.05, "api", .6), (.15, "angin", .7), (.45, "air", .6), (.86, "tarik", .9), (1.0, "angin", .7), (1.86, "ledak", 1), (1.87, "dentam", .9), (1.95, "desis", .6)],
}
PUNCAK = {m[1]: float(m[2]) for m in re.finditer(r"^  (\w+): \{ .*?puncak: ([\d.]+)", (Path(__file__).parent.parent / "engine" / "koreo.js").read_text(), re.M)}
LAMA = {"api_air": 1.95, "petir_angin": 1.85, "tanah_es": 1.85, "cahaya_gelap": 2.30, "alam_magma": 2.0, "cermin_racun": 1.95, "kuat_lentur": 1.85}   # lama adegan benturan; .28 detik pertamanya ancang-ancang

def _titik(L, K, pertama):
    """Tiga titik potong satu duel: serangan kiri, serangan kanan (kata pertama kalimat kedua), benturan."""
    t0 = 0 if pertama else L["t0"] - .10; p = next((K[i + 1]["t0"] for i, q in enumerate(K[:-1]) if q["kata"].strip('"*”')[-1:] in ".!?…"), (L["t0"] + L["t1"]) / 2)
    t1 = max(t0 + .9, p - .10); return t0, t1, max(t1 + .95, L["t1"] - .42)

def renggang(ep, w, x, sr):
    """Geser baris sesudah tiap duel supaya benturannya tampil utuh: hening ditambah atau dikurangi di antara baris, ucapannya tidak disentuh."""
    import numpy as np
    ids = [b["id"] for b in w["baris"]]
    for n, s in enumerate(ep["adegan"]):
        if s.get("baris") not in ids: continue
        i = ids.index(s["baris"])
        if i + 1 >= len(ids): continue
        L, N = w["baris"][i], w["baris"][i + 1]; _, _, t2 = _titik(L, [q for q in w["kata"] if q["baris"] == i], n == 0) if s.get("pembuka", 1) else (0, 0, L["t0"] - .10)
        d = max(t2 + s.get("lama", LAMA[s["duel"]]) + .10, L["t1"] + .30) - N["t0"]; m = int((L["t1"] + N["t0"]) / 2 * sr); k = int(round(abs(d) * sr))
        x = np.concatenate([x[:m], np.zeros(k, x.dtype), x[m:]]) if d > 0 else np.concatenate([x[:m - k // 2], x[m - k // 2 + k:]])
        for q in w["baris"][i + 1:] + [q for q in w["kata"] if q["baris"] > i]: q["t0"] += d; q["t1"] += d
    return x

def _tokoh(i, sisi, kunci=None):
    n = {"id": i, "koreo": sisi, "nyala": [[0, .5], [.25, 1], [2.2, .6]]}
    if sisi == "kanan": n["arah"] = -1
    return n
def _solo(s, D, sisi, tokoh, klip, benda, mulai):
    m = -1 if sisi == "kiri" else 1; r = s.get("rendah", D.get("rendah")); y, w = (1.12, 2.55) if r else (1.36, 2.25)
    a = {"mulai": mulai, "latar": s.get("latar", D["latar"]), "udara": s.get("udara", D["udara"]), "koreo": s["duel"], "solo": 1, "benda": benda, "tokoh": [_tokoh(tokoh, sisi)],
         "kamera": [{"t": 0, "x": m * 1.62, "y": y + .10, "lebar": w * .84, "miring": m * -.035}, {"t": .20, "x": m * 1.56, "y": y + .08, "lebar": w * .80, "miring": m * -.035}, {"t": .42, "x": m * 1.18, "y": y, "lebar": w, "miring": m * .02, "gerak": "cepat"}, {"t": 2.6, "x": m * 1.10, "y": y, "lebar": w * 1.07, "miring": m * .03}]}
    if klip: a["klip"] = {"nama": klip, "t": .22, "depan": D.get("depan", .55)}
    else: a["t0k"] = .34; a["bunyi"] = "cermin"
    return a

def kembangkan(ep, w):
    """Ganti tiap {"duel": ...} dengan tiga adegan yang jatuh tepat pada katanya."""
    out = []; ids = [b["id"] for b in w["baris"]]
    for s in ep["adegan"]:
        if "duel" not in s: out.append(s); continue
        if s["duel"] not in DUEL: raise SystemExit(f"Duel tidak dikenal: {s['duel']}. Pilihan: {', '.join(DUEL)}")
        if s.get("baris") not in ids: raise SystemExit(f"Duel {s['duel']} butuh 'baris' berisi id naskah. Yang ada: {', '.join(ids)}")
        D = DUEL[s["duel"]]; L = w["baris"][ids.index(s["baris"])]; K = [q for q in w["kata"] if q["baris"] == ids.index(s["baris"])]
        t0, t1, t2 = _titik(L, K, not out)
        ki, ka = s.get("kiri", D["kiri"]), s.get("kanan", D["kanan"]); so = D["solo"]
        if s.get("pembuka", 1): out += [_solo(s, D, "kiri", ki, *so[0], t0), _solo(s, D, "kanan", ka, *so[1], t1)]
        else: t2 = t0
        out.append({"mulai": t2, "latar": s.get("latar", D["latar"]), "udara": s.get("udara", D["udara"]), "koreo": s["duel"], "klip": {"nama": s["duel"], "t": .28, "depan": D.get("depan", .55)}, "benda": D["benda"], "tokoh": [_tokoh(ki, "kiri"), _tokoh(ka, "kanan")], "impak": s.get("impak", D.get("impak", 0)), **({"kamera": s["kamera"]} if "kamera" in s else {})})
    return out

def jangkar(v, R):
    """Ubah semua string berjangkar ("@id...") di dalam adegan menjadi detik sejak adegan mulai."""
    if isinstance(v, str): return R(v) if v.startswith("@") else v
    if isinstance(v, list): return [jangkar(q, R) for q in v]
    if isinstance(v, dict): return {k: q if k == "mulai" else jangkar(q, R) for k, q in v.items()}
    return v

def bunyi(ep):
    """Bunyi tiap klip + daftar hentakan untuk musik. Bunyi yang masih akan terdengar setelah adegannya lewat dibiarkan berekor."""
    S, H = [], []
    for i, s in enumerate(ep["adegan"]):
        ak = ep["adegan"][i + 1]["t0"] if i + 1 < len(ep["adegan"]) else ep["durasi"]; k = s.get("klip"); n = s.get("bunyi") or (k and k["nama"]); t = s["t0"] + (k["t"] if k else s.get("t0k", 0))
        if n and n not in BUNYI and "bunyi" in s: raise SystemExit(f"Bunyi klip tidak dikenal: {n}. Pilihan: {', '.join(BUNYI)}")
        for d, nm, g in BUNYI.get(n, []) if n and not s.get("tanpaBunyi") else []:
            q = t + (d - (k or {}).get("mulai", 0) / 24) / (k or {}).get("laju", 1)
            if s["t0"] - .3 <= q < ak - .05: S.append((q, nm, g * (.62 if s.get("solo") else 1)))
        if s.get("koreo") in PUNCAK and k and not s.get("solo"): H.append(round(t + PUNCAK[s["koreo"]] / k.get("laju", 1), 3))
        H += [s["t0"] + q for q in s.get("hentak", [])]
    return S, H
