cd /tmp/claude-0/s/171780634141/scratchpad; mkdir -p uj/pmr4 uj/ev2
r(){ for k in 1 2 3; do node "$@" && return; done; echo GAGAL "$@"; }
r pamer_f.mjs uj/pmr4 0-256 & r pamer_f.mjs uj/pmr4 256-512 & r pamer_f.mjs uj/pmr4 512-768 & wait; echo PM_SELESAI $(ls uj/pmr4 | wc -l)
python3 pamer_audio.py; ffmpeg -v error -y -framerate 24 -i uj/pmr4/%04d.jpg -i uj/pamer.wav -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart uj/pamer4.mp4 && echo PAMER4_OK
r evolusi.mjs uj/ev2 0-192 & r evolusi.mjs uj/ev2 192-384 & r evolusi.mjs uj/ev2 384-576 & wait; echo EV_SELESAI $(ls uj/ev2 | wc -l)
ffmpeg -v error -y -framerate 24 -i uj/ev2/%04d.jpg -i uj/ev.wav -c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart uj/evolusi2.mp4 && echo EV2_OK
