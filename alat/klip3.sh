cd /tmp/claude-0/s/171780634141/scratchpad; V=/home/user/video-serial
r(){ for k in 1 2 3; do node evolusi_$1.mjs uj/$2 $3 | tail -1 && return; done; }
(r kenshin gk 0-126; r emma ge 0-126) & (r kenshin gk 127-253; r emma ge 127-253) & (r klara gl 0-126; r klara gl 127-253) & wait
for n in kenshin klara emma; do python3 ${n}_audio.py | tail -1; done
X="-c:v libx264 -preset fast -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart"
for q in "gk kenshin kenshin_tiga_pedang" "gl klara klara_benang" "ge emma emma_cermin"; do set -- $q; echo "$2 $(ls uj/$1 | wc -l) frame"; ffmpeg -v error -y -framerate 24 -i uj/$1/%04d.jpg -i uj/$2.wav $X $V/$3_kv1media.mp4 && python3 patah.py $V/$3_kv1media.mp4 0 10.5; ffmpeg -i $V/$3_kv1media.mp4 -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input Int\|Input True"; done; echo SELESAI
