cd /tmp/claude-0/s/171780634141/scratchpad
kecil(){ ffmpeg -v error -y -i $1 -c:v libx264 -preset veryfast -crf 22 -maxrate 6.5M -bufsize 13M -pix_fmt yuv420p -c:a copy -movflags +faststart ${2%.mp4}.tmp.mp4 && mv ${2%.mp4}.tmp.mp4 $2; }
D=/home/user/video-serial
while pgrep -f "video1_asal_usul_dunia_siap" >/dev/null; do sleep 3; done
kecil v1/o/video1_asal_usul_dunia.mp4 $D/video1_asal_usul_dunia.mp4; echo V1 kecil
while pgrep -f "v2/ep.json" >/dev/null; do sleep 3; done
python3 /home/user/kartun-kisah/scripts/buat.py v3/ep.json --out v3/o --workers 3 > v3/r.log 2>&1 &
kecil v2/o/video2_kai_dari_dlaga.mp4 $D/video2_kai_dari_dlaga.mp4; cp v2/o/*.srt $D/; echo V2 kecil
wait; kecil v3/o/transformasi_16_petarung.mp4 $D/transformasi_16_petarung.mp4; echo V3 kecil
