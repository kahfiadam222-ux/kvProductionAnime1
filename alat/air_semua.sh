cd /tmp/claude-0/s/171780634141/scratchpad
r(){ for k in 1 2 3; do node "$@" && return; done; echo GAGAL; }
(r evolusi_air.mjs uj/air5 0-125; r pamer_f.mjs uj/pmr5 424-456) & (r evolusi_air.mjs uj/air5 125-250; r pamer_f.mjs uj/pmr5 456-489) & wait
echo $(ls uj/air5 | wc -l) $(ls uj/pmr5 | wc -l)
V=/home/user/video-serial; E="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
ffmpeg -v error -y -framerate 24 -i uj/air5/%04d.jpg -i uj/air.wav $E $V/levin_roh_air_kv1media.mp4 & ffmpeg -v error -y -framerate 24 -i uj/pmr5/%04d.jpg -i uj/pamer.wav $E $V/pamer_16_tokoh_kv1media_v5.mp4 & wait
python3 patah.py $V/levin_roh_air_kv1media.mp4 0 10.4 | tail -1; python3 patah.py $V/pamer_16_tokoh_kv1media_v5.mp4 0 32 | tail -1; echo AIR_OK
