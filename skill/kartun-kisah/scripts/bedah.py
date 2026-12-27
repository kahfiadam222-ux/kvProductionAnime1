#!/usr/bin/env python3
"""Bedah gaya sebuah reel: unduh, ukur, transkrip, lembar kontak.
  python3 bedah.py <link reel | berkas video> --out folder
"""
import argparse, json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import suara
import numpy as np
A = argparse.ArgumentParser(); A.add_argument("sumber"); A.add_argument("--out", default="bedah"); A.add_argument("--model", default="small"); a = A.parse_args(); O = Path(a.out); O.mkdir(parents=True, exist_ok=True)
sh = lambda *c: subprocess.run(list(map(str, c)), capture_output=True, text=True)
info = {}
if re.match(r"https?://", a.sumber):
    r = sh("yt-dlp", "--no-playlist", "-o", O / "sumber.%(ext)s", "--merge-output-format", "mp4", "--write-info-json", "--", a.sumber); v = next((p for p in O.glob("sumber.*") if p.suffix in (".mp4", ".mkv", ".webm")), None)
    if not v: raise SystemExit("Reel tidak bisa diunduh (mungkin privat atau dibatasi). Minta pengguna mengirim berkas videonya.\n" + r.stderr[-600:])
    j = next(O.glob("*.info.json"), None); info = json.loads(j.read_text()) if j else {}
else: v = Path(a.sumber)
p = json.loads(sh("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v).stdout); D = float(p["format"]["duration"]); V = next(s for s in p["streams"] if s["codec_type"] == "video"); ada = any(s["codec_type"] == "audio" for s in p["streams"])
# salinan kecil sekali saja; semua pengukuran memakai ini supaya cepat
k = O / "_kecil.mp4"; sh("ffmpeg", "-y", "-i", v, "-an", "-vf", "scale=360:-2", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "20", k)
cuts = [round(float(x), 2) for x in re.findall(r"pts_time:([\d.]+)", sh("ffmpeg", "-i", k, "-vf", "scale=240:-2,select='gt(scene,0.2)',showinfo", "-f", "null", "-").stderr)]
# gerak kamera: beda antarbingkai, untuk menemukan 'whip pan' yang bukan potongan
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(k), "-vf", "fps=10,scale=36:64,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout; g = np.frombuffer(raw, np.uint8).reshape(-1, 64, 36).astype(float); m = np.abs(np.diff(g, axis=0)).mean((1, 2)); th = m.mean() + 2 * m.std(); cambuk = [round((i + 1) / 10, 1) for i in range(1, len(m) - 1) if m[i] > th and m[i] >= m[i - 1] and m[i] >= m[i + 1]]
c = subprocess.run(["ffmpeg", "-v", "error", "-i", str(k), "-vf", "fps=1,scale=48:-2,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout; px = (np.frombuffer(c[:len(c) // 3 * 3], np.uint8).reshape(-1, 3) // 32); u, n = np.unique(px, axis=0, return_counts=True); pal = ["#%02x%02x%02x" % tuple(int(q) * 32 + 16 for q in u[i]) for i in np.argsort(-n)[:10]]
n = 24; sh("ffmpeg", "-y", "-i", k, "-vf", f"fps={n}/{D},scale=300:-2,tile=8x3", "-frames:v", "1", O / "lembar.png")
for i in range(6): sh("ffmpeg", "-y", "-ss", D * (i + .5) / 6, "-i", v, "-frames:v", "1", O / f"kunci_{i+1}.png")
kata = suara.whisper(suara.baca(v), a.model) if ada else []; wps = len(kata) / D
kal, cur = [], []
for w in kata:
    cur.append(w)
    if re.search(r"[.!?]$", w[0]): kal.append(cur); cur = []
if cur: kal.append(cur)
H = {"sumber": a.sumber, "pembuat": info.get("uploader"), "caption": info.get("description"), "durasi": round(D, 2), "ukuran": f"{V['width']}x{V['height']}", "fps": V["r_frame_rate"], "potongan_detik": cuts, "gerak_cepat_detik": cambuk, "rata_adegan_detik": round(D / (len(cuts) + 1), 1), "kata_per_detik": round(wps, 2), "warna_dominan": pal, "transkrip_otomatis": [{"t": round(k[0][1], 2), "teks": " ".join(w[0] for w in k)} for k in kal]}; (O / "_kecil.mp4").unlink(missing_ok=True)
(O / "bedah.json").write_text(json.dumps(H, indent=1, ensure_ascii=False)); print(json.dumps(H, indent=1, ensure_ascii=False)); print("Lihat gambar:", O / "lembar.png", "dan kunci_1..6.png")
