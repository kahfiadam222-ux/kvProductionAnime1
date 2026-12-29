# pt.sh folder ukuran wilayah:jam:sudut... ; 3 proses sejajar, lalu satu gambar gabungan
cd /tmp/claude-0/s/171780634141/scratchpad; d=$1; u=$2; shift 2; mkdir -p $d; i=0; for s in "$@"; do echo "$s" >> $d/.a$((i%3)); i=$((i+1)); done
for k in 0 1 2; do [ -f $d/.a$k ] && (timeout 170 node kk/scripts/jelajah.mjs $d $(cat $d/.a$k) --ukuran $u 2>&1 | grep GALAT | sort | uniq -c) & done; wait; rm -f $d/.a?
python3 - "$d" "$@" <<'P'
import sys; from PIL import Image; d=sys.argv[1]; L=[Image.open(f"{d}/{s.replace(':','_')}.png").convert('RGB') for s in sys.argv[2:]]; w,h=L[0].size; o=Image.new('RGB',(w*2,h*((len(L)+1)//2)))
for i,q in enumerate(L): o.paste(q,(i%2*w,i//2*h))
o.save(d+'/all.jpg',quality=88)
P
