#!/bin/bash
# jepret.sh <folder> <idx,idx> <kolom> <ukuran> <keluar.jpg> [frag]
cd /tmp/claude-0/s/171780634141/scratchpad; python3 - "$1" "$2" <<'P'
import sys; from PIL import Image; import os
d=sys.argv[1]
for i in sys.argv[2].split(','):
    for k in 'gc':
        p=f'{d}/{k}_{int(i):03d}.pgm'
        if os.path.exists(p): Image.open(p).save(p[:-3]+'png',compress_level=1)
P
T=/tmp/claude-0/s/171780634141/scratchpad/_p$$.png; n=$(echo $2 | tr ',' '\n' | wc -l); r=$(( (n + $3 - 1) / $3 )); NODE_PATH=$(npm root -g) node shot.mjs "lihat.html?d=$1&i=$2&k=$3&s=$4&p=$6" $T $(($3*$4)) $((r*$4)) && python3 -c "from PIL import Image; Image.open('$T').convert('RGB').save('$5',quality=92)"; rm -f $T
