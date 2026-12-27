cd /tmp/claude-0/s/171780634141/scratchpad; K=/home/user/kartun-kisah; AS=/home/user/aset-dunia; mkdir -p $AS uk/all
for f in $K/aset/unsur/*.mp4; do nice ffmpeg -v error -y -i $f -c:v libx264 -preset slow -crf 26 -g 24 -pix_fmt yuv420p -threads 1 uk/all/$(basename $f); done; echo klip selesai
while pgrep -f "antre.sh" >/dev/null; do sleep 4; done
node $K/scripts/render.mjs --bentuk $AS/transformasi --pose siaga,angkat --skala 4 &
node $K/scripts/dunia.mjs --foto $AS/panorama_16x9 --ukuran 1920x1080 & wait
node $K/scripts/dunia.mjs --foto $AS/panorama_9x16 --ukuran 1080x1920; echo foto selesai
