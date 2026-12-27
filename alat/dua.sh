#!/bin/bash
# dua.sh <keluar.jpg> "resep dx dw frame idx,idx,..." ...  : simulasi ketajaman sedang, 2 utas tiap resep, paling banyak 2 sekaligus
cd /tmp/claude-0/s/171780634141/scratchpad; o=$1; shift; export NODE_PATH=$(npm root -g) OMP_NUM_THREADS=2; i=0; L=""
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'set -- {}; rm -rf k/$1; mkdir -p k/$1; timeout 100 ./unsur $1 k/$1 $2 $3 640 $4 6 | cut -c1-90'
for a in "$@"; do set -- $a; ./jepret.sh k/$1 $5 6 480 _d$i.jpg & L="$L _d$i.jpg"; i=$((i+1)); done; wait
python3 - $o $L <<'P'
import sys; from PIL import Image
a=[Image.open(x) for x in sys.argv[2:]]; w=a[0].width; o=Image.new('RGB',(w,sum(i.height for i in a))); y=0
for i in a: o.paste(i,(0,y)); y+=i.height
o.resize((1980,int(o.height*1980/w))).save(sys.argv[1],quality=90)
P
