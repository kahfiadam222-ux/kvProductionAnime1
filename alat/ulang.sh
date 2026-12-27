cd /tmp/claude-0/s/171780634141/scratchpad
r(){ for k in 1 2 3; do node "$@" && return; done; echo GAGAL; }
(r pamer_f.mjs uj/pmr4 88-152; r pamer_f.mjs uj/pmr4 472-536; r pamer_f.mjs uj/pmr4 664-728) & (r evolusi.mjs uj/ev2 326-424; r evolusi.mjs uj/ev2 0-100) & wait
echo $(ls uj/pmr4 | wc -l) $(ls uj/ev2 | wc -l)
V=/home/user/video-serial; E="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
ffmpeg -v error -y -framerate 24 -i uj/pmr4/%04d.jpg -i uj/pamer.wav $E $V/pamer_16_tokoh_kv1media_v4.mp4
ffmpeg -v error -y -framerate 24 -i uj/ev2/%04d.jpg -i uj/ev.wav $E $V/evolusi_kawah_upas_bara_kv1media.mp4
for f in pamer_16_tokoh_kv1media_v4 evolusi_kawah_upas_bara_kv1media; do python3 patah.py $V/$f.mp4 0 32 | tail -1; done; echo ULANG_OK
