# klip10.sh : render penuh 8 klip di panggung 3D, 2 proses, lalu pasang suara dan cek patah
cd /tmp/claude-0/s/171780634141/scratchpad; V=/home/user/video-serial
r(){ for k in 1 2 3; do node $1.mjs uj/$2 $3 | tail -1; [ ${PIPESTATUS[0]} = 0 ] && return; done; echo GAGAL $1 $3; }
Q=(); for q in "evolusi_kenshin r9k 254" "evolusi_emma r9m 254" "evolusi_naira r9n 254" "evolusi_air r9a 250" "evolusi_klara r9l 254" "evolusi_rg r9g 432" "evolusi r9e 576" "pamer_f r9p 768"; do set -- $q; for ((a=0;a<$3;a+=64)); do b=$((a+64)); [ $b -gt $3 ] && b=$3; Q+=("$1 $2 $a-$b"); done; done
export -f r; printf '%s\n' "${Q[@]}" | xargs -P${P:-3} -L1 bash -c 'r "$@"' _
X="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
for q in "r9k kenshin kenshin_tiga_pedang_kv1media_v7" "r9m emma emma_cermin_kv1media_v7" "r9n naira naira_roh_angin_kv1media_v7" "r9a air levin_roh_air_kv1media_v7" "r9l klara klara_benang_kv1media_v7" "r9g rg evolusi_rin_arno_kv1media_v3" "r9e ev evolusi_kawah_upas_bara_kv1media_v7" "r9p pamer pamer_16_tokoh_kv1media_v8"; do set -- $q; F=$V/$3.mp4; ffmpeg -v error -y -framerate 24 -i uj/$1/%04d.jpg -i uj/$2.wav $X $F; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F); echo "$3 $(ls uj/$1/*.jpg | wc -l) $D $(python3 patah.py $F 0 ${D%.*} | tail -1) $(stat -c %s $F)"; done; echo SELESAI
