#!/usr/bin/env python3
"""Dari episode.json (naskah + adegan) sampai MP4.
  python3 buat.py episode.json --out folder [--rekaman suara.m4a] [--cek]   # --cek: hanya suara + lembar frame, tanpa render penuh
"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import suara, bunyi
import numpy as np
A = argparse.ArgumentParser(); A.add_argument("episode"); A.add_argument("--out", default="hasil"); A.add_argument("--rekaman"); A.add_argument("--cek", action="store_true"); A.add_argument("--workers"); A.add_argument("--draft", action="store_true"); a = A.parse_args()
ep = json.loads(Path(a.episode).read_text()); O = Path(a.out); O.mkdir(parents=True, exist_ok=True); RND = str(Path(__file__).parent / "render.mjs"); nm = ep.get("nama", "episode"); SN = ep.get("gaya") == "sinema"
if SN: import sinema
nas = ep.get("naskah", []); vo = ep.get("vo", {})

# 1. suara + waktu kata (di-cache: hanya dibuat ulang bila naskah/suara berubah)
kunci = json.dumps([nas, vo, a.rekaman and [str(Path(a.rekaman).resolve()), Path(a.rekaman).stat().st_mtime]], sort_keys=True); C = O / "waktu.json"; wv = O / f"{nm}_vo.wav"
if nas and C.exists() and wv.exists() and json.loads(C.read_text())["kunci"] == kunci: w = json.loads(C.read_text()); x = suara.baca(wv)
elif nas:
    mulai = ep.get("jedaAwal", 0.15)
    if a.rekaman: x = np.concatenate([np.zeros(int(mulai * suara.SR), np.float32), suara.rapikan(suara.baca(a.rekaman))]); batas = None
    else:
        sv = vo.get("suara", "klon"); tp_def = 1.0 if str(sv).lower().startswith(("klon", "kv", "asli")) else 1.12
        x, batas = suara.tts(nas, sv, vo.get("tempo", tp_def), vo.get("langkah", 16)); s0 = int(mulai * suara.SR); x = np.concatenate([np.zeros(s0, np.float32), x]); batas = [(p + mulai, q + mulai) for p, q in batas]
    kata, mirip, dengar = suara.sejajarkan(nas, x, batas); suara.tulis(wv, x)
    baris = []
    for i, b in enumerate(nas):
        k = [q for q in kata if q["baris"] == i]; baris.append({"id": b["id"], "t0": batas[i][0] if batas else k[0]["t0"], "t1": batas[i][1] if batas else k[-1]["t1"]})
    w = {"kunci": kunci, "kata": kata, "baris": baris, "mirip": mirip, "terdengar": dengar}; C.write_text(json.dumps(w, indent=1, ensure_ascii=False))
else: x = np.zeros(0, np.float32); w = {"kata": [], "baris": [], "mirip": 1, "terdengar": ""}
if w["mirip"] < .85: print(f"PERINGATAN: ucapan hanya {w['mirip']:.0%} cocok dengan naskah. Terdengar: {w['terdengar']}\nPerbaiki ejaan lewat field 'ucapan' pada baris itu, atau cek rekamannya.")
if SN and nas: x = sinema.renggang(ep, w, x, suara.SR); wv = O / f"{nm}_vo_jeda.wav"; suara.tulis(wv, x)
sub = suara.potong_subtitle(w["kata"]); B = {b["id"]: b for b in w["baris"]}

# 2. jangkar waktu: angka | "@id" (awal baris) | "@id.akhir" | "@id:kata" | semuanya boleh + - detik
def T(v, basis=0.0):
    if isinstance(v, (int, float)): return v + basis
    m = re.fullmatch(r"@(\w+)(\.akhir|:[^+\-\s]+)?((?:\s*[+-]\s*[\d.]+)*)", v.strip())
    if not m or m[1] not in B: raise SystemExit(f"Jangkar waktu salah: {v!r}. Id baris yang ada: {', '.join(B)}")
    b = B[m[1]]; t = b["t1"] if m[2] == ".akhir" else b["t0"]
    if m[2] and m[2][0] == ":":
        i = [q["id"] for q in w["baris"]].index(m[1]); k = [q for q in w["kata"] if q["baris"] == i and suara._n(q["kata"]) == suara._n(m[2][1:])]
        if not k: raise SystemExit(f"Kata tidak ada di baris {m[1]}: {v}")
        t = k[0]["t0"]
    return t + sum(float(q.replace(" ", "")) for q in re.findall(r"[+-]\s*[\d.]+", m[3]))
if SN: ep["adegan"] = sinema.kembangkan(ep, w)
akhir = max([b["t1"] for b in w["baris"]] or [0]); ep["durasi"] = round(T(ep["durasi"]) if "durasi" in ep else akhir + 1.2, 2); sfx = []
for i, sh in enumerate(ep["adegan"]):
    t0 = 0 if i == 0 else T(sh["mulai"]); sh["t0"] = round(t0, 3); R = lambda v: round(T(v) - t0, 3) if isinstance(v, str) else v   # angka di dalam adegan = detik sejak adegan mulai
    if SN:
        ep["adegan"][i] = sh = sinema.jangkar(sh, R)
        for s in sh.get("sfx", []): sfx.append((s["t"] + t0, s["n"], s.get("g", 1)))
        continue
    for k in sh["kamera"]: k["t"] = R(k["t"])
    for nk in ("guncang",):
        for g in sh.get(nk, []): g["t"] = R(g["t"])
    for c in sh.get("tokoh", []):
        for k in c["kunci"]:
            k["t"] = R(k["t"]); bd = k.get("benda")
            if bd and "tulisDari" in bd: bd["tulisDari"] = R(bd["tulisDari"])
        if any(q["t"] < p["t"] for p, q in zip(c["kunci"], c["kunci"][1:])): raise SystemExit(f"Kunci {c['id']} di adegan {i+1} tidak urut waktu")
        if "bicara" in c: c["bicara"] = [[R("@" + q), R("@" + q + ".akhir")] if isinstance(q, str) else q for q in c["bicara"]]
    for s in sh.get("sfx", []): sfx.append((T(s["t"]) if isinstance(s["t"], str) else s["t"] + t0, s["n"], s.get("g", 1)))
ts = [s["t0"] for s in ep["adegan"]]
if ts != sorted(ts): raise SystemExit("Adegan tidak urut waktu")
for i, sh in enumerate(ep["adegan"]):   # bidikan drone direkam sampai lewat ekor pudarnya
    if "drone" in sh: sh["drone"]["dur"] = round((ep["adegan"][i + 1]["t0"] + .1 + ep.get("lebur", .34) if i + 1 < len(ep["adegan"]) else ep["durasi"]) - sh["t0"] + 2 / 24, 3); sh.setdefault("kamera", [{"t": 0, "x": 0, "y": 1.5, "lebar": 4}])
hentak = []
if SN: oto, hentak = sinema.bunyi(ep); sfx += oto
ep["subtitle"] = sub; J = O / f"{nm}_siap.json"; J.write_text(json.dumps(ep, indent=1, ensure_ascii=False))

# 3. audio + subtitle
mk = dict(ep.get("musik", {})); mk.update({"fase": [[T(q), k] for q, k in mk["fase"]]} if "fase" in mk else {}); gm = mk.pop("gaya", "sinema" if SN else ""); mus = bunyi.musik_sinema(ep["durasi"], hentak=hentak, **mk) if gm == "sinema" else (bunyi.musik_aksi if gm == "aksi" else bunyi.musik)(ep["durasi"], **mk); mix = bunyi.campur(x, sfx, ep["durasi"], ep.get("musikDb", -19), ep.get("sfxDb", -9), mus, ruang=ep.get("ruang", 0), mantap=ep.get("mantap", 0), gelegar=ep.get("gelegar", 0)); raw, au = O / "_mix.wav", O / f"{nm}_audio.wav"; suara.tulis(raw, mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", bunyi.akhir(raw) if ep.get("mantap") else "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "44100", str(au)], check=True); raw.unlink(); (O / f"{nm}.srt").write_text(suara.srt(sub))
print(f"durasi {ep['durasi']}s | naskah cocok {w['mirip']:.0%} | " + "  ".join(f"{b['id']}@{b['t0']:.2f}" for b in w["baris"]))

# 4. gambar
# bidikan drone: tokoh 3D di dunia jelajah, direkam per bingkai (lihat references/drone.md), lalu jadi latar film adegannya
kecil = a.cek or a.draft; tcek = [round(ep["durasi"] * (i + .5) / n, 2) for n in [int(ep.get("jumlahCek", 12))] for i in range(n)]
if any("drone" in q for q in ep["adegan"]):
    for q in ep["adegan"][1:]: tcek = [round(q["t0"] + ep.get("lebur", 0) + .06, 2) if q["t0"] - .05 <= t < q["t0"] + ep.get("lebur", 0) + .05 else t for t in tcek]   # saat pudar silang butuh ekor adegan lama yang tidak digambar di mode cek
    subprocess.run(["node", str(Path(__file__).parent / "drone.mjs"), str(J), "--ukuran", "540x960" if kecil else "1080x1920", "--pekerja", str(a.workers or 3), *(["--detik", ",".join(map(str, tcek))] if a.cek else [])], check=True); ep = json.loads(J.read_text())
# 3. latar dunia dan film peta dipanggang sekali, lalu disimpan di tembolok (dunia sekitar 1-2 menit per tempat)
if SN:
    TB = Path(os.environ.get("KARTUN_TEMBOLOK") or Path.home() / ".cache/kartun-kisah/dunia"); LT = [str(q.get("latar", "")) for q in ep["adegan"]]; DN = Path(__file__).parent / "dunia.mjs"
    kurang = sorted({m[1] for q in LT if (m := re.match(r"dunia:([\w@]+)", q)) and not (TB / m[1] / "sidik").exists()})
    if kurang: print("memanggang latar:", ", ".join(kurang), flush=True); subprocess.run(["node", str(DN), "--pelat", ",".join(kurang)], check=True)
    for n, k in sorted({(m[1], int(m[2])) for q in LT if (m := re.match(r"film:(\w+)/(\d+)", q)) and not m[1].startswith("dr_")}):
        h = [i for i in range(k) if not (TB / "film" / n / f"{i}.webp").exists()]
        if h: print(f"merender film peta {n}: {len(h)} frame", flush=True)
        while h:
            j = next((i for i in range(1, len(h)) if h[i] != h[0] + i), len(h)); subprocess.run(["node", str(DN), "--film", f"{n},{h[0]},{h[0] + j}", "--ukuran", "1080x1920"], check=True, stdout=subprocess.DEVNULL); h = h[j:]

if a.cek:
    n = len(tcek); t = tcek; d = O / "cek"; subprocess.run(["rm", "-rf", str(d)]); e2 = O / "_c.json"; e2.write_text(J.read_text())
    subprocess.run(["node", RND, str(e2), "--still", ",".join(map(str, t)), "--out", str(d), "--draft"], check=True); e2.unlink()
    fs = sorted(d.glob("f_*.png"), key=lambda p: float(p.stem[2:])); fl = "".join(f"[{i}]scale=320:-1[a{i}];" for i in range(n)); lay = "|".join(f"{(i%6)*320}_{(i//6)*569}" for i in range(n))
    subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", str(f)] for f in fs], []), "-filter_complex", fl + "".join(f"[a{i}]" for i in range(n)) + f"xstack=inputs={n}:layout={lay}", str(O / "lembar_cek.png")], check=True); print("lembar cek ->", O / "lembar_cek.png")
else:
    subprocess.run(["node", RND, str(J), "--out", str(O / f"{nm}.mp4"), "--clean", str(O / f"{nm}_tanpa_subtitle.mp4"), "--audio", str(au), *(["--workers", a.workers] if a.workers else []), *(["--draft"] if a.draft else [])], check=True)
