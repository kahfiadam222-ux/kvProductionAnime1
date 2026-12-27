#!/usr/bin/env python3
"""Ekspor efek unsur saja (tanpa tokoh dan latar) untuk ditumpuk di CapCut atau editor lain.
  python3 efek.py <folder> [nama ...] [--hijau] [--ukuran 1080]
Latar hitam: pakai mode campur "Layar" (Screen), cocok untuk api, petir, cahaya, lava, air, angin.
--hijau    : latar hijau untuk chroma key, cocok untuk yang gelap atau padat: gelap, tanah, alam, cermin, racun.
Tanpa nama = semua. Hasil: persegi, 24 fps, tanpa suara; serangan bergerak dari tangan penyerang."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from sinema import DUEL
di = Path(__file__).parent; KL = di.parent / "aset" / "unsur"
A = argparse.ArgumentParser(); A.add_argument("folder"); A.add_argument("nama", nargs="*"); A.add_argument("--hijau", action="store_true"); A.add_argument("--ukuran", type=int, default=1080); a = A.parse_args()
BENDA = {n: d["benda"] for n, d in DUEL.items()}; ada = sorted(p.stem for p in KL.glob("*.json"))
for d in DUEL.values():
    for k, b in d["solo"]:
        if k: BENDA[k] = b
nama = a.nama or ada; O = Path(a.folder); O.mkdir(parents=True, exist_ok=True)
for n in nama:
    if n not in ada: raise SystemExit(f"Efek tidak dikenal: {n}. Pilihan: {', '.join(ada)}")
# semua efek dirender dalam satu video, lalu dipotong per efek
def lama(n): return json.loads((KL / f"{n}.json").read_text())["frame"] / 24
t, adegan, potong = 0, [], []
for n in nama:
    d = lama(n); adegan.append({"t0": round(t, 4), "latar": "hampa", "polos": "#00ff00" if a.hijau else "#000000", "udara": "bersih", "tokoh": [], "klip": {"nama": n, "t": 0}, "benda": BENDA.get(n, []), "kilas": 0, "kamera": [{"t": 0, "x": 0, "y": 1.52, "lebar": 3.3}]}); potong.append((n, t, d)); t += d
with tempfile.TemporaryDirectory() as T:
    ep = Path(T) / "e.json"; ep.write_text(json.dumps({"gaya": "sinema", "lebar": a.ukuran, "tinggi": a.ukuran, "fps": 24, "durasi": t, "tanpaSubtitle": True, "adegan": adegan})); v = Path(T) / "semua.mp4"
    subprocess.run(["node", str(di / "render.mjs"), str(ep), "--out", str(v)], check=True)
    akhiran = "_hijau" if a.hijau else ""
    for n, m, d in potong: subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{m:.4f}", "-i", str(v), "-t", f"{d:.4f}", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(O / f"{n}{akhiran}.mp4")], check=True)
print(f"{len(nama)} efek -> {O}")
