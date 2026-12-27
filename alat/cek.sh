#!/bin/bash
# cek.sh <keluar.jpg> resep:idx,idx,.. ...   simulasi kecil + pratinjau, paralel
cd /tmp/claude-0/s/171780634141/scratchpad; o=$1; shift; export NODE_PATH=$(npm root -g)
./uji.sh .0075 .0155 512 ${FR:-42} $(for a in "$@"; do echo ${a%%:*}; done) | cut -c1-90
i=0; L=""; for a in "$@"; do ./jepret.sh k/${a%%:*} ${a##*:} 6 480 _c$i.jpg & L="$L _c$i.jpg"; i=$((i+1)); done; wait
python3 - $o $L <<'P'
import sys; from PIL import Image
ims=[Image.open(k) for k in sys.argv[2:]]; w=ims[0].width; h=sum(i.height for i in ims); o=Image.new('RGB',(w,h)); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.resize((1980,int(h*1980/w))).save(sys.argv[1],quality=90)
P
