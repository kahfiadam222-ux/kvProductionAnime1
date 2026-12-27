cd /tmp/claude-0/s/171780634141/scratchpad
r(){ for k in 1 2 3; do node "$@" && return; done; echo GAGAL; }
(r pamer_f.mjs uj/pmr5 0-400; r evolusi.mjs uj/ev3 0-290) & (r pamer_f.mjs uj/pmr5 400-768; r evolusi.mjs uj/ev3 290-576) & wait
echo $(ls uj/pmr5 | wc -l) $(ls uj/ev3 | wc -l)
V=/home/user/video-serial; E="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
ffmpeg -v error -y -framerate 24 -i uj/pmr5/%04d.jpg -i uj/pamer.wav $E $V/pamer_16_tokoh_kv1media_v4.mp4
ffmpeg -v error -y -framerate 24 -i uj/ev3/%04d.jpg -i uj/ev.wav $E $V/evolusi_kawah_upas_bara_kv1media.mp4
for f in pamer_16_tokoh_kv1media_v4 evolusi_kawah_upas_bara_kv1media; do python3 patah.py $V/$f.mp4 0 32 | tail -1; done; echo ULANG_OK
