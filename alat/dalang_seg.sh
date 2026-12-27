cd /tmp/claude-0/s/171780634141/scratchpad
for i in $(seq 200); do grep -q PM_SELESAI /tmp/claude-0/-home-user/70102fbd-ed10-501e-87f2-ca33983499f8/tasks/blrs5986g.output && break; sleep 10; done
for k in 1 2 3; do node pamer_f.mjs uj/pm3 296-344 && break; done
cp uj/pm3/*.jpg uj/pmr3/; ls uj/pm3 | wc -l; ls uj/pmr3/*.jpg | wc -l
python3 pamer_audio.py; ffmpeg -v error -y -framerate 24 -i uj/pmr3/%04d.jpg -i uj/pamer.wav -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart uj/pamer4.mp4 && echo PAMER4_SELESAI
