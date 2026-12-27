#!/bin/bash
# uji6.sh <keluar.jpg> resep:t,t,t ...   (t = waktu klip) paralel 3
cd /tmp/claude-0/s/171780634141/scratchpad; o=$1; shift
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'a={}; k=${a%%:*}; t=$(python3 -c "print(\",\".join(str(round(float(x)+.4,3)) for x in \"${a##*:}\".split(\",\")))"); rm -rf s/$k; node /home/user/kartun-kisah/scripts/render.mjs s/$k.json --still $t --out s/$k ${DRAFT---draft} 2>&1 | grep -v "^ok"'
python3 - $o "$@" <<'P'
import sys,glob; from PIL import Image
w=330; L=[]
for a in sys.argv[2:]:
    k=a.split(':')[0]; L+=sorted(glob.glob(f's/{k}/*.png'),key=lambda p: float(p.rsplit('_',1)[1][:-4]))
n=6; h=w*16//9; r=(len(L)+n-1)//n; O=Image.new('RGB',(w*n,h*r))
for i,p in enumerate(L): O.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(w*(i%n),h*(i//n)))
O.save(sys.argv[1],quality=92)
P
