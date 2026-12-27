cd /tmp/claude-0/s/171780634141/scratchpad; V=/home/user/video-serial; mkdir -p gkr/seg uj/na7 uj/pmr7 uj/ev7 uj/air7 ep2/seg7
r(){ for k in 1 2 3; do "$@" && return; done; echo GAGAL "$@"; }
g(){ for a in $1; do r node kk_g/scripts/render.mjs gkr/gerak_luwes_siap.json --bagian $a --mutu 12 --workers 1 --out gkr/seg/${a%-*}.mp4 | tail -1; done; }
[ -d kk_g ] || cp -r kk kk_g
g "0-4 4-8 8-12" & g "12-16 16-20" & g "20-24 24-26.6" & wait
for a in 0 4 8 12 16 20 24; do echo "file '$a.mp4'"; done > gkr/seg/l.txt
ffmpeg -v error -y -f concat -safe 0 -i gkr/seg/l.txt -i gkr/gerak_luwes_audio.wav -vf "drawtext=text='@kv1media':fontfile=/tmp/claude-0/s/171780634141/scratchpad/m.ttf:fontsize=30:fontcolor=white@.5:x=(w-tw)/2:y=h*.70" -c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $V/latihan_gerak_luwes_kv1media.mp4; echo GERAK_OK
E="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
e(){ ffmpeg -v error -y -framerate 24 -i uj/$1/%04d.jpg -i uj/$2.wav $E $V/$3.mp4; echo "$3 $(ls uj/$1 | wc -l)"; }
(r node evolusi_naira.mjs uj/na7 0-254; r node evolusi.mjs uj/ev7 0-290) & (r node pamer_f.mjs uj/pmr7 0-384; r node evolusi.mjs uj/ev7 290-576) & (r node pamer_f.mjs uj/pmr7 384-768; r node evolusi_air.mjs uj/air7 0-250) & wait
e na7 naira naira_serigala_angin_kv1media; e pmr7 pamer pamer_16_tokoh_kv1media_v6; e ev7 ev evolusi_kawah_upas_bara_kv1media_v2; e air7 air levin_roh_air_kv1media_v2; echo KLIP_OK
bash eps2_luwes.sh 3
