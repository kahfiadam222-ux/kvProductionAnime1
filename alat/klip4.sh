cd /tmp/claude-0/s/171780634141/scratchpad; V=/home/user/video-serial
r(){ for k in 1 2 3; do node evolusi_$1.mjs uj/$2 $3 | tail -1 && return; done; echo GAGAL $1 $3; }
(r kenshin jk 0-126; r emma je 0-126; r naira jn 0-126) & (r kenshin jk 127-253; r emma je 127-253; r naira jn 127-254) & (r klara jl 0-126; r klara jl 127-253; r air ja 0-250) & wait
X="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
for q in "jk kenshin kenshin_tiga_pedang" "jl klara klara_benang" "je emma emma_cermin" "jn naira naira_serigala_angin" "ja air levin_roh_air"; do set -- $q; F=$V/$3_kv1media_v2.mp4; ffmpeg -v error -y -framerate 24 -i uj/$1/%04d.jpg -i uj/$2.wav $X $F && python3 patah.py $F 0 10.3 | tail -1; echo "$3 $(ls uj/$1 | wc -l) $(ffmpeg -i $F -af loudnorm=print_format=summary -f null - 2>&1 | grep 'Input Int\|Input True' | tr '\n' ' ')"; done; echo SELESAI
