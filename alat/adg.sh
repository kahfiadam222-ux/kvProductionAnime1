#!/bin/bash
# adg.sh <keluar.jpg> <kolom> <lebar> adegan:frac,frac ...   frame dari _siap.json; adegan = nomor, frac = 0..1 dari lama adegan (atau +detik)
cd /tmp/claude-0/s/171780634141/scratchpad; o=$1; k=$2; w=$3; shift 3
t=$(python3 - "$@" <<'P'
import json,sys
e=json.load(open('d3/enam_belas_pendekar_siap.json')); A=e['adegan']; T=[]
for q in sys.argv[1:]:
    i,f=q.split(':'); i=int(i); a=A[i]['t0']; b=A[i+1]['t0'] if i+1<len(A) else e['durasi']
    T+= [a+float(v[1:]) if v[0]=='+' else a+(b-a)*float(v) for v in f.split(',')]
print(' '.join('%.3f'%v for v in T))
P
); rm -rf s/adg; mkdir -p s/adg; n=$(echo $t | wc -w); set -- $t; b=$(( (n+2)/3 )); for g in 0 1 2; do L=$(echo "${@:$((g*b+1)):$b}" | tr ' ' ','); [ -n "$L" ] && node /home/user/kartun-kisah/scripts/render.mjs d3/enam_belas_pendekar_siap.json --still $L --out s/adg ${DRAFT---draft} 2>&1 | grep -v "^ok" & done; wait
python3 lb.py s/adg $o $w $k
