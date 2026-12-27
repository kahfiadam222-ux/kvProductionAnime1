cd /tmp/claude-0/s/171780634141/scratchpad; mkdir -p uj/na5 uj/ev4 uj/air6 uj/pmr6; [ -f uj/pmr6/0000.jpg ] || { cp uj/pmr5/*.jpg uj/pmr6/; for i in $(seq 138 198); do rm -f uj/pmr6/$(printf %04d $i).jpg; done; }
r(){ for k in 1 2 3; do node "$@" && return; done; echo GAGAL; }
(r evolusi_naira.mjs uj/na5 0-127; r pamer_f.mjs uj/pmr6 138-168; r evolusi.mjs uj/ev4 0-290; r evolusi_air.mjs uj/air6 0-125) & (r evolusi_naira.mjs uj/na5 127-254; r pamer_f.mjs uj/pmr6 168-199; r evolusi.mjs uj/ev4 290-576; r evolusi_air.mjs uj/air6 125-250) & wait
echo $(for d in na5 pmr6 ev4 air6; do ls uj/$d | wc -l; done)
V=/home/user/video-serial; E="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
e(){ ffmpeg -v error -y -framerate 24 -i uj/$1/%04d.jpg -i uj/$2.wav $E $V/$3.mp4; python3 patah.py $V/$3.mp4 0 32 | tail -1; }
(e na5 naira naira_serigala_angin_kv1media; e pmr6 pamer pamer_16_tokoh_kv1media_v6) & (e ev4 ev evolusi_kawah_upas_bara_kv1media_v2; e air6 air levin_roh_air_kv1media_v2) & wait; echo NAIRA_OK
