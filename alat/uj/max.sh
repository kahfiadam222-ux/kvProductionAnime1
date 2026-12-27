for f in palurune haori gaya tubuh3d bentuk; do cp kk_set/engine/$f.js uj/_c.mjs; node --check uj/_c.mjs 2>&1 | head -5 | cut -c1-200 | grep . && exit 1; done
KK=kk_set TUNGGU=30000 node shotq.mjs "evo.html?id=wira&k=${5:-4}&s=${6:-1.9}&w=${7:-284}&h=300&hd=${3:-70,70,70,70}&bl=${4:-0,1,2,3}&p2=${2:-diam}&ny=${8:-.1}" $1 2160 570 2>&1 | grep -v "Shadow\|404\|Canvas2D" | cut -c1-500 | head
