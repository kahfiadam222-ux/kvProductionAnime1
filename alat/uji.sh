# uji.sh episode.json keluaran.jpg kolom lebar t...
cd /tmp/claude-0/s/171780634141/scratchpad; e=$1; o=$2; k=$3; w=$4; shift 4; n=$(basename $e .json); mkdir -p uj/$n; rm -f uj/$n/f_*.png
[ $e -nt uj/$n/siap.json ] && { python3 kk/scripts/buat.py $e --out uj/$n --cek --draft > uj/$n/c.log 2>&1 || tail -5 uj/$n/c.log; cp uj/$n/*_siap.json uj/$n/siap.json; }
a=$(echo $@ | tr ' ' '\n' | awk 'NR%2==1' | paste -sd,); b=$(echo $@ | tr ' ' '\n' | awk 'NR%2==0' | paste -sd,)
for q in $a $b; do timeout 200 node kk/scripts/render.mjs uj/$n/siap.json --draft --still $q --out uj/$n 2>&1 | grep -iv "^ok" | cut -c1-500 & done; wait
python3 lembar.py $o $k $w $(for t in $@; do f=uj/$n/f_$(printf %.2f $t).png; [ -f $f ] && echo $f; done)
