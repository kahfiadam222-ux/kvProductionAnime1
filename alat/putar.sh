#!/bin/bash
# putar.sh keluar.jpg kolom lebar argumen...
S=/tmp/claude-0/s/171780634141/scratchpad; o=$1; k=$2; l=$3; shift 3; d=$S/pt_$(basename $o .jpg); rm -rf $d; mkdir -p $d
timeout 170 node /home/user/kartun-kisah/scripts/render.mjs --putar $d "$@" 2>&1 | tail -15
python3 - "$d" "$o" "$k" "$l" <<'P'
import sys,glob,os
from PIL import Image
d,o,k,l=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
L=sorted(glob.glob(d+'/*.png'),key=os.path.getmtime)
if L:
  I=[Image.open(f).convert('RGBA') for f in L]; h=int(l*I[0].height/I[0].width); r=-(-len(I)//k); C=Image.new('RGB',(k*l,r*h),(96,104,124))
  for i,m in enumerate(I):
    m=m.resize((l,h),3); C.paste(m,(i%k*l,i//k*h),m)
  C.save(o,quality=90)
P
