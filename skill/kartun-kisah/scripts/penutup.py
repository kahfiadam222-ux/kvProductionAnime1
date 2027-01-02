"""Tambahkan tanda air akun dan kartu penutup "Bersambung" ke video jadi.
  python3 penutup.py video.mp4 hasil.mp4 --font Montserrat.ttf --part 3 [--akun @kv1media] [--mulai 71.6] [--lama 4.6]
--mulai: detik bingkai terakhir cerita. Sesudahnya bingkai itu diburamkan dan digelapkan di belakang tulisan."""
import argparse, json, subprocess, tempfile
from pathlib import Path
A = argparse.ArgumentParser(); A.add_argument("masuk"); A.add_argument("keluar"); A.add_argument("--font", required=True); A.add_argument("--part", type=int, required=True); A.add_argument("--fps", type=int, default=24); A.add_argument("--pesan", default="", help="kalimat kecil di akhir cerita"); A.add_argument("--pesan-mulai", type=float, default=0, dest="pm"); A.add_argument("--akun", default="@kv1media"); A.add_argument("--mulai", type=float); A.add_argument("--lama", type=float, default=4.6); A.add_argument("--ajakan", default="Follow untuk cerita"); a = A.parse_args()
P = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "format=duration:stream=height", "-of", "json", a.masuk], capture_output=True, text=True, check=True).stdout); dur = float(P["format"]["duration"]); dy = (P["streams"][0]["height"] - 1920) // 2; m = min(a.mulai or dur - .1, dur - .06); L = a.lama
O = "0xFFB870"
def tulis(teks, ukuran, warna, y, t):   # muncul bergantian, naik sedikit
    k = f"clip((t-{t})/.35,0,1)"; return f"drawtext=fontfile='{a.font}':text='{teks}':fontsize={ukuran}:fontcolor={warna}:x=(w-tw)/2:y='{y}+24*(1-{k})':alpha='{k}'"
air = f"drawtext=fontfile='{a.font}':text='{a.akun}':fontsize=30:fontcolor=white@.5:x=(w-tw)/2:y=h*.70"
if a.pesan:   # satu kalimat kecil, muncul pelan sebelum kartu penutup; ":" dan "'" dihindari
    pm = a.pm or m - 3; b = a.pesan.split("|")
    for i, q in enumerate(b): air += f",drawtext=fontfile='{a.font}':text='{q}':expansion=none:fontsize=38:fontcolor=white:shadowcolor=black@.7:shadowx=2:shadowy=2:x=(w-tw)/2:y=h*.77+{i * 52}:alpha='clip((t-{pm})/.5,0,1)'"
kartu = ",".join([tulis("BERSAMBUNG", 40, O, 740 + dy, .25), tulis(a.akun, 104, "white", 845 + dy, .40), f"drawbox=x=(iw-280)/2:y={982 + dy}:w=280:h=5:color={O}:t=fill:enable='gte(t,.6)'", tulis(a.ajakan, 56, "white", 1052 + dy, .70), tulis(f"Part {a.part}", 84, O, 1125 + dy, .85)])
with tempfile.TemporaryDirectory() as d:
    g = str(Path(d) / "akhir.png"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{m:.3f}", "-i", a.masuk, "-frames:v", "1", g], check=True)
    f = (f"[0:v]trim=0:{m:.3f},setpts=PTS-STARTPTS,{air},fps={a.fps},format=yuv420p,setsar=1[a];[1:v]fps={a.fps},format=yuv420p,setsar=1,split[j][b0];[b0]gblur=sigma=22,eq=brightness=-.16:saturation=.85,{kartu}[b];"
         f"[j][b]xfade=transition=fade:duration=0.5:offset=0,trim=0:{L},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[k];[a][k]concat=n=2:v=1[v];[0:a]apad,atrim=0:{m + L:.3f},afade=t=out:st={m + L - 1.6:.3f}:d=1.6[s]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.masuk, "-loop", "1", "-framerate", str(a.fps), "-t", str(L + 1), "-i", g, "-filter_complex", f, "-map", "[v]", "-map", "[s]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.keluar], check=True)
print(a.keluar, f"{m + L:.2f} dtk")
